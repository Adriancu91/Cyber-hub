#!/bin/bash
# e25-sim-b, SIM-5 varianta (2), A DOUA SESIUNE (pornită 24 dec 04:53): aceleași rulări ca lant5b.sh, dar în ordine inversă
# (L8-s2, Gz, Gsr, Gs), ca să nu le dubleze pe ale sesiunii vechi (pornită 00:53), care rulează L8-s1, Gs, Gsr, Gz, L8-s2.
# Rulările sunt aceleași la bit pe ambele mașini (verificat: S4-300 și L8-s1-1340 identice). Brațele Gz/Gsr/Gs pornesc
# doar după ce paza (paza5b.py, pe L8-s1 din hub) trece.   bash lant5b-invers.sh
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
l8 2
# paza: așteaptă L8-s1-4020.json în hub (de la sesiunea veche), cel mult 90 de minute
for i in $(seq 90); do
  [ -f $R/L8-s1-4020.json ] && break
  (cd /home/claude/Cyber-hub && git pull -q --rebase 2>/dev/null) || true; sleep 60
done
python3 paza5b.py > $D/paza.out || { echo PAZA_PICATA > $D/lant5b.gata; exit 0; }
for B in Gz Gsr Gs; do
  [ -f $R/$B-4152.json ] && continue     # deja făcut (de oricare sesiune)
  P="--brat $B --porneste $D/baza300.pt"
  for N in 1584 2868 4152; do
    [ -f $D/$B-$N.pt ] || python3 sim5.py $P --pasi 1284 --phi 150 $E --salveaza-la $N --salveaza $D/$B-$N.pt \
       --iesire $R/$B-$N.json > $D/$B-$N.log 2>&1
    P="--brat $B+ --porneste $D/$B-$N.pt"
  done
done
echo GATA > $D/lant5b.gata
