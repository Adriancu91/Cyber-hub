#!/bin/sh
# verifica.sh <dosarul primirii> <N = AAAA-LL-ZZ_<model>_<suma8>> <dosarul manifestelor din hub>
# Rețeta chat-kronos v0.3 §2, verificările V1–V5 (scrise înainte de orice fișier adevărat). Doar citește; nu schimbă nimic.
# Sesiunea biblioteca, 1 ian 2027. Probată pe fișiere făcute de mână (toate cele cinci opriri și trecerea).
P=$1; N=$2; M=$3; AZI=$(TZ=Europe/Bucharest date +%F)
case "$N" in masura-*|raspunsuri-*|note-*) echo "oprit V5: fisier al masuratorii"; exit 1;; esac
echo "$N" | grep -Eq '^[0-9]{4}-[0-9]{2}-[0-9]{2}_[A-Za-z0-9._-]+_[0-9a-f]{8}$' || { echo "oprit V1: nume"; exit 1; }
ZI=${N%%_*}; MS=${N#*_}
O=$P/$N-original.txt; I=$P/$N-indreptat.txt
test -f "$O" && test -f "$I" || { echo "oprit V2: lipseste un fisier"; exit 1; }
T1=$(head -n 1 "$O" | sed 's/^\xEF\xBB\xBF//'); T2=$(head -n 1 "$I" | sed 's/^\xEF\xBB\xBF//')
case "$T1" in "Discuții cu Kronos · $ZI · de la "*" · model $MS · originalul, scris de fereastra"*) ;; *) echo "oprit V2: titlul originalului"; exit 1;; esac
case "$T2" in "Discuții cu Kronos · $ZI · "*"· model $MS · "*"indreptat de Adrian"*) ;; *) echo "oprit V2: titlul fisierului indreptat"; exit 1;; esac
test "$ZI" \< "$AZI" || { echo "oprit V3: ziua $ZI nu s-a incheiat"; exit 1; }
test ! -e "$M/chat-kronos-$N.json" || { echo "oprit V4: ziua are deja manifest"; exit 1; }
echo "V1-V5 trec: $N"
