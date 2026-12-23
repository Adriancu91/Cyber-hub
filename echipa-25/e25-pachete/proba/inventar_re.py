"""Inventarul expresiilor regulate (`re`) din lanțul conversației Kronos (C1–C3), scris de e25-pachete (23 dec 2026).

Citește fișierele Python ale lui Kronos (doar citire, cu `ast`: nu le importă, nu le rulează) și scoate:
- fiecare apel `re.<funcție>(<tipar>, ...)` și fiecare `re.compile(<tipar>, ...)`, cu fișierul, rândul și steagurile;
- tiparele care nu sunt scrise întregi în cod (f-string, lipite din variabile) = „dinamice”, cu locul lor;
- pentru tiparele scrise întregi: piesele de limbaj folosite, după analizorul lui Python (`re._parser`, Python 3.12).

    python3.12 -I inventar_re.py <clona cyberspace> <fișierul JSON de ieșire>
"""
from __future__ import annotations

import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path

FISIERE = ["unelte/conversatie_wikipedia.py", "unelte/conversatie_text.py", "unelte/conversatie_tipuri.py",
           "unelte/romana_raspunsuri.py", "unelte/genereaza_conversatie.py", "unelte/ortografie_ro.py",
           "unelte/conversatie_chat.py", "module/model_conversatie.py"]
FUNCTII = {"compile", "search", "match", "fullmatch", "sub", "subn", "split", "findall", "finditer", "escape"}
STEAGURI = {"I": re.I, "IGNORECASE": re.I, "S": re.S, "DOTALL": re.S, "M": re.M, "MULTILINE": re.M, "X": re.X,
            "VERBOSE": re.X, "A": re.A, "ASCII": re.A, "U": re.U, "UNICODE": re.U}


def steaguri(nod: ast.AST | None) -> int | None:
    if nod is None:
        return 0
    if isinstance(nod, ast.Attribute) and isinstance(nod.value, ast.Name) and nod.value.id == "re":
        return STEAGURI.get(nod.attr)
    if isinstance(nod, ast.BinOp) and isinstance(nod.op, ast.BitOr):
        a, b = steaguri(nod.left), steaguri(nod.right)
        return None if a is None or b is None else a | b
    return None


def literal(nod: ast.AST) -> str | None:
    """Textul tiparului dacă e scris întreg în cod (inclusiv șiruri lipite implicit, care în ast sunt deja unul)."""
    if isinstance(nod, ast.Constant) and isinstance(nod.value, str):
        return nod.value
    if isinstance(nod, ast.BinOp) and isinstance(nod.op, ast.Add):
        a, b = literal(nod.left), literal(nod.right)
        return None if a is None or b is None else a + b
    return None


def piese(tipar: str, st: int) -> list[str]:
    from re import _constants as C, _parser as P

    gasite: set[str] = set()

    def umbla(sub):
        for op, av in sub:
            nume = str(op)
            if op is C.IN:
                for o2, a2 in av:
                    gasite.add(f"IN:{o2}" + (f":{a2}" if o2 is C.CATEGORY else ""))
                continue
            if op is C.AT:
                gasite.add(f"AT:{av}")
                continue
            if op is C.CATEGORY:
                gasite.add(f"CATEGORY:{av}")
                continue
            if op in (C.MAX_REPEAT, C.MIN_REPEAT, C.POSSESSIVE_REPEAT):
                lo, hi, s = av
                gasite.add(f"{nume}")
                umbla(s)
                continue
            if op is C.SUBPATTERN:
                grup, add, dele, s = av
                gasite.add("SUBPATTERN" + (":captura" if grup else ":fara_captura") + (":steaguri_locale" if add or dele else ""))
                umbla(s)
                continue
            if op is C.BRANCH:
                gasite.add("BRANCH")
                for s in av[1]:
                    umbla(s)
                continue
            if op in (C.ASSERT, C.ASSERT_NOT):
                directie, s = av
                gasite.add(f"{nume}:{'inainte' if directie == 1 else 'inapoi'}")
                umbla(s)
                continue
            if op is C.GROUPREF_EXISTS:
                gasite.add(nume)
                continue
            if op is C.ATOMIC_GROUP:
                gasite.add(nume)
                umbla(av)
                continue
            gasite.add(nume)

    umbla(P.parse(tipar, st))
    return sorted(gasite)


