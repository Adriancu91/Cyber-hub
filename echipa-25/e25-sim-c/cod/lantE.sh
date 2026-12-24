# e25-sim-c, SIM-E: rulează brațele pe rând (braț:sămânță), pe bucăți de ~19 minute de ceas (simE.py iese cu 3 și se reia);
# după fiecare bucată: rezultatul mic (rezultate/simE/<braț>-s<n>.json), commit + push. Bugetul: 7.200 s de antrenare pe braț.
# Starea dintre bucăți stă în afara hub-ului (/home/claude/sim-date/E): un braț trebuie terminat în aceeași sesiune.
#   bash lantE.sh B0:1 B0:2 PLD:1
cd /home/claude/Cyber-hub/echipa-25/e25-sim-c/cod
D=/home/claude/sim-date
R=../rezultate/simE
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat sam <<< "$spec"
  extra=""
  if [ "$brat" = PLD ]; then
    pb=$(python3 -c "import json;r=json.load(open('$R/B0-s1.json'));assert r['gata'];print(r['pasi'])") || { echo "B0-s1 nu e gata" >> $D/E-git.log; exit 1; }
    extra="--pasi-b0 $pb"
  fi
  while true; do
    python3 simE.py --brat $brat --samanta $sam --sec 7200 $extra --iesire $R/$brat-s$sam.json >> $D/E-$brat-s$sam.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && git add echipa-25/e25-sim-c/rezultate/simE/$brat-s$sam.json && \
      git commit -qm "e25-sim-c: SIM-E $brat-s$sam (bucata, iesire $cod)" && \
      for i in 1 2 3; do git pull -q --rebase --autostash && git push -q && break; sleep 3; done ) >> $D/E-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $sam $cod" >> $D/E-git.log; exit 1
  done
done
echo GATA "$@" >> $D/E-gata.log
