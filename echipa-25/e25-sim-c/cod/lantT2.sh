# e25-sim-c, SIM-T2 (câte nopți pe aceleași date): rulează brațele pe rând (braț:sămânță), fiecare sub 20 de minute;
# simT2.py iese cu 3 dacă trebuie reluat. După fiecare braț: rezultatul mic în rezultate/simT2/<braț>-s<n>.json, commit + push.
#   bash lantT2.sh n1:1 n1:2 A:1 A:2 Ap:1 Ap:2 A3:1 A3:2 Ap3:1 Ap3:2 A4:1 A4:2 Ap4:1 Ap4:2 A5:1 A5:2 Ap5:1 Ap5:2
H=/home/claude/cyber-hub
cd $H/echipa-25/e25-sim-c/cod
D=/home/claude/sim-date
R=../rezultate/simT2
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat sam <<< "$spec"
  while true; do
    python3 simT2.py --brat $brat --samanta $sam --T 1500 --iesire $R/$brat-s$sam.json >> $D/T2-$brat-s$sam.log 2>&1
    cod=$?
    ( cd $H && git add echipa-25/e25-sim-c/rezultate/simT2/$brat-s$sam.json && \
      git commit -qm "e25-sim-c: SIM-T2 $brat-s$sam (iesire $cod)" -- echipa-25/e25-sim-c/rezultate/simT2/$brat-s$sam.json && \
      for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase --autostash origin main; done ) >> $D/T2-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $sam $cod" >> $D/T2-git.log; exit 1
  done
done
echo GATA "$@" >> $D/T2-gata.log
