#!/bin/bash
# #91: is the control's rate right? The control at two other rates (seed 1), after the L and L1 control runs.
cd "$(dirname "$0")"
while pgrep -f "ruleaza-l.sh|ruleaza-l1b.sh" >/dev/null; do sleep 30; done
P="venv/bin/python -I banc.py"
$P --nume martor-lr1e-3 --seed 1 --lr 1e-3
$P --nume martor-lr3e-3 --seed 1 --lr 3e-3
