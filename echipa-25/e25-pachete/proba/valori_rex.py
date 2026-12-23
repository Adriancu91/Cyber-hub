"""Datele de aur pentru motorul de expresii regulate al crate-ului (`pachet_kronos::rex`), scrise de e25-pachete.

Doar biblioteca standard a lui Python 3.12. Intră: inventarul tiparelor (ieșirea lui `inventar_re.py`) și textele
Wikipedia curățate din `pachet_kronos/tests/aur/curatare/wikipedia_ro/antrenare.txt` (CC BY-SA 3.0 + GFDL, deja în hub).
Ies, în `pachet_kronos/tests/aur/rex/`:
- `texte.json`  — textele probei (lista), în ordine;
- `tipare.jsonl` — pe rând: tiparul, steagurile, SHA-256 al rezultatelor pe toate textele, câte texte au o potrivire.

Rezultatele unui tipar pe un text (forma pe care o refac și testele Rust, rând cu rând):
    <i>|<finditer>|m:<match>|f:<fullmatch>|s:<sub>|p:<split>\n
- <finditer>: potrivirile despărțite de ';', fiecare = intervalele tuturor grupurilor (0..n) „s,e” despărțite de ' ',
  „-1,-1” pentru un grup care nu participă; indicii sunt în caractere (puncte de cod), ca în Python;
- <match>, <fullmatch>: la fel, pentru o singură potrivire, sau 'N';
- <sub>: `p.sub(r"[\\g<0>]", text)`, apoi, dacă are grupuri, '\x1d' + `p.sub(r"<\\1>", text)`;
- <split>: bucățile lui `p.split(text)` despărțite de '\x1f', None = '\x1e'.

    python3.12 -I valori_rex.py <inventar.json> <dosarul crate-ului>
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

PROPOZITII = re.compile(r"(?<=[.!?])\s+(?=[A-ZĂÂÎȘȚ„])")  # ca `_PROPOZITII` din conversatie_wikipedia.py
# Cazuri rare scrise de noi (nu din vreo sursă): textul gol, capetele de rând, literele cu mai multe forme mici / mari,
# cifre din alte alfabete, sublinierea, sedilele.
RARE = ["", "\n", "a\n", "\n\n", " ", "x", "_", "__init__", "Ana are mere.\n", "ANA ARE MERE", "ana\nare\nmere\n",
        "Douăzeci Turnee și CINCIZECI de ani", "DE, DIN. LA; CU: ÎN! PE?", "Istanbul İstanbul ıstanbul ISTANBUL",
        "ſtrada Strada STRADA", "Kelvin K K", "ΣΊΣΥΦΟΣ σίσυφος ς σ Σ", "٣٤ ١٢ 12 ۱۲ १२", "ş ţ Ş Ţ ș ț Ș Ț",
        "Întrebare: Ce este X?\nRăspuns: X este un sat.", "1. Î: ceva\nR: altceva\n", "GRADE: 7\nREASON: bun",
        "Nota: 10\nMOTIV: așa", "- Întrebare: prima\n- Întrebare: a doua\n", "(n. 15 ianuarie 1850, Botoșani – d. 1889)",
        "Ion Creangă (1837 – 1889) a fost un scriitor român.", "cel de-al 52-lea sezon a celei", "„” () «» \"\"",
        "ComitatulWestchester este din.", "25 turnee 1999 de ani 120 km 3,5 milioane locuitori", "a lui. și-a s-au",
        "Râul Mureș este un afluent de stânga al râului Tisa.", "a  b\t\tc\u00a0d\u2003e", "...!!!???", "ăâîșț ĂÂÎȘȚ",
        "x" * 300, "ab" * 50 + "\n", "Ce este un lac?  Un lac este o apă.   Da!", "pe 1 ianuarie 2000, la 12:30",
        "județul Cluj-Napoca, comuna Florești, raionul Orhei", "a fost regizat de Sergiu Nicolaescu în 1969",
        "pe ſub dın Kelvin, DIN ſat; La ıaşi.", "ΣΑΣ σας", "ultimul rând\n", "x\ny\n", "\nx", "  \n  "]
# Tipare de stres scrise de noi (nu din Kronos), pentru regulile pe care tiparele din inventar le ating rar.
STRES = [(r"a*", 0), (r"a*?", 0), (r"x*", 0), (r"", 0), (r"$", 0), (r"$", 8), (r"^", 8), (r"\b", 0), (r"\B", 0),
         (r"\w*", 0), (r"(a|ab)(c|bcd)(d*)", 0), (r"(?:a|)*", 0), (r"(a*)*b", 0), (r"(a|b)*?c", 0), (r"(\s*)+$", 0),
         (r"(?:(\w)|-)+", 0), (r"(?<=a)b", 0), (r"(?<!\w)\w", 0), (r"(?=(\w+))\w", 0), (r"(?!a)\w", 0),
         (r"(?i)din", 0), (r"(?i)[a-zăâîșț]+", 0), (r"(?i)σ", 0), (r"(?i)ſ|k", 0), (r"(?i)[^a-z]", 0), (r"[A-Z]", 2),
         (r"\d+", 0), (r"\D\S\W", 0), (r".", 16), (r".$", 0), (r"\w+$", 0), (r"\s*$", 0), (r"(x)?y|z", 0),
         (r"(?:ab){2,3}?", 0), (r"[-a]|[a-]|[]]|[^]]", 0), (r"\(n\.|\.\s*", 0), (r"(?P<n>\w)(?P<m>\w)?", 0),
         (r"x{2}|\d{1,}|e{,2}|{|a{x", 0), (r"^$", 8), (r"\A\w|\w\Z", 0)]


def spans(m: re.Match | None) -> str:
    if m is None:
        return "N"
    return " ".join(f"{m.start(g)},{m.end(g)}" for g in range(m.re.groups + 1))


def rezultate(p: re.Pattern, texte: list[str]) -> tuple[str, int]:
    h = hashlib.sha256()
    cu = 0
    for i, t in enumerate(texte):
        toate = list(p.finditer(t))
        cu += bool(toate)
        sub = p.sub(r"[\g<0>]", t)
        if p.groups:
            sub += "\x1d" + p.sub(r"<\1>", t)
        split = "\x1f".join("\x1e" if x is None else x for x in p.split(t))
        rand = (f"{i}|{';'.join(spans(m) for m in toate)}|m:{spans(p.match(t))}|f:{spans(p.fullmatch(t))}"
                f"|s:{sub}|p:{split}\n")
        h.update(rand.encode("utf-8", "surrogatepass"))
    return h.hexdigest(), cu


def main() -> int:
    inv = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    crate = Path(sys.argv[2])
    tipare: dict[tuple[str, int], str] = {}
    for t in inv["tipare"]:
        tipare.setdefault((t["tipar"], t["steaguri"]), t["loc"])
    for t in inv["compilate"]:
        if "tipar" in t:
            tipare.setdefault((t["tipar"], int(t["steaguri"])), f"{t['modul']}:{t['nume']}")
    for t in inv["dinamice"]:
        if t.get("tipar"):
            tipare.setdefault((t["tipar"], t["steaguri"]), t["loc"])
    text = (crate / "tests/aur/curatare/wikipedia_ro/antrenare.txt").read_text(encoding="utf-8")
    texte: list[str] = list(RARE)
    for articol in text.split("\n<|endoftext|>\n"):
        if not articol.strip():
            continue
        texte.append(articol[:1500])
        paragraf = articol.split("\n", 1)[0]
        texte.append(paragraf)
        texte.extend(PROPOZITII.split(paragraf)[:4])
        texte.append(paragraf[:400] + "\n")
        texte.append(paragraf[:400].upper())
    dosar = crate / "tests/aur/rex"
    dosar.mkdir(parents=True, exist_ok=True)
    (dosar / "texte.json").write_text(json.dumps(texte, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n")
    cu_potriviri = 0
    with (dosar / "tipare.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for (tipar, st), loc in sorted(tipare.items(), key=lambda kv: kv[1]):
            p = re.compile(tipar, st)
            sha, cu = rezultate(p, texte)
            cu_potriviri += cu > 0
            f.write(json.dumps({"loc": loc, "tipar": tipar, "steaguri": p.flags & ~re.U, "grupuri": p.groups,
                                "sha256": sha, "texte_cu_potriviri": cu}, ensure_ascii=False) + "\n")
    with (dosar / "tipare_stres.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for tipar, st in STRES:
            p = re.compile(tipar, st)
            sha, cu = rezultate(p, texte)
            f.write(json.dumps({"loc": "stres", "tipar": tipar, "steaguri": p.flags & ~re.U, "grupuri": p.groups,
                                "sha256": sha, "texte_cu_potriviri": cu}, ensure_ascii=False) + "\n")
    print(json.dumps({"tipare": len(tipare), "texte": len(texte), "tipare_cu_potriviri": cu_potriviri,
                      "python": sys.version.split()[0]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
