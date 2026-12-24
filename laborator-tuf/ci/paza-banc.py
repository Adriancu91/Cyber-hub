#!/usr/bin/env python3
"""The guard of the TUF laptop: one guard, on the battery (Adrian, 23 Dec 23:42-23:43, DECIZII.md; centre's orders of
23:44 and 23:46): "so that the laptop does not run out of charge". On mains with the battery not falling: full power,
no other brake than the emergency one at 98 C.

Runs by itself, every 5 seconds:
- M-28 (24 Dec 03:34): the way out needs no 98 %: 10 minutes on mains with the battery no longer falling. The level
  then is the mark (~/laborator-ci/paza-reper): every percent lost under it starts survival again, with an ALARM; at
  90 % or less survival stays until Adrian decides.
- SURVIVAL MODE (centre's correction of 24 Dec 00:16, M-24) when the battery shows 97 % or less (under the level it had
  when the last survival ended, if that was lower), or when the mains are missing for more than 60 seconds without a
  break. A short dip on battery with the percentage unchanged is only counted (~/laborator-ci/paza-baterie.log);
  an ALARM goes to the centre at once only if they pass 10 in an hour or one lasts more than 30 seconds:
  (1) all heavy work frozen (SIGSTOP): everything under the CI loop (ci-tuf.sh) and the candidate clock
      (candidat-ceas.sh), and the R4 exam download (aduce.py); nothing is killed;
  (2) the power profile "power-saver" (powerprofilesctl, no administrator rights);
  (3) the screen at its lowest brightness (GNOME's own setting over D-Bus); never a suspend (the sleep inhibitor
      stays);
  (4) the relay, the Dispatcher and the sessions are not touched;
  (5) an ALARM line in posta/centru.md of the hub with the time and the battery, one line for every 10 % lost and
      one when the mains come back;
  (6) back to normal (the profile and the brightness from before, SIGCONT) after 10 minutes on mains without a break
      and the battery no longer falling.
- the emergency brake: the processor above 98 C for a minute -> one slot less (down to 2) from the next pass; a slot
  taken so is given back after an hour without heat, up to the count it had.
- the slots live in ~/laborator-ci/locuri, which ci-tuf.sh reads at the start of each pass;
- the log ~/laborator-ci/paza-banc.log (also one line every 10 minutes with the temperature and the state).

  paza-banc.py            run (one copy: a lock in ~/laborator-ci/lucru/locks/paza-banc.lock)
Reads /sys and /proc; changes only the user-level power profile and screen brightness.
"""
import fcntl
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

CI = Path.home() / "laborator-ci"
SLOTS = CI / "locuri"
LOG = CI / "paza-banc.log"
HUB = Path(__file__).resolve().parents[2]
TICK, CALM_S, HOT_C, HOT_S, RAISE_S = 5, 600, 98.0, 60, 3600
MAX_SLOTS, MIN_SLOTS = 8, 2
LOW_PCT = 98
OFF_S, DIP_LONG_S, DIPS_PER_H = 60, 30, 10
FLOOR_PCT = 90          # M-28: at 90 % or less, survival stays until Adrian decides
MARK = CI / "paza-reper"
# M-29 (centre, 24 Dec 04:07, until Adrian wakes): after survival the profile is "power-saver", not the one from before;
# with this file present, one more dip or one more percent lost stops the bench for good (no way out by itself).
AFTER_PROFILE = "power-saver"
STRICT = CI / "paza-strict"   # the battery level of the last way out (kept over a restart of the guard)
DIPS = CI / "paza-baterie.log"
ROOTS = ("ci-tuf.sh", "candidat-ceas.sh", "examene/r4/program/aduce.py")


def say(line):
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {line}\n")


def read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return None


def on_mains():
    ac = read("/sys/class/power_supply/ACAD/online")
    status = read("/sys/class/power_supply/BAT1/status")
    return ac != "0" and status != "Discharging"


def battery():
    return read("/sys/class/power_supply/BAT1/capacity") or "?"


def capacity():
    try:
        return int(battery())
    except ValueError:
        return None


