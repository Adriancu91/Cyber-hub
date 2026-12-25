#!/bin/bash
# e25-sim-d, SIM-B: rulează brațele pe rând; după fiecare: json-ul în hub + commit + push (fără reînnoirea semnului in-lucru).
#   bash lantB.sh "B1-S4:1 B1-J2:1 B2-L:1 ..."
cd "$(dirname "$0")"
H=$(cd ../../.. && pwd)
FELIE=192000
for b in $1; do
  n=${b%%:*}; s=${b##*:}; f=rezultate/$n-s$s.json
  [ -f $f ] && continue
  ex=""
  case $n in
    B1-S4)  arg="--brat S4 --pasi 1500"; [ $s = 1 ] && ex="--salveaza /home/claude/simb-runs/S4-s1.pt";;
    B1-J2)  arg="--brat J2 --pasi 1500";;
    B2-L)   arg="--brat L --pasi 1500 --felie $FELIE";;
    B2-S4)  arg="--brat S4 --pasi 2068 --felie $FELIE";;
    B2-S6)  arg="--brat S6 --pasi 1500 --felie $FELIE";;
    B4-L272) arg="--brat L --d 272 --pasi 1345 --felie $FELIE";;
    *) echo "brat necunoscut $n"; exit 1;;
  esac
  python3 simB.py $arg --samanta $s --note_la 375,750,1125 $ex --iesire $f > /tmp/claude-0/$n-s$s.log 2>&1 || { echo "pica $n-s$s"; exit 1; }
  cd $H; git add echipa-25/e25-sim-d/simB/rezultate/$n-s$s.json
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: SIM-B $n-s$s"
  for i in 1 2 3; do git pull -q --rebase && git push -q && break; sleep 5; done
  cd - > /dev/null
done
echo LANT-GATA
