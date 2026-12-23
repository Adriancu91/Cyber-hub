# e25-sim-b, SIM-3b: pe rând, după SIM-5 (~17 min pe braț, 2 nuclee).
set -e
cd "$(dirname "$0")"
D=/home/claude/simb-date
R=../rezultate/sim3b
[ -f $R/L1b-s1.json ] || python3 sim3.py --brat L1 --nume L1b --samanta 1 --pasi 3000 --qa 0.30 --note_drum 500,1000,1500,2000,2500 --iesire $R > $D/L1b.log 2>&1
[ -f $R/B0b-s1.json ] || python3 sim3.py --brat B0 --nume B0b --samanta 1 --pasi 3000 --qa 0.30 --iesire $R > $D/B0b-s1.log 2>&1
[ -f $R/B0b-s2.json ] || python3 sim3.py --brat B0 --nume B0b --samanta 2 --pasi 3000 --qa 0.30 --iesire $R > $D/B0b-s2.log 2>&1
echo GATA > $D/lant3b.gata
