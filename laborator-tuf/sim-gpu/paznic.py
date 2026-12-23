#!/usr/bin/env python3
"""The heat guard for simulations on the TUF laptop's video card (COADA-UNELTE.md, "Placa video a laptopului", G1).

Runs one simulation as its child and keeps it inside Adrian's limits (23 Dec 17:04):
- video card: at most 70 W (one-minute average) and 75 C; at 78 C, or over 70 W on average, the child is paused
  (SIGSTOP to its whole process group) and resumed below 70 C, after at least 20 s, with the last 20 s under 70 W;
- processor: the child gets at most 4 cores (taskset 0-3, 4 threads); at 85 C package temperature it is paused;
- charger: if the laptop leaves the mains the child is stopped at once, an alarm line is written, exit code 3;
- the TUF test bench comes first (centre's answer, 23 Dec 17:30): with the bench idle the limits above; while it runs,
  the simulation may run only with the bench on 4 slots (the guard writes ~/laborator-ci/locuri = 4, read by ci-tuf.sh
  at the start of each pass) and at most one commit waiting for it, with the processor up to 92 C and the card up to
  60 W; more than one commit waiting -> the bench goes back to 6 slots and the simulation waits;
- a log line every minute (temperatures, watts, state) in laborator-tuf/sim-gpu/jurnal-<name>.txt.

  paznic.py <name> [--minute N] -- <command...>       N = stop the child after N minutes of running (paused time is
                                                     not counted: the 20 min / 1 h steps are 20 min / 1 h of work)
Exit code: the child's, 3 = stopped by the charger rule, 4 = stopped at the time limit.
Uses only nvidia-smi and /sys; changes no setting of the card.
"""
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
GPU_W, GPU_HOT, GPU_RESUME, CPU_HOT = 70.0, 78.0, 70.0, 85.0
BENCH_W, BENCH_CPU_HOT, BENCH_SLOTS = 60.0, 92.0, 4
CI = Path.home() / "laborator-ci"
SLOTS_FILE = CI / "locuri"
TICK, AVG_S, MIN_PAUSE = 5, 60, 20


def gpu():
    """(watts, celsius) of the card, or (None, None) when nvidia-smi does not answer."""
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=power.draw.instant,temperature.gpu", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=10).stdout.strip().split(",")
        return float(out[0]), float(out[1])
    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired):
        return None, None


def read(path, scale=1.0):
    try:
        return float(Path(path).read_text().strip()) / scale
    except (OSError, ValueError):
        return None


def cpu_temp():
    for z in Path("/sys/class/thermal").glob("thermal_zone*"):
        if (z / "type").read_text().strip() == "x86_pkg_temp":
            return read(z / "temp", 1000.0)
    return None


def on_mains():
    """True on the charger; False when the charger is gone or the battery discharges."""
    ac = read("/sys/class/power_supply/ACAD/online")
    status = Path("/sys/class/power_supply/BAT1/status")
    discharging = status.exists() and status.read_text().strip() == "Discharging"
    return ac != 0 and not discharging


def bench_busy():
    return subprocess.run(["pgrep", "-f", "qemu-system-x86_64"], capture_output=True).returncode == 0


def bench_slots():
    """The slots of the bench's running pass (its last "<n> locuri" line), or None."""
    try:
        lines = (CI / "ci-tuf.out").read_text(errors="replace").splitlines()[-200:]
    except OSError:
        return None
    for line in reversed(lines):
        words = line.split()
        if len(words) >= 2 and words[-1] == "locuri" and words[-2].isdigit():
            return int(words[-2])
    return None


def bench_waiting():
    """How many commits wait for the bench: tips of main / wip/* in its clone, not tested, not merged, not older than 2
    days (what ci/alege-ramura.sh would still pick). Read-only on the bench's clone."""
    git = ["git", "-C", str(CI / "unelte")]
    try:
        refs = subprocess.run(git + ["for-each-ref", "--format=%(objectname) %(committerdate:unix) %(refname)",
                                     "refs/remotes/origin/main", "refs/remotes/origin/wip/"],
                              capture_output=True, text=True, timeout=30).stdout.split("\n")
        tested = (CI / "testate.txt").read_text()
    except (OSError, subprocess.TimeoutExpired):
        return 0
    old = time.time() - 2 * 86400
    n = 0
    for r in refs:
        w = r.split()
        if len(w) != 3 or w[0] in tested:
            continue
        if w[2].endswith("/main"):
            n += 1
            continue
        merged = subprocess.run(git + ["merge-base", "--is-ancestor", w[0], "refs/remotes/origin/main"]).returncode == 0
        if not merged and int(w[1]) >= old:
            n += 1
    return n


