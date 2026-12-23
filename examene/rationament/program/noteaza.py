"""Notează examenul RAT-1 din biții dați de unealta Kronos. Determinist, fără alt AI, doar Python standard.

    python noteaza.py --examen ../EXAMEN/ --itemi itemi/ --raspunsuri biti.jsonl [--excluse scurgeri.json]
                      --iesire nota.json

`biti.jsonl`: un rând pe fiecare rând din `itemi_rat.jsonl`: {"id": …, "biti": <biți pe tot răspunsul>, "octeti": …}.
Refuză dacă suma lui `itemi_rat.jsonl` nu e cea din manifest, dacă lipsește sau prisosește un id, sau dacă
`octeti` nu e lungimea UTF-8 a răspunsului. Alegerea: varianta cu cei mai puțini biți pe octet („norm”) sau cu cei mai
puțini biți în total („brut”); la egalitate, creditul se împarte. Ce notă e principală la fiecare parte scrie în
`PRINCIPALA` (fixat înainte de orice notare, ca în `PRAGURI_PROPUSE.md`). R2: `bpb_rezolvare` = biți pe octet pe
toată rezolvarea omului; `bpb_calcule` = biți pe octet doar pe rezultatele scrise după „=” (cu pașii de dinainte în față).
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

PRINCIPALA = {"R1": "acc_norm", "R2": "bpb_calcule", "R2-variante": "acc_brut",
              "R3-easy": "acc_norm", "R3-challenge": "acc_norm"}


def wilson(k: float, n: int, z: float = 1.96) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    d = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round(c - d, 4), round(c + d, 4)]


def credit(valori: list[float], corect: int) -> float:
    m = min(valori)
    castig = [i for i, v in enumerate(valori) if v <= m + 1e-12]
    return 1.0 / len(castig) if corect in castig else 0.0


def noteaza(itemi: list[dict], biti: dict[str, dict], excluse: set[str]) -> dict:
    ids = {r["id"] for r in itemi}
    if set(biti) != ids:
        lipsa, prisos = sorted(ids - set(biti))[:5], sorted(set(biti) - ids)[:5]
        raise SystemExit(f"REFUZ: id-urile nu se potrivesc (lipsă {lipsa}, în plus {prisos})")
    alegeri: dict[tuple[str, str], list[dict]] = defaultdict(list)
    suma = {"rezolvare": [0.0, 0, 0], "calcul": [0.0, 0, 0]}        # biți, octeți, rânduri
    for r in itemi:
        b = biti[r["id"]]
        if int(b["octeti"]) != len(r["raspuns"].encode("utf-8")):
            raise SystemExit(f"REFUZ: {r['id']} are {b['octeti']} octeți, aștept {len(r['raspuns'].encode())}")
        if not (math.isfinite(float(b["biti"])) and float(b["biti"]) >= 0):
            raise SystemExit(f"REFUZ: {r['id']} are biți nevalizi: {b['biti']!r}")
        if r["grup"] in excluse:
            continue
        if r["conditie"] in suma:
            s = suma[r["conditie"]]
            s[0] += float(b["biti"])
            s[1] += int(b["octeti"])
            s[2] += 1
        else:
            parte = "R2-variante" if r["examen"] == "R2" else r["examen"]
            alegeri[(parte, r["grup"])].append({**r, "biti": float(b["biti"]), "octeti": int(b["octeti"])})
    pe_parte: dict[str, dict] = defaultdict(lambda: {"n": 0, "acc_norm": 0.0, "acc_brut": 0.0, "sansa": 0.0})
    for (parte, _g), var in sorted(alegeri.items()):
        var.sort(key=lambda v: int(v["id"].rsplit("-v", 1)[1]))
        corect = [i for i, v in enumerate(var) if v["corect"]]
        if len(corect) != 1:
            raise SystemExit(f"REFUZ: grupul {_g} are {len(corect)} variante corecte")
        s = pe_parte[parte]
        s["n"] += 1
        s["acc_norm"] += credit([v["biti"] / v["octeti"] for v in var], corect[0])
        s["acc_brut"] += credit([v["biti"] for v in var], corect[0])
        s["sansa"] += 1.0 / len(var)
    nota: dict = {}
    for parte, s in sorted(pe_parte.items()):
        n = s["n"]
        nota[parte] = {"n": n, "acc_norm": round(s["acc_norm"] / n, 4), "acc_brut": round(s["acc_brut"] / n, 4),
                       "sansa": round(s["sansa"] / n, 4),
                       "interval_95_principala": wilson(s[PRINCIPALA[parte]], n),
                       "principala": PRINCIPALA[parte]}
    (rb, ro, rn), (cb, co, cn) = suma["rezolvare"], suma["calcul"]
    nota["R2"] = {"n": rn, "bpb_rezolvare": round(rb / ro, 6) if ro else None, "octeti_rezolvare": int(ro),
                  "calcule": cn, "bpb_calcule": round(cb / co, 6) if co else None, "octeti_calcule": int(co),
                  "principala": PRINCIPALA["R2"]}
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
