"""Măsurători pentru WIKI-NOU.md §5 (e25-pachete, runda a noua): pe cele trei fluxuri de probă și pe indexul arhivei.
(1) Cât din fiecare flux e articol (ns 0, fără redirecționare) și cât text curățat dă un articol nou.
(2) Paginile vechi (id în W2): ce parte din paragrafele textului nou (scos cu extractorul simplu de probă) se regăsesc
    întocmai în textul W2 al aceluiași id — adică dacă „textul nou din articolele vechi” se poate afla pe paragrafe.
(3) Din index: câte pagini fără prefix de spațiu de nume au id peste cel mai mare id din W2.
    python3.12 -I masura_wiki_nou.py <dosar dump> <dosar W2> <depozitul Kronos> <pylib>
"""
from __future__ import annotations

import sys
from pathlib import Path

dump, w2d, kronos = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, sys.argv[4])
sys.path.insert(1, str(kronos))
sys.path.insert(2, str(Path(__file__).parent))
sys.argv = [sys.argv[0], str(dump), str(w2d), "/dev/null", str(kronos), sys.argv[4]]
import pyarrow.parquet as pq  # noqa: E402

from unelte.curata_date_ws import normalizeaza  # noqa: E402

# extractorul și cititorul de pagini din bucata_wiki_nou.py (fără să scrie nimic)
src = (Path(__file__).parent / "bucata_wiki_nou.py").read_text(encoding="utf-8")
cod = src.split("art = []")[0]
g: dict = {"__name__": "m"}
exec(compile(cod.replace('aur.mkdir(parents=True, exist_ok=True)', ''), "bucata_wiki_nou.py", "exec"), g)
pagini, text_din_wikitext = g["pagini"], g["text_din_wikitext"]

W2_MAX = 0
w2 = {}
for f in sorted(w2d.glob("train-*.parquet")):
    t = pq.read_table(f, columns=["id", "text"])
    for i, tx in zip(t.column("id").to_pylist(), t.column("text").to_pylist()):
        w2[i] = tx
        W2_MAX = max(W2_MAX, int(i))
for f in sorted(dump.glob("s_*.bz2"), key=lambda p: int(p.stem[2:])):
    tot = ns0 = red = 0
    noi_lung, vechi_par, vechi_gasite = [], 0, 0
    for p in pagini(f):
        tot += 1
        if p.findtext("ns") != "0":
            continue
        if p.find("redirect") is not None:
            red += 1
            continue
        ns0 += 1
        pid = p.findtext("id")
        txt = normalizeaza(text_din_wikitext(p.find("revision").findtext("text") or ""))[0]
        if pid in w2:
            vechi = {x.strip() for x in normalizeaza(w2[pid])[0].split("\n") if x.strip()}
            par = [x.strip() for x in txt.split("\n") if len(x.strip()) >= 80]
            vechi_par += len(par)
            vechi_gasite += sum(1 for x in par if x in vechi)
        elif len(txt) >= 300:
            noi_lung.append(len(txt.encode("utf-8")))
    print(f"{f.name}: pagini {tot}, ns0 articole {ns0}, redirecționări ns0 {red}, noi ≥300 litere {len(noi_lung)}"
          f" (medie {sum(noi_lung) // max(1, len(noi_lung))} octeți), vechi: paragrafe ≥80 {vechi_par},"
          f" găsite întocmai în W2 {vechi_gasite}")
NS = ("Wikipedia:", "Format:", "Categorie:", "Fișier:", "Portal:", "Modul:", "MediaWiki:", "Ajutor:", "Proiect:",
      "Draft:", "TimedText:", "Utilizator:")
n = sum(1 for r in (dump / "index.txt").open(encoding="utf-8")
        if int(r.split(":", 2)[1]) > W2_MAX and not r.split(":", 2)[2].startswith(NS))
print("W2: articole", len(w2), "id maxim", W2_MAX, "· index: pagini fără prefix cu id > maxim", n)
