#!/bin/sh
# Copies the crate `pachet_kronos` of e25-pachete from a clone of the hub into the OS repository, as `pachet_kronos/`
# (only `Cargo.toml` and `src/` without `src/bin/`: the tests and their data stay in the hub), and checks its sum.
#   sh aduce.sh <clone of the hub> <clone of cyber-universe>
set -eu
hub=$1; os=$2
from="$hub/echipa-25/e25-pachete/pachet_kronos"
want=$(sed -n 's/^suma: //p' "$(dirname "$0")/SUMA.txt")
got=$(cd "$from" && { echo Cargo.toml; find src -path src/bin -prune -o -type f -print; } | LC_ALL=C sort | xargs sha256sum | sha256sum | cut -d' ' -f1)
[ "$got" = "$want" ] || { echo "aduce.sh: pachet_kronos are alta suma ($got, astept $want): opresc"; exit 1; }
mkdir -p "$os/pachet_kronos"
(cd "$from" && { echo Cargo.toml; find src -path src/bin -prune -o -type f -print; } | tar cf - -T -) | (cd "$os/pachet_kronos" && tar xf -)
echo "aduce.sh: pachet_kronos copiat ($got)"
