# e25-sim-a: SIM-1b, refacerea punctului aplatizat al lui SIM-2b (F, sămânța 1) pe bucăți de câte 3.000 de pași,
# cu starea salvată; se oprește singur la regula de aplatizare (P* = 12.500 în SIM-2b). Rezultatul se compară cu
# rezultate/sim2b/F.json (trebuie identic) și devine punctul de plecare al brațelor SIM-1b.
set -e
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date; R=../rezultate/sim1b
P=$(python3 -c "import json;print(json.load(open('$R/F-refacut.json'))['pas'])" 2>/dev/null || echo 0)
while [ "$P" -lt 15000 ]; do
  U=$((P + 3000))
  if [ "$P" -eq 0 ]; then ARG=""; else ARG="--porneste $D/F1b.pt"; fi
  python3 sim2b.py aplatizeaza --pana-la $U $ARG --salveaza $D/F1b.pt --iesire $R/F-refacut.json >> $D/F1b.log 2>&1
  P=$(python3 -c "import json;print(json.load(open('$R/F-refacut.json'))['pas'])")
  echo "bucata gata la $P" >> $D/F1b.log
  if python3 -c "import json,sys;sys.exit(0 if json.load(open('$R/F-refacut.json'))['aplatizat'] else 1)"; then break; fi
done
cp $D/F1b.pt $D/plat1b.pt
echo GATA >> $D/F1b.log
