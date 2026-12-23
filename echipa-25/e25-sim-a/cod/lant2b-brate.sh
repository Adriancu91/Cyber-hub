# e25-sim-a: SIM-2b, brațele de la punctul aplatizat (plat.pt). Întâi toate la T, apoi toate la 2T.
# Fiecare rulare e o bucată de cel mult ~20 min; starea fiecărui braț se salvează după bucată.
set -e
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date; R=../rezultate/sim2b
GT=$(python3 -c "import json;print(json.load(open('$R/viteza.json'))['pasi_G_la_T'])")
G2T=$(python3 -c "import json;print(json.load(open('$R/viteza.json'))['pasi_G_la_2T'])")
fa() { # nume tip pasi start extra
  if [ -f $R/$1.json ] && python3 -c "import json,sys;sys.exit(0 if json.load(open('$R/$1.json'))['k']>=$3 else 1)"; then return; fi
  python3 sim2b.py brat --tip $2 --pasi $3 --porneste $4 $5 --salveaza $D/$1.pt --iesire $R/$1.json >> $D/$1.log 2>&1
  echo "$1 gata la $3" >> $D/brate.log
}
fa S-s1 S 3000 $D/plat.pt
fa S-s2 S 3000 $D/plat.pt "--samanta-noua 2"
fa G-a Ga $GT $D/plat.pt
fa G-b Gb $GT $D/plat.pt
fa S-s1 S 6000 $D/S-s1.pt
fa S-s2 S 6000 $D/S-s2.pt
fa G-a Ga $G2T $D/G-a.pt
fa G-b Gb $G2T $D/G-b.pt
echo GATA >> $D/brate.log
