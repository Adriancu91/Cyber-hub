"""Datele de aur ale rundei a opta (`pachet_kronos::formulari`, C3 fără examene), scrise de e25-pachete. Importă
`unelte/conversatie_chat.py` NESCHIMBAT și rulează pașii lui `formulari4` (S131) și `formulari3` (S129) întregi, pe o
rădăcină de probă (un dosar temporar), fără examenele lui Kronos (nota centrului 23:39, Î16):
  - în locul celor trei examene, fișiere de FORMĂ: goale (varianta „gol”) sau un **filtru de probă** făcut din ieșirile
    generatorului însuși (șabloane, întrebări sociale, perechi generate de varianta „gol”, rânduri s116 / r2), nu din
    examene; `unelte.examen_calcule` (`FORMULARI_NOI`, `interzise`) și `unelte.examen_formulari` (`interzise_examen`)
    sunt înlocuite în `sys.modules` cu module de probă, iar `EXAMEN_SOCIAL` cu o listă de probă: nu se citesc;
  - s116 (`lucru/conversatie_chat/perechi.jsonl`) = pasul `perechi` al uneltei pe candidații scriși de noi din
    `tests/aur/fapte/sintetice.json`, cu examenul gol (toate perechile ne-sociale + primele 25 sociale);
  - r2 (`lucru/romana_raspunsuri_r2/antrenare.jsonl`) = rânduri de FORMĂ făcute din s116 (cu `text`), cu `\\r\\n`, un
    rând gol și unul doar cu spații;
  - tokenizerul W2 din `integrare/kronos/vectori/mic_f32.kgr` (pentru `antrenare_info.json`, care nu se compară).
Scrie în `tests/aur/formulari/`: `s116.jsonl`, `r2.jsonl`, `filtru_proba.json` și `rezultate.txt`:
  „c124|c127|soc <cheie> <câte> <h>” listele de șabloane (înainte de filtru); „z <h>” formele a 12 texte;
  „pas <nume> <sha256 perechi_calcule.jsonl> <sha256 perechi_sociale.jsonl> <sha256 antrenare.jsonl> <rânduri>
   <scoase chat> <scoase calcule> <scoase r2> <h șabloane scoase>”.
h = sha256[:16] al textului JSON (ensure_ascii=False).
    python3.12 -I valori_formulari.py <depozitul Kronos> <dosarul crate-ului> <rădăcina hub-ului>
"""
from __future__ import annotations

import hashlib
import json
import random
import struct
import sys
import tempfile
import time
import types
from pathlib import Path
from unittest.mock import MagicMock

kronos, crate, hub = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(kronos))
for _m in ("torch", "torch.nn", "torch.nn.functional", "torch.utils", "torch.utils.data"):
    sys.modules.setdefault(_m, MagicMock())
from unelte import conversatie_chat as cc  # noqa: E402

aur = crate / "tests/aur/formulari"
aur.mkdir(parents=True, exist_ok=True)


def h(o) -> str:
    return hashlib.sha256(json.dumps(o, ensure_ascii=False).encode()).hexdigest()[:16]


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def text_kgr1(cale: Path, cheie: str) -> str:
    b = cale.read_bytes()
    _, n, _ = struct.unpack_from("<IQQ", b, 4)
    p = 24
    for _ in range(n):
        (l,) = struct.unpack_from("<Q", b, p)
        k = b[p + 8:p + 8 + l].decode()
        p += 8 + l
        (f,) = struct.unpack_from("<I", b, p)
        p += 4
        if f == 3:
            (l,) = struct.unpack_from("<Q", b, p)
            v = b[p + 8:p + 8 + l].decode()
            p += 8 + l
            if k == cheie:
                return v
        else:
            p += 8
    raise SystemExit("lipsește " + cheie)


linii = []
c124, c127, soc = cc.formulari_calcule_s124(), cc.formulari_calcule_s127(), cc.sociale_s124()
for nume, d in (("c124", c124), ("c127", c127), ("soc", soc)):
    for k, v in d.items():
        linii.append(f"{nume} {k} {len(v)} {h(v)}")
probe = ["Cât face 3 + 7?", "Cât face 12,5 + 1.000?", "3x7", "Ana are 1 000 de mere și 2_3", "", "  ", "Știi cât e 0007?",
         "Ce rezultat are 3 × 7?", "Împarte 21 în 7.", "x1y22z333", "N n N", "Ce o să fac mâine?"]
linii.append("z " + h([cc.formulare_fara_numere(s) for s in probe]))

# s116: pasul `perechi` (C2) pe candidații scriși de noi, cu examenul gol
cand = []
for s in json.loads((crate / "tests/aur/fapte/sintetice.json").read_text(encoding="utf-8")):
    for tip in ("om", "loc", "ce"):
        cand.append({**s, "tip": tip})
