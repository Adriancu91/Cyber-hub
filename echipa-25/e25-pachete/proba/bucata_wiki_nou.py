"""Bucata de probă pentru `pachet_kronos::wiki_nou` (runda a noua, partea 2), scrisă de e25-pachete. Doar biblioteca
standard a lui Python 3.12 + pyarrow (citirea copiei W2). Intrări (în afara hub-ului):
  <dosar dump>: trei fluxuri bz2 din `rowiki-latest-pages-articles-multistream.xml.bz2` (dumps.wikimedia.org, 1 dec 2026),
                luate cu cereri pe interval de octeți după indexul multistream: `s_<poziție>.bz2`;
  <dosar W2>:   `train-0000{0,1}.parquet` din `wikimedia/wikipedia` `20231101.ro` (copia W2; SHA-256 3caae45c…, c8ee8de1…).
Scrie în `<crate>/tests/aur/wiki_nou/`:
  articole.jsonl  — paginile din spațiul principal (ns 0), fără redirecționări (textul celor cu id-ul în W2 tăiat la
                    200 de litere: sunt sărite după id), cu textul scos din wikitext de un
                    extractor SIMPLU scris aici (nu e extractorul folosit pentru W2: doar ca intrare de probă), plus
                    câteva cazuri scrise de noi (marcate cu id-uri „p…”);
  w2_id_titlu.tsv — rândurile (id, titlu) din W2 pentru paginile din bucată (după id sau titlu);
  w2_curat.txt    — textul curățat (ca `wikipedia_ro`) al câtorva articole W2, pentru amprente;
  ferit.txt       — texte „de ferit” de PROBĂ (nu examene): un articol W2, o frază dintr-un articol nou, text scris de noi;
  deoparte.txt    — două titluri de probă alese de noi (nu lista lui Kronos).
    python3.12 -I bucata_wiki_nou.py <dosar dump> <dosar W2> <crate> <depozitul Kronos> <pylib cu pyarrow>
"""
from __future__ import annotations

import bz2
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

dump, w2d, crate, kronos = (Path(a) for a in sys.argv[1:5])
sys.path.insert(0, sys.argv[5])
sys.path.insert(1, str(kronos))
import pyarrow.parquet as pq  # noqa: E402

from unelte.curata_date_ws import SEPARATOR, normalizeaza  # noqa: E402

aur = crate / "tests/aur/wiki_nou"
aur.mkdir(parents=True, exist_ok=True)
NS = "{http://www.mediawiki.org/xml/export-0.11/}"


def pagini(cale: Path):
    x = bz2.decompress(cale.read_bytes()).decode("utf-8")
    for p in ET.fromstring("<r>" + x.replace("</mediawiki>", "") + "</r>").iter("page"):
        yield p


def fara_sabloane(t: str) -> str:
    # scoate {{...}} și {|...|} cu imbricare (o trecere, de la stânga)
    out, i, adanc = [], 0, 0
    while i < len(t):
        d = t[i:i + 2]
        if d in ("{{", "{|"):
            adanc += 1
            i += 2
        elif adanc and d in ("}}", "|}"):
            adanc -= 1
            i += 2
        else:
            if not adanc:
                out.append(t[i])
            i += 1
    return "".join(out)


def fara_fisiere(t: str) -> str:
    # [[Fișier:...]] / [[Imagine:...]] / [[File:...]] / [[Categorie:...]] cu legături imbricate
    r = re.compile(r"\[\[(?:Fișier|Fişier|Imagine|File|Image|Categorie|Category):", re.I)
    while True:
        m = r.search(t)
        if not m:
            return t
        i, adanc = m.start(), 0
        j = i
        while j < len(t):
            if t.startswith("[[", j):
                adanc += 1
                j += 2
            elif t.startswith("]]", j):
                adanc -= 1
                j += 2
                if adanc == 0:
                    break
            else:
                j += 1
        t = t[:i] + t[j:]


