"""Datele de aur pentru a doua bucată a lui C2 (`pachet_kronos::wiki::normalizat`, `bucati`, `Filtru::text_din`,
`are_straine`, `articol_bun`), scrise de e25-pachete. Importă uneltele Kronos NESCHIMBATE: `unelte/genereaza_conversatie.py`
(`normalizat`, `bucati`), `unelte/conversatie_text.py` (`text_din`, `_STRAINE`), `unelte/conversatie_chat.py`
(`cheie_subiect`) și `unelte/conversatie_wikipedia.py`.
Ies, în `pachet_kronos/tests/aur/wiki/`, `rezultate2.txt`:
  „u <sha256>”: suma rândurilor „<c în hex>\\t<normalizat(chr(c))>\\n” pentru fiecare punct de cod (fără U+D800–U+DFFF);
  „r <json>” pentru fiecare șir rar (scrise și în `rare.json`): [normalizat(s), sorted(bucati(s, 3))];
  „a <json>” pentru fiecare articol (aceleași 4.081 ca în `valori_wiki.py`): [h(normalizat(a)), len(bucati(a)),
      h(bucăți 8, sortate, pe rânduri), len(bucati(a, 3)), h(bucăți 3), c(text_din(a)), bool(_STRAINE.search(a)),
      filtrul], unde h = sha256[:16], c(t) = [len(t), h(t)], filtrul = motivul sau [x, tip, verb, prima, definitie,
      c(text), cheie_subiect(x)] (ca în `conversatie_chat.candidati`, fără bucățile interzise / folosite și ortografie).
    python3.12 -I valori_wiki2.py <depozitul Kronos> <dosarul crate-ului>
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

kronos, crate = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(kronos))
from unelte import conversatie_wikipedia as cw  # noqa: E402
from unelte.conversatie_chat import cheie_subiect  # noqa: E402
from unelte.conversatie_text import _STRAINE, text_din  # noqa: E402
from unelte.genereaza_conversatie import bucati, normalizat  # noqa: E402

aur = crate / "tests/aur/wiki"
arts = list(cw.articole(crate / "tests/aur/curatare/wikipedia_ro/antrenare.txt"))
sintetice = json.loads((aur / "sintetice.json").read_text(encoding="utf-8"))
B, C = [], []
for a in arts:
    pars = [q for q in a.strip().split("\n") if q.strip()]
    for j in range(1, min(len(pars), 16)):
        B.append("\n" + pars[j] + "\n" + "\n".join(pars[:j] + pars[j + 1:]) + "\n")
    for q in pars[:16]:
        for s in cw._PROPOZITII.split(q.strip()):
            if s:
                C.append("\n" + s + "\n" + pars[0] + "\n")
intrari = arts + B + C + sintetice
# șiruri rare scrise de noi: semne combinante pe mai multe caractere, litere care la lower() dau două, ligaturi,
# cifre și litere încercuite / matematice, Hangul, spații ciudate, sedile, alte alfabete
RARE = ["", " ", "a\u0301\u0326b", "A\u0301B\u0326 C", "İstanbul", "ΣΑΣ Ωmega", "ﬁﬂ ﬀ ŉ", "x² y³ ½ ⅷ Ⅷ", "①②③ ⓐⓑ",
        "𝐀𝐁𝐂 𝟏𝟐𝟑", "한국어 가나다", "a\tb\nc\x1cd\u00a0e\u2003f", "ş ţ Ş Ţ ș ț Ș Ț ă â î", "Москва Київ",
        "ÆØÅ æøå ß ẞ", "Ǆ ǅ ǆ", "℃ ℉ № ™ ㎞", "١٢٣ ٤٥", "foo_bar-baz.qux", "Ion Creangă (1837 – 1889) a fost un scriitor.",
        "a" * 10, " ".join(["unu", "doi", "trei"] * 4), "\u0300\u0301 a \u0302", "ǰ ẖ ẗ ẘ"]
U = "".join(f"{c:x}\t{normalizat(chr(c))}\n" for c in range(0x110000) if not 0xD800 <= c <= 0xDFFF)


def h(t):
    return hashlib.sha256(t.encode()).hexdigest()[:16]


def c(t):
    return [len(t), h(t)]


(aur / "rare.json").write_text(json.dumps(RARE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
linii = ["u " + hashlib.sha256(U.encode()).hexdigest()]
for s in RARE:
    linii.append("r " + json.dumps([normalizat(s), sorted(bucati(s, 3))], ensure_ascii=False))
bune = 0
for a in intrari:
    b8, b3 = sorted(bucati(a)), sorted(bucati(a, 3))
    p = cw.pereche_din(a)
    if p is None:
        filtru = "început necurat"
    else:
        text = text_din(a)
        if not 150 <= len(text) <= 700 or not text.startswith(p["raspuns"].split()[0]) or _STRAINE.search(text):
            filtru = "textul prea scurt, prea lung sau rupt"
        else:
            filtru = [p["x"], p["tip"], p["verb"], p["raspuns"], p["intrebare"], c(text), cheie_subiect(p["x"])]
            bune += 1
    linii.append("a " + json.dumps([h(normalizat(a)), len(b8), h("\n".join(b8)), len(b3), h("\n".join(b3)), c(text_din(a)),
                                    bool(_STRAINE.search(a)), filtru], ensure_ascii=False))
text = "\n".join(linii) + "\n"
(aur / "rezultate2.txt").write_text(text, encoding="utf-8", newline="\n")
print(f"{len(intrari)} articole, {bune} trec filtrul; {len(RARE)} șiruri rare; rezultate2.txt {len(text.encode())} octeți, "
      f"SHA-256 {hashlib.sha256(text.encode()).hexdigest()}; straine: {sum(1 for a in intrari if _STRAINE.search(a))}")
