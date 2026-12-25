# e25-sim-d, SIM-RSF-0 (informativ): câte rădăcini și câte forme din dicționarul D1 folosește felia de Wikipedia
# (ce mărime de vocabular ar cere „o poziție pe cuvânt”). Doar D1 (rădăcinile lui au același fel de nume). Scris de noi.
#   python3 numara_radacini.py /home/claude/rsf/date > numara_radacini-rezultat.txt
import os, sys
from collections import Counter
AICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AICI)
import dictionar, numara_rsf0 as N  # noqa: E401,E402
D1 = dictionar.d1_forme(sys.argv[1])
lex = N.Lexicon(D1)
texte, _, _ = N.felii()
for nume, text in texte.items():
    rad, frm, n = Counter(), Counter(), 0
    for m in N.CUV.finditer(text):
        n += 1
        a = lex.analizeaza(m.group(0))
        if a is None:
            continue
        for f, _ in a[0]:
            rad[D1[f]] += 1; frm[f] += 1
    tot = sum(rad.values())
    def acop(c, k):
        return 100 * sum(v for _, v in c.most_common(k)) / tot
    print(f"{nume}: cuvinte {n}, cu analiză în D1 {tot}; rădăcini folosite {len(rad)}, forme folosite {len(frm)}; "
          f"cele mai dese 16.384 rădăcini acoperă {acop(rad, 16384):.2f} %, 32.768 → {acop(rad, 32768):.2f} % "
          f"(din cuvintele cu analiză); 16.384 forme → {acop(frm, 16384):.2f} %")
