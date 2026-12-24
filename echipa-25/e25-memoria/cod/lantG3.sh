#!/bin/sh
# e25-memoria, SIM-G3: antrenările, pe rând, în bucăți de cel mult 1.000 de pași (sub 20 de minute).
# B0 (4 × 256) se antrenează direct cu patru treceri: primii 2.534 de pași sunt exact B0 din SIM-M1
# (rata e constantă după încălzire, loturile vin din același generator), deci B0 e oprirea de la 2.534,
# iar „B0 × 2” (de două ori mai mult) e capătul. Apoi 8 × 256 cu două treceri. Modelele stau în /home/claude/g3.
H=/home/claude/cyber-hub/echipa-25/e25-memoria
R=/home/claude/run/e25-memoria/cod
D=/home/claude/g3; mkdir -p $D $H/rezultate/simG3
cd $R
pas() { python3 -c "import torch,sys;print(torch.load(sys.argv[1],weights_only=False)['pas'])" $1 2>/dev/null || echo 0; }
for s in 1 2; do
  # 4 × 256, patru treceri, cu oprire exact la 2.534
  while [ ! -f $H/rezultate/simG3/M4x2-s$s.json ]; do
    p=$(pas $D/m4x2-s$s.pt.stare); b=1000
    [ $p -lt 2534 ] && [ $((p + 1000)) -gt 2534 ] && b=$((2534 - p))
    python3 simG3_antr.py --date /home/claude/sim-v4k --vocab 4096 --samanta $s --treceri 4 --bucata $b \
      --model $D/m4x2-s$s.pt --iesire $H/rezultate/simG3/M4x2-s$s.json >> $D/m4x2-s$s.log 2>&1 || exit 1
    p=$(pas $D/m4x2-s$s.pt.stare)
    if [ "$p" = 2534 ] && [ ! -f $D/b0-s$s.pt ]; then
      python3 -c "import torch,sys;torch.save(torch.load(sys.argv[1],weights_only=False)['model'],sys.argv[2])" $D/m4x2-s$s.pt.stare $D/b0-s$s.pt
    fi
    echo "bucata M4x2 s$s gata la pasul $p $(date +%H:%M)"
  done
  # 8 × 256, două treceri
  while [ ! -f $H/rezultate/simG3/M8-s$s.json ]; do
    python3 simG3_antr.py --date /home/claude/sim-v4k --vocab 4096 --samanta $s --treceri 2 --straturi 8 --bucata 1000 \
      --model $D/m8-s$s.pt --iesire $H/rezultate/simG3/M8-s$s.json >> $D/m8-s$s.log 2>&1 || exit 1
    echo "bucata M8 s$s gata $(date +%H:%M)"
  done
done
echo GATA
