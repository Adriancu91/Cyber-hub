"""Scrie `../pachet_kronos/src/fapte_date.rs` (datele faptelor C2) și `../pachet_kronos/src/unicode_fapte.rs` (tabelele
Unicode de care au nevoie), scrise de e25-pachete. Importă uneltele Kronos NESCHIMBATE și copiază din ele, ca DATE,
tiparele (`.pattern`, `.flags`), listele de cuvinte și șabloanele (formulările, răspunsurile, conversația socială).
Nu e cod tradus: logica e scrisă de noi în `src/fapte.rs`.
Tabelele Unicode (Python 3.12.3, Unicode 15.0.0):
  FARA  = pentru fiecare caracter c (în afară de silabele Hangul, făcute după algoritmul public din standardul
          Unicode): ce lasă `fara_diacritice(c)` (NFKD, fără semnele cu combining() ≠ 0), dacă nu e chiar c;
  MIC   = intervalele cu `chr(c).islower()`;  MT = intervalele cu `chr(c).istitle()` (= mare sau „titlu”);
  MARE  = caracterele cu `chr(c).upper() != chr(c)` și ce dau.
    python3.12 -I tabel_fapte.py <depozitul Kronos>
"""
from __future__ import annotations

import os
import re
import sys
import unicodedata

kronos = sys.argv[1]
sys.path.insert(0, kronos)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tabel_unicode_util import intervale, tabel  # noqa: E402
from unelte import conversatie_chat as cc  # noqa: E402
from unelte import conversatie_text as ctx  # noqa: E402
from unelte import conversatie_tipuri as ct  # noqa: E402
from unelte import conversatie_wikipedia as cw  # noqa: E402
from unelte import romana_raspunsuri as rr  # noqa: E402

AICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(AICI, "../pachet_kronos/src")


def rs(s: str) -> str:
    out = []
    for ch in s:
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ord(ch) < 0x20 or 0x7f <= ord(ch) < 0xa0:
            out.append(f"\\u{{{ord(ch):x}}}")
        else:
            out.append(ch)
    return '"' + "".join(out) + '"'


def lista(nume: str, v) -> str:
    return f"pub(crate) static {nume}: [&str; {len(v)}] = [" + ", ".join(rs(x) for x in v) + "];"


TIPARE = [
    ("PARANTEZA", ctx._PARANTEZA), ("JUDET", ctx._JUDET), ("COMUNA", ctx._COMUNA), ("LOCUITORI", ctx._LOCUITORI),
    ("DISTANTA", ctx._DISTANTA), ("REGIUNE", ctx._REGIUNE), ("CAPITALA", ctx._CAPITALA), ("SUPRAFATA", ctx._SUPRAFATA),
    ("NASCUT", ctx._NASCUT), ("MURIT", ctx._MURIT), ("OPERA", ctx._OPERA),
    ("F_REGIZAT", ctx._FACUT_DE["regizat"][0]), ("F_SCRIS", ctx._FACUT_DE["scris"][0]),
    ("F_FONDAT", ctx._FACUT_DE["fondat"][0]), ("F_DEZVOLTAT", ctx._FACUT_DE["dezvoltat"][0]),
    ("TARA", ct._TARA), ("TOATE_TARILE", ct._TOATE_TARILE), ("E_LOC", ct._E_LOC), ("SEDIU", ct._SEDIU),
    ("IN_ORAS", ct._IN_ORAS), ("MEDALIE", ct._MEDALIE), ("PREMIU", ct._PREMIU), ("ACTORI", ct._ACTORI),
    ("PROF_FRAZA", ct._PROF_FRAZA), ("POST", ct._POST), ("E_PICTURA", ct._E_PICTURA), ("PICTOR", ct._PICTOR),
    ("PRODUS", ct._PRODUS), ("FUNCTIE", ct._FUNCTIE), ("E_EMISIUNE", ct._E_EMISIUNE), ("CANAL", ct._CANAL),
    ("E_COMPETITIE", ct._E_COMPETITIE), ("CASTIGAT_DE", ct._CASTIGAT_DE), ("CASTIGATOR", ct._CASTIGATOR),
    ("CASATORIT", ct._CASATORIT), ("SOTIA_LUI", ct._SOTIA_LUI), ("ALT_SUBIECT", ct._ALT_SUBIECT),
    ("PROPOZITII", cw._PROPOZITII), ("COPULA", rr._COPULA),
    # runda a treisprezecea: tipul „personaj” (`extrage`, rândurile 306–313); la sfârșit, ca celelalte să rămână pe loc
    ("ROL_FILM", ct._ROL_FILM), ("ROL_CUNOSCUT", ct._ROL_CUNOSCUT),
    ("MIC_TITLU_SFARSIT", re.compile(rf"(?: {ct._MIC_TITLU})+$")),
]
# fapte_din folosește doar cele patru de mai sus din _FACUT_DE, în ordinea dicționarului
assert list(ctx._FACUT_DE) == ["regizat", "scris", "fondat", "dezvoltat"]
assert [k for k in ct.GENERATOR] == ["tara", "oras", "premiu", "actori", "profesie", "post", "pictor", "producator",
                                     "functie", "canal", "personaj", "castigator", "sot"]

