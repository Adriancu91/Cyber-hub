"""Proba de aur a curățării (runda a treia, pasul 10): rulează `unelte/curata_date_ws.py` din clona Kronos, NESCHIMBAT,
într-un dosar de lucru gol, pe un `date/ws/brut/` mic făcut aici, și copiază intrarea și ieșirea în
`../pachet_kronos/tests/aur/curatare/<sursa>/` (intrare.jsonl, antrenare.txt, validare.txt, info.json).

Intrarea:
- `wikipedia_ro`: (1) textele scrise de noi pentru cazurile rare (fișierul `a_cazuri.parquet`, citit primul) și
  (2) primele rânduri de cel mult 6.000 de octeți din fișierul Wikipedia în română folosit de Kronos (`20231101.ro/train-00000-of-00002.parquet`,
  SHA-256 `3caae45c…`, CC BY-SA 3.0 + GFDL; doar coloana `text`), până la ~300 KB (`b_wikipedia.parquet`);
- `cod_instruct`: rânduri scrise de noi (coloanele `instruction`, `response`, cu un `None`).

    python3.12 -I proba_aur_3.py <clona cyberspace> <wiki0.parquet> <dosar de lucru gol>
Cere pyarrow==25.0.1 (versiunea din requirements.txt al lui Kronos)."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

KRONOS, WIKI, LUCRU = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
AUR = Path(__file__).resolve().parent.parent / "pachet_kronos" / "tests" / "aur" / "curatare"
assert not LUCRU.exists() or not any(LUCRU.iterdir()), "dosarul de lucru trebuie să fie gol"
assert hashlib.sha256(WIKI.read_bytes()).hexdigest().startswith("3caae45c692dfa9b")

UMPLUTURA = (" Acesta este un text de probă scris pentru curățarea datelor, cu propoziții simple despre vreme, despre"
             " drumuri și despre o grădină cu meri, pere și pruni, ca să treacă de pragul de lungime al sursei.")


def lung(t, n=2):
    return t + UMPLUTURA * n


def amprenta_mea(text):  # doar ca să aleg texte care cad în validare; proba o face unealta
    import unicodedata
    t = unicodedata.normalize("NFC", text)
    return hashlib.blake2b(" ".join(t.lower().split()).encode("utf-8"), digest_size=8).digest()


def in_validare(baza):
    for k in range(100000):
        t = lung(f"{baza} Numărul {k}.")
        if int.from_bytes(amprenta_mea(t)[:4], "big") % 100 == 0:
            return t
    raise SystemExit("n-am găsit")


CAZURI = [
    lung("Şcoala şi ţara: Ştefan a citit despre Ţara de Sus. Sedile: ş ţ Ş Ţ, virgule: ș ț Ș Ț."),
    lung("Rânduri Windows:\r\nal doilea rând\r\n\r\n\r\n\r\nal treilea, după multe rânduri goale\rși un \\r singur."),
    lung("Spații la capăt de rând:   \t \nurmează\t\t\n   \n\n\n   rând cu spații la început și \u00a0spațiu fix la capăt\u00a0\n"),
    "\u3000\u2003  " + lung("Text cu spații Unicode la început și la sfârșit") + " \u2028\u00a0\u3000",
    lung("Caractere de control:\x00\x07\x08 aici\x0b\x0c\x1b\x1c\x1f\x7f, zero\u200blățime și\ufeffBOM; NEL\x85rămâne; tab\tși \x0e."),
    lung("Despărțitor în text: <|endoftext|> la mijloc, și unul ascuns <|endof\x00text|> de un caracter de control."),
    lung("Despărțitor dublu: <|endo<|endoftext|>ftext|> rămâne o dată."),
    lung("Forma descompusă: s\u0326 t\u0326 a\u0306 i\u0302 a\u0302 e\u0301 S\u0327 t\u0327 (cu sedilă descompusă)."),
    lung("Ordinea semnelor: a\u0302\u0323 și a\u0323\u0302, q\u0307\u0323, e\u0301\u0301, o\u031b\u0303, \u212b, \u2126, K\u0301."),
    lung("Excluderi: \u0958 \u0929 \u0915\u093c, \u1e9b\u0323, \uf900, Hangul: \u1100\u1161\u11a8 \u1100\u1161 \uac00\u11a8 \ud4db."),
    "\u0301\u0302" + lung("Semne la început de text, fără literă înainte."),
    lung("Greacă: ΟΔΟΣ ΚΑΙ ΑΣ. ΑΣ'Β ΣΑΣΣ Σ (σίγμα singur), ΌΣΟΣ, ΤΕΛΟΣ— și İstanbul, ẞ, Ǆ, ǅ."),
    lung("greacă: οδος και ας. ασ'β σασς σ (σίγμα singur), όσος, τελος— și i\u0307stanbul, ß, ǆ, ǆ."),
    lung("Semnul înlocuirii \ufffd strică textul."),
    lung("Codificare greșită: Ã® și È™ de două ori Ã® È™ în text.", 1),
    lung("O singură urmă: Ã® într-un text lung, care rămâne.", 3),
    lung("Urme rare: â€ž și â€œ și Å£ și Ä\u0192, plus â€ fără a treia literă.", 4),
    "1234567890 " * 40 + "cifre multe, litere puține.",
    "1234567890 " * 500 + lung("abc " * 2000),
    lung("Duplicat: același text cu alte spații și LITERE MARI."),
    lung("duplicat:   același text cu alte spații\nși litere mari."),
    "Prea scurt.",
    "     \n\n\t   ",
    "x" * 299,
    "y" * 300,
    in_validare("Text ales să cadă în validare (după amprentă)."),
    in_validare("Alt text în validare, cu ş și ţ cu sedilă,"),
    lung("Un text tăiat greșit: \ud7a3\u11a8 și \u1100\u1176 (vocală fără compunere) și \u0e40\u0e01."),
]

COD = [
    ("Scrie o funcție care adună două numere.", "def aduna(a, b):\r\n    return a + b  \r\n\r\n\r\n\r\n# ş în comentariu"),
    ("Scrie o funcție.", None),
    ("Prea scurt", "x = 1"),
    ("Funcție cu tab-uri și caractere de control", "def f():\n\tif True:\n\t\treturn 1\x00\x07   \n\n\n\nprint(f())  # ok"),
    ("Funcție cu semnul înlocuirii", "def g():\n    return '\ufffd'  # stricat, deși e cod destul de lung aici ca să treacă"),
    ("123", "456 789 " * 30),
    ("Scrie o funcție care adună două numere.", "def aduna(a, b):\n    return a + b\n\n# ş în comentariu"),
    ("Scrie o clasă cu un nume.", "class Om:\n    def __init__(self, nume):\n        self.nume = nume\n"),
]


def wiki_randuri():
    f = pq.ParquetFile(WIKI)
    randuri, total = [], 0
    date = f.read_row_group(0, columns=["text"]).to_pydict()["text"]
    for t in date:
        if len(t.encode("utf-8")) > 6000:  # articolele lungi le sar, ca proba să aibă mai multe texte diferite
            continue
        randuri.append(t)
        total += len(t.encode("utf-8"))
        if total > 300_000:
            break
    return randuri


def scrie_parquet(cale, coloane):
    cale.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.table({k: pa.array(v, type=pa.string()) for k, v in coloane.items()}), cale)


def main():
    LUCRU.mkdir(parents=True, exist_ok=True)
    brut = LUCRU / "date" / "ws" / "brut"
    wiki = wiki_randuri()
    scrie_parquet(brut / "wikipedia_ro" / "a_cazuri.parquet", {"text": CAZURI})
    scrie_parquet(brut / "wikipedia_ro" / "b_wikipedia.parquet", {"text": wiki})
    scrie_parquet(brut / "cod_instruct" / "a_cod.parquet",
                  {"instruction": [a for a, _ in COD], "response": [b for _, b in COD]})
    unealta = KRONOS / "unelte" / "curata_date_ws.py"
    r = subprocess.run([sys.executable, "-I", str(unealta), "--doar", "wikipedia_ro", "cod_instruct"], cwd=LUCRU,
                       capture_output=True, text=True, encoding="utf-8")
    print(r.stdout, r.stderr)
    assert r.returncode == 0
    intrari = {"wikipedia_ro": [[t] for t in CAZURI + wiki], "cod_instruct": [[a, b] for a, b in COD]}
    for sursa, randuri in intrari.items():
        tinta = AUR / sursa
        if tinta.exists():
            shutil.rmtree(tinta)
        tinta.mkdir(parents=True)
        with (tinta / "intrare.jsonl").open("w", encoding="utf-8", newline="\n") as f:
            for rand in randuri:
                f.write(json.dumps(rand, ensure_ascii=False) + "\n")
        for nume in ("antrenare.txt", "validare.txt", "info.json"):
            shutil.copyfile(LUCRU / "date" / "ws" / "curat" / sursa / nume, tinta / nume)
        info = json.loads((tinta / "info.json").read_text(encoding="utf-8"))
        print(sursa, {k: info[k] for k in ("citite", "prea_scurte", "stricate", "duplicate", "sedile_inlocuite",
                                           "texte_antrenare", "texte_validare")})
    print("unealta:", hashlib.sha256(unealta.read_bytes()).hexdigest())
    for f in sorted(AUR.rglob("*")):
        if f.is_file():
            print(f.relative_to(AUR), f.stat().st_size, hashlib.sha256(f.read_bytes()).hexdigest())


main()
