#!/bin/bash
# e25-sim-c, SIM-C: rulează brațele pe rând (braț:sămânță), fiecare sub 20 de minute; simC.py iese cu 3 dacă trebuie reluat.
# După fiecare braț: rezultatul mic în rezultate/simC/<braț>-s<n>.json, commit + push în hub.
#   bash lantC.sh A:1 A:2 B:1 B:2 C:1 C:2
H=$(cd "$(dirname "$0")/../../.." && pwd)
cd "$(dirname "$0")"
D=/home/claude/sim-date
R=../rezultate/simC
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat sam <<< "$spec"
  while true; do
    python3 simC.py --brat $brat --samanta $sam --iesire $R/$brat-s$sam.json >> $D/C-$brat-s$sam.log 2>&1
    cod=$?
    ( cd $H && git add echipa-25/e25-sim-c/rezultate/simC/$brat-s$sam.json && \
      git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-c: SIM-C $brat-s$sam (iesire $cod)" -- echipa-25/e25-sim-c/rezultate/simC/$brat-s$sam.json && \
      for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase --autostash origin main; done ) >> $D/C-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $sam $cod" >> $D/C-git.log; exit 1
  done
done
echo GATA "$@" >> $D/C-gata.log
