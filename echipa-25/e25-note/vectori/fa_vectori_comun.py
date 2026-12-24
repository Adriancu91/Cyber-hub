"""e25-note: vectorii pentru `note_r4::comun` — funcțiile din `examene/r4/program/comun.py` (importat neschimbat), pe
intrări făcute de program cu `random.Random(3232)`: texte cu semne combinate, Hangul, caractere excluse de la recompunere,
capete de rând și spații de tot felul (`normalizeaza`, NFC); adrese și nume de fișiere inventate din bucăți (`clasifica`,
`cheie_pereche`, `alta_proba_e_c`); rânduri JSON (`scrie_jsonl`). Nu sunt adrese reale de subiecte; date inventate.

    python3.12 -I vectori/fa_vectori_comun.py <dosarul examene/ din hub> vectori/r4_comun.json
"""
import importlib
import json
import random
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "r4" / "program"))
comun = importlib.import_module("comun")
R = random.Random(3232)

BAZA = list("aeiouAEIOUsStTcCnNzZyYwW") + ["ș", "ş", "Ţ", "é", "Ǻ", "Å", "Ω", "Å", "ﬁ", "ẞ", "ǅ", "क", "ड़", "क़", "ং", "ো"]
SEMNE = [chr(c) for c in range(0x300, 0x370)] + ["\u0323", "\u0327", "\u0328", "\u05b0", "\u05b8", "\u0e48", "\u0f71",
                                                 "\u0f72", "\u0f74", "\u09be", "\u09d7", "\u0b3e", "\u0b56", "\u0344",
                                                 "\u0345", "\u1dc0", "\u20d0", "\u302a", "\u3099"]
HANGUL = ["\uac00", "\ud7a3", "\u1100", "\u1161", "\u11a8", "\u1112", "\u1175", "\u11c2", "\uac01", "\u11a7", "\u1160"]
SPATII = [" ", "  ", "\t", "\u00a0", "\u2007", "\u202f", "\u2003", "\x1c", "\r\n", "\r", "\n", "\f", "\u00ad", "\v"]
DIVERSE = ["😀", "٣", "\u0958", "\u2126", "\u212b", "\u1e9b\u0323", "\u0f73", "\u0f75", "\u1fee", "\u0340", "\u0341"]


def text_nfc() -> str:
    r = []
    for _ in range(R.randint(0, 14)):
        x = R.random()
        if x < 0.35:
            r.append(R.choice(BAZA))
        elif x < 0.65:
            r.append(R.choice(SEMNE))
        elif x < 0.75:
            r.append(R.choice(HANGUL))
        elif x < 0.9:
            r.append(R.choice(SPATII))
        else:
            r.append(R.choice(DIVERSE))
    return "".join(r)


GAZDE = ["https://subiecte.edu.ro", "HTTPS://Subiecte.EDU.ro", "http://exemplu.invalid"]
DOSARE = ["2024", "2025", "2026", "2019", "evaluarenationala", "EvaluareNationala", "evaluarenationalaII",
          "evaluarenationala4", "bacalaureat", "Bacalaureat", "Simulare", "simulare", "modele", "Model", "probe",
          "SubiecteBarem", "202٣", "x2025y", "120251", "", "sesiunea_I", "matematica", "examen"]
PARTI = ["E_a", "E_c", "e_a", "E_C", "E_d", "en", "EN", "EN_VIII", "en_viii", "ENVIII", "envii", "evaluare", "Evaluare",
         "bac", "BAC", "romana", "Romana", "limba_si_literatura", "matematica", "Matematica", "mate", "_mate", "mate-info",
         "M_mate-info", "istorie", "istoria", "maghiara", "maghiar", "German", "sarba", "slovaca", "ucraineana", "croata",
         "ceha", "turca", "polona", "italiana", "bulgara", "materna", "limba_materna", "LRO", "lro", "LMA", "LMG", "lmg",
         "LG", "lg", "Lro", "LROX", "LmA", "barem", "Barem", "BAREM", "bareme", "bar", "bar1", "bar_", "var", "varianta",
         "Varianta", "test", "subiect", "subiecte", "sub", "sub1", "model", "Model", "simulare", "2024", "2025", "2026",
         "2019", "2030", "20240", "12024", "202٣", "٢٠٢٤", "03", "07", "v", "x", "ſ", "ı", "\u212a", "İ", "ß", "ﬁ", "ŉ",
         "ǆ", "Ⓛ", "romană", "matematică", "bareм", "maghıara", "ſarba", "matematıca", "lımba_ſi_literatura", "envıı",
         "evaluare", "ſlovaca", "bac", "barem\n", "LMA\n", "LRO\n", " ", "  ", "\n", "\t", "\u2003"]
SEP = ["_", "-", ".", " ", "", "__", "-_", "/"]
EXT = [".pdf", ".PDF", ".Pdf", ".pdf\n", "", ".zip", ".pdf.pdf", ".", ".docx"]


