#!/bin/bash
# e25-sim-b, SIM-6: tot lanțul (după antrenarea semințelor). Pe rând, pe aceeași mașină.
cd "$(dirname "$0")"; D=/home/claude/sim6
while [ ! -f $D/B0-s1.json ]; do sleep 20; done
python3 sim5.py --brat B0 --samanta 2 --pasi 3000 --salveaza-la 3000 --salveaza $D/m2.pt --evaluari 500 --iesire $D/B0-s2.json > $D/B0-s2.log 2>&1
bash lant6.sh 1 > $D/lant1.log 2>&1
bash lant6.sh 2 > $D/lant2.log 2>&1
echo GATA > $D/lant.gata
