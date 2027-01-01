#!/usr/bin/env python3
"""Keeps the bench launchers paused while P-5 runs (C-221 gentle mode): the CI loop starts a new launcher each round,
and a one-off `banc-asteapta.py stop` does not cover it. Every 60 s, while lant.sh lives, stop the launchers again.
When lant.sh ends it does nothing more and exits; resuming the bench stays a lab decision."""
import subprocess, time, datetime, os
from pathlib import Path
LOG = Path.home() / "laborator-sim/p5/banc-pauza.log"
TOOL = str(Path.home() / "proiecte/cyber-hub/laborator-tuf/ci/banc-asteapta.py")
def lant_alive():
    for d in Path("/proc").iterdir():
        if d.name.isdigit():
            try:
                if (d / "cmdline").read_bytes().endswith(b"lant.sh\0") and \
                        os.readlink(d / "cwd") == str(Path.home() / "laborator-sim/p5"): return True
            except Exception: pass
    return False
def log(s):
    with LOG.open("a") as f: f.write(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S ") + s + "\n")
log("paza pauzei bancului pornita")
HOLD = Path.home() / "laborator-sim/BANC-PAUZA"  # held by hand (e.g. during a chat): stays paused while it exists
while lant_alive() or HOLD.exists():
    r = subprocess.run(["python3", TOOL, "stop"], capture_output=True, text=True)
    log("stop: " + (r.stdout.strip() or r.stderr.strip())[:120])
    time.sleep(60)
log("lant.sh gata si BANC-PAUZA lipsa; ies, bancul ramane cum e")
