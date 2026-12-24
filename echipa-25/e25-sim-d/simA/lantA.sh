#!/bin/bash
# SIM-A: cele 6 rulări pe rând (AdamW / Adam-mini × semințele 1–3), fiecare în 2 bucăți de 1.000 de pași (~17 min); după fiecare bucată, fișierul mic + commit.
#   bash lantA.sh   (din echipa-25/e25-sim-d/simA; textul: python3 aduceA.py /home/claude/simA-date)
cd "$(dirname "$0")"
D=/home/claude/simA-date; mkdir -p rezultate
urca() { (cd ../../.. && git add echipa-25/e25-sim-d/simA/rezultate && \
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: simA $1" && \
  for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase origin main; done) >> $D/lant-git.txt 2>&1; }
for s in 1 2 3; do for b in adamw mini; do
  while [ ! -f rezultate/$b$s.json ]; do
    python3 antreneazaA.py --brat $b --samanta $s --bucata 1000 --stare $D/stare-$b$s.pt --iesire rezultate/$b$s.json \
      --salveaza $D/model-$b$s.pt >> $D/log-$b$s.txt 2>&1 || { echo "EROARE $b$s" >> $D/log-$b$s.txt; exit 1; }
    urca "$b$s"
  done
  rm -f $D/stare-$b$s.pt
done; done
echo GATA > $D/lantA-gata
