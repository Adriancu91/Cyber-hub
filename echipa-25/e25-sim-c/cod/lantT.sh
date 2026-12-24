# e25-sim-c, SIM-T + SIM-MA: rulează brațele pe rând (braț:sămânță), fiecare sub 20 de minute; simT.py iese cu 3 dacă trebuie reluat.
# După fiecare braț: rezultatul mic în rezultate/simT/<braț>-s<n>.json, commit + push în hub.
#   bash lantT.sh n1:1 n1:2 A:1 A:2 Ap:1 Ap:2 A3:1 A3:2 Ap3:1 Ap3:2
H=/home/claude/cyber-hub
cd $H/echipa-25/e25-sim-c/cod
D=/home/claude/sim-date
R=../rezultate/simT
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat sam <<< "$spec"
  while true; do
    python3 simT.py --brat $brat --samanta $sam --T 1500 --iesire $R/$brat-s$sam.json >> $D/T-$brat-s$sam.log 2>&1
    cod=$?
    ( cd $H && git add echipa-25/e25-sim-c/rezultate/simT/$brat-s$sam.json && \
      git commit -qm "e25-sim-c: SIM-T $brat-s$sam (iesire $cod)" -- echipa-25/e25-sim-c/rezultate/simT/$brat-s$sam.json && \
      for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase --autostash origin main; done ) >> $D/T-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $sam $cod" >> $D/T-git.log; exit 1
  done
done
echo GATA "$@" >> $D/T-gata.log
