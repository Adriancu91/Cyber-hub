#!/bin/sh
# T69 (e25-revizie-os, trecerea 69): ia `cut_at_sentence` din kronos.rs al OS-ului (doar citire) si o incearca pe
# procesor pe cazuri noi. Folosire: sh proba.sh <dosarul OS-ului> [fisier-reparatie.rs]
set -e
OS="$1"; W=$(mktemp -d)
if [ -n "$2" ]; then cp "$2" "$W/f.rs"; else
  awk '/^fn cut_at_sentence\(/{p=1} p{print} p&&/^}/{exit}' "$OS/user/src/bin/kronos.rs" > "$W/f.rs"; fi
cat "$(dirname "$0")/cazuri.rs" >> "$W/f.rs"
rustc --edition 2021 -O -o "$W/t" "$W/f.rs" 2>&1 | grep -v '^$' || true
"$W/t"
