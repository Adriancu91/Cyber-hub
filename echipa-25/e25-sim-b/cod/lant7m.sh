#!/bin/bash
# e25-sim-b, SIM-7: memoria, după fiecare antrenare terminată (așteaptă modelul de la lant7.sh).
# (a)s → rezultate/sim7/b<s>.json ; (c)s → rezultate/sim7/cm<s>.json.   bash lant7m.sh  (din echipa-25/e25-sim-b/cod)
cd "$(dirname "$0")"
D=/home/claude/sim7-date; R=../rezultate/sim7
urca() { ( cd ../../.. && for i in 1 2 3; do git add echipa-25/e25-sim-b/rezultate/sim7 && git commit -qm "e25-sim-b: SIM-7 $1" ; \
  (git push -q || (git pull -q --rebase && git push -q)) && break; sleep 7; done ) >> $D/log-git.txt 2>&1; }
for br in ${BRATE:-a1 c1 a2 c2 a3 c3 a4 c4}; do
  b=${br:0:1}; s=${br:1:1}; o=$R/$([ $b = a ] && echo b$s || echo cm$s).json
  while [ ! -f $R/$br.json ] || [ ! -f $D/model-$br.pt ]; do sleep 30; done
  [ -f $o ] && continue
  # două procese pe 2 fire se încurcă rău (de ~10 ori mai încet): antrenarea în curs stă pe loc cât rulează memoria
  # (bugetul e în pași, deci cifrele nu se schimbă; doar ora)
  # așteaptă să pornească antrenarea următoare (altfel oprirea n-o prinde și cele două rulează deodată)
  for i in $(seq 40); do pgrep -f "python3 sim7_antr.py" >/dev/null && break; [ -f $D/lant7-gata ] && break; sleep 15; done
  pkill -STOP -f "python3 sim7_antr.py"
  python3 sim7_mem.py --brat $b --samanta $s --model $D/model-$br.pt --iesire $o >> $D/logm-$br.txt 2>&1 || { echo "EROARE $br" >> $D/logm-$br.txt; pkill -CONT -f "python3 sim7_antr.py"; exit 1; }
  pkill -CONT -f "python3 sim7_antr.py"
  urca "memorie $br"
done
echo GATA > $D/lant7m-gata
