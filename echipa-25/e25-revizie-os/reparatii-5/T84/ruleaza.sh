#!/bin/sh
# Proba trecerii 84 (e25-revizie-os). OS = clona depozitului OS (doar citire), main 13bfbb71 (kronos.rs = 3e33d25).
# Taie shift_hours din kronos.rs-ul OS-ului (neschimbat) si ruleaza main.rs pe gazda.
set -e
OS=${OS:-/home/claude/os}; T=$(mktemp -d); H=$(cd "$(dirname "$0")" && pwd)
mkdir -p $T/src && cp $H/Cargo.toml $T/ && cp $H/main.rs $T/src/main.rs
sed -n '/^fn shift_hours(/,/^}/p' $OS/user/src/bin/kronos.rs > $T/src/shift.rs
test -s $T/src/shift.rs
(cd $T && cargo run -q)