d = ["//! Generat de `../../proba/tabel_fapte.py` din uneltele Kronos (date: tipare, liste, șabloane). Nu se scrie de mână.",
     "", "pub(crate) static TIPARE: [(&str, &str, u32); %d] = [" % len(TIPARE)]
for n, r in TIPARE:
    d.append(f"    ({rs(n)}, {rs(r.pattern)}, {r.flags & ~32}),")  # 32 = re.UNICODE (implicit)
d.append("];")
d.append(f"pub(crate) static NUME_TIPURI: &str = {rs(ct._NUME)};")
d.append(lista("DESPRE", list(ct._DESPRE)))
d.append(lista("LUNI", sorted(ct._LUNI)))
d.append(lista("PROFESII", sorted(cw.PROFESII)))
d.append(lista("ADJECTIVE_INAINTE", sorted(cw.ADJECTIVE_INAINTE)))
# CATEGORIE, FORMULARI, RASPUNS (conversatie_chat), GENERATOR (conversatie_tipuri), conversația socială
d.append("pub(crate) static CATEGORIE: [(&str, &str); %d] = [" % len(cc.CATEGORIE)
         + ", ".join(f"({rs(k)}, {rs(v)})" for k, v in cc.CATEGORIE.items()) + "];")
d.append("pub(crate) static FORMULARI: [(&str, &[&str]); %d] = [" % len(cc.FORMULARI))
for k, v in cc.FORMULARI.items():
    d.append(f"    ({rs(k)}, &[{', '.join(rs(x) for x in v)}]),")
d.append("];")
d.append("pub(crate) static RASPUNS: [(&str, &str); %d] = [" % len(cc.RASPUNS)
         + ", ".join(f"({rs(k)}, {rs(v)})" for k, v in cc.RASPUNS.items()) + "];")
gen = [(t, f, v) for t, fel in ct.GENERATOR.items() for f, v in fel.items()]
d.append("pub(crate) static GENERATOR: [(&str, &str, &[&str]); %d] = [" % len(gen))
for t, f, v in gen:
    d.append(f"    ({rs(t)}, {rs(f)}, &[{', '.join(rs(x) for x in v)}]),")
d.append("];")
for nume, dic in (("SOCIAL_INTREBARI", cc.SOCIAL_INTREBARI), ("SOCIAL_RASPUNSURI", cc.SOCIAL_RASPUNSURI)):
    d.append(f"pub(crate) static {nume}: [(&str, &[&str]); {len(dic)}] = [")
    for k, v in dic.items():
        d.append(f"    ({rs(k)}, &[{', '.join(rs(x) for x in v)}]),")
    d.append("];")
d.append(f"pub const PLAFON_PE_TIP: usize = {cc.PLAFON_PE_TIP};")
d.append(f"pub const SAMANTA_GENERATOR: i128 = {cc.SAMANTA_GENERATOR};")
d.append(f"pub const SAMANTA_DEOPARTE: i128 = {cc.SAMANTA_DEOPARTE};")
d.append(f"pub const FRACTIE_DEOPARTE: f64 = {cc.FRACTIE_DEOPARTE!r};")
open(os.path.join(SRC, "fapte_date.rs"), "w", encoding="utf-8", newline="\n").write("\n".join(d) + "\n")

# --- Unicode ---------------------------------------------------------------------------------------------------------
def fara(c: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFKD", c) if not unicodedata.combining(ch))


mapa, mare = [], []
for c in range(0x110000):
    if 0xD800 <= c <= 0xDFFF or 0xAC00 <= c <= 0xD7A3:
        continue
    f = fara(chr(c))
    if f != chr(c):
        mapa.append((c, f))
    u = chr(c).upper()
    if u != chr(c):
        mare.append((c, u))
# silabele Hangul: NFKD = descompunerea algoritmică, iar Jamo au combining() = 0 (verificat)
for c in range(0xAC00, 0xD7A4):
    s = c - 0xAC00
    l, v, t = 0x1100 + s // 588, 0x1161 + (s % 588) // 28, 0x11A7 + s % 28
    asteptat = chr(l) + chr(v) + (chr(t) if t != 0x11A7 else "")
    assert fara(chr(c)) == asteptat, hex(c)


def perechi(nume, m):
    linii = [f"pub(crate) static {nume}: [(u32, &str); {len(m)}] = ["]
    rand = []
    for c, r in m:
        rand.append(f"(0x{c:x}, {rs(r)}),")
        if len(rand) == 6:
            linii.append("    " + " ".join(rand))
            rand = []
    if rand:
        linii.append("    " + " ".join(rand))
    linii.append("];")
    return "\n".join(linii)


cap = (f"//! Generat de `../../proba/tabel_fapte.py` cu Python {sys.version.split()[0]}, Unicode "
       f"{unicodedata.unidata_version}. Nu se scrie de mână.\n\n")
corp = "\n\n".join([perechi("FARA", mapa), tabel("MIC", intervale(lambda ch: ch.islower())),
                    tabel("MT", intervale(lambda ch: ch.istitle())), perechi("MARE", mare)])
open(os.path.join(SRC, "unicode_fapte.rs"), "w", encoding="utf-8", newline="\n").write(cap + corp + "\n")
print(len(TIPARE), len(mapa), len(mare))
