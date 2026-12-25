#!/bin/bash
# e25-sim-d, SIM-C5 proba 4 (bucla intră: B4 a trecut): la bit pe buclă, apoi LM (1.500 de pași, felia, 3 semințe), apoi timpul pe buclă.
# După fiecare sămânță LM: json-ul în hub + commit + push.
cd "$(dirname "$0")"
H=$(cd ../../.. && pwd)
bash lantC5.sh "L0 LR LM LMR" || exit 1
NOTE=$(seq -s, 100 100 1500)
for s in 1 2 3; do
  f=rezultate/LM-s$s.json; [ -f $f ] && continue
  python3 comb.py --brat L --felie 192000 --m16 --pasi 1500 --samanta $s --note_la $NOTE --iesire $f > /tmp/claude-0/LM-s$s.log 2>&1 || { echo "pica LM-s$s"; exit 1; }
  cd $H; git add echipa-25/e25-sim-d/simC5/rezultate/LM-s$s.json
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: SIM-C5 LM-s$s"
  for i in 1 2 3; do git pull -q --rebase && git push -q && break; sleep 5; done
  cd - > /dev/null
done
[ -f rezultate/timp-L.json ] || python3 timp.py --runde 40 --brat L --felie 192000 --iesire rezultate/timp-L.json > /tmp/claude-0/timp-L.log 2>&1
echo LANT-GATA
