#!/bin/sh
# e25-sim-c, SIM-RF: reface toate cifrele (în dosarul cod/). ~20 de minute pe 2 nuclee. Cere datele din aduce.py (SIM_DATE).
set -e
R=../rezultate/simRF; mkdir -p $R
for k in 0 1 2 3 4 6; do MALLOC_ARENA_MAX=1 python3 simRF.py --mod grad --k $k --iesire $R/grad-k$k.json; done
for k in 0 1 2 3 4 6; do python3 simRF.py --mod antren --k $k --pasi 200 --iesire $R/antren-k$k.json; done
python3 simRF.py --mod timp --pasi 20 --runde 4 --iesire $R/timp.json
python3 simRF.py --mod timp2 --pasi 100 --iesire $R/timp2.json
# (în hub, timp.json și timp2-fara-k1.json sunt rulările dinainte de k = 1: aceleași, fără brațul k = 1)
