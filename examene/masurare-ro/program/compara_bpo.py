"""Comparația a două modele pe același text, din ieșirile `bpo.py` (doar biblioteca standard Python).

Regula (ciorna liniei noi a lui Kronos, §9.6, scrisă înaintea oricărei cifre; aici doar pusă în cod):

- A = Kronos, B = modelul străin. bpO(X) = Σ biți(X) / Σ octeți, pe toate documentele.
- Δ = bpO(A) − bpO(B); Δ % = 100 · Δ / bpO(B).
- Zgomotul: 1.000 de reeșantionări pe documente, cu întoarcere, sămânța 20261228 (`random.Random`, `randrange`; la
  fiecare reeșantionare se trag n indici, apoi Δ* = Σ (biți A − biți B) / Σ octeți pe indicii trași). Intervalul 95 % =
  percentilele 2,5 și 97,5 ale celor 1.000 de Δ*, cu interpolare liniară între valorile sortate (ca `numpy.percentile`,
  metoda „linear”: poziția q · (R − 1)).
- **PESTE** (A mai bun): capătul de sus < 0 și |Δ| ≥ 1 % din bpO(B). **SUB** (A mai slab): capătul de jos > 0 și
  |Δ| ≥ 1 % din bpO(B). **LA FEL**: orice altceva.
- **Doar se scrie** (fără verdict, §9.4 d): mai puțin de 200 de documente sau mai puțin de 500.000 de octeți.
- Refuz (cod 1): documente diferite (alt id sau altă ordine), octeți diferiți la același document (alt numitor),
  biți care nu sunt numere finite ≥ 0; fereastra sau forma diferite între cele două ieșiri (din `.meta.json`, dacă
  există), afară de `--informativ` (de ex. B la W = 1.024).

    python compara_bpo.py --a bpo_kronos_w512_virgula.jsonl --b bpo_neo_w512_virgula.jsonl --iesire compara.json
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from pathlib import Path
from typing import Any

SAMANTA = 20261228
REESANTIONARI = 1000
PRAG_RELATIV = 0.01
MIN_DOCUMENTE = 200
MIN_OCTETI = 500_000


class Refuz(Exception):
    pass


def citeste(cale: str | Path) -> list[dict[str, Any]]:
    cale = Path(cale)
    if not cale.is_file():
        raise Refuz(f"„{cale}” nu există")
    randuri = []
    for nr, rand in enumerate(cale.read_text(encoding="utf-8").splitlines(), 1):
        if not rand.strip():
            continue
        r = json.loads(rand)
        if not isinstance(r.get("id"), str) or not isinstance(r.get("octeti"), int) or r["octeti"] <= 0:
            raise Refuz(f"„{cale}”, rândul {nr}: lipsește id sau octeti > 0")
        b = r.get("biti")
        if not isinstance(b, (int, float)) or not math.isfinite(b) or b < 0:
            raise Refuz(f"„{cale}”, rândul {nr} („{r['id']}”): biții nu sunt un număr finit ≥ 0")
        randuri.append({"id": r["id"], "biti": float(b), "octeti": r["octeti"]})
    if not randuri:
        raise Refuz(f"„{cale}” e gol")
    return randuri


def citeste_meta(cale: str | Path) -> dict[str, Any] | None:
    m = Path(str(cale) + ".meta.json")
    return json.loads(m.read_text(encoding="utf-8")) if m.is_file() else None


def percentila(valori: list[float], q: float) -> float:
    """Ca numpy.percentile(valori, 100 q), metoda „linear”."""
    v = sorted(valori)
    poz = q * (len(v) - 1)
    jos = math.floor(poz)
    sus = min(jos + 1, len(v) - 1)
    return v[jos] + (v[sus] - v[jos]) * (poz - jos)


def compara(a: list[dict[str, Any]], b: list[dict[str, Any]], samanta: int = SAMANTA,
            ori: int = REESANTIONARI) -> dict[str, Any]:
    if [x["id"] for x in a] != [x["id"] for x in b]:
        raise Refuz("cele două ieșiri nu au aceleași documente în aceeași ordine")
    for x, y in zip(a, b):
        if x["octeti"] != y["octeti"]:
            raise Refuz(f"„{x['id']}”: octeți diferiți ({x['octeti']} ≠ {y['octeti']}) — alt numitor")
    n = len(a)
    o = [x["octeti"] for x in a]
    d = [x["biti"] - y["biti"] for x, y in zip(a, b)]
    total_o = sum(o)
    bpo_a = sum(x["biti"] for x in a) / total_o
    bpo_b = sum(y["biti"] for y in b) / total_o
    delta = sum(d) / total_o
    rng = random.Random(samanta)
    stele = []
    for _ in range(ori):
        idx = [rng.randrange(n) for _ in range(n)]
        stele.append(sum(d[i] for i in idx) / sum(o[i] for i in idx))
    jos, sus = percentila(stele, 0.025), percentila(stele, 0.975)
    mare = abs(delta) >= PRAG_RELATIV * bpo_b
    if sus < 0 and mare:
        verdict = "PESTE"
    elif jos > 0 and mare:
        verdict = "SUB"
    else:
        verdict = "LA FEL"
    valabil = n >= MIN_DOCUMENTE and total_o >= MIN_OCTETI
    return {
        "documente": n, "octeti": total_o,
        "bpo_a": round(bpo_a, 6), "bpo_b": round(bpo_b, 6),
        "delta": round(delta, 6), "delta_procente": round(100 * delta / bpo_b, 3) if bpo_b > 0 else None,
        "interval_95": [round(jos, 6), round(sus, 6)],
        "documente_a_mai_bun": sum(1 for x in d if x < 0),
        "reesantionari": ori, "samanta": samanta,
        "verdict": verdict if valabil else "DOAR SE SCRIE",
        "verdict_daca_ar_fi_valabil": verdict,
        "valabil": valabil,
        "regula": {"prag_relativ": PRAG_RELATIV, "min_documente": MIN_DOCUMENTE, "min_octeti": MIN_OCTETI},
    }


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    p = argparse.ArgumentParser(description="Δ bpO între două modele pe același text, cu intervalul 95 % și verdictul.")
    p.add_argument("--a", required=True, help="ieșirea bpo.py pentru Kronos")
    p.add_argument("--b", required=True, help="ieșirea bpo.py pentru modelul străin")
    p.add_argument("--iesire", help="raportul JSON (altfel doar pe ecran)")
    p.add_argument("--informativ", action="store_true", help="îngăduie fereastră / formă diferite (fără verdict)")
    x = p.parse_args(argv)
    try:
        a, b = citeste(x.a), citeste(x.b)
        ma, mb = citeste_meta(x.a), citeste_meta(x.b)
        setari = {}
        if ma and mb:
            for cheie in ("fereastra", "forma"):
                va, vb = ma["setari"].get(cheie), mb["setari"].get(cheie)
                setari[cheie] = [va, vb]
                if va != vb and not x.informativ:
                    raise Refuz(f"„{cheie}” diferă: {va} ≠ {vb} (cu --informativ se scrie fără verdict)")
            if ma["documente"]["sha256"] != mb["documente"]["sha256"]:
                raise Refuz("cele două ieșiri nu vin din același fișier de documente (sume diferite)")
        if x.iesire and Path(x.iesire).exists():
            raise Refuz(f"„{x.iesire}” există deja: nu scriu peste")
        r = compara(a, b)
    except Refuz as e:
        print(f"REFUZ: {e}", file=sys.stderr)
        return 1
    if x.informativ and any(va != vb for va, vb in setari.values()):
        r["verdict"] = "INFORMATIV (setări diferite)"
    r["setari"] = setari
    r["intrari"] = {"a": Path(x.a).name, "b": Path(x.b).name,
                    "a_model": (ma or {}).get("model"), "b_model": (mb or {}).get("model"),
                    "documente_sha256": (ma or {}).get("documente", {}).get("sha256")}
    text = json.dumps(r, ensure_ascii=False, indent=1)
    if x.iesire:
        Path(x.iesire).write_text(text + "\n", encoding="utf-8")
    print(f"bpO A {r['bpo_a']:.6f} · B {r['bpo_b']:.6f} · Δ {r['delta']:+.6f} ({r['delta_procente']:+.3f} %) · "
          f"95 %: [{r['interval_95'][0]:+.6f}, {r['interval_95'][1]:+.6f}] · {r['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
