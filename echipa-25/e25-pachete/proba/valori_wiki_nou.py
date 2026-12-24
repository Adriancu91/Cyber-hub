"""Datele de aur ale rundei a noua, partea 2 (`pachet_kronos::wiki_nou`), scrise de e25-pachete. Nu există o unealtă
Kronos pentru bucata nouă de Wikipedia, așa că regula (WIKI-NOU.md §3) e scrisă aici a doua oară, în Python, peste
funcțiile Kronos NESCHIMBATE: `normalizeaza`, `e_stricat`, `amprenta`, `SEPARATOR` din `unelte/curata_date_ws.py`;
`amprente`, `coduri`, `texte_validare` din `unelte/scurgeri_examen.py`; `TokenizerBPE` (tokenizerul W2 public, din
`integrare/kronos/vectori/mic_f32.kgr`). Intrările: `tests/aur/wiki_nou/` (făcute de `bucata_wiki_nou.py`).
Scrie în același dosar `manifest.json` (cu sumele SHA-256 ale lui `antrenare.txt` și `validare.txt`; fișierele
însele nu intră în hub).
    python3.12 -I valori_wiki_nou.py <depozitul Kronos> <dosarul crate-ului> <rădăcina hub-ului> <pylib cu numpy>
"""
from __future__ import annotations

import hashlib
import json
import struct
import sys
import tempfile
from pathlib import Path

kronos, crate, hub = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, sys.argv[4])
sys.path.insert(1, str(kronos))
from module.tokenizer_bpe import TokenizerBPE  # noqa: E402
from unelte.curata_date_ws import SEPARATOR, amprenta, e_stricat, normalizeaza  # noqa: E402
from unelte.scurgeri_examen import amprente, coduri, texte_validare  # noqa: E402

aur = crate / "tests/aur/wiki_nou"
LUNGIME, MINIM = 50, 300


def text_kgr1(cale: Path, cheie: str) -> str:
    b = cale.read_bytes()
    _, n, _ = struct.unpack_from("<IQQ", b, 4)
    p = 24
    for _ in range(n):
        (l,) = struct.unpack_from("<Q", b, p)
        k = b[p + 8:p + 8 + l].decode()
        p += 8 + l
        (f,) = struct.unpack_from("<I", b, p)
        p += 4
        if f == 3:
            (l,) = struct.unpack_from("<Q", b, p)
            v = b[p + 8:p + 8 + l].decode()
            p += 8 + l
            if k == cheie:
                return v
        else:
            p += 8
    raise SystemExit("lipsește " + cheie)


with tempfile.TemporaryDirectory() as t:
    (Path(t) / "bpe.json").write_text(text_kgr1(hub / "integrare/kronos/vectori/mic_f32.kgr", "tokenizer.bpe"),
                                      encoding="utf-8")
    tok = TokenizerBPE.incarca(Path(t) / "bpe.json")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def intrare(nume: str, cheie: str, cate: int) -> dict:
    return {"nume": nume, "sha256": sha((aur / nume).read_bytes()), cheie: cate}


# copia W2
ids, titluri, randuri = set(), set(), 0
for r in (aur / "w2_id_titlu.tsv").read_bytes().decode("utf-8").split("\n"):
    r = r.removesuffix("\r")
    if r:
        i, ti = r.split("\t", 1)
        ids.add(i)
        titluri.add(ti)
        randuri += 1
w2_texte = texte_validare(aur / "w2_curat.txt", None)
w2_amprente = {amprenta(x) for x in w2_texte}
deoparte = {r.removesuffix("\r") for r in (aur / "deoparte.txt").read_bytes().decode("utf-8").split("\n")} - {""}
ferit_texte = texte_validare(aur / "ferit.txt", None)
ferit = set()
for x in ferit_texte:
    ferit |= set(int(h) for h in amprente(coduri(x), LUNGIME))

n = dict.fromkeys(["citite", "in_w2_dupa_id", "titlu_in_w2", "deoparte", "prea_scurte", "stricate", "la_fel_ca_in_w2",
                   "duplicate", "atinge_textele_de_ferit", "sedile_inlocuite", "texte_antrenare", "texte_validare",
                   "octeti_antrenare", "octeti_validare", "simboluri_antrenare", "simboluri_validare"], 0)
