#!/bin/sh
# Copies the crate `pachet_kronos` of e25-pachete from a clone of the hub into the OS repository, as `pachet_kronos/`
# (only `Cargo.toml` and `src/` without `src/bin/`: the tests and their data stay in the hub), and checks its sum.
# The version is the tested one: the commit of the hub in SUMA.txt, not today's files (e25-pachete goes on working on it).
#   sh aduce.sh <clone of the hub> <clone of cyber-universe>
set -eu
hub=$1; os=$2
crate=echipa-25/e25-pachete/pachet_kronos
want=$(sed -n 's/^suma: //p' "$(dirname "$0")/SUMA.txt")
commit=$(sed -n 's/^commit: //p' "$(dirname "$0")/SUMA.txt")
git -C "$hub" cat-file -e "$commit^{commit}" 2>/dev/null || git -C "$hub" fetch -q --depth 1 origin "$commit"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git -C "$hub" archive "$commit" "$crate/Cargo.toml" "$crate/src" | tar xf - -C "$tmp"
rm -rf "$tmp/$crate/src/bin"
got=$(cd "$tmp/$crate" && { echo Cargo.toml; find src -type f -print; } | LC_ALL=C sort | xargs sha256sum | sha256sum | cut -d' ' -f1)
[ "$got" = "$want" ] || { echo "aduce.sh: pachet_kronos are alta suma ($got, astept $want): opresc"; exit 1; }
mkdir -p "$os/pachet_kronos"
cp -r "$tmp/$crate/." "$os/pachet_kronos/"
echo "aduce.sh: pachet_kronos copiat din commit-ul $commit al hub-ului ($got)"
