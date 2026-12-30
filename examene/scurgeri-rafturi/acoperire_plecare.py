#!/usr/bin/env python3
"""Acoperirea mutării (ap-1.0): pentru fiecare rând de învățare din `PLECARE.tsv`, ce rezumat de pe TUF
l-a verificat față de un examen (după suma SHA-256 a fișierului, nu după nume) și cu ce cifră.

Doar Python standard, fără rețea; citește doar fișierele date. Nu hotărăște nimic: regula care hotărăște
rămâne `r4/zero/scurgeri_zero.py` pe workstation, cu `surse_zero.json`.

  python3 -I acoperire_plecare.py --plecare PLECARE.tsv --rezumat R1.json [--rezumat R2.json ...] [--examen R4] [--limba ro]

Ieșirea: un rând pe fișier de învățare: VERIFICAT (itemi atinși) / NEVERIFICAT; codul 1 dacă un rând de
învățare în limba examenului (partea A sau B) e NEVERIFICAT sau are itemi atinși.
"""
import argparse
import csv
import json
import sys

PARTI_ROMANA = ("A", "B")  # C = engleza: R4 / CM-1 sunt în română


def citeste_plecare(cale):
    with open(cale, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def sume_verificate(rezumate, examen):
    sume = {}
    for cale in rezumate:
        with open(cale, encoding="utf-8") as f:
            r = json.load(f)
        plan = (r.get("plan") or {}).get("nume", cale)
        for x in r.get("randuri", []):
            if x.get("examen") != examen or x.get("verdict") in ("LIPSĂ", "ALTĂ SUMĂ"):
                continue
            s = x.get("sha256_raft")
            if s:
                sume.setdefault(s, []).append((plan, x.get("raft"), x.get("itemi_atinsi"), x.get("verdict")))
    return sume


def acoperire(randuri, sume):
    iesire = []
    for r in randuri:
        if not r.get("rol", "").startswith("invatare"):
            continue
        v = sume.get(r.get("sha256", ""))
        iesire.append({
            "nr": r.get("nr"), "parte": r.get("parte"), "raft": r.get("raft"),
            "stare": "VERIFICAT" if v else "NEVERIFICAT",
            "itemi_atinsi": max(t[2] or 0 for t in v) if v else None,
            "din": [f"{t[0]}:{t[1]}" for t in v] if v else [],
        })
    return iesire


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--plecare", required=True)
    p.add_argument("--rezumat", action="append", required=True)
    p.add_argument("--examen", default="R4")
    a = p.parse_args(argv)
    rez = acoperire(citeste_plecare(a.plecare), sume_verificate(a.rezumat, a.examen))
    rau = 0
    for x in rez:
        romana = x["parte"] in PARTI_ROMANA
        semn = ""
        if romana and (x["stare"] == "NEVERIFICAT" or x["itemi_atinsi"]):
            semn, rau = "  <- de spus", rau + 1
        cifra = "" if x["itemi_atinsi"] is None else f" itemi atinși {x['itemi_atinsi']}"
        print(f"{x['nr']}\t{x['parte']}\t{x['raft']}\t{x['stare']}{cifra}\t{' '.join(x['din'])}{semn}")
    ro = [x for x in rez if x["parte"] in PARTI_ROMANA]
    print(f"{a.examen}: română (A+B) {sum(x['stare'] == 'VERIFICAT' for x in ro)} / {len(ro)} verificate, "
          f"atinse {sum(bool(x['itemi_atinsi']) for x in ro)}; engleză (C) {sum(x['parte'] == 'C' for x in rez)} în afara examenului")
    return 1 if rau else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