vazute, primele = set(), []
antrenare, validare = bytearray(), bytearray()
for rand in (aur / "articole.jsonl").read_bytes().decode("utf-8").split("\n"):
    if not rand.strip():
        continue
    a = json.loads(rand)
    n["citite"] += 1
    if a["id"] in ids:
        n["in_w2_dupa_id"] += 1
        continue
    if a["title"] in titluri:
        n["titlu_in_w2"] += 1
        continue
    if a["title"] in deoparte:
        n["deoparte"] += 1
        continue
    text, sedile = normalizeaza(a["text"].strip())
    if len(text) < MINIM:
        n["prea_scurte"] += 1
        continue
    if e_stricat(text, "proza"):
        n["stricate"] += 1
        continue
    cheie = amprenta(text)
    if cheie in w2_amprente:
        n["la_fel_ca_in_w2"] += 1
        continue
    if cheie in vazute:
        n["duplicate"] += 1
        continue
    vazute.add(cheie)
    if ferit and any(int(h) in ferit for h in amprente(coduri(text), LUNGIME)):
        n["atinge_textele_de_ferit"] += 1
        continue
    n["sedile_inlocuite"] += sedile
    o = f"{text}\n{SEPARATOR}\n".encode("utf-8")
    care = "validare" if int.from_bytes(cheie[:4], "big") % 100 == 0 else "antrenare"
    (validare if care == "validare" else antrenare).extend(o)
    n[f"texte_{care}"] += 1
    n[f"octeti_{care}"] += len(o)
    n[f"simboluri_{care}"] += len(tok.codifica(o.decode("utf-8")))
    if len(primele) < 10:
        primele.append(a["title"])

# verificarea numărării: tot fișierul codificat o dată = suma pe texte
assert len(tok.codifica(antrenare.decode("utf-8"))) == n["simboluri_antrenare"], "simbolurile pe texte ≠ fișierul întreg"
m = {"format": "wiki_nou", "versiune": 1,
     "sursa": "rowiki-latest-pages-articles-multistream.xml.bz2 (trei fluxuri, 1 dec 2026)",
     "sha256_sursa": "de-proba",
     "desfacere": "extractorul simplu de probă din proba/bucata_wiki_nou.py",
     "licenta": "CC BY-SA 4.0 + GFDL (textul contribuitorilor Wikipedia în română)",
     **n, "minim_caractere": MINIM, "fereastra_de_ferit": LUNGIME, "ferestre_de_ferit": len(ferit),
     "intrari": {"articole": [intrare("articole.jsonl", "articole", n["citite"])],
                 "w2_id_titlu": [intrare("w2_id_titlu.tsv", "randuri", randuri)],
                 "w2_curat": [intrare("w2_curat.txt", "texte", len(w2_texte))],
                 "deoparte": [intrare("deoparte.txt", "titluri", len(deoparte))],
                 "ferit": [intrare("ferit.txt", "texte", len(ferit_texte))]},
     "primele_titluri": primele, "sha256_antrenare": sha(bytes(antrenare)), "sha256_validare": sha(bytes(validare))}
(aur / "manifest.json").write_bytes(json.dumps(m, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps({k: v for k, v in m.items() if k not in ("intrari", "primele_titluri")}, ensure_ascii=False))

# ferestrele uneltei Kronos pe un text scris de noi (cu litere din afara BMP), pentru `tests/wiki_nou.rs`
PROBA = "Ăsta e un text scurt, cu ș, ț, î și un 😀 la mijloc, ca să aibă și litere din afara BMP."
with (aur / "ferestre.txt").open("w", encoding="utf-8", newline="\n") as o:
    for l in (1, 2, 7, 50):
        h = [int(x) for x in amprente(coduri(PROBA), l)]
        o.write(f"{l} {len(h)} {h[0]} {h[-1]} {sha(' '.join(map(str, h)).encode())}\n")
