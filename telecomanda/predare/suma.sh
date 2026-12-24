#!/bin/sh
# The SHA-256 of a handed-over folder: of the list "sum  path" of its files in Git, in byte order.
#   sh telecomanda/predare/suma.sh codec
cd "$(dirname "$0")/.." && git ls-files -- "$1" | LC_ALL=C sort | xargs sha256sum | sha256sum | cut -d' ' -f1
