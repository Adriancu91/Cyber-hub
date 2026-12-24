# e25-sim-a: SIM-1b, brațele de la punctul aplatizat refăcut (plat1b.pt), pe bucăți de câte 1.500 de pași-echivalenți (~15 min).
set -e
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date; R=../rezultate/sim1b
fa() { # nume tip pana_la start extra
  if [ -f $R/$1.json ] && python3 -c "import json,sys;sys.exit(0 if json.load(open('$R/$1.json'))['calc']>=$3-1e-9 else 1)"; then return; fi
  python3 sim1b.py --tip $2 --buget 3000 --pana-la $3 --porneste $4 $5 --salveaza $D/$1.pt --iesire $R/$1.json >> $D/$1.log 2>&1
  echo "$1 gata la $3 $(TZ=Europe/Bucharest date +%H:%M)" >> $D/brate1b.log
}
fa B0-s1 B0 1500 $D/plat1b.pt
[ -f $D/B0-s1-1500.pt ] || cp $D/B0-s1.pt $D/B0-s1-1500.pt
fa B0-s1 B0 3000 $D/B0-s1.pt
fa H1 H1 1500 $D/plat1b.pt
fa H1 H1 3000 $D/H1.pt
fa H2 H2 3000 $D/B0-s1-1500.pt
fa B0-s2 B0 1500 $D/plat1b.pt "--samanta-noua 2"
fa B0-s2 B0 3000 $D/B0-s2.pt
fa B0-s3 B0 1500 $D/plat1b.pt "--samanta-noua 3"
fa B0-s3 B0 3000 $D/B0-s3.pt
echo GATA >> $D/brate1b.log
