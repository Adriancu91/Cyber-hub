#!/bin/sh
# Proba trecerii 86 (e25-revizie-os). OS = clona depozitului OS (doar citire); azi = storage.rs la c4f908ad (= main 5cbcf766),
# reparat = acelasi fisier cu RO86-1.diff aplicat. Taie csw_verdict din amandoua si ruleaza main.rs pe gazda.
set -e
OS=${OS:-/home/claude/os}; T=$(mktemp -d); H=$(cd "$(dirname "$0")" && pwd)
mkdir -p $T/src $T/gen && cp $H/Cargo.toml $T/ && cp $H/main.rs $T/src/main.rs
git -C $OS show c4f908ad:kernel/src/drivers/usb/storage.rs > $T/azi-storage.rs
cp $T/azi-storage.rs $T/rep-storage.rs
(cd $T && mkdir -p kernel/src/drivers/usb && cp rep-storage.rs kernel/src/drivers/usb/storage.rs && git apply --include='kernel/src/drivers/usb/storage.rs' $H/RO86-1.diff && cp kernel/src/drivers/usb/storage.rs rep-storage.rs)
sed -n '/^pub fn csw_verdict(/,/^}/p' $T/azi-storage.rs > $T/gen/azi.rs
sed -n '/^pub fn csw_verdict(/,/^}/p' $T/rep-storage.rs > $T/gen/reparat.rs
test -s $T/gen/azi.rs && test -s $T/gen/reparat.rs
(cd $T && OUT_DIR_T86=$T/gen cargo run -q)
