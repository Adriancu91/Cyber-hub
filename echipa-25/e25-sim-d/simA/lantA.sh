#!/bin/bash
# SIM-A: cele 6 rulări pe rând (AdamW / Adam-mini × semințele 1–3), fiecare ~15–20 min; după fiecare, rezultatul + commit.
#   bash lantA.sh   (din echipa-25/e25-sim-d/simA; textul: python3 aduceA.py /home/claude/simA-date)
cd "$(dirname "$0")"
D=/home/claude/simA-date; mkdir -p rezultate
urca() { (cd ../../.. && git add echipa-25/e25-sim-d/simA/rezultate && \
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: simA $1" && \
  for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase origin main; done) >> $D/lant-git.txt 2>&1; }
for s in 1 2 3; do for b in adamw mini; do
  [ -f rezultate/$b$s.json ] && continue
  python3 antreneazaA.py --brat $b --samanta $s --iesire rezultate/$b$s.json --salveaza $D/model-$b$s.pt >> $D/log-$b$s.txt 2>&1 || { echo "EROARE $b$s" >> $D/log-$b$s.txt; exit 1; }
  urca "$b$s"
done; done
echo GATA > $D/lantA-gata
