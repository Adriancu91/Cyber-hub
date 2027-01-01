#!/bin/sh
# Trecerea 89 (e25-revizie-os): tools/verifica-rand.py al OS-ului (care copiaza `allowed` din auto.rs) la 0b0db90e,
# fara si cu reparatia RO89-1 (ro89-1.diff). Doar citire: worktree-uri detasate in /tmp, sterse la capat.
# Folosire: sh ruleaza.sh <calea clonei cyber-universe>
OS=${1:?calea clonei cyber-universe}
D=$(cd "$(dirname "$0")" && pwd)
ROWS="timp antrenare verifica-pachet --reteta 0|timp antrenare punct-nou 117064|timp antrenare punct-deoparte|timp antrenare copiaza-pachet|antrenare verifica-pachet --reteta 0|antrenare punct-nou 117064|antrenare punct-deoparte|antrenare copiaza-pachet|timp uptime"
for v in azi reparat; do
  W=$(mktemp -d); git -C "$OS" worktree add -q --detach "$W" 0b0db90e
  [ "$v" = reparat ] && git -C "$W" apply "$D/ro89-1.diff"
  echo "=== 0b0db90e $v"
  echo "$ROWS" | tr '|' '\n' | while read -r r; do
    out=$(python3 "$W/tools/verifica-rand.py" "$r" 2>&1); code=$?
    echo "[$code] $r :: $(echo "$out" | grep -v '^verifica-rand:' | tail -1 | cut -c1-140)"
  done
  git -C "$OS" worktree remove --force "$W"
done
