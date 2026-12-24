# e25-sim-a, SIM-R3: așteaptă să se termine SIM-Z (ambele semințe), face paza (f16-s1 din nou până la pasul 250, alături),
# apoi rulează brațele pe rând (2 fire), pe bucăți de ~19 minute; după fiecare bucată: rezultate/simR3/<braț>.json, commit + push.
#   bash lantR3.sh            (brațele: f8-s1 f3-s1 f3-s2 f6x20-s1)
#   bash lantR3.sh <braț:treceri:sămânță:parte> ...   (doar brațele date, fără așteptare și fără pază)
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date
R=../rezultate/simR3
mkdir -p $R
SPECS="$*"
if [ -z "$SPECS" ]; then
SPECS="f8-s1:8:1:0.1 f3-s1:3:1:0.1 f3-s2:3:2:0.1 f6x20-s1:6:1:0.2"
while [ "$(grep -c GATA $D/Z-gata.log 2>/dev/null)" != "2" ]; do sleep 60; done
python3 simR2.py --brat f16-s1 --felie-treceri 16 --samanta 1 --iesire $R/paza-f16-s1.json --stare $D/R3-paza.pt --max-sec 330 >> $D/R3-paza.log 2>&1
( cd /home/claude/Cyber-hub && flock $D/git.lock sh -c "git add echipa-25/e25-sim-a/rezultate/simR3/paza-f16-s1.json && \
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm 'e25-sim-a: SIM-R3 paza f16-s1' -- echipa-25/e25-sim-a/rezultate/simR3/paza-f16-s1.json && \
  for i in 1 2 3; do git push -q && break; git pull -q --rebase --autostash; done" ) >> $D/R3-git.log 2>&1
fi
for spec in $SPECS; do
  IFS=: read -r brat tr sam parte <<< "$spec"
  while true; do
    python3 simR2.py --brat $brat --felie-treceri $tr --felie-parte $parte --samanta $sam --iesire $R/$brat.json --stare $D/R3-$brat.pt >> $D/R3-$brat.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && flock $D/git.lock sh -c "git add echipa-25/e25-sim-a/rezultate/simR3/$brat.json && \
      git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm 'e25-sim-a: SIM-R3 $brat (bucata, iesire $cod)' -- echipa-25/e25-sim-a/rezultate/simR3/$brat.json && \
      for i in 1 2 3; do git push -q && break; git pull -q --rebase --autostash; done" ) >> $D/R3-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $cod" >> $D/R3-git.log; exit 1
  done
done
echo GATA R3 >> $D/R3-gata.log
