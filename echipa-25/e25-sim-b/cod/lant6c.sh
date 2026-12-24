#!/bin/bash
# e25-sim-b, SIM-6c (sim6c/PREDICTIE.md): sămânța 1. Antrenarea ca SIM-6b (4 bucăți de 3.000 de pași), magaziile și întrebările,
# căutarea exactă (paza: trebuie să refacă SIM-6b s1 la bit), apoi brațele. Se poate relua: sare peste ce e gata.
# Rulat SINGUR pe mașină (milisecundele se compară între brațe).   bash lant6c.sh
set -e
cd "$(dirname "$0")"
S=1; D=/home/claude/sim6b; T=/home/claude/simb-date; R=../rezultate/sim6c; mkdir -p $D $R/antr
[ -f $T/B.bin ] || python3 aduce6.py $T > $D/aduce6.json
P=""
for N in 3000 6000 9000 12000; do
  [ -f $D/m$S-$N.pt ] || python3 sim5.py --brat B0 --samanta $S --pasi 3000 $P --salveaza-la $N --salveaza $D/m$S-$N.pt \
      --evaluari 500 --iesire $R/antr/B0-s$S-$N.json > $D/B0-s$S-$N.log 2>&1
  P="--porneste $D/m$S-$N.pt"
done
M=$D/m$S-12000.pt
[ -f $D/A$S.val.npy ] || python3 sim6.py chei --model $M --text $T/antr.bin   --pas 128 --iesire $D/A$S
[ -f $D/B$S.val.npy ] || python3 sim6.py chei --model $M --text $T/B.bin      --pas 128 --iesire $D/B$S
[ -f $D/P$S.val.npy ] || python3 sim6.py chei --model $M --text $T/proba.bin  --pas 129 --ferestre 640 --iesire $D/P$S
[ -f $D/R$S.val.npy ] || python3 sim6.py chei --model $M --text $T/reglaj.bin --pas 129 --ferestre 48  --iesire $D/R$S
# căutarea exactă (reperul și paza), cu programul SIM-6b neschimbat
E=$D/exact; mkdir -p $E
[ -f $E/R$S-vec.0-6144.npz ] || python3 sim6.py cauta --k 256 --intrebari $D/R$S --magazii $D/A$S,$D/B$S --iesire $E/R$S-vec >> $E/lant.log
for b in 0:6144 6144:12288 12288:20480; do
  [ -f $E/P$S-vec.${b/:/-}.npz ] || python3 sim6.py cauta --k 256 --intrebari $D/P$S --magazii $D/A$S,$D/B$S --iesire $E/P$S-vec --bucata $b >> $E/lant.log
done
for f in $D/{A,B,P,R}$S.{lp,val,poz}.npy; do [ -e $E/$(basename $f) ] || ln -s $f $E/; done
mkdir -p $R/exact
[ -f $R/exact/note-s$S.json ] || python3 note6b.py --d $E --samanta $S --jurnal $E/lant.log --iesire $R/exact > $E/note.log
python3 - <<PY || { echo PAZA_PICATA > $D/lant6c.gata; exit 0; }
import json, sys
a = json.load(open("$R/exact/note-s$S.json")); b = json.load(open("../rezultate/sim6b/note-s$S.json"))
ok = a["fara_magazie"]["tot"] == b["fara_magazie"]["tot"] and a["b_A_plus_B"]["proba"]["tot"] == b["b_A_plus_B"]["proba"]["tot"]
print("paza_reface_SIM6b_la_bit", ok); sys.exit(0 if ok else 1)
PY
[ -f $D/c$S-pregatit.json ] || python3 sim6c.py pregateste --d $D --s $S
for B in "mici 8" "grupe 8" "grupe 2" "grupe 32" "mici-grupe 8"; do
  set -- $B; N=$1-p$2; [ $1 = mici ] && N=mici
  O=$D/c-$N
  [ -f $O/P$S-vec.0-20480.npz ] || python3 sim6c.py cauta --d $D --s $S --fel $1 --p $2 --iesire $O > $O.log
  mkdir -p $R/$N
  [ -f $R/$N/note-s$S.json ] || python3 note6b.py --d $O --samanta $S --jurnal $O.log --iesire $R/$N > $O.note.log
done
echo GATA > $D/lant6c.gata
