# e25-sim-c, SIM-L: rulează brațele pe rând (braț:sămânță), fiecare sub 20 de minute; simL.py iese cu 3 dacă trebuie reluat.
# După fiecare braț (sau bucată): rezultatul mic în rezultate/simL/<braț>-s<n>.json, commit + push în hub.
#   bash lantL.sh n1:1 n1:2 A:1 A:2 B:1 B:2 Ap:1 Ap:2 C:1 C:2
cd /home/claude/Cyber-hub/echipa-25/e25-sim-c/cod
D=/home/claude/sim-date
R=../rezultate/simL
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat sam <<< "$spec"
  while true; do
    python3 simL.py --brat $brat --samanta $sam --T 1500 --iesire $R/$brat-s$sam.json >> $D/L-$brat-s$sam.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && git add echipa-25/e25-sim-c/rezultate/simL/$brat-s$sam.json && \
      git commit -qm "e25-sim-c: SIM-L $brat-s$sam (iesire $cod)" && \
      for i in 1 2 3; do git push -q && break; git pull -q --rebase; done ) >> $D/L-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $sam $cod" >> $D/L-git.log; exit 1
  done
done
echo GATA "$@" >> $D/L-gata.log
