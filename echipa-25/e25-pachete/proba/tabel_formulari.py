"""Scrie `../pachet_kronos/src/formulari_date.rs` (datele generatoarelor C3, runda a opta), scris de e25-pachete. Importă
`unelte/conversatie_chat.py` NESCHIMBAT și copiază din el, ca DATE, listele de la nivelul modulului: șabloanele de calcul
(S120, S124, S127), răspunsurile, semnele, prefixele, cotele și semințele. Nu citește examenele (nu le importă: nota
centrului 23:39). Logica (combinațiile, `_unice`, generatoarele) e scrisă de noi în `src/formulari.rs`; listele sociale
din `sociale_s124` sunt scrise acolo de mână și dovedite de proba de aur.
    python3.12 -I tabel_formulari.py <depozitul Kronos>
"""
from __future__ import annotations

import os
import sys
from unittest.mock import MagicMock

kronos = sys.argv[1]
sys.path.insert(0, kronos)
for _m in ("torch", "torch.nn", "torch.nn.functional", "torch.utils", "torch.utils.data"):
    sys.modules.setdefault(_m, MagicMock())
from unelte import conversatie_chat as cc  # noqa: E402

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


def lista(v) -> str:
    return "&[" + ", ".join(rs(x) for x in v) + "]"


def dic(nume: str, d: dict) -> str:
    return (f"pub(crate) static {nume}: [(&str, &[&str]); {len(d)}] = [\n"
            + "".join(f"    ({rs(k)}, {lista(v)}),\n" for k, v in d.items()) + "];")


OPS = ["adunare", "scadere", "inmultire", "impartire"]
assert list(cc.FORMULARI_CALCULE) == OPS and list(cc.SEMN) == OPS and list(cc.COTE_CALCULE5) == OPS
assert list(cc._EXPRESII_CALCUL) == OPS and list(cc._EXPRESII_CALCUL2) == OPS
assert list(cc._VERBALE_CALCUL) == OPS
assert cc.SAMANTA_FORMULARI4 == 1131 and cc.ORI_R2_6 == 3 and (cc.ORI_CHAT5, cc.ORI_CALCULE5) == (5, 4)
assert cc.BUCATA_S127 == 6 and cc.NU_SCRIE == "nu scrie in text"

d = ["//! Generat de `../../proba/tabel_formulari.py` din `unelte/conversatie_chat.py` (date: șabloane, cote, semințe).",
     "//! Nu se scrie de mână.", ""]
d.append(dic("FORMULARI_CALCULE", cc.FORMULARI_CALCULE))
d.append(f"pub(crate) static RASPUNS_CALCULE: &[&str] = {lista(cc.RASPUNS_CALCULE)};")
d.append(f"pub(crate) static SEMN: [(&str, &str); 4] = [" + ", ".join(f"({rs(k)}, {rs(v)})" for k, v in cc.SEMN.items())
         + "];")
d.append(f"pub(crate) static CADRE_CALCUL: &[&str] = {lista(cc._CADRE_CALCUL)};")
d.append(f"pub(crate) static CADRE_CALCUL2: &[&str] = {lista(cc._CADRE_CALCUL2)};")
d.append(dic("EXPRESII_CALCUL", cc._EXPRESII_CALCUL))
d.append(dic("EXPRESII_CALCUL2", cc._EXPRESII_CALCUL2))
d.append(dic("VERBALE_CALCUL", cc._VERBALE_CALCUL))
d.append(dic("VERBALE_CALCUL2", cc._VERBALE_CALCUL2))
d.append(f"pub(crate) static PREFIXE_VERBALE2: &[&str] = {lista(cc._PREFIXE_VERBALE2)};")
d.append(f"pub(crate) static NUME_PROPRII: &[&str] = {lista(cc._NUME_PROPRII)};")
d.append("pub const COTE_CALCULE5: [(&str, usize); 4] = ["
         + ", ".join(f"({rs(k)}, {v})" for k, v in cc.COTE_CALCULE5.items()) + "];")
d.append(f"pub const SAMANTA_FORMULARI4: i128 = {cc.SAMANTA_FORMULARI4};")
d.append(f"pub const ORI_R2_6: usize = {cc.ORI_R2_6};")
d.append(f"pub const ORI_CHAT5: usize = {cc.ORI_CHAT5};")
d.append(f"pub const ORI_CALCULE5: usize = {cc.ORI_CALCULE5};")
d.append(f"pub const BUCATA_S127: usize = {cc.BUCATA_S127};")
with open(os.path.join(SRC, "formulari_date.rs"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(d) + "\n")
print("formulari_date.rs:", len(d), "rânduri")
