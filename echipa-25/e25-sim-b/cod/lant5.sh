# e25-sim-b, SIM-5: lanțul rulărilor, pe rând, pe aceeași mașină (~105 min pe 2 nuclee).
set -e
cd "$(dirname "$0")"
D=/home/claude/simb-date
R=../rezultate/sim5
mkdir -p $R
[ -f $R/S4-s1.json ] || python3 sim5.py --brat S4 --samanta 1 --straturi 4 --pasi 3000 --evaluari 150 --salveaza-la 300 --salveaza $D/baza300.pt --iesire $R/S4-s1.json > $D/S4.log 2>&1
[ -f $R/L8-s1.json ] || python3 sim5.py --brat L8 --samanta 1 --straturi 8 --pasi 1675 --evaluari 150 --iesire $R/L8-s1.json > $D/L8-s1.log 2>&1
for B in Gs Gsr Gz; do
  [ -f $R/$B.json ] || python3 sim5.py --brat $B --porneste $D/baza300.pt --pasi 1507 --evaluari 150 --phi 150 --iesire $R/$B.json > $D/$B.log 2>&1
done
[ -f $R/L8-s2.json ] || python3 sim5.py --brat L8 --samanta 2 --straturi 8 --pasi 1675 --evaluari 150 --iesire $R/L8-s2.json > $D/L8-s2.log 2>&1
echo GATA > $D/lant5.gata
