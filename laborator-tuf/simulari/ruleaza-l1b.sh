#!/bin/bash
# #91, L1 cleaned up: the control's rate falls to 10 %, WSD's to 0. These two separate "how far it falls" from "WSD".
cd "$(dirname "$0")"
while pgrep -f ruleaza-l.sh >/dev/null; do sleep 30; done
P="venv/bin/python -I banc.py"
for seed in 1 2; do
  $P --nume martor-cos0 --seed $seed --sched cos0
  $P --nume L1-wsd10 --seed $seed --sched wsd10
done
