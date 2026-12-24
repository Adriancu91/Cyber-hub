"""Runda a treisprezecea: vectorii tipului „personaj” al lui `extrage` (`unelte/conversatie_tipuri.py`, Kronos `7f95261`,
NESCHIMBAT). Intrarea: `articole.jsonl` (ieșirea programului `desface` pe cele 111 fluxuri ale măsurii, Wikipedia RO
1 dec 2026, CC BY-SA 4.0 + GFDL; PROVENIENTA.md), textul tăiat la primele 2.000 de litere, x = titlul fără „ (…)” de la
sfârșit, verbul „este” / „a fost” pe rând. Scrie în hub toate cazurile cu rezultat + 150 fără (întâi cele cu „rol” în text)
+ aceleași texte cu tip_subiect „ce” (trebuie None).

    python3.12 -I valori_personaj.py <clona cyberspace> <articole.jsonl>
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from unelte import conversatie_tipuri as ct  # noqa: E402

AUR = Path(__file__).resolve().parent.parent / "pachet_kronos/tests/aur/personaj"
cu, fara = [], []
for k, r in enumerate(open(sys.argv[2], encoding="utf-8")):
    a = json.loads(r)
    t = a["text"][:2000]
    x = re.sub(r" \([^()]*\)$", "", a["title"])
    verb = "este" if k % 2 == 0 else "a fost"
    rez = ct.extrage("personaj", t, x, "om", verb)
    caz = {"x": x, "verb": verb, "text": t, "r": rez}
    (cu if rez is not None else fara).append(caz)
fara.sort(key=lambda c: ("rol" not in c["text"], len(c["text"])))
alese = cu + fara[:150]
with (AUR / "cazuri.jsonl").open("w", encoding="utf-8", newline="\n") as f:
    for c in alese:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
ce = [ct.extrage("personaj", c["text"], c["x"], "ce", c["verb"]) for c in alese]
assert all(r is None for r in ce)
print(len(cu), "cu rezultat;", sum(1 for c in cu if c["r"]["fel"] == "film"), "film,",
      sum(1 for c in cu if c["r"]["fel"] == "cunoscut"), "cunoscut; scrise", len(alese))
