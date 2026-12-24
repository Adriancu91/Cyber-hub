#!/bin/sh
# Aduce cele 5 fluxuri din rowiki-20261201-pages-articles-multistream.xml.bz2 (dumps.wikimedia.org) folosite la proba
# lui `discutii` (DISCUTII.md §4), pe intervale de octeți, și le verifică suma. Nu intră în hub (au nume de utilizatori).
# Folosire: sh aduce_discutii.sh <dosar gol>; apoi DISCUTII_FLUXURI=<dosar> cargo test --release --test discutii -- --ignored
set -e
D="$1"; mkdir -p "$D"; cd "$D"
U=https://dumps.wikimedia.org/rowiki/20261201/rowiki-20261201-pages-articles-multistream.xml.bz2
while read a b sha; do
  curl -s -r "$a-$b" -o "s_$a.bz2" "$U"
  echo "$sha  s_$a.bz2" | sha256sum -c -
done <<'L'
169946595 170013740 3db46718cea87180facfe3cd47433f6da8c94b49f9dbcc7dc8d468d933779f28
425592567 425693808 a17c734ce467cdeffc044a82f1ffe874c465cc6028787eaa2ef295b0b3c220ff
678939664 679050345 a34e2883f25f7a08f28cb51b57d72c204db9faa3f3caad3278c8203e76a856ec
704313259 704499881 ea49d8fb6302aa425f4a5b2eb8b40d594b23b3e47606a9078ba645c2408fbbe9
728824257 728923821 d124d1f3dfe73cbd80b321ef7970d068e2a82ec143a4fbbae5b1043b6c7dad32
L
