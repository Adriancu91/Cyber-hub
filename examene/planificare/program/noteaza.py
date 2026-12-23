"""Notează examenul PLAN-1 din biții dați de unealta Kronos. Determinist, fără alt AI, doar Python standard.

    python noteaza.py --examen ../EXAMEN/ --itemi itemi/ --raspunsuri biti.jsonl [--excluse scurgeri.json]
                      --iesire nota.json

`biti.jsonl`: un rând pe fiecare rând din `itemi_plan.jsonl`: {"id": …, "biti": <biți pe tot răspunsul>, "octeti": …}.
Refuză dacă suma lui `itemi_plan.jsonl` nu e cea din manifest, dacă lipsește sau prisosește un id, sau dacă `octeti`
nu e lungimea UTF-8 a răspunsului. Alegerea: varianta cu cei mai puțini biți pe octet („norm”) sau în total („brut”);
la egalitate între mai multe variante, creditul = partea dintre ele care e corectă. Ghicitul (`sansa`) = media
(corecte / variante). Ce notă e principală la fiecare parte scrie în `PRINCIPALA` (fixat înainte de orice notare).
`--excluse`: grupurile scoase la scurgeri (un id de item `pl1-NNNN` / `pl2-NNNN` scoate toate rândurile lui).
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

PRINCIPALA = {"PL1-urmator": "acc_norm", "PL1-ordine": "acc_brut", "PL1-pasi": "bpb_pasi",
              "PL2-drum": "acc_norm", "PL2-start": "acc_norm"}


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


def item_de(id_: str) -> str:
    return "-".join(id_.split("-")[:2])


def noteaza(itemi: list[dict], biti: dict[str, dict], excluse: set[str]) -> dict:
    ids = {r["id"] for r in itemi}
    if set(biti) != ids:
        lipsa, prisos = sorted(ids - set(biti))[:5], sorted(set(biti) - ids)[:5]
        raise SystemExit(f"REFUZ: id-urile nu se potrivesc (lipsă {lipsa}, în plus {prisos})")
    alegeri: dict[tuple[str, str], list[dict]] = defaultdict(list)
    pasi = [0.0, 0, 0]                                       # biți, octeți, rânduri
    for r in itemi:
        b = biti[r["id"]]
        if int(b["octeti"]) != len(r["raspuns"].encode("utf-8")):
            raise SystemExit(f"REFUZ: {r['id']} are {b['octeti']} octeți, aștept {len(r['raspuns'].encode())}")
        if not (math.isfinite(float(b["biti"])) and float(b["biti"]) >= 0):
            raise SystemExit(f"REFUZ: {r['id']} are biți nevalizi: {b['biti']!r}")
        if item_de(r["id"]) in excluse:
            continue
        v = {**r, "biti": float(b["biti"]), "octeti": int(b["octeti"])}
        if r["conditie"] == "pas":
            pasi[0] += v["biti"]
            pasi[1] += v["octeti"]
            pasi[2] += 1
        elif r["conditie"] == "urmator":
            alegeri[("PL1-urmator", r["grup"])].append(v)
        elif r["conditie"] == "ordine":
            alegeri[("PL1-ordine", r["grup"])].append(v)
        else:
            alegeri[("PL2-drum", r["grup"])].append(v)
            if r["start"]:
                alegeri[("PL2-start", r["grup"])].append(v)
    pe_parte: dict[str, dict] = defaultdict(lambda: {"n": 0, "acc_norm": 0.0, "acc_brut": 0.0, "sansa": 0.0})
    for (parte, g), var in sorted(alegeri.items()):
        var.sort(key=lambda v: int(v["id"].rsplit("-v", 1)[1]))
        corecte = {i for i, v in enumerate(var) if v["corect"]}
        if not (0 < len(corecte) < len(var)) or (parte.startswith("PL1") and len(corecte) != 1):
            raise SystemExit(f"REFUZ: grupul {g} are {len(corecte)} variante corecte din {len(var)}")
        s = pe_parte[parte]
        s["n"] += 1
        s["acc_norm"] += credit([v["biti"] / v["octeti"] for v in var], corecte)
        s["acc_brut"] += credit([v["biti"] for v in var], corecte)
        s["sansa"] += len(corecte) / len(var)
    nota: dict = {}
    for parte, s in sorted(pe_parte.items()):
        n = s["n"]
        nota[parte] = {"n": n, "acc_norm": round(s["acc_norm"] / n, 4), "acc_brut": round(s["acc_brut"] / n, 4),
                       "sansa": round(s["sansa"] / n, 4),
                       "peste_sansa": round((s[PRINCIPALA[parte]] - s["sansa"]) / n, 4),
                       "interval_95_principala": wilson(s[PRINCIPALA[parte]], n),
                       "principala": PRINCIPALA[parte]}
    nota["PL1-pasi"] = {"n": pasi[2], "bpb_pasi": round(pasi[0] / pasi[1], 6) if pasi[1] else None,
                        "octeti": int(pasi[1]), "principala": PRINCIPALA["PL1-pasi"]}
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
