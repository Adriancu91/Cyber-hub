#!/usr/bin/env python3
"""The heat guard for simulations on the TUF laptop's video card (COADA-UNELTE.md, "Placa video a laptopului", G1).

Runs one simulation as its child and keeps it inside Adrian's limits (23 Dec 17:04):
- video card: at most 70 W (one-minute average) and 75 C; at 78 C, or over 70 W on average, the child is paused
  (SIGSTOP to its whole process group) and resumed below 70 C, after at least 20 s, with the last 20 s under 70 W;
- processor: the child gets at most 4 cores (taskset 0-3, 4 threads); at 85 C package temperature it is paused;
- charger: if the laptop leaves the mains the child is stopped at once, an alarm line is written, exit code 3;
- the TUF test bench comes first: while QEMU runs and the card is at 70 C or more, the child stays paused;
- a log line every minute (temperatures, watts, state) in laborator-tuf/sim-gpu/jurnal-<name>.txt.

  paznic.py <name> [--minute N] -- <command...>       N = stop the child after N minutes (the 20 min / 1 h steps)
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
    env = dict(os.environ, OMP_NUM_THREADS="4", MKL_NUM_THREADS="4")
    child = subprocess.Popen(["taskset", "-c", "0-3", *cmd], env=env, start_new_session=True)
    say(f"pornit: {' '.join(cmd)} (pid {child.pid}; limite {GPU_W:g} W, {GPU_HOT:g} C, procesor {CPU_HOT:g} C, 4 fire)")
    start = time.time()
    watts = []  # (time, W) of the last minute
    paused_at, why = None, ""
    next_log = start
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
        reasons = []
        if t is not None and t >= GPU_HOT:
            reasons.append(f"placa {t:.0f} C")
        if len(watts) >= AVG_S // TICK - 1 and avg > GPU_W:
            reasons.append(f"placa {avg:.0f} W in medie")
        if c is not None and c >= CPU_HOT:
            reasons.append(f"procesorul {c:.0f} C")
        if bench_busy() and t is not None and t >= GPU_RESUME:
            reasons.append("bancul ruleaza")
        if paused_at is None and reasons:
            os.killpg(child.pid, signal.SIGSTOP)
            paused_at, why = now, ", ".join(reasons)
            say(f"PAUZA: {why}")
        elif paused_at is not None and now - paused_at >= MIN_PAUSE:
            cool = (t is None or t < GPU_RESUME) and (c is None or c < CPU_HOT - 5)
            calm = all(v <= GPU_W for v in recent) and not (bench_busy() and t is not None and t >= GPU_RESUME)
            if cool and calm:
                os.killpg(child.pid, signal.SIGCONT)
                say(f"RELUAT dupa {now - paused_at:.0f} s ({why})")
                paused_at = None
        if now >= next_log:
            state = "pauza" if paused_at is not None else "merge"
            fmt = lambda v, u: "?" if v is None else f"{v:.0f} {u}"
            say(f"{state}: placa {fmt(t, 'C')}, {fmt(w, 'W')} (medie {avg:.0f} W), procesorul {fmt(c, 'C')}, "
                f"bancul {'da' if bench_busy() else 'nu'}")
            next_log = now + 60
        if limit is not None and now - start >= limit:
            os.killpg(child.pid, signal.SIGCONT)
            os.killpg(child.pid, signal.SIGTERM)
            say(f"OPRIT la limita de {limit / 60:.0f} minute")
            child.wait()
            return 4
        code = child.poll()
    say(f"gata: cod {code}, {(time.time() - start) / 60:.1f} minute")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
