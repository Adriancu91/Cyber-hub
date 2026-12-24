#!/bin/bash
# e25-sim-b, SIM-5 varianta (2): bugetul T = 7.200 de pași mici (sim5/PREDICTIE-2.md). Pe rând, bucăți de ≤ 1.340 de pași mari.
#   bash lant5b.sh            (se poate relua: sare peste bucățile gata)
set -e
cd "$(dirname "$0")"
D=/home/claude/sim5b; R=../rezultate/sim5/v2; mkdir -p $D $R
E="--evaluari 150 --note_la 3500,4000"
[ -f $D/baza300.pt ] || python3 sim5.py --brat S4 --samanta 1 --straturi 4 --pasi 300 --evaluari 150 --salveaza-la 300 \
   --salveaza $D/baza300.pt --iesire $R/S4-300.json > $D/S4-300.log 2>&1
l8 () {  # sămânța
  P="--straturi 8"
  for N in 1340 2680 4020; do
    [ -f $D/L8-s$1-$N.pt ] || python3 sim5.py --brat L8 --samanta $1 --pasi 1340 $P $E --salveaza-la $N --salveaza $D/L8-s$1-$N.pt \
       --iesire $R/L8-s$1-$N.json > $D/L8-s$1-$N.log 2>&1
    P="--porneste $D/L8-s$1-$N.pt"
  done
}
l8 1
python3 paza5b.py || { echo PAZA_PICATA > $D/lant5b.gata; exit 0; }
for B in Gs Gsr Gz; do
  P="--brat $B --porneste $D/baza300.pt"
  for N in 1584 2868 4152; do
    [ -f $D/$B-$N.pt ] || python3 sim5.py $P --pasi 1284 --phi 150 $E --salveaza-la $N --salveaza $D/$B-$N.pt \
       --iesire $R/$B-$N.json > $D/$B-$N.log 2>&1
    P="--brat $B+ --porneste $D/$B-$N.pt"
  done
done
l8 2
echo GATA > $D/lant5b.gata
