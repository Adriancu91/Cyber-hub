#!/bin/sh
# e25-memoria, SIM-G3: alegerea lui λ pe reglaj și generările, pe măsură ce apar modelele (alături de lantG3.sh).
# Răspunsurile (.npy) stau în /home/claude/g3/iesiri/<model>; în hub intră gen-*.json (cu SHA-256) și măsurile.
H=/home/claude/cyber-hub/echipa-25/e25-memoria
R=/home/claude/run/e25-memoria/cod
D=/home/claude/g3; L=$D/lucru; Z=$H/rezultate/simG3
U=/home/claude/build/numarari/target/release/examples/unealta
LIB=/home/claude/build/numarari/legatura/target/release/libnumarari_c.so
cd $R
# 24 dec, 21:45: generările și antrenarea în paralel (2 + 2 fire pe 2 nuclee) s-au încetinit una pe alta de 3–6 ori;
# de aici generările pornesc abia după ce lantG3.sh a terminat toate antrenările (pe rând, fără suprapunere).
while ! grep -q GATA /home/claude/lantG3.log; do sleep 30; done
astept() { while [ ! -f $1 ]; do sleep 30; done; }
lam() { python3 -c "import json,sys;e=json.load(open(sys.argv[1]))[sys.argv[2]];print(e['lambda'],e['alfa'])" $Z/lam-s1.json $1; }
gen() { # model nume straturi samanta brate moduri [trageri]
  set -- "$@"; M=$1; N=$2; S=$3; s=$4; BR=$5; MO=$6; T=${7:-1}
  set -- $(lam $N)
  python3 simG2_gen.py --date /home/claude/sim-v4k --samanta $s --model $M --straturi $S --tabel $L/a34b.tab --lib $LIB \
    --set proba --iesiri $D/iesiri/$N --rez $Z/$N --brate $BR --moduri $MO --trageri $T --lam $1 --alfa $2 >> $D/gen.log 2>&1 || exit 1
  python3 simG2_mas.py --date /home/claude/sim-v4k --iesiri $D/iesiri/$N --rez $Z/$N --set proba >> $D/mas.log 2>&1 || exit 1
}
alege() { # nume straturi model_s1
  python3 -c "import json,sys;sys.exit(0 if sys.argv[2] in json.load(open(sys.argv[1])) else 1)" $Z/lam-s1.json $1 2>/dev/null || \
  python3 simG3_lam.py --date /home/claude/sim-v4k --unealta $U --tabel $L/a34b.tab --lucru $L --nume $1 --straturi $2 \
    --modele $3 --iesire $Z/lam-s1.json >> $D/lam.log 2>&1 || exit 1
}
# B0 sămânța 1: paza (α = 4, λ = 0,4; SHA-256 ca SIM-G), apoi c3 la argmax
astept $D/b0-s1.pt
alege B0 4 $D/b0-s1.pt
gen $D/b0-s1.pt B0 4 1 oprit,a34b argmax
gen $D/b0-s1.pt B0 4 1 c3 argmax
for N in M4x2 M8; do
  if [ $N = M8 ]; then S=8; F=$D/m8-s1.pt; else S=4; F=$D/m4x2-s1.pt; fi
  astept $F; alege $N $S $F
  gen $F $N $S 1 oprit,a34b,c3 argmax,T0.8
  gen $F $N $S 1 oprit T0.8 2
done
astept $D/b0-s2.pt
gen $D/b0-s2.pt B0 4 2 c3 argmax
for N in M4x2 M8; do
  if [ $N = M8 ]; then S=8; F=$D/m8-s2.pt; else S=4; F=$D/m4x2-s2.pt; fi
  astept $F
  gen $F $N $S 2 oprit,a34b,c3 argmax,T0.8
done
echo GATA