def main() -> int:
    clona, iesire = Path(sys.argv[1]), Path(sys.argv[2])
    tipare, dinamice, apeluri = [], [], Counter()
    for rel in FISIERE:
        cod = (clona / rel).read_text(encoding="utf-8")
        for nod in ast.walk(ast.parse(cod)):
            if not (isinstance(nod, ast.Call) and isinstance(nod.func, ast.Attribute)):
                continue
            f = nod.func
            if isinstance(f.value, ast.Name) and f.value.id == "re" and f.attr in FUNCTII:
                apeluri[f"re.{f.attr}"] += 1
                if f.attr == "escape" or not nod.args:
                    continue
                arg_st = nod.args[2] if f.attr in ("search", "match", "fullmatch", "findall", "finditer") and len(nod.args) > 2 \
                    else nod.args[1] if f.attr == "compile" and len(nod.args) > 1 else None
                for k in nod.keywords:
                    if k.arg == "flags":
                        arg_st = k.value
                if f.attr in ("sub", "subn") and len(nod.args) > 4:
                    arg_st = nod.args[4]
                if f.attr == "split" and len(nod.args) > 3:
                    arg_st = nod.args[3]
                t, st = literal(nod.args[0]), steaguri(arg_st)
                loc = f"{rel}:{nod.lineno}"
                if t is None or st is None:
                    seg = ast.get_source_segment(cod, nod.args[0])
                    dinamice.append({"loc": loc, "functie": f.attr, "cod": seg[:160], "cod_intreg": seg,
                                     "steaguri": st})
                    continue
                tipare.append({"loc": loc, "functie": f.attr, "tipar": t, "steaguri": st, "piese": piese(t, st)})
            elif f.attr in FUNCTII - {"compile", "escape"}:
                apeluri[f"<compilat>.{f.attr}"] += 1
    # a doua trecere: tiparele compilate la nivel de modul, cu tot cu cele dinamice (importul doar definește funcții și
    # constante; nu rulează nicio unealtă)
    sys.path.insert(0, str(clona))
    import importlib
    compilate = []
    for rel in FISIERE:
        try:
            mod = importlib.import_module(rel[:-3].replace("/", "."))
        except ImportError as e:  # model_conversatie cere torch: îi rămân doar tiparele scrise întregi
            compilate.append({"modul": rel, "neimportat": str(e)})
            continue
        for nume, v in vars(mod).items():
            if isinstance(v, re.Pattern):
                compilate.append({"modul": rel, "nume": nume, "tipar": v.pattern, "steaguri": v.flags & ~re.U,
                                  "piese": piese(v.pattern, 0)})
    # dinamicele din funcții (un f-string sau un nume de constantă a modulului): se evaluează în spațiul modulului
    moduri = {rel: sys.modules.get(rel[:-3].replace("/", ".")) for rel in FISIERE}
    for d in dinamice:
        rel = d["loc"].split(":")[0]
        mod = moduri.get(rel)
        try:
            d["tipar"] = eval("(" + d["cod_intreg"] + ")", vars(mod)) if mod else None
        except Exception as e:  # o variabilă locală a funcției: rămâne nerezolvat
            d["tipar"] = None
            d["eroare"] = type(e).__name__
        del d["cod_intreg"]
    for t in tipare:
        t["steaguri_efective"] = re._parser.parse(t["tipar"], t["steaguri"]).state.flags & ~re.U
    toate = Counter(p for t in tipare for p in t["piese"])
    toate_c = Counter(p for t in compilate for p in t.get("piese", []))
    st = Counter(t["steaguri"] for t in tipare)
    json.dump({"python": sys.version.split()[0], "fisiere": FISIERE, "tipare_scrise": len(tipare),
               "tipare_dinamice": len(dinamice), "apeluri": dict(sorted(apeluri.items())),
               "steaguri": {str(k): v for k, v in sorted(st.items())}, "piese": dict(sorted(toate.items())),
               "tipare": tipare, "dinamice": dinamice,
               "compilate_la_modul": len(compilate), "piese_compilate": dict(sorted(toate_c.items())),
               "steaguri_compilate": dict(Counter(str(t["steaguri"]) for t in compilate if "steaguri" in t)), "compilate": compilate}, iesire.open("w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"compilate": len(compilate), "piese_compilate": dict(sorted(toate_c.items())),
                      "steaguri_compilate": dict(Counter(str(t["steaguri"]) for t in compilate if "steaguri" in t)),
                      "steaguri_efective": dict(Counter(t["steaguri_efective"] for t in tipare)),
                      "scrise": len(tipare), "dinamice": len(dinamice), "piese": dict(sorted(toate.items())),
                      "steaguri": dict(st), "apeluri": dict(apeluri)}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
