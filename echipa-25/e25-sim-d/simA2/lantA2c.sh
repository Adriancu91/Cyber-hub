#!/bin/bash
# SIM-A2, informativ (PREDICTIE.md: „dacă rămâne timp”): β2 = 0,95 (ca la SIM-A), sămânța 1, la ambele brațe (adăugat după verdictul SIM-A2, ca diagnostic). Pornește după lantA2b.
# Nu intră în verdict. Bucăți de ~18 minute; după fiecare: fișierul mic, in-lucru, commit + push.
cd "$(dirname "$0")"
D=/home/claude/simA2-date; R=rezultate/informativ; mkdir -p $R
INCEPUT="2026-12-24 19:47"
urca() { (cd ../../.. && flock /home/claude/git.lock bash -c '
  printf "ocupat · început '"$INCEPUT"' · reînnoit %s · sarcina: SIM-A2 informativ (lanțul: '"$1"') · estimat gata: 25 dec 12:00\n" "$(TZ=Europe/Bucharest date "+%Y-%m-%d %H:%M")" > in-lucru/e25-sim-d.md
  git add echipa-25/e25-sim-d/simA2/rezultate in-lucru/e25-sim-d.md &&
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: simA2 informativ '"$1"'" &&
  for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase origin main; done') >> $D/lant-git.txt 2>&1; }
while [ ! -f /home/claude/simA2-date/lantA2b-gata ]; do sleep 60; done
for b in adamw mini; do
  n=${b}8-s1-b095
  while [ ! -f $R/$n.json ]; do
    python3 antreneazaA2.py --brat $b --straturi 8 --samanta 1 --beta2 0.95 --bucata_sec 1080 --stare $D/stare-$n.pt \
      --iesire $R/$n.json >> $D/log-$n.txt 2>&1 || { echo "EROARE $n" >> $D/log-$n.txt; exit 1; }
    urca "$n"
  done
  rm -f $D/stare-$n.pt $R/$n-bucata.json; urca "$n gata"
done
echo GATA > $D/lantA2c-gata
