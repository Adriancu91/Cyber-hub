#!/bin/sh
# Proba trecerii 87 (e25-revizie-os). OS = clona depozitului OS (doar citire); azi = antrenare_model513.rs la a938bad2
# (= main 0f38acb4), reparat = acelasi fisier cu RO87-1.diff aplicat. Taie last_model si run_end din amandoua si ruleaza main.rs.
set -e
OS=${OS:-/home/claude/os}; T=$(mktemp -d); H=$(cd "$(dirname "$0")" && pwd)
F=kernel/src/shell/antrenare_model513.rs
mkdir -p $T/src $T/gen $T/kernel/src/shell && cp $H/Cargo.toml $T/ && cp $H/main.rs $T/src/main.rs
git -C $OS show a938bad2:$F > $T/azi.rs
(cd $T && cp azi.rs $F && git apply --include=$F $H/RO87-1.diff && cp $F rep.rs)
for x in azi rep; do
  { sed -n '/^pub fn last_model(/,/^}/p' $T/$x.rs; sed -n '/^pub fn run_end(/,/^}/p' $T/$x.rs; } > $T/gen/$x.rs
  test "$(grep -c '^pub fn' $T/gen/$x.rs)" = 2
done
mv $T/gen/rep.rs $T/gen/reparat.rs
(cd $T && OUT_DIR_T87=$T/gen cargo run -q 2>&1 | grep -v '^warning\|^ *|\|^ *=\|^$' )
