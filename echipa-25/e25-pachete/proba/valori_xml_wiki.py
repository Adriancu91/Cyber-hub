"""Aurul cititorului XML `pachet_kronos::xml_wiki` (runda a zecea), scris de e25-pachete: paginile fiecărui flux citite cu
`xml.etree.ElementTree` din biblioteca standard a lui Python 3.12 (cititorul obișnuit, nu o unealtă Kronos).
Scrie `<ieșire>/pagini_<flux>.tsv`: id, ns, titlul redirecționării (sau „-”), mărimea textului în octeți UTF-8,
SHA-256 al textului, titlul — câte o pagină pe rând, în ordinea din flux.
    python3.12 -I valori_xml_wiki.py <dosar cu s_*.bz2> <ieșire>
"""
import bz2
import hashlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

d, o = Path(sys.argv[1]), Path(sys.argv[2])
for f in sorted(d.glob("s_*.bz2")):
    x = bz2.decompress(f.read_bytes()).decode("utf-8")
    rad = ET.fromstring("<r>" + x.replace("</mediawiki>", "") + "</r>")
    rand = []
    for p in rad.iter("page"):
        r = p.find("redirect")
        t = (p.find("revision").findtext("text") or "").encode("utf-8")
        rand.append("\t".join([p.findtext("id"), p.findtext("ns"), "-" if r is None else r.get("title"), str(len(t)),
                               hashlib.sha256(t).hexdigest(), p.findtext("title")]))
    (o / f"pagini_{f.stem}.tsv").write_text("".join(r + "\n" for r in rand), encoding="utf-8", newline="\n")
    print(f.name, len(rand))
