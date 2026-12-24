#!/bin/sh
# Comparația cu martorul Python, fir cu fir: același text curățat, aceleași motive, aceleași numărători.
# Cere un fișier `pagini.json` (titlu → text, făcut de retete/discutii-en/martor/refdesk_aduce_titluri.py sau
# refdesk_alege_paritate.py), în afara hub-ului. Rulare: tests/compara.sh <pagini.json>
set -e
cd "$(dirname "$0")/.."
M=../../retete/discutii-en/martor
cargo build -q --release
o=$(mktemp -d)
python3 -I "$M/toate_martor.py" "$1" "$o/py.jsonl"
./target/release/curata_refdesk --martor "$1" --toate "$o/rs.jsonl"
python3 -I -c "
import json,sys
a=[json.loads(l) for l in open('$o/py.jsonl')]; b=[json.loads(l) for l in open('$o/rs.jsonl')]
d=sum(1 for x,y in zip(a,b) if x!=y)+abs(len(a)-len(b))
print('fire:',len(a),'| la fel:',len(a)-d,'| diferite:',d); sys.exit(1 if d else 0)"
rm -rf "$o"
