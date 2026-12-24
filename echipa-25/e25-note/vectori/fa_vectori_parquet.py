"""e25-note, runda R5 (1): vectorii de probă pentru `scurgeri` cu fișiere `.parquet` (`note_r4`, `crate::parquet`).

Face, cu `random.Random(3434)`, examene R4 MICI inventate de program (aceleași funcții ca `fa_vectori_r4.py`) și fișiere
`.parquet` de antrenare scrise aici cu pyarrow 27.0.0 (coloana `text` cu bucăți din textele examenului puse înăuntru, ca
să fie potriviri), în multe feluri: fără arhivare / Snappy, cu și fără dicționar (și cu dicționarul plin la jumătate),
pagini v1 / v2, pagini și grupuri mici, `required` / `optional`, `large_string`, alte coloane înainte și după (și o
structură cu un câmp `text` înăuntru), valori lipsă, octeți UTF-8 stricați, alte tipuri pentru `text`, fișiere goale,
cozi stricate. Apoi rulează `main()` ADEVĂRAT al lui `scurgeri.py` (importat neschimbat din `examene/r4/program/`) și scrie
ce a ieșit: ecranul, fișierul scris, codul de ieșire sau numele excepției. Cazurile cu `"limita": true` folosesc o
arhivare sau o codare pe care cititorul nostru nu o știe (gzip, zstd, brotli, lz4, DELTA_*): acolo crate-ul trebuie să
se oprească cu „nesuportat: .parquet …” (se numără separat). Nimic din subiectele oficiale nu intră aici; nu sunt date de
antrenare și nici examen.

    python3.12 -I vectori/fa_vectori_parquet.py <dosarul examene/ din hub> vectori/r4_parquet.json   (scrie r4_parquet_<k>.json; al treilea argument = altă sămânță)
"""
from __future__ import annotations

import io
import json
import random
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

EXAMENE, IESIRE = sys.argv[1], Path(sys.argv[2]).resolve()
SAMANTA = int(sys.argv[3]) if len(sys.argv) > 3 else 3434   # a doua probă, nesalvată: altă sămânță
sys.argv = [sys.argv[0], EXAMENE, str(IESIRE.parent / "_nefolosit.json")]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fa_vectori_r4 as v  # noqa: E402  (funcțiile de examen și `ruleaza`; nu-i rulăm main)

R = v.R
R.seed(SAMANTA)
scurgeri = v.scurgeri


def randuri_text(itemi: list[dict]) -> list[str]:
    intr, pas, _m = scurgeri.texte_examen(itemi)
    surse = list(intr.values()) + list(pas.values())
    rez = []
    for _ in range(R.randint(1, 25)):
        x = R.random()
        if surse and x < 0.6:
            s = R.choice(surse)
            rez.append(v.variaza(s if R.random() < 0.4 else v.bucata_din(s)))
        elif x < 0.7:
            rez.append("")
        else:
            rez.append(v.text(1, 25))
    return rez


def scrie(tabel: pa.Table, **opt) -> bytes:
    b = io.BytesIO()
    pq.write_table(tabel, b, **opt)
    return b.getvalue()


