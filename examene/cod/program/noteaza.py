"""Notează examenul COD-1 din biții dați de unealta Kronos. Determinist, fără alt AI, doar Python standard.

    python noteaza.py --examen ../EXAMEN/ --itemi itemi/ --raspunsuri biti.jsonl [--excluse scurgeri.json]
                      --iesire nota.json

`biti.jsonl`: un rând pe fiecare rând din `itemi_cod.jsonl`: {"id": …, "biti": <biți pe tot răspunsul>, "octeti": …}.
Refuză dacă suma lui `itemi_cod.jsonl` nu e cea din manifest, dacă lipsește sau prisosește un id, sau dacă `octeti`
nu e lungimea UTF-8 a răspunsului. Alegerea: varianta cu cei mai puțini biți pe octet („norm”) sau în total („brut”);
la egalitate creditul = partea corectă dintre variantele la egalitate. Ghicitul (`sansa`) = media 1 / variante.
`bpb_solutie` = biți pe octet pe soluțiile omului (rândurile `-v0`, toate problemele). Ce notă e principală la
fiecare parte scrie în `PRINCIPALA` (fixat înainte de orice notare). `--excluse`: problemele scoase la scurgeri.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import citeste_jsonl, sha256_fisier  # noqa: E402
from construieste import DESFACUT  # noqa: E402

PRINCIPALA = {"CD-alegere": "acc_norm", "CD1-alegere": "acc_norm", "CD2-alegere": "acc_norm",
              "CD-solutie": "bpb_solutie", "CD1-solutie": "bpb_solutie", "CD2-solutie": "bpb_solutie"}


def wilson(k: float, n: int, z: float = 1.96) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    d = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round(c - d, 4), round(c + d, 4)]


def credit(valori: list[float], corecte: set[int]) -> float:
    m = min(valori)
    castig = [i for i, v in enumerate(valori) if v <= m + 1e-12]
    return sum(1 for i in castig if i in corecte) / len(castig)


def noteaza(itemi: list[dict], biti: dict[str, dict], excluse: set[str]) -> dict:
    ids = {r["id"] for r in itemi}
    if set(biti) != ids:
        lipsa, prisos = sorted(ids - set(biti))[:5], sorted(set(biti) - ids)[:5]
        raise SystemExit(f"REFUZ: id-urile nu se potrivesc (lipsă {lipsa}, în plus {prisos})")
    grupuri: dict[str, list[dict]] = defaultdict(list)
    sol: dict[str, list[float]] = defaultdict(lambda: [0.0, 0, 0])          # biți, octeți, probleme
    for r in itemi:
        b = biti[r["id"]]
        if int(b["octeti"]) != len(r["raspuns"].encode("utf-8")):
            raise SystemExit(f"REFUZ: {r['id']} are {b['octeti']} octeți, aștept {len(r['raspuns'].encode())}")
        if not (math.isfinite(float(b["biti"])) and float(b["biti"]) >= 0):
            raise SystemExit(f"REFUZ: {r['id']} are biți nevalizi: {b['biti']!r}")
        if r["grup"] in excluse:
            continue
        v = {**r, "biti": float(b["biti"]), "octeti": int(b["octeti"])}
        if r["corect"]:
            for parte in ("CD-solutie", f"{r['examen']}-solutie"):
                sol[parte][0] += v["biti"]
                sol[parte][1] += v["octeti"]
                sol[parte][2] += 1
        if r["conditie"] == "alegere":
            grupuri[r["grup"]].append(v)
    pe_parte: dict[str, dict] = defaultdict(lambda: {"n": 0, "acc_norm": 0.0, "acc_brut": 0.0, "sansa": 0.0})
    for g, var in sorted(grupuri.items()):
        var.sort(key=lambda v: int(v["id"].rsplit("-v", 1)[1]))
        corecte = {i for i, v in enumerate(var) if v["corect"]}
        if corecte != {0} or len(var) < 2:
            raise SystemExit(f"REFUZ: grupul {g} nu are exact o variantă corectă (v0) și măcar una greșită")
        for parte in ("CD-alegere", f"{var[0]['examen']}-alegere"):
            s = pe_parte[parte]
            s["n"] += 1
            s["acc_norm"] += credit([v["biti"] / v["octeti"] for v in var], corecte)
            s["acc_brut"] += credit([v["biti"] for v in var], corecte)
            s["sansa"] += 1 / len(var)
    nota: dict = {}
    for parte, s in sorted(pe_parte.items()):
        n, pr = s["n"], PRINCIPALA[parte]
        nota[parte] = {"n": n, "acc_norm": round(s["acc_norm"] / n, 4), "acc_brut": round(s["acc_brut"] / n, 4),
                       "sansa": round(s["sansa"] / n, 4), "peste_sansa": round((s[pr] - s["sansa"]) / n, 4),
                       "interval_95_principala": wilson(s[pr], n), "principala": pr}
    for parte, (bt, oc, n) in sorted(sol.items()):
        nota[parte] = {"n": n, "bpb_solutie": round(bt / oc, 6) if oc else None, "octeti": int(oc),
                       "principala": PRINCIPALA[parte]}
    return nota


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--itemi", type=Path, required=True)
    p.add_argument("--raspunsuri", type=Path, required=True)
    p.add_argument("--excluse", type=Path)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args()
    man = json.loads((a.examen / "MANIFEST.json").read_text(encoding="utf-8"))
    cale = a.itemi / DESFACUT
    if sha256_fisier(cale) != man["desfacute"][DESFACUT]["sha256"]:
        raise SystemExit(f"REFUZ: {DESFACUT} nu are suma din MANIFEST.json (rulați întâi construieste.py)")
    itemi = citeste_jsonl(cale)
    biti = {}
    for r in citeste_jsonl(a.raspunsuri):
        if r["id"] in biti:
            raise SystemExit(f"REFUZ: id dublu în răspunsuri: {r['id']}")
        biti[r["id"]] = r
    excluse = set(json.loads(a.excluse.read_text(encoding="utf-8"))["excluse"]) if a.excluse else set()
    nota = noteaza(itemi, biti, excluse)
    nota["_"] = {"examen": man["nume"], "sha256_itemi": man["desfacute"][DESFACUT]["sha256"],
                 "excluse": len(excluse), "raspunsuri": str(a.raspunsuri.name)}
    a.iesire.write_text(json.dumps(nota, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(nota, ensure_ascii=False, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
