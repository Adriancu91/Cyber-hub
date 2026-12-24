#!/usr/bin/env bash
# R15-1 / R16-2 on the host, without the OS repository: takes the three programs, their crates and their cases out of the
# bindings' legare.diff files ("nou": the repair is in them), takes ../reparatie.diff back out of a copy ("vechi") and runs both
# over a disk kept in memory (cyber_user/ here is a stand-in, not the OS's library).   bash ruleaza.sh <hub clone> <new empty folder> [repede]
set -euo pipefail
HUB=$(cd "$1" && pwd); mkdir -p "$2"; D=$(cd "$2" && pwd)
[ -z "$(ls -A "$D")" ] || { echo "$D nu e gol"; exit 2; }
L="$HUB/echipa-25/e25-integrator/legari"; P="$L/reparatii/R15-1"
mkdir "$D/t"; cd "$D/t"; git init -q .
for l in note-r4 note-examene construieste-r4; do
    git apply --whitespace=nowarn --exclude=tests/scenarios.txt --exclude=user/Cargo.toml --exclude=user/src/programe.rs \
        --exclude='kernel/*' --exclude='tools/*' --include='user/*' --include='tests/*' "$L/$l/legare.diff"
done
cp -r "$P/proba" "$D/banc"; mv "$D/banc/Cargo.toml.in" "$D/banc/Cargo.toml"
pune() {   # the program as a module of the bench: without its two crate-level attributes
    mkdir -p "$D/banc/src/$1"
    for f in construieste-r4 note-examene note-r4; do sed '/^#!\[no_/d; s#^//!#//#' "user/src/bin/$f.rs" > "$D/banc/src/$1/${f//-/_}.rs"; done
}
pune nou
git apply -R --check "$P/reparatie.diff"; git apply -R "$P/reparatie.diff"
pune vechi
cd "$D/banc"; cargo build --release --quiet; ./target/release/banc_r15 "$D/t" ${3:+repede}
