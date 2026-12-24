#!/bin/sh
# Vectorii de probă pentru `pachet_kronos::bz2` (runda a zecea), făcuți cu programul obișnuit `bzip2` (1.0.8) al
# sistemului, din octeți scriși aici (nimic luat din altă parte). Scrie în <dosar>: x_<nume>.bz2 și vectori.txt
# (nume, mărimea dezarhivată, SHA-256 al ieșirii lui `bzcat`).   sh vectori_bz2.sh <dosar>
set -e
d=$1; t=$(mktemp -d)
printf '' > $t/gol
printf 'a' > $t/unu
for n in 4 5 255 256 259 1000; do python3 -c "import sys;sys.stdout.buffer.write(b'x'*$n)" > $t/la_fel_$n; done
python3 -c "import sys;sys.stdout.buffer.write(bytes(range(256))*3)" > $t/toti_octetii
python3 -c "
import sys,random
r=random.Random(2512)
sys.stdout.buffer.write(bytes(r.randrange(256) for _ in range(120000)))" > $t/aleator
python3 -c "
import sys
sys.stdout.buffer.write(''.join(f'Rândul {i}: un text scris pentru probă, cu ă î â ș ț și numere {i*i}.\n' for i in range(4000)).encode())" > $t/text
python3 -c "
import sys,random
r=random.Random(7)
sys.stdout.buffer.write(b''.join(bytes([r.choice(b'ab')])*r.randrange(1,600) for _ in range(3000)))" > $t/siruri
for f in gol unu la_fel_4 la_fel_5 la_fel_255 la_fel_256 la_fel_259 la_fel_1000 toti_octetii siruri; do bzip2 -9 -c $t/$f > $d/x_$f.bz2; done
bzip2 -1 -c $t/aleator > $d/x_aleator_1.bz2
bzip2 -1 -c $t/text > $d/x_text_1.bz2
bzip2 -9 -c $t/text > $d/x_text_9.bz2
cat $d/x_unu.bz2 $d/x_gol.bz2 $d/x_text_1.bz2 > $d/x_lipite.bz2
: > $d/vectori.txt
for f in $d/x_*.bz2; do n=$(basename $f .bz2); echo "$n $(bzcat $f | wc -c) $(bzcat $f | sha256sum | cut -d' ' -f1)" >> $d/vectori.txt; done
rm -r $t
