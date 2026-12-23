#!/bin/bash
# e25-sim-b, SIM-6: lanțul pentru o sămânță S (după ce mS.pt există). Fiecare bucată sub 20 de minute.
#   bash lant6.sh 1
set -e
S=$1; D=/home/claude/sim6; T=/home/claude/simb-date
cd "$(dirname "$0")"
python3 sim6.py chei --model $D/m$S.pt --text $T/antr.bin   --pas 128 --iesire $D/A$S
python3 sim6.py chei --model $D/m$S.pt --text $T/B.bin      --pas 128 --iesire $D/B$S
python3 sim6.py chei --model $D/m$S.pt --text $T/proba.bin  --pas 129 --ferestre 640 --iesire $D/P$S
python3 sim6.py chei --model $D/m$S.pt --text $T/reglaj.bin --pas 129 --ferestre 48  --iesire $D/R$S
python3 sim6.py cauta --intrebari $D/R$S --magazii $D/A$S,$D/B$S --iesire $D/R$S-vec
for b in 0:6144 6144:12288 12288:20480; do
  python3 sim6.py cauta --intrebari $D/P$S --magazii $D/A$S,$D/B$S --iesire $D/P$S-vec --bucata $b
done
python3 note6.py --d $D --samanta $S --iesire ../rezultate/sim6/note-s$S.json
