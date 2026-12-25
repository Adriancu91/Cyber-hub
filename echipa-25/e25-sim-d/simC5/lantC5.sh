#!/bin/bash
# e25-sim-d, SIM-C5: proba 1 (la bit, 200 de pași, sămânța 1) pentru brațele date; json-urile în rezultate/.
#   bash lantC5.sh "0 M R MR"          (L0 LM LR LMR = aceleași pe buclă, felia lui B2)
cd "$(dirname "$0")"
for b in $1; do
  f=rezultate/bit-$b.json; [ -f $f ] && continue
  case $b in
    0) arg="";; M) arg="--m16";; R) arg="--rf 2";; MR) arg="--m16 --rf 2";;
    L0) arg="--brat L --felie 192000";; LM) arg="--brat L --felie 192000 --m16";;
    LR) arg="--brat L --felie 192000 --rf 2";; LMR) arg="--brat L --felie 192000 --m16 --rf 2";;
    *) echo "brat necunoscut $b"; exit 1;;
  esac
  python3 comb.py $arg --pasi 200 --samanta 1 --iesire $f || { echo "pica $b"; exit 1; }
done
echo LANT-GATA
