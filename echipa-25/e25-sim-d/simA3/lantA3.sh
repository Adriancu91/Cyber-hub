#!/bin/bash
# SIM-A3: după SIM-A2 (lantA2-gata): ceasul (ceas.py), apoi Adam-mini 9 × 256 la semințele 1–3 cu bugetul din ceas,
# apoi (informativ) Adam-mini 14 × 256, sămânța 1. Bucăți de ~18 minute; după fiecare: fișierul mic, in-lucru, commit + push.
cd "$(dirname "$0")"
D=/home/claude/simA3-date; mkdir -p $D rezultate
INCEPUT="2026-12-24 19:47"
urca() { (cd ../../.. && flock /home/claude/git.lock bash -c '
  printf "ocupat · început '"$INCEPUT"' · reînnoit %s · sarcina: SIM-A3 (lanțul: '"$1"') · estimat gata: 25 dec 07:00\n" "$(TZ=Europe/Bucharest date "+%Y-%m-%d %H:%M")" > in-lucru/e25-sim-d.md
  git add echipa-25/e25-sim-d/simA3/rezultate in-lucru/e25-sim-d.md &&
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: simA3 '"$1"'" &&
  for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase origin main; done') >> $D/lant-git.txt 2>&1; }
while [ ! -f /home/claude/simA2-date/lantA2-gata ]; do sleep 60; done
[ -f rezultate/ceas.json ] || { python3 ceas3.py > $D/ceas3.txt 2>&1 || exit 1; urca "ceas3"; }
for r in "mini 9 1" "mini 9 2" "mini 9 3" "mini 14 1"; do
  set -- $r; b=$1; L=$2; s=$3; n=$b$L-s$s
  P=$(python3 -c "import json;print(json.load(open('rezultate/ceas.json'))['pasi']['$b$L'])")
  while [ ! -f rezultate/$n.json ]; do
    python3 ../simA2/antreneazaA2.py --brat $b --straturi $L --samanta $s --pasi $P --bucata_sec 1080 --stare $D/stare-$n.pt \
      --date /home/claude/simA2-date --iesire rezultate/$n.json >> $D/log-$n.txt 2>&1 || { echo "EROARE $n" >> $D/log-$n.txt; exit 1; }
    urca "$n"
  done
  rm -f $D/stare-$n.pt rezultate/$n-bucata.json; urca "$n gata"
done
echo GATA > $D/lantA3-gata
