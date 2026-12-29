"""Verifică un `REZUMAT.json` adus de Laborator față de `plan_tuf.json` — doar numerele (Python standard, fără rețea).

Scris de agentul `examene`, 29 dec 2026 (prima verificare: M-83, rafturile noi, rulat de Laborator 28 dec seara). Nu
rulează nimic pe date și nu schimbă nimic: citește doar cele două fișiere JSON și spune, rând cu rând, dacă rezumatul
e cel pe care trebuia să-l dea `ruleaza_plan.py` pe planul acesta.

    python3 -I verifica_rezumat.py --plan plan_tuf.json --rezumat <hub>/laborator-tuf/biblioteca/<dosar>/REZUMAT.json

Ce verifică: (1) suma planului din rezumat = suma fișierului `--plan`, aceeași `versiune`; uneltele = versiunile din hub;
(2) aceleași rânduri, în aceeași ordine, cu aceeași așteptare (nimic schimbat după cifre); (3) suma raftului / examenului
= cea din plan (unde planul are una; vr-1.1, 29 dec: unde planul are doar `sha256_scurt` „început…sfârșit”, suma scrisă
la rulare trebuie să înceapă și să se termine așa); (4) la rândurile rulate: metoda și felul din plan, `itemi_atinsi` = numărul de
id-uri, `inregistrari_atinse` ≤ `inregistrari`, aceleași numere ale examenului pe toate rândurile lui, verdictul refăcut
din `astept_max_itemi` (aceeași regulă ca în `ruleaza_plan.py`); (5) niciun câmp de text: doar cheile știute; un rând `REFUZ` e greșeală.
Cod 0 = rezumatul e bun (spune și câte rânduri sunt `ÎN AȘTEPTARE` / `PESTE AȘTEPTARE` / `LIPSĂ`); cod 1 = ceva nu se
potrivește (de spus centrului); cod 2 = un fișier nu se poate citi.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

AICI = Path(__file__).resolve().parent
VERSIUNI = {"unealta": "ruleaza_plan", "versiune": "rp-1.0", "scurgeri_raft": "sr-1.1"}
CHEI_RULAT = {"examen", "raft", "astept_max_itemi", "sha256_examen", "sha256_raft", "secunde", "metoda", "fel",
              "prag_comuna", "bucati_proprii", "bucati_comune", "inregistrari", "inregistrari_atinse",
              "itemi_atinsi", "ids_itemi_atinsi", "itemi_examen", "verdict"}
CHEI_NERULAT = {"examen", "raft", "astept_max_itemi", "sha256_examen", "sha256_raft", "verdict", "de_ce"}
NERULAT = ("LIPSĂ", "ALTĂ SUMĂ")
VERSIUNE = "vr-1.1"


def suma_raftului_buna(suma: str | None, raft: dict) -> bool:
    """Suma scrisă la rulare față de plan: egală cu `sha256`; dacă planul n-o are, la fel ca `sha256_scurt`
    („început…sfârșit”); dacă planul n-are niciuna, orice sumă (se scrie la prima rulare)."""
    if raft.get("sha256") is not None:
        return suma == raft["sha256"]
    scurt = raft.get("sha256_scurt")
    if scurt is None:
        return True
    inceput, sep, sfarsit = scurt.partition("…")
    return (bool(sep) and isinstance(suma, str) and len(suma) == 64 and len(inceput) >= 6 and len(sfarsit) >= 4
            and suma.startswith(inceput) and suma.endswith(sfarsit))


def verdict_asteptat(m: int | None, atinsi: int) -> str:
    return "DOAR SCRIS" if m is None else "ÎN AȘTEPTARE" if atinsi <= m else "PESTE AȘTEPTARE"


def verifica(plan_bytes: bytes, rez: dict) -> tuple[list[str], dict[str, int]]:
    """(greșelile, numărătoarea verdictelor). Fără greșeli = rezumatul e bun."""
    plan = json.loads(plan_bytes.decode("utf-8"))
    g: list[str] = []
    for k, v in VERSIUNI.items():
        if rez.get(k) != v:
            g.append(f"{k}: „{rez.get(k)}” ≠ „{v}”")
    p = rez.get("plan") or {}
    if p.get("sha256") != hashlib.sha256(plan_bytes).hexdigest():
        g.append("suma planului din rezumat ≠ suma fișierului plan")
    if p.get("versiune") != plan.get("versiune"):
        g.append(f"versiunea planului: „{p.get('versiune')}” ≠ „{plan.get('versiune')}”")
    rr, pr = rez.get("randuri") or [], plan["randuri"]
    if len(rr) != len(pr):
        g.append(f"{len(rr)} rânduri în rezumat, {len(pr)} în plan")
    numar: dict[str, int] = {}
    examen_vazut: dict[str, tuple] = {}
    for i, (r, q) in enumerate(zip(rr, pr), 1):
        eticheta = f"rândul {i} ({q['examen']} × {q['raft']})"
        if (r.get("examen"), r.get("raft")) != (q["examen"], q["raft"]):
            g.append(f"{eticheta}: în rezumat e {r.get('examen')} × {r.get('raft')}")
            continue
        if r.get("astept_max_itemi") != q.get("astept_max_itemi"):
            g.append(f"{eticheta}: așteptarea {r.get('astept_max_itemi')} ≠ {q.get('astept_max_itemi')} din plan")
        ex, raft = plan["examene"][q["examen"]], plan["rafturi"][q["raft"]]
        v = r.get("verdict")
        numar[v] = numar.get(v, 0) + 1
        if v in NERULAT:
            if set(r) - CHEI_NERULAT:
                g.append(f"{eticheta}: chei necunoscute {sorted(set(r) - CHEI_NERULAT)}")
            if r.get("de_ce") not in (q["examen"], q["raft"]):
                g.append(f"{eticheta}: „de_ce” nu numește examenul sau raftul")
            if r.get("sha256_raft") is not None and not suma_raftului_buna(r["sha256_raft"], raft) and v != "ALTĂ SUMĂ":
                g.append(f"{eticheta}: suma raftului ≠ plan")
            continue
        if v == "REFUZ":
            g.append(f"{eticheta}: REFUZ la rulare (`scurgeri_raft.py` n-a dat ieșire)")
            continue
        if set(r) != CHEI_RULAT:
            g.append(f"{eticheta}: cheile ≠ cele știute (lipsă {sorted(CHEI_RULAT - set(r))}, "
                     f"în plus {sorted(set(r) - CHEI_RULAT)})")
            continue
        if not suma_raftului_buna(r["sha256_raft"], raft):
            g.append(f"{eticheta}: suma raftului ≠ plan")
        if ex.get("sha256") is not None and r["sha256_examen"] != ex["sha256"]:
            g.append(f"{eticheta}: suma examenului ≠ plan")
        if (r["metoda"], r["fel"]) != (ex["metoda"], ex["fel"]):
            g.append(f"{eticheta}: metoda / felul {r['metoda']} / {r['fel']} ≠ plan")
        ids = r["ids_itemi_atinsi"]
        if not isinstance(ids, list) or len(ids) != r["itemi_atinsi"] or len(set(ids)) != len(ids):
            g.append(f"{eticheta}: itemi_atinsi = {r['itemi_atinsi']}, dar {len(ids)} id-uri")
        if not 0 <= r["inregistrari_atinse"] <= r["inregistrari"]:
            g.append(f"{eticheta}: înregistrări atinse {r['inregistrari_atinse']} din {r['inregistrari']}")
        if not 0 <= r["itemi_atinsi"] <= r["itemi_examen"]:
            g.append(f"{eticheta}: itemi atinși {r['itemi_atinsi']} din {r['itemi_examen']}")
        cheie = (r["sha256_examen"], r["itemi_examen"], r["bucati_proprii"], r["bucati_comune"], r["prag_comuna"])
        if examen_vazut.setdefault(q["examen"], cheie) != cheie:
            g.append(f"{eticheta}: numerele examenului diferă de rândul lui de dinainte")
        if v != verdict_asteptat(q.get("astept_max_itemi"), r["itemi_atinsi"]):
            g.append(f"{eticheta}: verdictul „{v}” ≠ „{verdict_asteptat(q.get('astept_max_itemi'), r['itemi_atinsi'])}”")
    return g, numar


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--plan", type=Path, default=AICI / "plan_tuf.json")
    a.add_argument("--rezumat", type=Path, required=True)
    x = a.parse_args(argv)
    try:
        plan_bytes = x.plan.read_bytes()
        rez = json.loads(x.rezumat.read_text(encoding="utf-8"))
        greseli, numar = verifica(plan_bytes, rez)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"REFUZ: {e}", file=sys.stderr)
        return 2
    for gr in greseli:
        print(f"NU: {gr}")
    print(("BUN" if not greseli else "DE SPUS CENTRULUI") + ": " +
          ", ".join(f"{k} {v}" for k, v in sorted(numar.items())))
    return 0 if not greseli else 1


if __name__ == "__main__":
    sys.exit(main())
