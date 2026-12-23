"""e25-note, runda a treia: proba pe structura REALĂ a itemilor (doar local, nimic din ieșire nu intră în hub).

Citește fișierele desfăcute adevărate (`itemi_rat.jsonl`, `itemi_plan.jsonl`, `itemi_c1.jsonl`, `itemi_cod.jsonl`, făcute
de `construieste.py` al fiecărui examen și verificate la suma din `MANIFEST.json`), inventează biți de probă
(`random.Random(2828)`), rulează `main()` adevărat cu `EXAMEN/` adevărat și scrie, în dosarul de ieșire, câte un fișier
`examen_<examen>.json` în forma vectorilor (itemii DOAR ca structură: id, grup, examen, condiție, corect, start, variantă,
lungimea răspunsului; niciun prompt, niciun răspuns). Testul Rust `tests/real.rs` le citește din `NOTE_EXAMENE_REAL`.

    python3.12 -I vectori/fa_real.py <dosarul examene/ din hub> <dosarul cu itemi/<examen>/> <ieșire, în afara hub-ului>
"""
from __future__ import annotations

import contextlib
import importlib
import io
import json
import random
import sys
from pathlib import Path

EXAMENE, ITEMI, IESIRE = (Path(a).resolve() for a in sys.argv[1:4])
R = random.Random(2828)
FISIER = {"rationament": "itemi_rat.jsonl", "planificare": "itemi_plan.jsonl", "context": "itemi_c1.jsonl",
          "cod": "itemi_cod.jsonl"}


def incarca_program(examen: str):
    for m in ("noteaza", "comun", "construieste", "aduna"):
        sys.modules.pop(m, None)
    dosar = str(EXAMENE / examen / "program")
    sys.path.insert(0, dosar)
    try:
        return importlib.import_module("noteaza")
    finally:
        sys.path.remove(dosar)


def main() -> None:
    IESIRE.mkdir(parents=True, exist_ok=True)
    for examen, fisier in FISIER.items():
        it_dir = ITEMI / examen
        itemi = [json.loads(r) for r in (it_dir / fisier).read_text(encoding="utf-8").splitlines() if r.strip()]
        biti = []
        for r in itemi:
            o = len(r["raspuns"].encode("utf-8"))
            b = R.uniform(0.5, 9) * o if R.random() < 0.9 else float(R.randint(0, 50))
            biti.append({"id": r["id"], "biti": b, "octeti": o})
        R.shuffle(biti)
        cale_biti = IESIRE / f"biti_{examen}.jsonl"
        cale_biti.write_text("".join(json.dumps(b) + "\n" for b in biti), encoding="utf-8")
        if examen == "planificare":
            baze = sorted({"-".join(r["id"].split("-")[:2]) for r in itemi})
        elif examen == "context":
            baze = sorted({r["grup"].rsplit("-", 1)[0] for r in itemi})
        else:
            baze = sorted({r["grup"] for r in itemi})
        excluse = R.sample(baze, len(baze) // 10)
        (IESIRE / f"scurgeri_{examen}.json").write_text(json.dumps({"excluse": excluse}), encoding="utf-8")
        nota = IESIRE / f"nota_{examen}.json"
        argv = ["noteaza.py", "--examen", str(EXAMENE / examen / "EXAMEN"), "--itemi", str(it_dir),
                "--raspunsuri", str(cale_biti), "--excluse", str(IESIRE / f"scurgeri_{examen}.json"),
                "--iesire", str(nota)]
        prog = incarca_program(examen)
        sys.argv = argv
        with contextlib.redirect_stdout(io.StringIO()):
            cod = prog.main()
        assert cod in (None, 0), cod
        antet = None
        if examen != "context":
            man = json.loads((EXAMENE / examen / "EXAMEN" / "MANIFEST.json").read_text(encoding="utf-8"))
            antet = {"examen": man["nume"], "sha256_itemi": man["desfacute"][fisier]["sha256"],
                     "raspunsuri": cale_biti.name}
        proba = {"examen": examen, "fel": "real",
                 "itemi": [[r["id"], r["grup"], r["examen"], r["conditie"], bool(r.get("corect", False)),
                            bool(r.get("start", False)), int(r.get("varianta", 0)), len(r["raspuns"].encode("utf-8"))]
                           for r in itemi],
                 "raspunsuri": [[b["id"], repr(b["biti"]), b["octeti"]] for b in biti],
                 "excluse": excluse, "nota": nota.read_text(encoding="utf-8"), "antet": antet}
        (IESIRE / f"examen_{examen}.json").write_text(json.dumps({"probe": [proba]}, ensure_ascii=True), encoding="ascii")
        print(examen, len(itemi), "itemi;", len(excluse), "grupuri scoase")


if __name__ == "__main__":
    main()
