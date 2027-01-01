#!/usr/bin/env python3
"""P-5 guard (C-221, the centre's note of 1 Jan 15:45: one heavy task at a time, stop it before 50 % battery).
Every 10 s: the P-5 trainer processes (cantar_mic-p5) get SIGSTOP when
  - the laptop is on battery and at 60 % or less, or
  - the file ~/laborator-sim/p5/PAUZA exists (the lab pauses P-5 by hand, e.g. for the chat with a model);
and SIGCONT when neither holds any more and, after a battery stop, the charge is back to 70 % on mains.
Nothing is killed: a stopped run goes on from the same step. The battery ALARM itself is paza-banc.py's.
"""
import os, signal, time
from pathlib import Path

P5 = Path.home() / "laborator-sim" / "p5"
LOG = P5 / "paza-p5.log"
STOP_PCT, GO_PCT = 60, 70

def bat():
    pct, on_mains = None, None
    for d in Path("/sys/class/power_supply").iterdir():
        t = (d / "type").read_text().strip() if (d / "type").exists() else ""
        if t == "Battery":
            pct = int((d / "capacity").read_text())
        elif t == "Mains":
            on_mains = (d / "online").read_text().strip() == "1"
    return pct, on_mains

def trainers():
    out = []
    for d in Path("/proc").iterdir():
        if d.name.isdigit():
            try:
                cmd = (d / "cmdline").read_bytes().split(b"\0")[0]
            except OSError:
                continue
            if cmd.endswith(b"/cantar_mic-p5"):
                out.append(int(d.name))
    return out

def say(msg):
    with open(LOG, "a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}\n")

stopped_for_battery = False
state = None
say("paza P-5 pornita")
while True:
    pct, mains = bat()
    if pct is not None and mains is False and pct <= STOP_PCT:
        stopped_for_battery = True
    if stopped_for_battery and mains and pct is not None and pct >= GO_PCT:
        stopped_for_battery = False
    want_stop = stopped_for_battery or (P5 / "PAUZA").exists()
    why = "baterie" if stopped_for_battery else ("PAUZA" if want_stop else "")
    for pid in trainers():
        try:
            os.kill(pid, signal.SIGSTOP if want_stop else signal.SIGCONT)
        except OSError:
            pass
    if want_stop != state:
        say(("P-5 oprita (" + why + ")" if want_stop else "P-5 merge") + f", bateria {pct} %, priza {mains}")
        state = want_stop
    time.sleep(10)
