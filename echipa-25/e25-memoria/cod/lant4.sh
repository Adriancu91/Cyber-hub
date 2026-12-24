#!/bin/sh
# e25-memoria, pasul 4: vecinii cu e25-sim-b/cod/sim6.py, rulat NESCHIMBAT dintr-o copie în afara hub-ului.
# Magazia = doar A; întrebările: primele 160 de ferestre de 129 din probă și din reglaj. Apoi cod/sim4_note.py.
H=/home/claude/cyber-hub/echipa-25
R=/home/claude/run/e25-sim-b/cod
D=/home/claude/sim4
mkdir -p $R $D
cp $H/e25-sim-b/cod/sim6.py $H/e25-sim-b/cod/model.py $R/
cd $R
for s in ${SEMINTE:-1 2}; do
  [ -f $D/m$s.pt ] || python3 -c "import torch; torch.save({'straturi': 4, 'model': torch.load('/home/claude/m1/v4096-s$s.pt')}, '$D/m$s.pt')"
  [ -f $D/A$s.val.npy ] || python3 sim6.py chei --model $D/m$s.pt --text /home/claude/sim-v4k/antr.bin --pas 128 --iesire $D/A$s
  [ -f $D/P$s.val.npy ] || python3 sim6.py chei --model $D/m$s.pt --text /home/claude/sim-v4k/proba.bin --pas 129 --ferestre 160 --iesire $D/P$s
  [ -f $D/R$s.val.npy ] || python3 sim6.py chei --model $D/m$s.pt --text /home/claude/sim-v4k/reglaj.bin --pas 129 --ferestre 160 --iesire $D/R$s
  for q in P R; do for b in 0:10240 10240:20480; do
    f=$D/$q$s-vec.$(echo $b | tr : -).npz
    [ -f $f ] || python3 sim6.py cauta --intrebari $D/$q$s --magazii $D/A$s --iesire $D/$q$s-vec --bucata $b
  done; done
done
