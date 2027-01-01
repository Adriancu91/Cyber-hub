#!/bin/sh
# Trecerea 88 (e25-revizie-os): tools/verifica-rand.py al OS-ului, la 807e2da4 (CI rosu) si la 6fe92bec (P6-752),
# pe randurile `antrenare model-pe-stick ...`. Doar citire: worktree-uri detasate in /tmp, sterse la capat.
# Folosire: sh ruleaza.sh <calea clonei cyber-universe>
OS=${1:?calea clonei cyber-universe}
ROWS="antrenare model-pe-stick ultimul|antrenare model-pe-stick ultimul-513|antrenare model-pe-stick 117064|antrenare model-pe-stick ultimul 4|antrenare model-pe-stick ultima|antrenare model-pe-stick 4 --x|antrenare verifica-pachet --forma 16x768 --reteta 0"
for c in 807e2da4 6fe92bec 8e341693; do
  W=$(mktemp -d); git -C "$OS" worktree add -q --detach "$W" $c
  echo "=== $c"
  echo "$ROWS" | tr '|' '\n' | while read -r r; do
    out=$(python3 "$W/tools/verifica-rand.py" "$r" 2>&1); code=$?
    echo "[$code] $r :: $(echo "$out" | tail -1 | cut -c1-150)"
  done
  git -C "$OS" worktree remove --force "$W"
done
