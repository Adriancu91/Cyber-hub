#!/bin/bash
# e25-sim-b, SIM-8: memoria, după fiecare antrenare terminată (așteaptă modelul de la lant8.sh), în trei bucăți cu commit după fiecare.
#   bash lant8m.sh  (din echipa-25/e25-sim-b/cod)
cd "$(dirname "$0")"
D=/home/claude/sim8-date; R=../rezultate/sim8
urca() { ( cd ../../.. && for i in 1 2 3; do git add echipa-25/e25-sim-b/rezultate/sim8 && git commit -qm "e25-sim-b: SIM-8 $1" ; \
  (git push -q || (git pull -q --rebase && git push -q)) && break; sleep 7; done ) >> $D/log-git.txt 2>&1; }
for br in ${BRATE:-c1 c2 c3 c4 a1 a2 a3 a4}; do
  b=${br:0:1}; s=${br:1:1}; o=$([ $b = a ] && echo b$s || echo c$s)
  while [ ! -f $R/$br.json ] || [ ! -f $D/model-$br.pt ]; do sleep 30; done
  if [ $b = c ]; then BUC="m1,q2 m4,m16 v,f2,tab"; ULT=tab; else BUC="m1,q2 f2,tab"; ULT=tab; fi
  # două procese pe 2 fire se încurcă rău: antrenarea în curs stă pe loc cât rulează memoria (bugetul e în pași; doar ora se schimbă)
  for i in $(seq 40); do pgrep -f "python3 sim7_antr.py" >/dev/null && break; [ -f $D/lant8-gata ] && break; sleep 15; done
  for buc in $BUC; do
    prima=${buc%%,*}; ultima=${buc##*,}
    [ -f $R/$ultima-$o.json ] && continue
    pkill -STOP -f "python3 sim7_antr.py"
    python3 sim8_mem.py --brat $b --samanta $s --model $D/model-$br.pt --parti $buc >> $D/logm-$br.txt 2>&1 || { echo "EROARE $br $buc" >> $D/logm-$br.txt; pkill -CONT -f "python3 sim7_antr.py"; exit 1; }
    pkill -CONT -f "python3 sim7_antr.py"
    urca "memorie $br $buc"
  done
done
echo GATA > $D/lant8m-gata