rng = random.Random(cc.SAMANTA_GENERATOR)
fapte, _ = cc.perechi_fapte(cand, set(), rng)
toate = fapte + cc.perechi_sociale(rng) + cc.perechi_dialog(fapte, rng, cate=len(fapte) // 10)
rng.shuffle(toate)
for i, p in enumerate(toate):
    p["id"] = f"chat_{i:06d}"
sociale_vechi = [p for p in toate if p["fel"] == "chat_social"][:25]
s116 = [p for p in toate if p["fel"] != "chat_social" or p in sociale_vechi]
b_s116 = ("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in s116)).encode("utf-8")
(aur / "s116.jsonl").write_bytes(b_s116)
ne_soc = [p for p in s116 if p["fel"] != "chat_social"]

# r2: rânduri de formă
r2 = []
for i, p in enumerate(ne_soc[:60]):
    r2.append(json.dumps({"fel": "din_text", "tip": p["tip"], "prompt": p["prompt"], "intrebare": p["intrebare"],
                          "raspuns": p["raspuns"], "text": f"{p['raspuns']} {p['subiect']} are un text de probă.",
                          "cheie": p["cheie"], "id": f"r2_{i:04d}"}, ensure_ascii=False))
r2.insert(7, "")
r2.insert(20, "   ")
b_r2 = ("\r\n".join(r2) + "\r\n").encode("utf-8")
(aur / "r2.jsonl").write_bytes(b_r2)

d_tok = json.loads(text_kgr1(hub / "integrare/kronos/vectori/mic_f32.kgr", "tokenizer.bpe"))


def ruleaza(nume: str, pas, filtru: dict) -> list:
    """Rulează pasul uneltei pe o rădăcină de probă, cu examenele de formă din `filtru`; întoarce perechile de calcul."""
    ec = types.ModuleType("unelte.examen_calcule")
    ec.FORMULARI_NOI = filtru["formulari_noi"]
    ec.interzise = lambda _ex: {tuple(t) for t in filtru["interzise"]}
    ef = types.ModuleType("unelte.examen_formulari")
    ef.interzise_examen = lambda _ex: set()
    sys.modules["unelte.examen_calcule"], sys.modules["unelte.examen_formulari"] = ec, ef
    cc.EXAMEN_SOCIAL = filtru["examen_social"]
    with tempfile.TemporaryDirectory() as t:
        rad = Path(t)
        for cale, b in ((cc.PERECHI, b_s116), (cc.R2, b_r2),
                        (cc.EXAMEN_CALCULE, json.dumps({"perechi": filtru["ex_calc"]}, ensure_ascii=False).encode()),
                        (cc.EXAMEN, json.dumps({"perechi": filtru["ex_chat"]}, ensure_ascii=False).encode()),
                        (cc.EXAMEN_FORMULARI, json.dumps(filtru["ex_form_tot"], ensure_ascii=False).encode()),
                        ("date/ws/bpe_16384.json", json.dumps(d_tok, ensure_ascii=False).encode())):
            (rad / cale).parent.mkdir(parents=True, exist_ok=True)
            (rad / cale).write_bytes(b)
        cod = pas(rad, time.time())
        dosar = rad / (cc.DOSAR6 if pas is cc.pas_formulari4 else cc.DOSAR5)
        bc, bs, ba = (tuple((dosar / n).read_bytes() for n in ("perechi_calcule.jsonl", "perechi_sociale.jsonl",
                                                              "antrenare.jsonl")))
        info = json.loads((dosar / "antrenare_info.json").read_text(encoding="utf-8"))
    sc = info["scoase_pentru_scurgeri"]
    linii.append(f"pas {nume} {sha(bc)} {sha(bs)} {sha(ba)} {info['perechi_total']} {sc['chat']} {sc['calcule']} "
                 f"{sc['r2']} {h(info['sabloane_scoase_fiindca_sunt_in_examene'])}")
    print(nume, "cod", cod, "rânduri", info["perechi_total"], "scoase", sc, "șabloane scoase",
          len(info["sabloane_scoase_fiindca_sunt_in_examene"]), "pe operație", info["pe_operatie"])
    return [json.loads(r) for r in bc.decode().splitlines()]


gol = {"ex_form_tot": {"sabloane_calcule": {}, "perechi": []}, "ex_calc": [], "ex_chat": [], "formulari_noi": {},
       "examen_social": {}, "interzise": []}
calc = ruleaza("gol", cc.pas_formulari4, gol)

# filtrul de probă: DIN IEȘIRILE GENERATORULUI (nu din examene)
def ca_calcul(p):
    return {"intrebare": p["intrebare"], "a": p["numere"][0], "b": p["numere"][1], "operatie": p["tip"]}


proba = {
    "ex_form_tot": {
        "sabloane_calcule": {"adunare": [c127["adunare"][i] for i in (0, 10, 40)], "impartire": [c127["impartire"][5]]},
        "perechi": [{"parte": "social", "intrebare": soc["salut"][5]},
                    {"parte": "calcul", **ca_calcul(calc[7])},
                    {"parte": "chat", "intrebare": ne_soc[3]["intrebare"]}]},
    "ex_calc": [ca_calcul(calc[i]) for i in (100, 2500)],
    "ex_chat": [{"parte": "a", "intrebare": ne_soc[11]["intrebare"], "raspuns_asteptat": ne_soc[11]["raspuns"],
                 "text_sursa": json.loads(r2[30])["text"]},
                {"parte": "c", "intrebare": "Salut!", "raspuns_asteptat": "", "text_sursa": ""}],
    "formulari_noi": {"scadere": [c127["scadere"][3]]},
    "examen_social": {"ce_faci": [soc["ce_faci"][2]]},
    "interzise": [[3, 7, "adunare"], [5, 6, "inmultire"], [12, 4, "scadere"]],
}
proba["interzise"] += [[c["a"], c["b"], c["operatie"]] for c in proba["ex_calc"]]
(aur / "filtru_proba.json").write_text(json.dumps(proba, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
ruleaza("proba", cc.pas_formulari4, proba)
ruleaza("proba_s129", cc.pas_formulari3, proba)
(aur / "rezultate.txt").write_text("\n".join(linii) + "\n", encoding="utf-8", newline="\n")
print("s116", len(s116), "r2", len(r2), "rezultate", len(linii))
