#!/bin/bash
# proba P6-734: blocul filtrului din tools/build.sh, scris aici cu aceleasi conditii (bc8ede09 r. 177-181)
filtru() { local EXTRA_FEATURES="$1" DISK_ROOT="$2"
  if [[ ",$EXTRA_FEATURES," == *",test-kronos-rezumat,"* || ",$EXTRA_FEATURES," == *",test-kronos-fereastra,"* ]]; then
      find "$DISK_ROOT/kronos" -maxdepth 1 -iname '*.kgr' ! -name 'mic_q8_0.kgr' -delete
  fi; }
fa() { rm -rf "$1"; mkdir -p "$1/kronos" "$1/kronos-513" "$1/kronos-477" "$1/kronos-459"
  for f in mic_f32.kgr mic_q8_0.kgr mini-f32.kgr mini-q8.kgr X.KGR note.txt; do : > "$1/kronos/$f"; done
  for f in a.kgr kronos_513_q8_0.kgr; do : > "$1/kronos-513/$f"; done; : > "$1/kronos-477/a.kgr"; : > "$1/kronos-459/a.kgr"; }
for feat in "test-kronos-fereastra" "test-kronos-note" "qemu-test,test-kronos-fereastra"; do
  d=./disc; fa $d; filtru "$feat" $d
  echo "[$feat] kronos/: $(ls $d/kronos | tr '\n' ' ')| 513: $(ls $d/kronos-513 | tr '\n' ' ')| 477: $(ls $d/kronos-477) | 459: $(ls $d/kronos-459)"
done
