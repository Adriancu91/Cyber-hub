#!/usr/bin/env bash
# `desface` cut at every change on the disk, then run again, on the host, from the hub alone: ruleaza.sh <hub clone> <new empty folder> [another desface.rs]
# The program and its crate come out of desfacere/legare.diff; the disk is the stand-in of reparatii/R15-1, SHA-256 that of note-ec1's proof.
set -euo pipefail
HUB=$(cd "$1" && pwd); mkdir -p "$2"; D=$(cd "$2" && pwd)
[ -z "$(ls -A "$D")" ] || { echo "$D nu e gol"; exit 2; }
L="$HUB/echipa-25/e25-integrator/legari"
mkdir "$D/t"; cd "$D/t"; git init -q .
git apply --whitespace=nowarn --include='user/desface_examene/*' --include='user/src/bin/desface.rs' --include='tests/disk/*' --include='tests/desface/*' "$L/desfacere/legare.diff"
cp -r "$L/desfacere/proba/test_taiere" "$D/banc"; cp -r "$L/reparatii/R15-1/proba/cyber_user" "$L/note-ec1/proba/test_reluare/cyber_crypto" "$D/banc/"
mv "$D/banc/Cargo.toml.in" "$D/banc/Cargo.toml"
sed '/^#!\[no_/d; s#^//!#//#' "${3:-user/src/bin/desface.rs}" > "$D/banc/src/desface.rs"
cd "$D/banc"; cargo build --release --quiet; ./target/release/test_taiere "$D/t"
