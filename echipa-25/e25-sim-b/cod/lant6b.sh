#!/bin/bash
# e25-sim-b, SIM-6b: magaziile, întrebările și căutarea (k = 256) pentru sămânța S, cu modelul de la 12.000 de pași.
# Fiecare bucată sub 20 de minute.   bash lant6b.sh 1
set -e
S=$1; D=/home/claude/sim6b; T=/home/claude/simb-date; M=$D/m$S-12000.pt
cd "$(dirname "$0")"
python3 sim6.py chei --model $M --text $T/antr.bin   --pas 128 --iesire $D/A$S
python3 sim6.py chei --model $M --text $T/B.bin      --pas 128 --iesire $D/B$S
python3 sim6.py chei --model $M --text $T/proba.bin  --pas 129 --ferestre 640 --iesire $D/P$S
python3 sim6.py chei --model $M --text $T/reglaj.bin --pas 129 --ferestre 48  --iesire $D/R$S
python3 sim6.py cauta --k 256 --intrebari $D/R$S --magazii $D/A$S,$D/B$S --iesire $D/R$S-vec
for b in 0:6144 6144:12288 12288:20480; do
  python3 sim6.py cauta --k 256 --intrebari $D/P$S --magazii $D/A$S,$D/B$S --iesire $D/P$S-vec --bucata $b
done
python3 note6b.py --samanta $S --jurnal $D/lant$S.log
