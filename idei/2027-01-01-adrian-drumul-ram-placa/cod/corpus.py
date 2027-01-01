# Textul probei mici: sursele .py ale bibliotecii Python de pe masina de lucru (engleza + cod), lipite pana la ~12 MB.
# Doar material de proba pentru comparatia intre feluri de a tine starea; nu e text de antrenare pentru Kronos.
import os, glob, sys
dosar = sys.argv[1]
radacina = os.path.dirname(os.__file__)
buf = bytearray()
for f in sorted(glob.glob(radacina + '/**/*.py', recursive=True)):
    try: b = open(f, 'rb').read()
    except Exception: continue
    if b'\x00' in b: continue
    buf += b
    if len(buf) > 12_000_000: break
os.makedirs(dosar, exist_ok=True)
open(os.path.join(dosar, 'corpus.bin'), 'wb').write(bytes(buf))
print(len(buf), 'octeti')