def profile(name=None):
    """Reads (no name) or sets the power profile; user level, no password."""
    try:
        if name is None:
            return subprocess.run(["powerprofilesctl", "get"], capture_output=True, text=True, timeout=20).stdout.strip()
        subprocess.run(["powerprofilesctl", "set", name], capture_output=True, timeout=20, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return name


BRIGHT = ["gdbus", "call", "--session", "--dest", "org.gnome.SettingsDaemon.Power", "--object-path",
          "/org/gnome/SettingsDaemon/Power", "--method"]
IFACE = ["org.gnome.SettingsDaemon.Power.Screen", "Brightness"]


def brightness(value=None):
    env = dict(os.environ, DISPLAY=os.environ.get("DISPLAY", ":1"),
               DBUS_SESSION_BUS_ADDRESS=os.environ.get("DBUS_SESSION_BUS_ADDRESS", f"unix:path=/run/user/{os.getuid()}/bus"))
    try:
        if value is None:
            out = subprocess.run(BRIGHT + ["org.freedesktop.DBus.Properties.Get"] + IFACE, capture_output=True,
                                 text=True, timeout=20, env=env).stdout
            return int("".join(ch for ch in out if ch.isdigit()) or -1)
        subprocess.run(BRIGHT + ["org.freedesktop.DBus.Properties.Set"] + IFACE + [f"<{value}>"],
                       capture_output=True, timeout=20, env=env)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None
    return value


def cpu_temp():
    for z in Path("/sys/class/thermal").glob("thermal_zone*"):
        if read(z / "type") == "x86_pkg_temp":
            t = read(z / "temp")
            return float(t) / 1000 if t else None
    return None


def gpu_temp():
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=10).stdout.strip()
        return float(out)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def processes():
    """{pid: (ppid, command line)} of all processes."""
    out = {}
    for d in Path("/proc").iterdir():
        if not d.name.isdigit():
            continue
        try:
            stat = (d / "stat").read_text()
            ppid = int(stat[stat.rindex(")") + 2:].split()[1])
            cmd = (d / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
        except (OSError, ValueError):
            continue
        out[int(d.name)] = (ppid, cmd)
    return out


def heavy():
    """The pids under the bench's roots (not the roots themselves: the loop only waits for its children)."""
    procs = processes()
    roots = {p for p, (_, cmd) in procs.items() if any(r in cmd for r in ROOTS) and "paza-banc" not in cmd}
    # The download has no children to wait for it: it is frozen itself.
    own = {p for p in roots if "aduce.py" in procs[p][1] and procs[p][1].startswith(("python", "/usr/bin/python"))}
    children = {}
    for p, (pp, _) in procs.items():
        children.setdefault(pp, []).append(p)
    out, todo = set(), list(roots)
    while todo:
        for c in children.get(todo.pop(), []):
            if c not in out:
                out.add(c)
                todo.append(c)
    return (out | own) - {os.getpid()}


def stopped_heavy():
    """Heavy processes already frozen (a guard restarted during survival finds them so)."""
    n = 0
    for p in heavy():
        try:
            if Path(f"/proc/{p}/stat").read_text().rsplit(")", 1)[1].split()[0] == "T":
                n += 1
        except (OSError, IndexError):
            pass
    return n


def signal_all(sig):
    n = 0
    # Twice: a child started between the listing and the signal is caught the second time.
    for _ in range(2):
        for p in heavy():
            try:
                os.kill(p, sig)
                n += 1
            except OSError:
                pass
    return n


def slots():
    try:
        return int(read(SLOTS) or MAX_SLOTS)
    except ValueError:
        return MAX_SLOTS


def set_slots(n, why):
    n = max(MIN_SLOTS, min(MAX_SLOTS, n))
    if n != slots():
        SLOTS.write_text(f"{n}\n")
        say(f"bancul pe {n} locuri de la trecerea urmatoare ({why})")


def alarm(text):
    """One line in the hub's posta/centru.md, committed and pushed (best effort: the log has it anyway)."""
    say("POSTA: " + text)
    line = f"- {time.strftime('%Y-%m-%d %H:%M')} · laborator-tuf · {text}\n"
    git = ["git", "-C", str(HUB)]
    who = ["-c", "user.name=Laborator TUF", "-c", "user.email=adriancu91@users.noreply.github.com"]
    try:
        subprocess.run(git + ["pull", "-q", "--rebase", "--autostash"], timeout=120, capture_output=True)
        with (HUB / "posta" / "centru.md").open("a", encoding="utf-8") as f:
            f.write(line)
        subprocess.run(git + ["add", "posta/centru.md"], timeout=60, capture_output=True)
        subprocess.run(git + who + ["commit", "-q", "-m", "laborator-tuf: paza bancului (ALARMA)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>",
                                    "--", "posta/centru.md"], timeout=60, capture_output=True)
        for _ in range(3):
            subprocess.run(git + ["pull", "-q", "--rebase", "--autostash"], timeout=120, capture_output=True)
            push = subprocess.run(git + ["-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential", "push", "-q"],
                                  timeout=120, capture_output=True)
            if push.returncode == 0:
                return
        say("posta: nu am putut impinge in hub (ramane in jurnal)")
    except (OSError, subprocess.TimeoutExpired) as e:
        say(f"posta: eroare {e}")


def main():
    lock = open(CI / "lucru" / "locks" / "paza-banc.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("paza-banc: ruleaza deja", file=sys.stderr)
        return 1
    say(f"pornit (pid {os.getpid()}): supravietuire sub {LOW_PCT} % sau {OFF_S} s fara priza; treceri scurte doar numarate, frana {HOT_C:g} C, "
        f"{CALM_S // 60} min pe priza pana la reluare, locuri {slots()}")
    frozen_at, mains_since = None, time.time()
    hot_since, last_change, next_note = None, time.time(), time.time()
    worst, low_mark = 0.0, None
    # M-28: after a way out, the level of then is the mark; one percent lost under it starts survival again.
    try:
        floor = min(LOW_PCT, int(read(MARK) or LOW_PCT))
    except ValueError:
        floor = LOW_PCT
    saved_profile, saved_bright = None, None
    taken = 0       # slots taken by the heat brake: only those are given back
    off_since, off_pct, dips, warned = None, None, [], 0.0
    pct_at_mains = None
    hold = False    # M-29: stopped for good, no way out by itself
    if stopped_heavy():
        frozen_at, mains_since, saved_profile, saved_bright = time.time(), (time.time() if on_mains() else None), AFTER_PROFILE, 30
        pct_at_mains, low_mark = capacity(), capacity()
        say(f"pornit in modul de supravietuire: {stopped_heavy()} procese grele gasite oprite")
    while True:
        time.sleep(TICK)
        now = time.time()
        c = cpu_temp()
        mains = on_mains()
        pct = capacity()
        low = pct is not None and pct < floor
        if c is not None and frozen_at is not None:
            worst = max(worst, c)
        # A dip on battery: counted while it lasts; survival only past OFF_S.
        if not mains and off_since is None:
            off_since, off_pct = now, pct
        if mains and off_since is not None:
            took = now - off_since
            dips = [t for t in dips if now - t < 3600] + [off_since]
            with DIPS.open("a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(off_since))} pe baterie {took:.0f} s, "
                        f"bateria {off_pct} -> {pct} %\n")
            if frozen_at is None and (took > DIP_LONG_S or (len(dips) > DIPS_PER_H and now - warned > 3600)):
                warned = now if len(dips) > DIPS_PER_H else warned
                alarm(f"**ALARMĂ {time.strftime('%H:%M')}: treceri scurte pe baterie** — ultima {took:.0f} s, "
                      f"{len(dips)} în ultima oră, bateria {pct} % (fără oprire: modul de supraviețuire pornește doar sub "
                      f"{LOW_PCT} % sau după {OFF_S} s fără priză).")
            off_since = None
        long_off = off_since is not None and now - off_since > OFF_S
        strict_hit = STRICT.exists() and frozen_at is None and (off_since is not None or low)
        if strict_hit:
            n = signal_all(signal.SIGSTOP)
            frozen_at, hold, worst, low_mark, mains_since, pct_at_mains = now, True, c or 0.0, pct, None, pct
            saved_profile, saved_bright = AFTER_PROFILE, brightness()
            profile("power-saver")
            brightness(0)
            why = "a trecut iar pe baterie" if off_since is not None else f"a pierdut încă un procent (sub {floor} %)"
            alarm(f"**ALARMĂ {time.strftime('%H:%M')}: laptopul {why}, bateria {battery()} %, pe „putere mică”. "
                  f"Bancul e OPRIT DE TOT (M-29):** SIGSTOP la {n} procese, ecranul la minimum, fără suspendare; "
                  f"nu se mai pornește singur — așteaptă hotărârea lui Adrian sau a centrului.")
            continue
        if frozen_at is None and (long_off or low):
            n = signal_all(signal.SIGSTOP)
            frozen_at, worst, low_mark, mains_since = now, c or 0.0, pct, (now if mains else None)
            pct_at_mains = pct
            saved_profile, saved_bright = profile(), brightness()
            profile("power-saver")
            brightness(0)
            why = (f"e pe baterie de peste {OFF_S} s" if long_off else f"bateria a scăzut sub {floor} %")
            alarm(f"**ALARMĂ {time.strftime('%H:%M')}: laptopul {why}, bateria {battery()} %** (procesorul {c or 0:.0f} C, "
                  f"placa {gpu_temp() or 0:.0f} C). **Modul de supraviețuire:** munca grea oprită (SIGSTOP la {n} procese: "
                  f"bancul, candidatul, descărcarea R4), profilul „putere mică”, ecranul la minimum, fără suspendare; "
                  f"releul, Dispecerul și sesiunile merg. Revin la normal după {CALM_S // 60} minute neîntrerupte pe priză, "
                  f"cu bateria care nu mai scade.")
            continue
        if frozen_at is None:
            pass
        elif not mains:
            if mains_since is not None:
                alarm(f"{time.strftime('%H:%M')}: iar pe baterie, {battery()} % (modul de supraviețuire rămâne).")
            mains_since = None
            if pct is not None and low_mark is not None and pct <= low_mark - 10:
                low_mark = pct
                alarm(f"{time.strftime('%H:%M')}: tot pe baterie, **{pct} %** (modul de supraviețuire).")
            continue
        else:
            if mains_since is None:
                mains_since, pct_at_mains = now, pct
                alarm(f"{time.strftime('%H:%M')}: **priza a revenit**, bateria {battery()} %; revin la normal după "
                      f"{CALM_S // 60} minute neîntrerupte, cu bateria care nu mai scade.")
            if pct is not None and pct_at_mains is not None and pct < pct_at_mains:
                mains_since, pct_at_mains = now, pct       # still falling on mains: the 10 minutes start again
            if hold or now - mains_since < CALM_S:
                continue
            if pct is not None and pct <= FLOOR_PCT:
                if low_mark != -1:
                    low_mark = -1
                    alarm(f"{time.strftime('%H:%M')}: bateria e la **{pct} %** (≤ {FLOOR_PCT} %): rămân în modul de "
                          f"supraviețuire până hotărăște Adrian (M-28).")
                continue
            n = signal_all(signal.SIGCONT)
            if saved_profile:
                profile(AFTER_PROFILE if AFTER_PROFILE else saved_profile)
            if saved_bright is not None and saved_bright >= 0:
                brightness(saved_bright)
            # A battery that stays lower on mains (it does not charge above its limit) must not start it again.
            floor = min(LOW_PCT, pct if pct is not None else LOW_PCT)
            MARK.write_text(f"{floor}\n")
            alarm(f"**ALARMA s-a încheiat {time.strftime('%H:%M')}:** {CALM_S // 60} min neîntrerupte pe priză; munca "
                  f"reluată (SIGCONT la {n} procese) după {(now - frozen_at) / 60:.0f} min, profilul „{AFTER_PROFILE or saved_profile}”, "
                  f"bateria {battery()} %, procesorul cel mult {worst:.0f} C. Testele oprite la mijloc pot ieși roșii "
                  f"din cauza timpului (nu sunt roșii adevărate).")
            frozen_at, last_change = None, now
            if AFTER_PROFILE:
                STRICT.write_text("M-29\n")
            continue
        if pct is not None and pct >= LOW_PCT and floor != LOW_PCT:
            floor = LOW_PCT
            MARK.write_text(f"{floor}\n")
        # The emergency brake: a minute above the threshold -> one slot less.
        if c is not None and c > HOT_C:
            hot_since = hot_since or now
            if now - hot_since >= HOT_S and slots() > MIN_SLOTS:
                taken += 1
                set_slots(slots() - 1, f"frana: procesorul peste {HOT_C:g} C de un minut")
                hot_since, last_change = None, now
        else:
            hot_since = None
        if taken > 0 and now - last_change >= RAISE_S and hot_since is None:
            taken -= 1
            set_slots(slots() + 1, "o ora fara caldura peste prag (locul luat de frana, inapoi)")
            last_change = now
        if now >= next_note:
            say(f"priza, bateria {battery()} %, procesorul {c or 0:.0f} C, profil {profile()}, bancul pe {slots()} locuri")
            next_note = now + 600

if __name__ == "__main__":
    sys.exit(main())
