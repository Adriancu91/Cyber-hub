#!/bin/sh
# Proba RO78-1 (e25-revizie-os, trecerea 78). OS = clona depozitului OS la e87269aa (doar citire).
# Ia add_missing al lui P6-719 din OS (azi, apoi cu RO78-1.diff aplicat) si il ruleaza pe verdictul bibliotecii.
set -e
OS=${OS:-/home/claude/os}; T=$(mktemp -d); H=$(cd "$(dirname "$0")" && pwd)
mkdir -p $T/src && sed "s#/home/claude/os#$OS#g" $H/Cargo.toml > $T/Cargo.toml && sed "s#/home/claude/os#$OS#g" $H/main.rs > $T/src/main.rs
extrage() { sed -n '/^pub const RECIPE_FIELDS/,/^\/\/\/ The report.s lines/p' "$1" | sed '$d' | sed 's/^fn add_missing(r: &mut Raport/fn add_missing(r: \&mut pachet_kronos::noapte::Raport/'; }
F=$OS/kernel/src/shell/antrenare_verifica_pachet.rs
echo "### azi (e87269aa)"; extrage $F > $T/src/p719.rs; (cd $T && cargo run -q)
cp $F $T/f.rs && (cd $T && patch -s -p4 f.rs < $H/RO78-1.diff) 
echo "### cu RO78-1.diff"; extrage $T/f.rs > $T/src/p719.rs; (cd $T && cargo run -q)
