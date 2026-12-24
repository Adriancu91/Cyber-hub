#!/bin/bash
# SIM-A2: rulările pe rând (vezi PREDICTIE.md, „Ordinea”), fiecare în bucăți de ~18 minute cu starea locală;
# după fiecare bucată: fișierul mic în rezultate/, rândul in-lucru reînnoit, commit + push.
#   bash lantA2.sh   (din echipa-25/e25-sim-d/simA2; textul: python3 aduceA2.py /home/claude/simA2-date)
cd "$(dirname "$0")"
D=/home/claude/simA2-date; mkdir -p rezultate
INCEPUT="2026-12-24 19:47"
urca() { (cd ../../.. && flock /home/claude/git.lock bash -c '
  printf "ocupat · început '"$INCEPUT"' · reînnoit %s · sarcina: SIM-A2 (lanțul: '"$1"'), apoi SIM-A3 și PENTRU-CYBER-GPU · estimat gata: 25 dec 06:00\n" "$(TZ=Europe/Bucharest date "+%Y-%m-%d %H:%M")" > in-lucru/e25-sim-d.md
  git add echipa-25/e25-sim-d/simA2/rezultate in-lucru/e25-sim-d.md &&
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: simA2 '"$1"'" &&
  for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase origin main; done') >> $D/lant-git.txt 2>&1; }
for r in "adamw 8 1" "adamw 4 1" "mini 8 1" "adamw 8 2" "mini 8 2" "adamw 8 3" "mini 8 3"; do
  set -- $r; b=$1; L=$2; s=$3; n=$b$L-s$s
  while [ ! -f rezultate/$n.json ]; do
    python3 antreneazaA2.py --brat $b --straturi $L --samanta $s --bucata_sec 1080 --stare $D/stare-$n.pt \
      --iesire rezultate/$n.json >> $D/log-$n.txt 2>&1 || { echo "EROARE $n" >> $D/log-$n.txt; exit 1; }
    urca "$n"
  done
  rm -f $D/stare-$n.pt rezultate/$n-bucata.json; urca "$n gata"
done
echo GATA > $D/lantA2-gata
