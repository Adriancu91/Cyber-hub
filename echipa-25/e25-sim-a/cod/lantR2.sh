# e25-sim-a, SIM-R2: rulează brațele pe rând, pe bucăți de ~19 minute (simR2.py iese cu 3 când trebuie reluat);
# după fiecare bucată: rezultatul (mic) în rezultate/simR2/<braț>.json, commit + push în hub.
#   bash lantR2.sh a-s1:0:1 f16-s1:16:1 ... f16r-s1:16:1:tarziu m-s1:16:1:mascat     (braț:treceri-felie:sămânță[:tarziu])
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date
R=../rezultate/simR2
mkdir -p $R
for spec in "$@"; do
  IFS=: read -r brat tr sam tz <<< "$spec"
  extra=""; [ "$tz" = "tarziu" ] && extra="--tarziu"; [ "$tz" = "mascat" ] && extra="--mascat"
  while true; do
    python3 simR2.py --brat $brat --felie-treceri $tr --samanta $sam $extra --iesire $R/$brat.json --stare $D/R2-$brat.pt >> $D/R2-$brat.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && git add echipa-25/e25-sim-a/rezultate/simR2/$brat.json && \
      git commit -qm "e25-sim-a: SIM-R2 $brat (bucata, iesire $cod)" && \
      for i in 1 2 3; do git push -q && break; git pull -q --rebase; done ) >> $D/R2-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $cod" >> $D/R2-git.log; exit 1
  done
done
echo GATA "$@" >> $D/R2-gata.log
