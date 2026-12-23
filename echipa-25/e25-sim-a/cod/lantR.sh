# e25-sim-a, SIM-R: rulează brațele pe rând, pe bucăți de ~19 minute (simR.py iese cu 3 când trebuie reluat);
# după fiecare bucată: rezultatul (mic) în rezultate/simR/<braț>.json, commit + push în hub.
#   bash lantR.sh a-s1:1:1 a-s2:1:2 ...     (braț:treceri:sămânță[:parte:pași-parte])
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date
R=../rezultate/simR
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat tr sam parte pp <<< "$spec"
  extra=""; [ -n "$parte" ] && extra="--parte $parte --pasi-parte $pp"
  while true; do
    python3 simR.py --brat $brat --treceri $tr --samanta $sam $extra --iesire $R/$brat.json --stare $D/R-$brat.pt >> $D/R-$brat.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && git add echipa-25/e25-sim-a/rezultate/simR/$brat.json && \
      git commit -qm "e25-sim-a: SIM-R $brat (bucata, iesire $cod)" && \
      for i in 1 2 3; do git push -q && break; git pull -q --rebase; done ) >> $D/R-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $cod" >> $D/R-git.log; exit 1
  done
done
echo GATA "$@" >> $D/R-gata.log
