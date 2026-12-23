#!/bin/bash
# proba D: brațele pe rând, pe aceeași mașină; după fiecare, rezultatul (mic) se urcă în hub.
#   bash lant.sh   (din echipa-25/e25-cercetas/proba-d; ~17 minute pe braț, 2 fire)
cd "$(dirname "$0")"
for br in a1 b1 a2 b2 c1 c2; do
  b=${br:0:1}; s=${br:1:1}
  [ -f rezultate/$br.json ] && continue
  python3 antreneaza_d.py --brat $b --samanta $s --pasi-pre 2400 --pasi-qa 400 --iesire rezultate/$br.json > /home/claude/proba-d-date/log-$br.txt 2>&1
  cd ../../.. && git add echipa-25/e25-cercetas/proba-d/rezultate/$br.json && git commit -qm "e25-cercetas: proba-d, bratul $br" \
    && (git push -q || (git pull -q --rebase && git push -q) || (sleep 5; git pull -q --rebase && git push -q)); cd - >/dev/null
done
echo GATA > /home/claude/proba-d-date/lant-gata