def main(argv):
    if "--" not in argv or not argv or argv[0].startswith("-"):
        print(__doc__, file=sys.stderr)
        return 2
    name = argv[0]
    cut = argv.index("--")
    opts, cmd = argv[1:cut], argv[cut + 1:]
    limit = float(opts[opts.index("--minute") + 1]) * 60 if "--minute" in opts else None
    log = HERE / f"jurnal-{name}.txt"

    def say(line):
        stamp = time.strftime("%Y-%m-%d %H:%M:%S")
        with log.open("a", encoding="utf-8") as f:
            f.write(f"{stamp} {line}\n")

    if not on_mains():
        say("NU PORNESC: laptopul e pe baterie")
        return 3
    # Since 23 Dec 20:25 the bench guard (ci/paza-banc.py) owns the slots file: the bench stays at 4 or fewer, so
    # this guard only lowers it while it runs and puts back what was there.
    before = SLOTS_FILE.read_text() if SLOTS_FILE.exists() else None
    if before is None or int(before.strip() or 6) > BENCH_SLOTS:
        SLOTS_FILE.write_text(f"{BENCH_SLOTS}\n")
    try:
        return guard(name, cmd, limit, say)
    finally:
        if before is not None:
            SLOTS_FILE.write_text(before)


def guard(name, cmd, limit, say):
    env = dict(os.environ, OMP_NUM_THREADS="4", MKL_NUM_THREADS="4")
    child = subprocess.Popen(["taskset", "-c", "0-3", *cmd], env=env, start_new_session=True)
    say(f"pornit: {' '.join(cmd)} (pid {child.pid}; limite {GPU_W:g} W, {GPU_HOT:g} C, procesor {CPU_HOT:g} C, 4 fire)")
    start = time.time()
    watts = []  # (time, W) of the last minute
    paused_at, why = None, ""
    next_log = start
    waiting, next_queue = 0, start
    pauses = 0
    ran, last = 0.0, start
    code = None
    while code is None:
        time.sleep(TICK)
        now = time.time()
        w, t = gpu()
        c = cpu_temp()
        if w is not None:
            watts.append((now, w))
        watts = [(s, v) for s, v in watts if now - s <= AVG_S]
        avg = sum(v for _, v in watts) / len(watts) if watts else 0.0
        recent = [v for s, v in watts if now - s <= MIN_PAUSE]
        if not on_mains():
            os.killpg(child.pid, signal.SIGCONT)
            os.killpg(child.pid, signal.SIGTERM)
            say("ALARMA: laptopul e pe baterie; simularea oprita")
            child.wait()
            return 3
        if paused_at is None:
            ran += now - last
        last = now
        busy = bench_busy()
        if now >= next_queue:
            waiting, next_queue = bench_waiting(), now + 300
            if False and waiting > 1 and SLOTS_FILE.exists():  # never back to 6 (order of 23 Dec 20:25)
                SLOTS_FILE.unlink()
                say(f"bancul are {waiting} commituri la coada: inapoi la 6 locuri, simularea asteapta")
            elif waiting <= 1 and not SLOTS_FILE.exists():
                SLOTS_FILE.write_text(f"{BENCH_SLOTS}\n")
        slots = bench_slots() if busy else None
        w_max, cpu_hot = (BENCH_W, BENCH_CPU_HOT) if busy else (GPU_W, CPU_HOT)
        reasons = []
        if t is not None and t >= GPU_HOT:
            reasons.append(f"placa {t:.0f} C")
        if len(watts) >= AVG_S // TICK - 1 and avg > w_max:
            reasons.append(f"placa {avg:.0f} W in medie (limita {w_max:g})")
        if c is not None and c >= cpu_hot:
            reasons.append(f"procesorul {c:.0f} C (limita {cpu_hot:g})")
        if busy and slots is not None and slots > BENCH_SLOTS:
            reasons.append(f"bancul pe {slots} locuri")
        if busy and waiting > 1:
            reasons.append(f"{waiting} commituri asteapta bancul")
        if paused_at is None and reasons:
            os.killpg(child.pid, signal.SIGSTOP)
            paused_at, why = now, ", ".join(reasons)
            pauses += 1
            say(f"PAUZA: {why}")
        elif paused_at is not None and now - paused_at >= MIN_PAUSE:
            cool = (t is None or t < GPU_RESUME) and (c is None or c < cpu_hot - 5)
            calm = all(v <= w_max for v in recent) and not (busy and ((slots or 0) > BENCH_SLOTS or waiting > 1))
            if cool and calm:
                os.killpg(child.pid, signal.SIGCONT)
                say(f"RELUAT dupa {now - paused_at:.0f} s ({why})")
                paused_at = None
        if now >= next_log:
            state = "pauza" if paused_at is not None else "merge"
            fmt = lambda v, u: "?" if v is None else f"{v:.0f} {u}"
            bench = f"da, {slots} locuri, {waiting} la coada" if busy else "nu"
            say(f"{state} ({ran / 60:.0f} min de lucru): placa {fmt(t, 'C')}, {fmt(w, 'W')} (medie {avg:.0f} W), procesorul {fmt(c, 'C')}, "
                f"bancul {bench}, pauze {pauses}")
            next_log = now + 60
        if limit is not None and ran >= limit:
            os.killpg(child.pid, signal.SIGCONT)
            os.killpg(child.pid, signal.SIGTERM)
            say(f"OPRIT dupa {limit / 60:.0f} minute de lucru ({(now - start) / 60:.0f} cu pauzele), pauze {pauses}")
            child.wait()
            return 4
        code = child.poll()
    say(f"gata: cod {code}, {ran / 60:.1f} minute de lucru din {(time.time() - start) / 60:.1f}, pauze {pauses}")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
