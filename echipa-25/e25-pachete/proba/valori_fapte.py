"""Datele de aur ale rundei a șaptea (`pachet_kronos::fapte`), scrise de e25-pachete. Importă uneltele Kronos NESCHIMBATE
(`unelte/conversatie_chat.py`, `conversatie_wikipedia.py`, `conversatie_text.py`, `romana_raspunsuri.py`).
Candidații (în forma lui `lucru/conversatie_chat/candidati.jsonl`), în ordine:
  - din fiecare articol din `tests/aur/curatare/wikipedia_ro/antrenare.txt` cu `pereche_din`: textele = `text_din(articol)`
    și primele 16 paragrafe nevide; pentru fiecare text, felurile „om”, „loc”, „ce”; `folosit_text` = (al câtelea text) % 2;
  - din `tests/aur/fapte/sintetice.json` (scriși de noi, fictivi): fiecare, cu felurile „om”, „loc”, „ce”.
Ies, în `tests/aur/fapte/rezultate.txt`:
  „s <h>” pentru fiecare șir (prima, textul și propozițiile lor, fără repetări, în ordinea întâlnirii):
      h(json [norm, contine(s, substantiv sau primul cuvânt), substantiv, scurtata(s), scurtata(s, 20, True),
      valoare_cheie]);
  „f <n> <h>” pentru fiecare candidat: câte fapte și h(json fapte_din(a));
  „d <h>” titlurile `alege_deoparte(cand, Random(126))`;
  „p <examen> <sha256 perechi.jsonl> <sha256 perechi_info.json fără „secunde”> <câte perechi>” pentru examenul gol și
      pentru un examen de FORMĂ (nu e examen: texte Wikipedia din candidați la „text_sursa” și o întrebare a
      generatorului, „Mersi!”, la „parte b”), cu sumele fișierelor „examen” / „deoparte” date ca text fix; „toti” =
      examenul de formă fără niciun subiect ținut deoparte (ca să intre mai multe fapte).
h = sha256[:16] al textului JSON (ensure_ascii=False).
    python3.12 -I valori_fapte.py <depozitul Kronos> <dosarul crate-ului>
"""
from __future__ import annotations

import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

kronos, crate = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(kronos))
# `module/model_conversatie.py` (de unde vine `intrebarea`, care nu atinge torch) importă torch la început; torch nu e
# instalat aici, așa că i se dă un înlocuitor gol (MagicMock) doar ca importul să treacă. Codul Kronos rămâne neschimbat.
from unittest.mock import MagicMock  # noqa: E402
for _m in ("torch", "torch.nn", "torch.nn.functional", "torch.utils", "torch.utils.data"):
    sys.modules.setdefault(_m, MagicMock())
from unelte import conversatie_chat as cc  # noqa: E402
from unelte import conversatie_wikipedia as cw  # noqa: E402
from unelte.conversatie_text import text_din  # noqa: E402
from unelte.romana_raspunsuri import contine, norm, scurtata, substantiv, valoare_cheie  # noqa: E402

aur = crate / "tests/aur/fapte"


def h(o) -> str:
    return hashlib.sha256(json.dumps(o, ensure_ascii=False).encode()).hexdigest()[:16]


def candidati() -> list[dict]:
    out = []
    for art in cw.articole(crate / "tests/aur/curatare/wikipedia_ro/antrenare.txt"):
        p = cw.pereche_din(art)
        if p is None:
            continue
        pars = [q for q in art.strip().split("\n") if q.strip()]
        for j, t in enumerate([text_din(art)] + pars[:16]):
            for tip in ("om", "loc", "ce"):
                out.append({"x": p["x"], "tip": tip, "verb": p["verb"], "prima": p["raspuns"], "definitie": p["intrebare"],
                            "text": t, "folosit_text": j % 2 == 1})
    for s in json.loads((aur / "sintetice.json").read_text(encoding="utf-8")):
        for tip in ("om", "loc", "ce"):
            out.append({**s, "tip": tip})
    return out


cand = candidati()
linii = []
sir, vazute = [], set()
for a in cand:
    for t in [a["prima"], a["text"]] + cw._PROPOZITII.split(a["text"]):
        if t not in vazute:
            vazute.add(t)
            sir.append(t)
for s in sir:
    gen = substantiv(s)
    b = gen or (s.split() or [""])[0]
    linii.append("s " + h([norm(s), contine(s, b), gen, scurtata(s), scurtata(s, 20, la_virgula=True), valoare_cheie(s)]))
pe_tip = Counter()
for a in cand:
    f = cc.fapte_din(a)
    pe_tip.update(x["tip"] for x in f)
    linii.append(f"f {len(f)} {h(f)}")
titluri = cc.alege_deoparte(cand, random.Random(cc.SAMANTA_DEOPARTE))
linii.append("d " + h(titluri))
deoparte = {cc.cheie_subiect(t) for t in titluri}
SHA_EXAMEN, SHA_DEOPARTE = "0" * 64, "1" * 64
forma = [{"parte": "c", "categorie": "forma", "intrebare": "", "text_sursa": cand[k]["text"], "subiect": cand[k]["x"]}
         for k in (0, 7, 40) if k < len(cand)] + [{"parte": "b", "categorie": "forma", "intrebare": "Mersi!"}]
for nume, examen, deop in (("gol", [], deoparte), ("forma", forma, deoparte), ("toti", forma, set())):
    # pasul `perechi` din `conversatie_chat.main`, neschimbat (fără scrierea pe disc și fără „secunde”)
    rng = random.Random(cc.SAMANTA_GENERATOR)
    fapte, numar = cc.perechi_fapte(cand, deop, rng)
    sociale = cc.perechi_sociale(rng)
    dialog = cc.perechi_dialog(fapte, rng, cate=len(fapte) // 10)
    toate = fapte + sociale + dialog
    toate, scoase = cc.scoate_scurgeri(toate, examen)
    rng.shuffle(toate)
    for i, p in enumerate(toate):
        p["id"] = f"chat_{i:06d}"
    jsonl = ("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in toate)).encode("utf-8")
    verif = cc.verifica_scurgeri(toate, examen)
    exemple = random.Random(1160).sample(toate, 20)
    info = {"nota": "S116: perechile de chat fără text alături, random.Random(1126).",
            "pe_fel": dict(Counter(p["fel"] for p in toate)), "pe_tip": dict(Counter(p["tip"] for p in toate)),
            "fapte_pe_tip": numar, "scoase_pentru_scurgeri": scoase, "verificare_scurgeri": verif,
            "exemple_random_1160": exemple, "sha256": {"perechi": hashlib.sha256(jsonl).hexdigest(), "examen": SHA_EXAMEN,
                                                       "deoparte": SHA_DEOPARTE}}
    b_info = json.dumps(info, ensure_ascii=False, indent=1).encode("utf-8")
    linii.append(f"p {nume} {hashlib.sha256(jsonl).hexdigest()} {hashlib.sha256(b_info).hexdigest()} {len(toate)}")
    print(nume, len(toate), "scoase", scoase, dict(Counter(p["fel"] for p in toate)), verif)
(aur / "rezultate.txt").write_text("\n".join(linii) + "\n", encoding="utf-8", newline="\n")
print("candidați", len(cand), "șiruri", len(sir), "titluri", len(titluri), "fapte pe tip", dict(sorted(pe_tip.items())))