def optiuni(n: int) -> dict:
    o = {"compression": R.choice(["none", "snappy", "snappy"]),
         "use_dictionary": R.random() < 0.6,
         "data_page_version": R.choice(["1.0", "2.0"]),
         "write_statistics": R.random() < 0.5,
         "store_schema": R.random() < 0.8,
         "row_group_size": R.choice([1, 2, 3, 5, 8, max(1, n // 2), max(1, n), 10_000])}
    if R.random() < 0.4:
        o["data_page_size"] = R.choice([1, 16, 64, 256])
    if o["use_dictionary"] and R.random() < 0.4:
        o["dictionary_pagesize_limit"] = R.choice([1, 32, 128])
    if R.random() < 0.15:
        o["write_page_index"] = True
    return o


def coloana_text(texte: list, tip: str = "string") -> pa.Array:
    if tip == "large":
        return pa.array(texte, pa.large_string())
    return pa.array(texte, pa.string())


def tabel(texte: list, tip_text: pa.Array | None = None, required=False, alte=True) -> pa.Table:
    col = tip_text if tip_text is not None else coloana_text(texte, R.choice(["string"] * 4 + ["large"]))
    n = len(col)
    campuri, coloane = [], []
    if alte and R.random() < 0.5:
        campuri.append(pa.field("id", pa.int64()))
        coloane.append(pa.array(list(range(n)), pa.int64()))
    if alte and R.random() < 0.3:
        campuri.append(pa.field("meta", pa.struct([("text", pa.string()), ("n", pa.int32())])))
        coloane.append(pa.array([{"text": "nu e coloana", "n": i} for i in range(n)],
                                pa.struct([("text", pa.string()), ("n", pa.int32())])))
    campuri.append(pa.field("text", col.type, nullable=not required))
    coloane.append(col)
    if alte and R.random() < 0.5:
        campuri.append(pa.field("titlu", pa.string()))
        coloane.append(pa.array([v.text(1, 3) for _ in range(n)], pa.string()))
    if R.random() < 0.2:                    # ordinea coloanelor schimbată
        z = list(zip(campuri, coloane))
        R.shuffle(z)
        campuri, coloane = [a for a, _ in z], [b for _, b in z]
    return pa.Table.from_arrays(coloane, schema=pa.schema(campuri))


def strica_utf8(texte: list[str]) -> pa.Array:
    octeti = [t.encode("utf-8") for t in texte]
    i = R.randrange(len(octeti))
    b = octeti[i]
    p = R.randint(0, len(b))
    octeti[i] = b[:p] + R.choice([b"\xff", b"\xc3", b"\xe2\x82", b"\xf0\x9f\x98", b"\xed\xa0\x80", b"\x80\x80"]) + b[p:]
    return pa.array(octeti, pa.binary()).view(pa.string())


def fisier_parquet(itemi: list[dict], fel: str) -> tuple[bytes, bool]:
    """Conținutul unui .parquet și dacă e o limită declarată a cititorului."""
    texte = randuri_text(itemi) if itemi else [v.text(1, 9) for _ in range(R.randint(1, 9))]
    o = optiuni(len(texte))
    if fel == "null":
        for _ in range(R.randint(1, 3)):
            texte[R.randrange(len(texte))] = None
        return scrie(tabel(texte), **o), False
    if fel == "rau_utf8":
        return scrie(tabel(texte, strica_utf8(texte)), **o), False
    if fel == "null_si_rau":
        octeti = [t.encode("utf-8") for t in texte]
        octeti[R.randrange(len(octeti))] += b"\xff"
        octeti[R.randrange(len(octeti))] = None
        return scrie(tabel(texte, pa.array(octeti, pa.binary()).view(pa.string())), **o), False
    if fel == "binar":
        return scrie(tabel(texte, pa.array([t.encode() for t in texte], pa.binary())), **o), False
    if fel == "intregi":
        return scrie(tabel(texte, pa.array(list(range(len(texte))), pa.int64())), **o), False
    if fel == "structura":
        return scrie(tabel(texte, pa.array([{"a": t} for t in texte])), **o), False
    if fel == "lista":
        return scrie(tabel(texte, pa.array([[t] for t in texte])), **o), False
    if fel == "fara_text":
        return scrie(pa.table({"titlu": texte}), **o), False
    if fel == "fara_text_gol":
        return scrie(pa.table({"titlu": pa.array([], pa.string())}), **o), False
    if fel in ("gol", "gol_intregi"):
        t = pa.array([], pa.string() if fel == "gol" else pa.int64())
        return scrie(tabel([], t, alte=False), **o), False
    if fel == "required":
        return scrie(tabel(texte, required=True), **o), False
    if fel == "limita":
        o["use_dictionary"] = R.random() < 0.5
        x = R.choice(["gzip", "zstd", "brotli", "lz4", "delta", "delta_len"])
        if x.startswith("delta"):
            o.update(compression=R.choice(["none", "snappy"]), use_dictionary=False,
                     column_encoding={"text": "DELTA_BYTE_ARRAY" if x == "delta" else "DELTA_LENGTH_BYTE_ARRAY"})
            o.pop("dictionary_pagesize_limit", None)
        else:
            o["compression"] = x
        return scrie(tabel(texte, coloana_text(texte), alte=False), **o), True
    if fel == "coada":
        b = scrie(tabel(texte), **o)
        lm = int.from_bytes(b[-8:-4], "little")
        x = R.choice(["mic", "magie_sfarsit", "magie_inceput", "lungime", "lungime_exact", "gunoi", "zero", "taiat"])
        if x == "mic":
            return R.choice([b"", b"PAR1", b"PAR", b"1234567"]), False
        if x == "magie_sfarsit":
            return b[:-4] + b"PAR2", False
        if x == "magie_inceput":
            return b"XXXX" + b[4:], False
        if x == "lungime":
            return b[:-8] + (len(b) - 7).to_bytes(4, "little") + b"PAR1", False
        if x == "lungime_exact":                  # metadatele încep chiar de la octetul 0 (fără PAR1 în față)
            return b[-8 - lm:], False
        if x == "gunoi":
            g = bytes(R.choice([0xff, 0x19, 0x7f]) for _ in range(R.randint(1, 12)))
            return b[:-8 - lm] + g + len(g).to_bytes(4, "little") + b"PAR1", False
        if x == "zero":
            return b[:-8 - lm] + b"\x00" + (1).to_bytes(4, "little") + b"PAR1", False
        return b[:-8 - lm] + b[-8 - lm:-8][:lm // 2] + (lm // 2).to_bytes(4, "little") + b"PAR1", False
    return scrie(tabel(texte), **o), False


FELURI = (["bun"] * 14 + ["null", "null", "rau_utf8", "rau_utf8", "null_si_rau", "binar", "intregi", "structura", "lista",
          "fara_text", "fara_text_gol", "gol", "gol_intregi", "required", "required", "limita", "limita", "coada", "coada",
          "coada", "doua", "doua", "amestec", "amestec"] + ["taiat"] * 6 + ["un_rand"] * 3)


def taiat(itemi: list[dict]) -> tuple[bytes, int] | None:
    """Un enunț lung tăiat în două rânduri, în două grupuri vecine; `--caractere` pus exact la granița dintre ele
    (în caractere sau în octeți, ± 1), ca să se vadă dacă bucata se rupe acolo (amprenta peste graniță se pierde)."""
    intr, _p, _m = scurgeri.texte_examen(itemi)
    lungi = [x for x in intr.values() if len(x) > 60 and " " in x[20:-20]]
    if not lungi:
        return None
    x = R.choice(lungi)
    k = x.index(" ", 20)
    inainte = [v.text(1, 6) for _ in range(R.randint(0, 3))]
    randuri = inainte + [x[:k], x[k + 1:]] + [v.text(1, 6) for _ in range(R.randint(0, 2))]
    o = optiuni(len(randuri))
    o["row_group_size"] = len(inainte) + 1          # primul grup se termină chiar după prima jumătate
    car = sum(len(t) for t in inainte + [x[:k]])
    octeti = sum(len(t.encode()) for t in inainte + [x[:k]])
    prag = R.choice([car - 1, car, car + 1, octeti, octeti + 1])
    return scrie(tabel(randuri, coloana_text(randuri), alte=R.random() < 0.5), **o), prag


def caz(i: int) -> dict:
    acelasi = R.random() < 0.3
    itemi = v.examen_mic(n_grup=R.randint(4, 6) if acelasi else R.randint(1, 5), n_bac=R.randint(0, 3), pasaje=0.6,
                         acelasi=acelasi)
    fel = R.choice(FELURI)
    if fel in ("taiat", "un_rand"):
        intr = list(scurgeri.texte_examen(itemi)[0].values())
        t = taiat(itemi) if fel == "taiat" else None
        if t is None:                     # un singur rând rămas la sfârșit, cu un enunț întreg
            fel = "un_rand"
            ultim = v.variaza(R.choice(intr))
            rest = [v.text(1, 6) for _ in range(R.randint(1, 4))]
            while sum(len(x) for x in rest) <= len(ultim):     # rândurile dinainte ating pragul, ultimul singur nu
                rest.append(v.text(4, 12))
            randuri = rest + [ultim]
            o = optiuni(len(randuri))
            o["row_group_size"] = R.choice([1, len(rest)])
            b = scrie(tabel(randuri, coloana_text(randuri)), **o)
            prag = sum(len(x) for x in rest)               # bucata se dă după `rest`; ultimul rând rămâne singur la sfârșit
        else:
            b, prag = t
        fisiere = {"dest/itemi_r4.jsonl": v.jsonl(itemi), "w.parquet": b}
        argv = ["--dest", "dest", "--antrenare", "w.parquet", "--iesire", "s.json", "--data-surse", "2000-01-01",
                "--caractere", str(prag)]
        py = v.ruleaza(scurgeri.main, fisiere, argv, "s.json")
        return {"nume": f"parquet-{i:03d}-{fel}", "program": "scurgeri", "limita": False, "fisiere": v.codifica(fisiere),
                "argv": argv, "python": py}
    fisiere: dict = {"dest/itemi_r4.jsonl": v.jsonl(itemi)}
    nume, limita = [], False
    feluri = [fel] if fel not in ("doua", "amestec") else [R.choice(["bun"] * 4 + ["required", "gol", "null"])
                                                           for _ in range(R.randint(2, 3))]
    for k, f in enumerate(feluri):
        cont, lim = fisier_parquet(itemi, f)
        limita |= lim
        n = R.choice([f"w{k}.parquet"] * 5 + [f"W{k}.PARQUET", f"w{k}.Parquet"])
        fisiere[n] = cont
        nume.append(n)
        if fel == "amestec":
            t = f"a{k}.txt"
            fisiere[t] = v.antrenare(itemi, "txt")
            nume.insert(R.randint(0, len(nume)), t)
    argv = ["--dest", "dest", "--antrenare", *nume, "--iesire", "s.json"]
    if R.random() < 0.5:
        argv += ["--data-surse", R.choice(["2000-01-01", "2024-04-30", "2025-06-01", "2023-10-01", "2030-01-01"])]
    if R.random() < 0.85:
        argv += ["--caractere", str(R.choice([1, 0, -1, 7, 49, 50, 51, 100, 333, 1000, 10 ** 6]))]
    py = v.ruleaza(scurgeri.main, fisiere, argv, "s.json")
    return {"nume": f"parquet-{i:03d}-{fel}", "program": "scurgeri", "limita": limita, "fisiere": v.codifica(fisiere),
            "argv": argv, "python": py}


def main() -> int:
    assert sys.version_info[:2] == (3, 12) and pa.__version__ == "27.0.0", (sys.version, pa.__version__)
    cazuri = [caz(i) for i in range(240)]
    for k in range(0, len(cazuri), 40):          # câte 40 de cazuri pe fișier (fișierele din hub ≤ 1 MB)
        tot = {"despre": "vectorii note_r4 pentru scurgeri.py al lui R4 (rulat neschimbat) cu fișiere .parquet inventate",
               "python": sys.version.split()[0], "pyarrow": pa.__version__, "cazuri": cazuri[k:k + 40]}
        f = IESIRE.parent / f"{IESIRE.stem}_{k // 40 + 1}.json"
        f.write_text(json.dumps(tot, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
        assert f.stat().st_size < 1_000_000, f
        print(f.name, f.stat().st_size, "octeți")
    fel: dict = {}
    for c in cazuri:
        k = ("limita" if c["limita"] else "", c["python"]["iesire"])
        fel[k] = fel.get(k, 0) + 1
    for k, n in sorted(fel.items(), key=str):
        print(k, n)
    print(f"{len(cazuri)} cazuri")
    return 0


if __name__ == "__main__":
    sys.exit(main())
