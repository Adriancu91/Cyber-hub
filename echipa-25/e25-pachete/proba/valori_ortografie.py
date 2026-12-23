"""Datele de aur pentru filtrul de ortografie (`pachet_kronos::ortografie`, C2 a treia bucată), scrise de e25-pachete.
Importă unealta Kronos `unelte/ortografie_ro.py` NESCHIMBATĂ. Scrie întâi, în `pachet_kronos/tests/aur/wiki/`, intrările
scrise de noi: `sursa_ortografie.txt` (un text de probă: „și” / „si”, „mănâncă” / „mananca”, cratime, nume proprii),
`exceptii.txt`, `lista_rara.txt` (rânduri fără număr, separatori Unicode); apoi `rezultate3.txt`:
  „l <bucata> <minim> <cuvinte> <sha256 al fișierului listei> <câte fără diacritice greșit> <sha256 al lor, pe rânduri>”
      pentru construieste([antrenare.txt din hub, sursa_ortografie.txt], minim, bucata);
  „x <json>”: citeste_exceptii(exceptii.txt), sortate; „k <json>”: citeste_lista(lista_rara.txt): numărătorile și cele greșite;
  „n <json>” = necunoscute(...) cu lista (64 Mi, 3) citită înapoi cu citeste_lista și cu excepțiile, pe fiecare
      propoziție din `valori_wiki.py` (P), pe primele 600 de caractere ale fiecărui articol (A + B + C + D) și pe
      fiecare rând din sursa_ortografie.txt.
    python3.12 -I valori_ortografie.py <depozitul Kronos> <dosarul crate-ului>
"""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
from pathlib import Path

kronos, crate = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(kronos))
from unelte import conversatie_wikipedia as cw  # noqa: E402
from unelte import ortografie_ro as o  # noqa: E402

aur = crate / "tests/aur/wiki"
SURSA = ("Ana și Ion merg acasă. " * 40 + "Ana si Ion merg. " * 2 + "Pisica mănâncă pește. " * 25 + "Pisica mananca. "
         + "Câinele mănâncă oase. Câinele mananca oase. Câinele mananca. " + "Țara și-a ales într-o zi un drum nou: "
         + "Maria a plecat la Paris. " * 3 + "Ştefan cel Mare (cu sedilă) şi Ștefan. " + "ÎNTREBARE: Ce faci?\n\n"
         + "Răspuns… bine! Ce mai faci? Ñandú și Çağlar și Ébène. tara tara țara țară " * 2 + "\n")
(aur / "sursa_ortografie.txt").write_text(SURSA, encoding="utf-8", newline="\n")
(aur / "exceptii.txt").write_text("# termeni tehnici\nAPI\n  Python  \n\n#comentariu\nmananca\n", encoding="utf-8", newline="\n")
(aur / "lista_rara.txt").write_text("ana\t3\r\nsi\t1\nși\t20\u2028fara\nfără\t5\x1cmar\t2\x85măr\t40\n\n", encoding="utf-8",
                                    newline="")
surse = [crate / "tests/aur/curatare/wikipedia_ro/antrenare.txt", aur / "sursa_ortografie.txt"]
linii = []
cunoscute = None
for bucata, minim in ((64 * 2**20, 3), (997, 1), (50, 2)):
    n = o.construieste(surse, minim, bucata)
    text = "".join(f"{c}\t{v}\n" for c, v in sorted(n.items()))
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "cuvinte_ro.txt"
        p.write_text(text, encoding="utf-8", newline="\n")
        k = o.citeste_lista(p)
    g = "".join(c + "\n" for c in sorted(k.fara_diacritice_gresit))
    linii.append(f"l {bucata} {minim} {len(n)} {hashlib.sha256(text.encode()).hexdigest()} {len(k.fara_diacritice_gresit)} "
                 f"{hashlib.sha256(g.encode()).hexdigest()}")
    if cunoscute is None:
        cunoscute = k
exceptii = o.citeste_exceptii(aur / "exceptii.txt")
linii.append("x " + json.dumps(sorted(exceptii), ensure_ascii=False))
k = o.citeste_lista(aur / "lista_rara.txt")
linii.append("k " + json.dumps([sorted(k.numarate.items()), sorted(k.fara_diacritice_gresit)], ensure_ascii=False))
# aceleași intrări ca valori_wiki.py
arts = list(cw.articole(crate / "tests/aur/curatare/wikipedia_ro/antrenare.txt"))
sintetice = json.loads((aur / "sintetice.json").read_text(encoding="utf-8"))
B, C, P = [], [], []
for a in arts:
    pars = [q for q in a.strip().split("\n") if q.strip()]
    for j in range(1, min(len(pars), 16)):
        B.append("\n" + pars[j] + "\n" + "\n".join(pars[:j] + pars[j + 1:]) + "\n")
    for q in pars[:16]:
        for s in cw._PROPOZITII.split(q.strip()):
            if s:
                P.append(s)
                C.append("\n" + s + "\n" + pars[0] + "\n")
for a in sintetice:
    P.append(a.strip().split("\n", 1)[0])
texte = P + [a[:600] for a in arts + B + C + sintetice] + SURSA.split("\n")
gasite = 0
for t in texte:
    r = o.necunoscute(t, cunoscute, exceptii)
    gasite += bool(r)
    linii.append("n " + json.dumps(r, ensure_ascii=False))
text = "\n".join(linii) + "\n"
(aur / "rezultate3.txt").write_text(text, encoding="utf-8", newline="\n")
print(f"{len(texte)} texte, {gasite} cu cuvinte necunoscute; rezultate3.txt {len(text.encode())} octeți, "
      f"SHA-256 {hashlib.sha256(text.encode()).hexdigest()}")
print("\n".join(l for l in linii if l[0] in "lxk"))
