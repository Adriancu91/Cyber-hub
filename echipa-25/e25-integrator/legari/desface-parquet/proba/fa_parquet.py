"""Face discul de probă al scenariului `desface-parquet`: fișiere parquet MICI, inventate, scrise de pyarrow, cu cele trei
documente inventate ale probei `desface` (tests/disk/desface/desface/bun/texte.jsonl) și rânduri de umplutură, plus sumele
de referință ale lui `construieste.py` NESCHIMBAT (din hub). Niciun text de examen adevărat.

    python -I fa_parquet.py <clona hub-ului> <clona OS-ului, cu legarea desfacere aplicată>

Singura atingere a programelor Python: `alege_fineweb.SHA256_PARQUET` primește suma fișierului de probă (altfel construieste.py
refuză orice alt fișier decât parquet-ul FineWeb-2 adevărat). Restul rulează cum e.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

hub, osr = Path(sys.argv[1]), Path(sys.argv[2])
prog = hub / "examene/context/program"
sys.path.insert(0, str(prog))
import alege_fineweb  # noqa: E402
import construieste  # noqa: E402

bun = osr / "tests/disk/desface/desface/bun"
dest = osr / "tests/disk/desface-parquet/dp"
if dest.exists():
    shutil.rmtree(dest)
dest.mkdir(parents=True)
docs = [json.loads(r) for r in (bun / "texte.jsonl").read_bytes().decode("utf-8").split("\n") if r.strip()]


def randuri(fara=None, gol=None):
    """14 rânduri: cele 4 rânduri ale lui texte.jsonl (3 documente cerute + unul necerut), în grupuri diferite, umplutură, un id lipsă și un text lipsă (în rânduri necerute)."""
    umplutura = [{"id": f"<urn:uuid:umplutura-{i:02d}>", "text": f"Rand de umplutura numarul {i}, scris pentru proba. " * (i + 1)}
                 for i in range(10)]
    umplutura[3]["id"] = None
    umplutura[6]["text"] = None
    r = (umplutura[:2] + [dict(docs[0])] + umplutura[2:5] + [dict(docs[1]), dict(docs[2])] + umplutura[5:9] + [dict(docs[3])]
         + umplutura[9:])
    if fara is not None:
        r = [x for x in r if x["id"] != fara]
    if gol is not None:
        for x in r:
            if x["id"] == gol:
                x["text"] = None
    for i, x in enumerate(r):
        x["url"] = f"https://exemplu.invalid/pagina-{i}"
        x["language_score"] = 0.5 + i / 100
    return r


def scrie(nume, rows, **opt):
    t = pa.Table.from_pylist(rows, schema=pa.schema([("text", pa.string()), ("id", pa.string()), ("url", pa.string()),
                                                     ("language_score", pa.float64())]))
    d = dest / nume
    shutil.copytree(bun / "context", d)
    f = d / "fw.parquet"
    pq.write_table(t, f, row_group_size=4, **opt)
    s = hashlib.sha256(f.read_bytes()).hexdigest()
    c2 = json.loads((d / "c2_documente.json").read_text(encoding="utf-8"))
    c2 = {"sha256_parquet": s, **c2}
    (d / "c2_documente.json").write_text(json.dumps(c2, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return d, f, s


# pyarrow 27 scrie pagini v2 dacă nu i se cere altceva: `zstd` are pagini v2; paginile v1 doar în `v1` (pagini.py le numără)
cazuri = {
    "v1": (randuri(), dict(compression="zstd", data_page_version="1.0")),
    "zstd": (randuri(), dict(compression="zstd")),
    "v2": (randuri(), dict(compression="snappy", data_page_version="2.0", use_dictionary=["id"])),
    "gzip": (randuri(), dict(compression="gzip")),
    "lipsa": (randuri(fara="doc-50-1"), dict(compression="zstd")),
    "gol": (randuri(gol="doc-50-2"), dict(compression="zstd")),
}
for nume, (rows, opt) in cazuri.items():
    d, f, s = scrie(nume, rows, **opt)
    alege_fineweb.SHA256_PARQUET = s
    out = osr.parent / f"_ref_{nume}"
    shutil.rmtree(out, ignore_errors=True)
    try:
        cod = construieste.main(["--examen", str(d), "--parquet", str(f), "--iesire", str(out)])
    except SystemExit as e:
        cod = f"SystemExit: {e}"
    except Exception as e:  # noqa: BLE001 (ce face Python la un text lipsă)
        cod = f"{type(e).__name__}"
    c2 = out / "itemi_c2.jsonl"
    print(f"{nume}: {f.stat().st_size} octeti, sha256 {s}; construieste.py: {cod}"
          + (f"; itemi_c2.jsonl {hashlib.sha256(c2.read_bytes()).hexdigest()}" if c2.exists() else ""))
    shutil.rmtree(out, ignore_errors=True)
