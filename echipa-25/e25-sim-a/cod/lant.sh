set -e
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
D=/home/claude/sim-date
R=../rezultate
python3 antreneaza.py --brat B0 --samanta 2 --buget 3000 --iesire $R/sim1/B0-s2.json > $D/B0-s2.log 2>&1
python3 antreneaza.py --brat H1 --samanta 1 --buget 3000 --iesire $R/sim1/H1.json > $D/H1.log 2>&1
python3 antreneaza.py --brat H2 --samanta 1 --buget 3000 --porneste $D/B0-s1-p1500.pt --iesire $R/sim1/H2.json > $D/H2.log 2>&1
python3 antreneaza.py --brat G --samanta 1 --buget 2575 --porneste $D/B0-s1-p1500.pt --mareste-la 1500 --straturi-noi 2 --iesire $R/sim2/G.json > $D/G.log 2>&1
python3 antreneaza.py --brat L --samanta 1 --straturi 6 --buget 2150 --iesire $R/sim2/L.json > $D/L.log 2>&1
echo GATA > $D/lant.gata