def nume_structurat() -> str:
    """Un nume în forma fișierelor de pe site (inventat): proba, profilul, anul, varianta, barem, limba."""
    ex = R.choice([["E_c", "matematica", R.choice(["M_mate-info", "M_st-nat", "M_tehnologic", "M_pedagogic"])],
                   ["E_a", "romana", R.choice(["real", "uman", "tehnologic"])], ["E_c", "istorie"], ["E_a", "limba_materna"],
                   ["EN_VIII", R.choice(["matematica", "Matematica", "limba_romana", "Limba_si_literatura_romana"])],
                   ["en_VIII", "romana"], ["ENVIII", "mate"], ["E_d", "fizica"], ["Bac", "Romana"]])
    p = ex + [R.choice(["2024", "2025", "2026", "2019", "202٣", "20240", "12024", "٣2024", "2025٣"])]
    if R.random() < 0.6:
        p.append(R.choice(["var", "Var", "varianta", "model", "test", "Test", "subiect", "sub"]) + R.choice(["_", ""]) +
                 f"{R.randint(0, 12):02d}")
    if R.random() < 0.45:
        p.append(R.choice(["barem", "Barem", "BAREM", "bar", "bareme"]))
    if R.random() < 0.6:
        p.append(R.choice(["LRO", "LRO", "LMA", "LMG", "lro", "LRO_LMA", "LGE", "LMAG", "lmxy", "LFR_LRO", "LRO_LFR",
                           "LFR", "LGE_LRO"]))
    R.shuffle(p) if R.random() < 0.15 else None
    return R.choice(["_", "-", "_", "."]).join(p) + R.choice([".pdf", ".pdf", ".PDF", ".pdf\n", ".zip", "\n", ""])


def nume_fisier() -> str:
    if R.random() < 0.55:
        return nume_structurat()
    n = "".join(R.choice(PARTI) + R.choice(SEP) for _ in range(R.randint(1, 6)))
    if R.random() < 0.1:
        n = R.choice([".", "..", ".pdf", "/", "a/", ""]) + n
    return n.rstrip("/") + R.choice(EXT)


def adresa(nume: str) -> str:
    d = "/".join(R.choice(DOSARE) for _ in range(R.randint(0, 4)))
    if R.random() < 0.3:
        d = "/".join(x for x in d.split("/") if not any(ch.isdigit() for ch in x))
    return f"{R.choice(GAZDE)}/{d}/{nume}" if R.random() < 0.9 else nume


def main() -> int:
    assert sys.version_info[:2] == (3, 12)
    nfc = []
    for t in ["\uac00\u11a7", "\uac00\u11a8", "\u1100\u1161\u11a7", "\u1100\u1161\u11a8", "\uac00\u11c2", "\uac00\u11c3",
              "\u1112\u1175\u11a7x", "\ud7a3\u11a8", "\u1100\u1175\u11a6"]:
        nfc.append([t, unicodedata.normalize("NFC", t), comun.normalizeaza(t)])
    for _ in range(3000):
        t = text_nfc()
        nfc.append([t, unicodedata.normalize("NFC", t), comun.normalizeaza(t)])
    clas = []
    for _ in range(3000):
        n = nume_fisier()
        u = adresa(n)
        clas.append([u, n, comun.clasifica(u, n), comun.cheie_pereche(n), comun.alta_proba_e_c(n)])
    jl = []
    for _ in range(60):
        randuri = []
        for _ in range(R.randint(0, 4)):
            randuri.append({R.choice(["b", "a", "ă", "Z", "_", "10", "1"]): R.choice(
                [1, -2, 0.1, 1e-7, 1e22, 123456789.125, 2.5, -0.0, True, None, "ș\n\"\\\t\x01😀", [1, 2.0, {"y": "x"}],
                 {"z": 1, "a": [None]}, float("inf"), float("nan")]) for _ in range(R.randint(0, 5))})
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "x.jsonl"
            comun.scrie_jsonl(f, randuri)
            jl.append([randuri, f.read_bytes().decode("utf-8")])
    prompt = [[p, e, comun.prompt_alegere(p, e)] for p, e in [("", "a"), ("x", "y"), ("Text", ""), ("", "")]]
    Path(sys.argv[2]).write_text(json.dumps({"nfc": nfc, "clasifica": clas, "jsonl": jl, "prompt": prompt},
                                            ensure_ascii=False) + "\n", encoding="utf-8")
    n_clas = sum(1 for c in clas if c[2])
    print(f"nfc {len(nfc)} (schimbate {sum(1 for x in nfc if x[0] != x[1])}), clasifica {len(clas)} "
          f"(cu rezultat {n_clas}, barem {sum(1 for c in clas if c[2] and c[2]['fel'] == 'barem')}), "
          f"alta_proba {sum(1 for c in clas if c[4])}, jsonl {len(jl)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
