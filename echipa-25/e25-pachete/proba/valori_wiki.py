"""Datele de aur pentru filtrul articolelor Wikipedia (`pachet_kronos::wiki`, veriga C2, prima bucată), scrise de
e25-pachete. Importă unealta Kronos `unelte/conversatie_wikipedia.py` NESCHIMBATĂ și scrie ce dau funcțiile ei.

Intrările (aceeași construcție o refac testele Rust, `tests/wiki.rs`):
  A = articole(antrenare.txt)  — articolele Wikipedia curățate din hub (CC BY-SA 3.0 + GFDL);
  B = pentru fiecare articol, fiecare paragraf j (1 ≤ j < 16) pus primul: "\\n" + par[j] + "\\n" + restul + "\\n";
  C = fiecare propoziție (din primele 16 paragrafe) ca articol: "\\n" + propoziție + "\\n" + par[0] + "\\n";
  D = articolele scrise de noi (`sintetice.json`, pentru ramurile rare).
Rândurile din `rezultate.txt`:
  „i <json>” pentru fiecare intrare: [pereche_din(a), pereche_din(a, 30, 20), pereche_din(a, 100, 50),
      c(curata_inceputul(a)), c(curata_inceputul(a, 20))], unde c(t) = [len(t), sha256(t)[:16]] sau null;
  „p <json>” pentru fiecare propoziție (A, B, C și primul paragraf din D): [are_lista, numeral_fara_de,
      propozitie_rupta, greseala_de_tipar cu (200, 1000), (2, 50), (1, 10**9)];
      numărătorile = Counter(findall(r"\\b[a-zăâîșț]+\\b", a.lower())) pe toate intrările A și D;
  „o <json>” pentru minim 1, 2, 3: [minim, schimbate, [[tip, intrebare], …]] după oamenii_dupa_prenume pe perechile
      implicite (pereche_din(a)) ale tuturor intrărilor, în ordine.

    python3.12 -I valori_wiki.py <depozitul Kronos> <dosarul crate-ului>
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

kronos, crate = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(kronos))
from unelte import conversatie_wikipedia as cw  # noqa: E402

aur = crate / "tests/aur/wiki"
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
intrari = arts + B + C + sintetice
numarate = Counter()
for a in arts + sintetice:
    numarate.update(re.findall(r"\b[a-zăâîșț]+\b", a.lower()))


def c(t):
    return None if t is None else [len(t), hashlib.sha256(t.encode()).hexdigest()[:16]]


linii, candidati = [], []
for a in intrari:
    p = cw.pereche_din(a)
    if p is not None:
        candidati.append(p)
    linii.append("i " + json.dumps([p, cw.pereche_din(a, 30, 20), cw.pereche_din(a, 100, 50), c(cw.curata_inceputul(a)),
                                    c(cw.curata_inceputul(a, 20))], ensure_ascii=False))
for s in P:
    linii.append("p " + json.dumps([cw.are_lista(s), cw.numeral_fara_de(s), cw.propozitie_rupta(s),
                                    cw.greseala_de_tipar(s, numarate), cw.greseala_de_tipar(s, numarate, 2, 50),
                                    cw.greseala_de_tipar(s, numarate, 1, 10**9)], ensure_ascii=False))
for minim in (1, 2, 3):
    cc = copy.deepcopy(candidati)
    n = cw.oamenii_dupa_prenume(cc, minim)
    linii.append("o " + json.dumps([minim, n, [[p["tip"], p["intrebare"]] for p in cc]], ensure_ascii=False))
text = "\n".join(linii) + "\n"
(aur / "rezultate.txt").write_text(text, encoding="utf-8", newline="\n")
tipuri = Counter(p["tip"] for p in candidati)
print(f"{len(intrari)} intrări (A {len(arts)}, B {len(B)}, C {len(C)}, D {len(sintetice)}), {len(P)} propoziții; "
      f"perechi: {len(candidati)} {dict(tipuri)}; rezultate.txt {len(text.encode())} octeți, "
      f"SHA-256 {hashlib.sha256(text.encode()).hexdigest()}")
print("schimbate de oamenii_dupa_prenume:", [json.loads(l[2:])[1] for l in linii if l.startswith("o ")])
print("perechi din A:", sum(1 for a in arts if cw.pereche_din(a)), "din D:", sum(1 for a in sintetice if cw.pereche_din(a)))
