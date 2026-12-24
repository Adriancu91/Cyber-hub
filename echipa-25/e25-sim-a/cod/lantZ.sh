# e25-sim-a, SIM-Z: rulează lucrările unei semințe pe rând, pe bucăți de ~18 minute (simZ.py iese cu 3 când trebuie
# reluat); după fiecare bucată: rezultatul (mic) în rezultate/simZ/s<sămânță>-<lucrare>.json, commit + push în hub.
#   bash lantZ.sh <sămânța> [lucrări...]   (un fir; se pot rula două semințe deodată, câte una pe nucleu)
#   lucrările implicite: trunchi racire:0.1 racire:0 racire:0.03 racire:0.01 noapte2:0.1   (noapte2:0 doar dacă paza o cere)
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
S=$1; shift
LUC="$*"; [ -z "$LUC" ] && LUC="trunchi racire:0.1 racire:0 racire:0.03 racire:0.01 noapte2:0.1"
D=/home/claude/sim-date
R=../rezultate/simZ
mkdir -p $R
for spec in $LUC; do
  IFS=: read -r luc c <<< "$spec"
  case $luc in
    trunchi) n=trunchi; extra="";;
    racire)  n=Z$(python3 -c "print(round($c*100))"); extra="--capat $c";;
    noapte2) n=Z$(python3 -c "print(round($c*100))")N2; extra="--capat $c";;
  esac
  while true; do
    python3 simZ.py --lucrare $luc --samanta $S $extra --iesire $R/s$S-$n.json >> $D/Z-s$S-$n.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && flock $D/git.lock sh -c "git add echipa-25/e25-sim-a/rezultate/simZ/s$S-$n.json && \
      git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm 'e25-sim-a: SIM-Z s$S-$n (bucata, iesire $cod)' -- echipa-25/e25-sim-a/rezultate/simZ/s$S-$n.json && \
      for i in 1 2 3; do git push -q && break; git pull -q --rebase --autostash; done" ) >> $D/Z-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE s$S-$n $cod" >> $D/Z-git.log; exit 1
  done
done
echo GATA s$S >> $D/Z-gata.log