def text_din_wikitext(w: str) -> str:
    """Extractorul simplu de probă (reguli scrise aici, nu cele ale copiei W2)."""
    t = re.sub(r"<!--.*?-->", "", w, flags=re.S)
    t = re.sub(r"<ref[^>/]*/>", "", t)
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = fara_sabloane(t)
    t = fara_fisiere(t)
    t = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[https?://[^\s\]]+ ([^\]]*)\]", r"\1", t)
    t = re.sub(r"\[https?://[^\]]*\]", "", t)
    t = re.sub(r"'{2,}", "", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"^=+\s*(.*?)\s*=+\s*$", r"\1", t, flags=re.M)
    t = re.sub(r"^[*#:;]+\s*", "", t, flags=re.M)
    t = t.replace("&nbsp;", " ")
    return t.strip()


art = []
for f in sorted(dump.glob("s_*.bz2"), key=lambda p: int(p.stem[2:])):
    for p in pagini(f):
        if p.findtext("ns") != "0" or p.find("redirect") is not None:
            continue
        w = p.find("revision").findtext("text") or ""
        art.append({"id": p.findtext("id"), "title": p.findtext("title"), "text": text_din_wikitext(w)})
ids, titluri = {a["id"] for a in art}, {a["title"] for a in art}

w2 = []
for f in sorted(w2d.glob("train-*.parquet")):
    t = pq.read_table(f, columns=["id", "title", "text"])
    for i, ti, tx in zip(t.column("id").to_pylist(), t.column("title").to_pylist(), t.column("text").to_pylist()):
        if i in ids or ti in titluri:
            w2.append({"id": i, "title": ti, "text": tx})
print("articole", len(art), "W2 potrivite", len(w2))

noi = [a for a in art if a["id"] not in {x["id"] for x in w2} and a["title"] not in {x["title"] for x in w2}
       and len(a["text"]) > 400]
w2_alese = sorted((x for x in w2 if len(x["text"]) > 500), key=lambda x: (len(x["text"]), x["id"]))[:3]
# cazurile scrise de noi
art.append({"id": "p1", "title": "Pagină de probă refăcută", "text": w2_alese[0]["text"]})  # text la fel ca în W2
art.append({"id": "p2", "title": w2_alese[1]["title"], "text": "Un titlu care există în W2, cu alt id. " * 12})
art.append({"id": "p3", "title": "Pagină de probă scurtă", "text": "Prea scurt."})
art.append({"id": "p4", "title": "Pagină de probă stricată", "text": "Ã®n Ã¢nc ÅŸi " * 60})
art.append({"id": "p5", "title": "Pagină de probă dublată", "text": noi[0]["text"].upper()})  # aceeași amprentă
art.append({"id": "p6", "title": "Pagină de probă cu sedile",
            "text": "Aceasta este o pagină scrisă de noi, cu sedile vechi: ş, ţ, Ş, Ţ.\r\n\r\n\r\nŞi rânduri goale.   \n" * 8})
art.append({"id": "p7", "title": "Pagină de probă de ferit",
            "text": "O pagină scrisă de noi care conține o frază din textele de ferit: Ceasul din turnul vechi bate "
                    "de treisprezece ori în fiecare noapte de iarnă. " + "Restul e text obișnuit, scris pentru probă. " * 8})
from unelte.curata_date_ws import amprenta  # noqa: E402

k = 0
while True:  # un text scris de noi care cade în validare (amprenta % 100 == 0), ca drumul validării să fie atins
    tv = f"Pagina de probă numărul {k} pentru validare: un text scris de noi, cu destule litere ca să treacă de prag. " * 5
    if int.from_bytes(amprenta(normalizeaza(tv)[0])[:4], "big") % 100 == 0:
        break
    k += 1
art.append({"id": "p8", "title": "Pagină de probă pentru validare", "text": tv})
deoparte = [noi[1]["title"], "Titlu de probă care nu apare"]
ferit = [normalizeaza(w2_alese[2]["text"])[0],
         "Ceasul din turnul vechi bate de treisprezece ori în fiecare noapte de iarnă.",
         noi[2]["text"][200:320]]

# ca bucata să încapă în hub (≤ 1 MB): textul paginilor al căror id e în W2 se taie la 200 de litere (sunt sărite
# după id, înainte de orice altă regulă, deci textul lor nu schimbă nimic)
w2_ids = {x["id"] for x in w2}
for a in art:
    if a["id"] in w2_ids:
        a["text"] = a["text"][:200]
with (aur / "articole.jsonl").open("w", encoding="utf-8", newline="\n") as o:
    for a in art:
        o.write(json.dumps(a, ensure_ascii=False) + "\n")
with (aur / "w2_id_titlu.tsv").open("w", encoding="utf-8", newline="\n") as o:
    for x in w2:
        o.write(f"{x['id']}\t{x['title']}\n")
with (aur / "w2_curat.txt").open("w", encoding="utf-8", newline="\n") as o:
    for x in w2_alese:
        o.write(f"{normalizeaza(x['text'])[0]}\n{SEPARATOR}\n")
with (aur / "ferit.txt").open("w", encoding="utf-8", newline="\n") as o:
    for x in ferit:
        o.write(f"{x}\n{SEPARATOR}\n")
(aur / "deoparte.txt").write_text("".join(t + "\n" for t in deoparte), encoding="utf-8", newline="\n")
print("noi (după id și titlu, > 400 litere)", len(noi), "deoparte", deoparte)
for n in ("articole.jsonl", "w2_id_titlu.tsv", "w2_curat.txt", "ferit.txt", "deoparte.txt"):
    print(n, (aur / n).stat().st_size)
