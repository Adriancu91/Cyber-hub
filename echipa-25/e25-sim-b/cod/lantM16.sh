#!/bin/bash
# e25-sim-b, SIM-M16: rulează brațele pe rând; după fiecare: rezultatul în hub, semnul in-lucru reînnoit, commit + push.
#   bash lantM16.sh "0:1 1:1 2:1 3:1 0:2 ..."   (var:sămânță; "s" după var = cu scară, ex. 1s:1)
cd "$(dirname "$0")"
H=/home/claude/Cyber-hub
for b in $1; do
  v=${b%%:*}; s=${b##*:}; sc=""; n="v$v-s$s"
  if [[ $v == *s ]]; then v=${v%s}; sc="--scara"; n="v${v}scara-s$s"; fi
  f=../rezultate/simM16/$n.json
  [ -f $f ] && continue
  python3 simM16.py --var $v --samanta $s --pasi 1500 --note_la 375,750,1125 $sc --iesire $f > /tmp/claude-0/$n.log 2>&1 || { echo "pica $n"; exit 1; }
  ora=$(TZ=Europe/Bucharest date "+%Y-%m-%d %H:%M")
  echo "ocupat · început 2026-12-25 05:55 · reînnoit $ora · sarcina: SIM-M16 (R-7, starea pe 16 biti) · facut: $n · estimat gata: 09:30" > $H/in-lucru/e25-sim-b.md
  cd $H; git add echipa-25/e25-sim-b/rezultate/simM16/$n.json in-lucru/e25-sim-b.md
  git commit -qm "e25-sim-b: SIM-M16 $n"
  for i in 1 2 3; do git pull -q --rebase && git push -q && break; sleep 5; done
  cd - > /dev/null
done
