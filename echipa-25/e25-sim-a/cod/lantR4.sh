# e25-sim-a, SIM-R4 („o felie sau două”): paza (f16-s1 din nou până la pasul 250), apoi brațele pe rând (2 fire),
# pe bucăți de ~19 minute; după fiecare bucată: rezultate/simR4/<braț>.json, commit + push.
#   bash lantR4.sh            (paza, dacă lipsește, apoi brațele: p-s1 p-s2 f4-s2)
#   bash lantR4.sh <braț:treceri:sămânță:parte> ...   (doar brațele date, fără pază)
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date
R=../rezultate/simR4
mkdir -p $R
gitpune() {  # $1 = fișierul, $2 = mesajul
  ( cd /home/claude/Cyber-hub && flock $D/git.lock sh -c "git add echipa-25/e25-sim-a/rezultate/simR4/$1 && \
    git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm 'e25-sim-a: $2' -- echipa-25/e25-sim-a/rezultate/simR4/$1 && \
    for i in 1 2 3; do git push -q && break; git pull -q --rebase --autostash; done" ) >> $D/R4-git.log 2>&1
}
SPECS="$*"
if [ -z "$SPECS" ]; then
  SPECS="p-s1:4:1:0.025 p-s2:4:2:0.025 f4-s2:4:2:0.1"
  if [ ! -f $R/paza-f16-s1.json ]; then
    python3 simR2.py --brat f16-s1 --felie-treceri 16 --samanta 1 --iesire $R/paza-f16-s1.json --stare $D/R4-paza.pt --max-sec 330 >> $D/R4-paza.log 2>&1
  fi
  gitpune paza-f16-s1.json "SIM-R4 paza f16-s1"
fi
for spec in $SPECS; do
  IFS=: read -r brat tr sam parte <<< "$spec"
  while true; do
    python3 simR2.py --brat $brat --felie-treceri $tr --felie-parte $parte --samanta $sam --iesire $R/$brat.json --stare $D/R4-$brat.pt >> $D/R4-$brat.log 2>&1
    cod=$?
    gitpune $brat.json "SIM-R4 $brat (bucata, iesire $cod)"
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE $brat $cod" >> $D/R4-git.log; exit 1
  done
done
echo GATA R4 >> $D/R4-gata.log
