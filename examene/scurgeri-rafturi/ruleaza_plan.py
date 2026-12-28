"""Rulează pe TUF, dintr-o singură comandă, toate rândurile „examen × raft nou” din `plan_tuf.json` (doar Python standard).

Scris de agentul `examene`, 28 dec 2026 seara (C-216: scurgerile față de rafturile noi, pe măsură ce apar sumele). Așteptările
fiecărui rând sunt în `plan_tuf.json`, scrise **înainte de orice cifră**; programul doar le compară, nu le schimbă.

    python3 -I ruleaza_plan.py --plan plan_tuf.json --dosar ~/scurgeri-rafturi-AAAALLZZ \\
        --loc R4=~/kronos-r4-b/itemi_r4.jsonl --loc europarl-ro=<D>/ep/texte.jsonl \\
        --loc dgt-tm-2012=<D>/tm/texte.jsonl --loc discutii-articole-ro=<D>/fire-v2/fire.jsonl \\
        --loc adrian-carti=<B>/adrian-carti/<data>/invatare.jsonl

Pentru fiecare rând: (1) dacă examenul sau raftul n-are `--loc` ori fișierul lipsește → `LIPSĂ` (nu se rulează);
(2) suma SHA-256 a fișierului ≠ cea din plan → `ALTĂ SUMĂ` (nu se rulează; se scrie ce sumă are); o sumă `null` în plan
(de ex. lista lui Adrian, care încă nu există) se scrie la prima rulare; (3) altfel `scurgeri_raft.py` (aceeași regulă,
aceeași versiune), cu ieșirea `<examen>__<raft>.json` și id-urile înregistrărilor de scos `<examen>__<raft>.ids.txt`
în `--dosar` (rămân pe TUF); (4) verdictul: `ÎN AȘTEPTARE` dacă itemii atinși ≤ `astept_max_itemi`, `PESTE AȘTEPTARE`
altfel, `DOAR SCRIS` unde planul nu are așteptare. `REZUMAT.json` (doar numere, sume și id-uri de itemi, niciun text,
niciun id din raft) e singurul fișier care merge în hub. Cod 0 = toate rândurile rulate sau `LIPSĂ`; cod 1 = măcar un
`ALTĂ SUMĂ` sau `PESTE AȘTEPTARE` (de spus centrului, fără să se schimbe nimic); cod 2 = refuz (planul stricat,
dosarul există deja).
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

AICI = Path(__file__).resolve().parent
sys.path.insert(0, str(AICI))
import scurgeri_raft as sr  # noqa: E402

VERSIUNE = "rp-1.0"


def citeste_plan(cale: Path) -> dict:
    try:
        plan = json.loads(cale.read_text(encoding="utf-8"))
        for r in plan["randuri"]:
            ex, raft = plan["examene"][r["examen"]], plan["rafturi"][r["raft"]]
            if ex["fel"] not in ("cm", "prompt-raspuns", "text", "lista", "r4"):
                raise ValueError(f"felul „{ex['fel']}”")
            if ex["metoda"] not in ("caractere50", "cuvinte6"):
                raise ValueError(f"metoda „{ex['metoda']}”")
            m = r.get("astept_max_itemi")
            if m is not None and (not isinstance(m, int) or m < 0):
                raise ValueError(f"astept_max_itemi „{m}”")
            _ = raft["sha256"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise sr.Refuz(f"planul „{cale}” nu e bun: {e}") from e
    return plan


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--plan", type=Path, default=AICI / "plan_tuf.json")
    p.add_argument("--dosar", type=Path, required=True, help="dosar nou, gol (ieșirile rămân pe TUF)")
    p.add_argument("--loc", action="append", default=[], metavar="NUME=CALE")
    a = p.parse_args(argv)
    try:
        plan = citeste_plan(a.plan)
        loc: dict[str, Path] = {}
        for x in a.loc:
            nume, sep, cale = x.partition("=")
            if not sep or nume not in {**plan["examene"], **plan["rafturi"]}:
                raise sr.Refuz(f"--loc „{x}”: numele nu e în plan")
            loc[nume] = Path(cale).expanduser()
        if a.dosar.exists():
            raise sr.Refuz(f"„{a.dosar}” există deja: dă un dosar nou")
    except sr.Refuz as e:
        print(f"REFUZ: {e}", file=sys.stderr)
        return 2
    a.dosar.mkdir(parents=True)
    sume: dict[str, str] = {}

    def verifica(nume: str, asteptat: str | None) -> tuple[str, str | None]:
        cale = loc.get(nume)
        if cale is None or not cale.is_file():
            return "LIPSĂ", None
        if nume not in sume:
            sume[nume] = sr.sha_fisier(cale)
        if asteptat is not None and sume[nume] != asteptat:
            return "ALTĂ SUMĂ", sume[nume]
        return "", sume[nume]

    rezultate, rau = [], False
    for r in plan["randuri"]:
        ex, raft = plan["examene"][r["examen"]], plan["rafturi"][r["raft"]]
        rand = {"examen": r["examen"], "raft": r["raft"], "astept_max_itemi": r.get("astept_max_itemi")}
        st_e, sha_e = verifica(r["examen"], ex.get("sha256"))
        st_r, sha_r = verifica(r["raft"], raft["sha256"])
        rand["sha256_examen"], rand["sha256_raft"] = sha_e, sha_r
        if st_e or st_r:
            rand["verdict"] = st_e or st_r
            rand["de_ce"] = r["examen"] if st_e else r["raft"]
            rau |= "ALTĂ SUMĂ" in (st_e, st_r)
            rezultate.append(rand)
            print(f"{r['examen']} × {r['raft']}: {rand['verdict']} ({rand['de_ce']})")
            continue
        baza = a.dosar / f"{r['examen']}__{r['raft']}"
        t0 = time.monotonic()
        cod = sr.main(["--examen", str(loc[r["examen"]]), "--fel", ex["fel"], "--metoda", ex["metoda"],
                       "--raft", str(loc[r["raft"]]), "--nume-raft", r["raft"],
                       "--iesire", f"{baza}.json", "--ids-scoase", f"{baza}.ids.txt"])
        rand["secunde"] = round(time.monotonic() - t0, 1)
        if cod != 0:
            rand["verdict"] = "REFUZ"
            rau = True
        else:
            o = json.loads(Path(f"{baza}.json").read_text(encoding="utf-8"))
            for k in ("metoda", "fel", "prag_comuna", "bucati_proprii", "bucati_comune", "inregistrari",
                      "inregistrari_atinse", "itemi_atinsi", "ids_itemi_atinsi"):
                rand[k] = o[k]
            rand["itemi_examen"] = o["examen"]["itemi"]
            m = r.get("astept_max_itemi")
            rand["verdict"] = ("DOAR SCRIS" if m is None else
                               "ÎN AȘTEPTARE" if o["itemi_atinsi"] <= m else "PESTE AȘTEPTARE")
            rau |= rand["verdict"] == "PESTE AȘTEPTARE"
        rezultate.append(rand)
        print(f"{r['examen']} × {r['raft']}: {rand['verdict']}")
    rez = {"unealta": "ruleaza_plan", "versiune": VERSIUNE, "scurgeri_raft": sr.VERSIUNE,
           "plan": {"nume": a.plan.name, "sha256": sr.sha_fisier(a.plan), "versiune": plan.get("versiune")},
           "randuri": rezultate}
    (a.dosar / "REZUMAT.json").write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"REZUMAT.json: {len(rezultate)} rânduri; " + ("de spus centrului" if rau else "nimic peste așteptare"))
    return 1 if rau else 0


if __name__ == "__main__":
    sys.exit(main())
