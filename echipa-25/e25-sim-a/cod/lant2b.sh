# e25-sim-a: SIM-2b, aplatizarea pe bucăți de câte 3.000 de pași (~18 min), cu starea salvată.
set -e
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date; R=../rezultate/sim2b
P=$(python3 -c "import json;print(json.load(open('$R/F.json'))['pas'])" 2>/dev/null || echo 0)
while [ "$P" -lt 30000 ]; do
  U=$((P + 3000))
  if [ "$P" -eq 0 ]; then ARG=""; else ARG="--porneste $D/F.pt"; fi
  python3 sim2b.py aplatizeaza --pana-la $U $ARG --salveaza $D/F.pt --iesire $R/F.json >> $D/F.log 2>&1
  P=$(python3 -c "import json;print(json.load(open('$R/F.json'))['pas'])")
  echo "bucata gata la $P" >> $D/F.log
  if python3 -c "import json,sys;sys.exit(0 if json.load(open('$R/F.json'))['aplatizat'] else 1)"; then break; fi
done
cp $D/F.pt $D/plat.pt
echo GATA >> $D/F.log
