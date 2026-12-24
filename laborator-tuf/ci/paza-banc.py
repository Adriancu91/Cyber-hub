#!/usr/bin/env python3
"""The guard of the TUF laptop, version 3 (Adrian's "yes" of 24 Dec 12:38 in DECIZII.md; the centre's note of 12:39,
M-34): the laptop is next to Adrian, on a cooling pad, at full power.

Runs by itself, every 5 seconds:
- the battery at 80 % or less: an ALARM line in posta/centru.md ("Adrian should unplug the charger for a minute": that
  is what starts the recharge on this laptop) and nothing else; the bench goes on at full power. Once per descent: it
  is armed again when the battery is back above 80 %.
- the battery at 50 % or less: the power profile "power-saver" by itself plus an ALARM; it stays (the file
  ~/laborator-ci/paza-putere-mica) until Adrian decides.
- the mains missing for more than 60 seconds without a break: an ALARM (one per absence) and one when they come back.
  Short dips are only counted in ~/laborator-ci/paza-baterie.log.
- a lost percent changes nothing; nothing is frozen any more (no SIGSTOP), so the guard never mistakes the bench's own
  pause (banc-asteapta.py) for a state of its own after a restart.
- the emergency brake: the processor above 98 C for a minute -> one slot less (down to 2) from the next pass; a slot
  taken so is given back after an hour without heat, up to the count it had.
- every hold of the brake goes to ~/laborator-ci/paza-frana.log, more than 3 in an hour = an ALARM (note of 14:40);
  the peak of each minute goes to ~/laborator-ci/paza-temp.log, for the hourly readings;
- the slots live in ~/laborator-ci/locuri, which ci-tuf.sh reads at the start of each pass;
- the log ~/laborator-ci/paza-banc.log (also one line every 10 minutes with the temperature and the state).

  paza-banc.py            run (one copy: a lock in ~/laborator-ci/lucru/locks/paza-banc.lock)
Reads /sys and /proc; changes only the user-level power profile and the slot file.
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
TICK, HOT_C, HOT_S, RAISE_S = 5, 98.0, 60, 3600
MAX_SLOTS, MIN_SLOTS = 8, 2
WARN_PCT, SAVE_PCT = 80, 50
OFF_S = 60
LATCH = CI / "paza-putere-mica"
DIPS = CI / "paza-baterie.log"
TEMPS = CI / "paza-temp.log"     # one line a minute: the processor's peak of that minute (the hourly readings use it)
HOLDS = CI / "paza-frana.log"    # one line each time the 98 C brake held for a minute
HOLDS_PER_H = 3                  # the centre's note of 24 Dec 14:40: more than 3 holds in an hour -> an ALARM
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
    say(f"pornit v3 (pid {os.getpid()}): alarma la {WARN_PCT} %, putere mica la {SAVE_PCT} %, alarma dupa {OFF_S} s "
        f"fara priza, frana {HOT_C:g} C, locuri {slots()}, profil {profile()}")
    hot_since, last_change, next_note = None, time.time(), time.time()
    taken = 0       # slots taken by the heat brake: only those are given back
    pct0 = capacity()
    warned = pct0 is not None and pct0 <= WARN_PCT      # a guard restarted under 80 % does not repeat the alarm
    off_since, off_pct, off_told = None, None, False
    minute_peak, minute_at, holds, holds_told = 0.0, int(time.time() // 60), [], 0.0
    while True:
        time.sleep(TICK)
        now = time.time()
        c = cpu_temp()
        mains = on_mains()
        pct = capacity()
        if not mains and off_since is None:
            off_since, off_pct, off_told = now, pct, False
        if not mains and not off_told and now - off_since > OFF_S:
            off_told = True
            alarm(f"**ALARMĂ {time.strftime('%H:%M')}: laptopul e pe baterie de peste {OFF_S} s, bateria {battery()} %** "
                  f"(procesorul {c or 0:.0f} C). Bancul merge mai departe; la {SAVE_PCT} % trec singur pe „putere mică”.")
        if mains and off_since is not None:
            took = now - off_since
            with DIPS.open("a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(off_since))} pe baterie {took:.0f} s, "
                        f"bateria {off_pct} -> {pct} %\n")
            if off_told:
                alarm(f"{time.strftime('%H:%M')}: **priza a revenit** după {took / 60:.0f} min, bateria {battery()} %.")
            off_since = None
        if pct is not None:
            if pct > WARN_PCT:
                warned = False
            elif not warned:
                warned = True
                alarm(f"**ALARMĂ {time.strftime('%H:%M')}: bateria {pct} %: Adrian să scoată încărcătorul un minut** și "
                      f"să-l pună la loc (așa pornește reîncărcarea). Bancul merge mai departe la putere plină.")
            if pct <= SAVE_PCT and not LATCH.exists():
                LATCH.write_text(f"{time.strftime('%Y-%m-%d %H:%M')} bateria {pct} % (≤ {SAVE_PCT} %)\n")
                profile("power-saver")
                alarm(f"**ALARMĂ {time.strftime('%H:%M')}: bateria {pct} % (≤ {SAVE_PCT} %): am trecut singur pe "
                      f"„putere mică”**, bancul merge mai încet. Rămâne așa până hotărăște Adrian.")
        if c is not None:
            minute_peak = max(minute_peak, c)
        if int(now // 60) != minute_at:
            with TEMPS.open("a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(minute_at * 60))} {minute_peak:.0f}\n")
            minute_peak, minute_at = 0.0, int(now // 60)
        # The emergency brake: a minute above the threshold -> one slot less (each hold is counted).
        if c is not None and c > HOT_C:
            hot_since = hot_since or now
            if now - hot_since >= HOT_S:
                holds = [t for t in holds if now - t < 3600] + [now]
                with HOLDS.open("a", encoding="utf-8") as f:
                    f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} frana a tinut, {c:.0f} C, locuri {slots()}\n")
                if slots() > MIN_SLOTS:
                    taken += 1
                    set_slots(slots() - 1, f"frana: procesorul peste {HOT_C:g} C de un minut")
                hot_since, last_change = None, now
                if len(holds) > HOLDS_PER_H and now - holds_told > 3600:
                    holds_told = now
                    alarm(f"**ALARMĂ {time.strftime('%H:%M')}: frâna de {HOT_C:g} °C a ținut de {len(holds)} ori în ultima "
                          f"oră** (pragul {HOLDS_PER_H}); bancul e acum pe {slots()} locuri. Hotărăște Adrian dacă scădem "
                          f"locurile (nota centrului 24 dec 14:40).")
        else:
            hot_since = None
        if taken > 0 and now - last_change >= RAISE_S and hot_since is None:
            taken -= 1
            set_slots(slots() + 1, "o ora fara caldura peste prag (locul luat de frana, inapoi)")
            last_change = now
        if now >= next_note:
            say(f"{'priza' if mains else 'BATERIE'}, bateria {battery()} %, procesorul {c or 0:.0f} C, "
                f"profil {profile()}, bancul pe {slots()} locuri")
            next_note = now + 600

if __name__ == "__main__":
    sys.exit(main())
