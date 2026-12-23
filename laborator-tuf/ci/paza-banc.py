#!/usr/bin/env python3
"""The bench guard of the TUF laptop (centre's order of 23 Dec 20:25, from Adrian's words at 20:23: "so that we never
lose the relay or the laptop; if the laptop shuts down it does not come back on without me").

Runs by itself, every 5 seconds:
- the charger: at ANY moment on battery (no mains, or the battery discharging with the charger in) all heavy work is
  frozen at once: every process under the CI loop (ci-tuf.sh: candidat.sh, its builds and QEMU) and under the
  candidate clock (candidat-ceas.sh) gets SIGSTOP. Nothing is killed; the relay, the Dispatcher and the sessions are
  not touched. After 10 minutes on mains without a break everything gets SIGCONT, and the bench goes to 2 slots
  (from its next pass), then up one slot per hour of quiet, to at most 8;
- the heat: if the processor stays above 95 C for more than a minute, one slot less (down to 2), from the next pass
  (order of 23 Dec 20:45, from Adrian's decision at 20:43: 8 slots, turbo off);
- the slots live in ~/laborator-ci/locuri, which ci-tuf.sh reads at the start of each pass;
- every battery event is an ALARM line in posta/centru.md of the hub (committed and pushed), and in the log
  ~/laborator-ci/paza-banc.log (also one line every 10 minutes with the temperature and the state).

  paza-banc.py            run (one copy: a lock in ~/laborator-ci/lucru/locks/paza-banc.lock)
Reads only /sys and /proc; changes nothing in the system.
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
TICK, CALM_S, HOT_C, HOT_S, RAISE_S = 5, 600, 95.0, 60, 3600
MAX_SLOTS, MIN_SLOTS = 8, 2
ROOTS = ("ci-tuf.sh", "candidat-ceas.sh")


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
    children = {}
    for p, (pp, _) in procs.items():
        children.setdefault(pp, []).append(p)
    out, todo = set(), list(roots)
    while todo:
        for c in children.get(todo.pop(), []):
            if c not in out:
                out.add(c)
                todo.append(c)
    return out - {os.getpid()}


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
    say(f"pornit (pid {os.getpid()}): prag {HOT_C:g} C, {CALM_S // 60} min pe priza pana la reluare, locuri {slots()}")
    frozen_at, mains_since = None, time.time()
    hot_since, last_change, next_note = None, time.time(), time.time()
    worst = 0.0
    # Slots this guard took away (battery, heat): only those it gives back; a lower count set by hand stays.
    taken = 0
    while True:
        time.sleep(TICK)
        now = time.time()
        c = cpu_temp()
        mains = on_mains()
        if c is not None and frozen_at is not None:
            worst = max(worst, c)
        if not mains:
            mains_since = None
            if frozen_at is None:
                n = signal_all(signal.SIGSTOP)
                frozen_at, worst = now, c or 0.0
                taken += max(0, slots() - MIN_SLOTS)
                set_slots(MIN_SLOTS, "trecere pe baterie")
                alarm(f"**ALARMĂ: laptopul e pe baterie** (bateria {battery()} %, procesorul {c or 0:.0f} C, placa {gpu_temp() or 0:.0f} C): "
                      f"munca grea a bancului oprită pe loc (SIGSTOP la {n} procese); releul, Dispecerul și sesiunile merg. Reiau după 10 minute pe priză, pe 2 locuri.")
            continue
        if mains_since is None:
            mains_since = now
            if frozen_at is not None:
                say(f"din nou pe priza (bateria {battery()} %); astept {CALM_S // 60} minute")
        if frozen_at is not None and now - mains_since >= CALM_S:
            n = signal_all(signal.SIGCONT)
            alarm(f"**ALARMA s-a încheiat:** bancul reluat (SIGCONT la {n} procese) după {(now - frozen_at) / 60:.0f} min oprit, "
                  f"{CALM_S // 60} min neîntrerupte pe priză; bateria {battery()} %, procesorul cel mult {worst:.0f} C cât a stat. "
                  f"Testele în lucru la oprire pot ieși roșii din cauza timpului (le reia trecerea următoare).")
            frozen_at, last_change = None, now
            continue
        if frozen_at is not None:
            continue
        # The heat: 5 minutes above the threshold -> one slot less.
        if c is not None and c > HOT_C:
            hot_since = hot_since or now
            if now - hot_since >= HOT_S and slots() > MIN_SLOTS:
                taken += 1
                set_slots(slots() - 1, f"procesorul peste {HOT_C:g} C de {HOT_S // 60} minute")
                hot_since, last_change = None, now
        else:
            hot_since = None
        # Back up, one slot an hour of quiet.
        if taken > 0 and slots() < MAX_SLOTS and now - last_change >= RAISE_S and hot_since is None:
            taken -= 1
            set_slots(slots() + 1, "o ora fara baterie si fara caldura prelungita")
            last_change = now
        if now >= next_note:
            say(f"priza, procesorul {c or 0:.0f} C, bancul pe {slots()} locuri (fisierul)")
            next_note = now + 600


if __name__ == "__main__":
    sys.exit(main())
