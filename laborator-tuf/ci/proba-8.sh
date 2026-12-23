#!/usr/bin/env bash
# The 20-minute test of 23 Dec (Adrian's decision at 20:43): the bench on 8 slots with turbo off. Waits until a bench
# pass starts on 8 slots, lets it build for 5 minutes, then takes 10 readings 2 minutes apart: the hottest processor
# temperature, the mean and highest frequency, how many QEMU run, mains, battery, the video card's power.
# Stops early on any moment on battery (the bench guard then freezes the heavy work).
#   proba-8.sh <output file>
set -u
OUT=${1:?fisierul de iesire}
CI=$HOME/laborator-ci
until grep -q " 8 locuri$" <(tail -1 "$CI/ci-tuf.out"); do sleep 30; done
echo "# trecerea: $(tail -1 "$CI/ci-tuf.out")" > "$OUT"
sleep 300
echo "# ora | procesorul C (max 2 min) | frecventa MHz medie/max | QEMU | priza | bateria | placa W" >> "$OUT"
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
    q=$(pgrep -c qemu-system)
    echo "$(date +%H:%M) | $hot | $freq | $q | $(cat /sys/class/power_supply/ACAD/online) | $(cat /sys/class/power_supply/BAT1/capacity) % $(cat /sys/class/power_supply/BAT1/status) | $(nvidia-smi --query-gpu=power.draw --format=csv,noheader,nounits)" >> "$OUT"
    if (( bad )); then echo "# OPRIT: trecere pe baterie" >> "$OUT"; break; fi
done
echo "# gata $(date +%H:%M)" >> "$OUT"
