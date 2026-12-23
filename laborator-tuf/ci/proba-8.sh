#!/usr/bin/env bash
# The 20-minute test of 23 Dec (Adrian's decision at 20:43): the bench on 8 slots with turbo off. Waits until a bench
# pass starts on 8 slots, lets it build for 5 minutes, then takes 10 readings 2 minutes apart: the hottest processor
# temperature, the mean and highest frequency, how many QEMU run, mains, battery, the video card's power.
# Stops early on any moment on battery (the bench guard then freezes the heavy work).
#   proba-8.sh <output file>      (PROBA_ACUM=1: readings at once, no waiting for the pass)
set -u
OUT=${1:?fisierul de iesire}
CI=$HOME/laborator-ci
if [[ ${PROBA_ACUM:-0} == 1 ]]; then
    echo "# acum, fara asteptare (${PROBA_ETICHETA:-})" > "$OUT"
else
    until grep -q " 8 locuri$" <(tail -1 "$CI/ci-tuf.out"); do sleep 30; done
    echo "# trecerea: $(tail -1 "$CI/ci-tuf.out")" > "$OUT"
    sleep 300
fi
echo "# ora | profil | procesorul C (max 2 min) | frecventa MHz medie/max | QEMU in lucru | priza | bateria | placa W" >> "$OUT"
for i in $(seq 1 10); do
    hot=0; bad=0
    # 2 minutes: the temperature and the battery every 5 s, so a short peak or a short dip is not missed.
    for _ in $(seq 1 24); do
        t=$(( $(cat /sys/class/thermal/thermal_zone*/temp | sort -n | tail -1) / 1000 ))
        (( t > hot )) && hot=$t
        [[ $(cat /sys/class/power_supply/ACAD/online) == 1 && $(cat /sys/class/power_supply/BAT1/status) != Discharging ]] || bad=1
        sleep 5
    done
    freq=$(awk '/MHz/{s+=$4;n++; if($4+0>m+0)m=$4+0} END{printf "%d/%d", s/n, m}' /proc/cpuinfo)
    # QEMU that work now (stopped ones, state T, do not count).
    q=$(ps -C qemu-system-x86_64 -o stat= | grep -vc "^T")
    echo "$(date +%H:%M) | $(powerprofilesctl get) | $hot | $freq | $q | $(cat /sys/class/power_supply/ACAD/online) | $(cat /sys/class/power_supply/BAT1/capacity) % $(cat /sys/class/power_supply/BAT1/status) | $(nvidia-smi --query-gpu=power.draw.instant --format=csv,noheader,nounits)" >> "$OUT"
    if (( bad )); then echo "# OPRIT: trecere pe baterie" >> "$OUT"; break; fi
done
echo "# gata $(date +%H:%M)" >> "$OUT"
