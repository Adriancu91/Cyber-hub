# e25-sim-a, SIM-N, brațul D (diagnostic, adăugat după cifrele A/B/C): lanțul reluat 2.850 → 5.700, apoi ramura liniară de 950.
# reluat); după fiecare bucată: rezultatul (mic) în rezultate/simN/s<sămânță>-<lucrare>.json, commit + push în hub.
#   bash lantN.sh <sămânța>        (un fir; se pot rula două semințe deodată, câte una pe nucleu)
cd /home/claude/Cyber-hub/echipa-25/e25-sim-a/cod
S=$1
D=/home/claude/sim-date
R=../rezultate/simN
mkdir -p $R
for spec in "lant2::" "ramura:5700:lin:950"; do
  IFS=: read -r luc din forma lung <<< "$spec"
  case $luc in lant2) n=lant2;; ramura) n=D$din-$lung;; esac
  extra=""; [ $luc = ramura ] && extra="--din $din --forma $forma --lung $lung"
  while true; do
    python3 simN.py --lucrare $luc --samanta $S $extra --iesire $R/s$S-$n.json >> $D/N-s$S-$n.log 2>&1
    cod=$?
    ( cd /home/claude/Cyber-hub && flock /home/claude/sim-date/git.lock sh -c "git add echipa-25/e25-sim-a/rezultate/simN/s$S-$n.json && \
      git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm 'e25-sim-a: SIM-N s$S-$n (bucata, iesire $cod)' -- echipa-25/e25-sim-a/rezultate/simN/s$S-$n.json && \
      for i in 1 2 3; do git push -q && break; git pull -q --rebase --autostash; done" ) >> $D/N-git.log 2>&1
    [ $cod -eq 3 ] && continue
    [ $cod -eq 0 ] && break
    echo "EROARE s$S-$n $cod" >> $D/N-git.log; exit 1
  done
done
echo GATA-D s$S >> $D/N-gata.log
