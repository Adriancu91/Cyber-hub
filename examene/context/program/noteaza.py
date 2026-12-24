"""Notează examenul de context lung din biții scoși de unealta Kronos. Determinist, pe procesor, fără alt AI.

    python noteaza.py --itemi itemi/ --raspunsuri biti_model.jsonl [--excluse scurgeri_context.json]
                      [--examen ../EXAMEN] [--iesire nota.json] [--doar-c1]

`--excluse`: ieșirea lui `scurgeri.py`; grupurile atinse de scurgeri nu intră în notă (nici în numărători).

`biti_model.jsonl`: un rând pe item, {"id": ..., "biti": <suma biților răspunsului dat promptul>, "octeti": <octeții
UTF-8 ai răspunsului>}. Refuză (cod 2) dacă: o sumă din MANIFEST nu se potrivește, lipsește vreun id, apare un id
necunoscut, `octeti` nu e lungimea răspunsului, sau un `biti` nu e un număr finit ≥ 0.
Refuză (cod 2) și dacă lipsește `itemi_c1.jsonl`, sau dacă lipsește ori e gol `itemi_c2.jsonl` — altfel C2 și C3 ar ieși
goale fără niciun semn (nota centrului la C-205, 23 dec 19:50). Doar C1, anume: `--doar-c1` (C2 / C3 nu se citesc deloc,
iar nota scrie la `nenotate` de ce lipsesc — o notă fără C2 nu înseamnă „fără câștig”).

Notele:
- C1 (Belebele): pe fiecare condiție, partea de întrebări la care varianta corectă are cei mai puțini biți pe octet
  (egalitate → varianta cu indicele mai mic). Ghicitul = 0,25. `pierdere_<K>` = C1(aproape_K) − C1(departe_K).
- C2 (text lung): biți pe octet pe ținte, la fiecare context; `castig_<K>` = bpb(k1000) − bpb(k<K>) (> 0 = ajută).
- C3 (nume reapărute departe): la fel, doar pe numele care apar numai departe în urmă.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import CONTEXTE_C2, LUNGIMI_C1, citeste_jsonl, sha256_fisier  # noqa: E402


class Refuz(Exception):
    pass


def verifica_manifest(examen: Path, itemi: Path) -> None:
    m = json.loads((examen / "MANIFEST.json").read_text(encoding="utf-8"))
    for nume, info in m["fisiere"].items():
        if sha256_fisier(examen / nume) != info["sha256"]:
            raise Refuz(f"{nume}: altă sumă decât în MANIFEST")
    for nume, info in m["desfacute"].items():
        cale = itemi / nume
        if cale.exists() and sha256_fisier(cale) != info["sha256"]:
            raise Refuz(f"{nume}: altă sumă decât în MANIFEST (desfacute)")


MOTIV_DOAR_C1 = "nenotat: cerut anume doar C1 (--doar-c1); lipsa notei NU înseamnă „fără câștig”"


def incarca(itemi_dir: Path, raspunsuri: Path, doar_c1: bool = False) -> tuple[list[dict], dict[str, dict]]:
    if not (itemi_dir / "itemi_c1.jsonl").exists():
        raise Refuz(f"lipsește {itemi_dir / 'itemi_c1.jsonl'} (pasul 2 din README)")
    itemi = citeste_jsonl(itemi_dir / "itemi_c1.jsonl")
    if not itemi:
        raise Refuz("itemi_c1.jsonl e gol")
    if not doar_c1:
        c2 = itemi_dir / "itemi_c2.jsonl"
        if not c2.exists():
            raise Refuz(f"lipsește {c2}: C2 și C3 nu se pot nota. Fă-l cu pasul 2 din README (FineWeb-2) "
                        "sau cere anume doar C1 cu --doar-c1")
        de_c2 = citeste_jsonl(c2)
        if not any(i.get("examen") in ("C2", "C3") for i in de_c2):
            raise Refuz(f"{c2} nu are niciun item C2 / C3")
        itemi += de_c2
    biti = {}
    for r in citeste_jsonl(raspunsuri):
        if r["id"] in biti:
            raise Refuz(f"id dublu în răspunsuri: {r['id']}")
        biti[r["id"]] = r
    stiute = {i["id"] for i in itemi}
    if set(biti) - stiute:
        raise Refuz(f"id-uri necunoscute: {sorted(set(biti) - stiute)[:3]}")
    for i in itemi:
        r = biti.get(i["id"])
        if r is None:
            raise Refuz(f"lipsește id-ul {i['id']}")
        if int(r["octeti"]) != len(i["raspuns"].encode("utf-8")):
            raise Refuz(f"{i['id']}: octeti={r['octeti']}, răspunsul are {len(i['raspuns'].encode('utf-8'))}")
        b = float(r["biti"])
        if not math.isfinite(b) or b < 0:
            raise Refuz(f"{i['id']}: biti={r['biti']}")
    return itemi, biti


def baza_grup(i: dict) -> str:
    """Grupul de scurgeri: la C1 întrebarea (c1-0001), la C2/C3 grupul întreg."""
    return i["grup"].rsplit("-", 1)[0] if i["examen"] == "C1" else i["grup"]


def noteaza(itemi: list[dict], biti: dict[str, dict], excluse: set[str] = frozenset()) -> dict:
    nota: dict = {"C1": {}, "C2": {}, "C3": {}, "grupuri_scoase": len(excluse)}
    itemi = [i for i in itemi if baza_grup(i) not in excluse]
    grupuri: dict[str, list[dict]] = defaultdict(list)
    for i in itemi:
        if i["examen"] == "C1":
            grupuri[i["grup"]].append(i)
    pe_cond: dict[str, list[int]] = defaultdict(list)
    for g, rand in grupuri.items():
        rand.sort(key=lambda i: i["varianta"])
        bpb = [float(biti[i["id"]]["biti"]) / max(1, int(biti[i["id"]]["octeti"])) for i in rand]
        ales = min(range(len(bpb)), key=lambda v: (bpb[v], v))
        pe_cond[rand[0]["conditie"]].append(int(rand[ales]["corect"]))
    for cond in sorted(pe_cond):
        v = pe_cond[cond]
        p = sum(v) / len(v)
        nota["C1"][cond] = {"corecte": round(p, 4), "n": len(v), "eroare_standard": round(math.sqrt(p * (1 - p) / len(v)), 4)}
    for k in LUNGIMI_C1:
        a, d = nota["C1"].get(f"aproape_{k}"), nota["C1"].get(f"departe_{k}")
        if a and d:
            nota["C1"][f"pierdere_{k}"] = round(a["corecte"] - d["corecte"], 4)
    for ex in ("C2", "C3"):
        suma: dict[str, list[float]] = defaultdict(lambda: [0.0, 0])
        for i in itemi:
            if i["examen"] == ex:
                s = suma[i["conditie"]]
                s[0] += float(biti[i["id"]]["biti"])
                s[1] += int(biti[i["id"]]["octeti"])
        for cond, (b, o) in sorted(suma.items()):
            nota[ex][cond] = {"bpb": round(b / o, 4), "octeti": o}
        baza = nota[ex].get(f"k{min(CONTEXTE_C2)}")
        for k in CONTEXTE_C2[1:]:
            if baza and f"k{k}" in nota[ex]:
                nota[ex][f"castig_{k}"] = round(baza["bpb"] - nota[ex][f"k{k}"]["bpb"], 4)
    return nota


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--itemi", type=Path, required=True)
    p.add_argument("--raspunsuri", type=Path, required=True)
    p.add_argument("--examen", type=Path, default=Path(__file__).resolve().parent.parent / "EXAMEN")
    p.add_argument("--iesire", type=Path)
    p.add_argument("--excluse", type=Path, help="ieșirea lui scurgeri.py")
    p.add_argument("--doar-c1", action="store_true", help="notează doar C1; C2 / C3 trec la „nenotate”")
    a = p.parse_args(argv)
    excluse = set(json.loads(a.excluse.read_text(encoding="utf-8"))["excluse"]) if a.excluse else set()
    try:
        verifica_manifest(a.examen, a.itemi)
        nota = noteaza(*incarca(a.itemi, a.raspunsuri, a.doar_c1), excluse)
        if a.doar_c1:
            nota["nenotate"] = {"C2": MOTIV_DOAR_C1, "C3": MOTIV_DOAR_C1}
    except Refuz as e:
        print(f"REFUZ: {e}", file=sys.stderr)
        return 2
    text = json.dumps(nota, ensure_ascii=False, indent=1)
    if a.iesire:
        a.iesire.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
