"""Datele de aur ale rundei a noua, partea 1 (`antrenare_info.json` al lui C3), scrise de e25-pachete. Ca
`valori_formulari.py` (runda a opta): importă `unelte/conversatie_chat.py` NESCHIMBAT și rulează `formulari4` (S131) și
`formulari3` (S129) pe o rădăcină de probă, fără examenele lui Kronos, cu intrările deja scrise de runda a opta în
`tests/aur/formulari/` (`s116.jsonl`, `r2.jsonl`, `filtru_proba.json`). Păstrează `antrenare_info.json` al fiecărei
variante, octet cu octet, în `tests/aur/formulari/info_<gol|proba|proba_s129>.json`.
    python3.12 -I valori_formulari_info.py <depozitul Kronos> <dosarul crate-ului> <rădăcina hub-ului>
"""
from __future__ import annotations

import json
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
b_s116 = (aur / "s116.jsonl").read_bytes()
b_r2 = (aur / "r2.jsonl").read_bytes()
proba = json.loads((aur / "filtru_proba.json").read_text(encoding="utf-8"))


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


d_tok = json.loads(text_kgr1(hub / "integrare/kronos/vectori/mic_f32.kgr", "tokenizer.bpe"))


def ruleaza(nume: str, pas, filtru: dict) -> None:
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
        b = (dosar / "antrenare_info.json").read_bytes()
        ba = (dosar / "antrenare.jsonl").read_bytes()
    (aur / f"info_{nume}.json").write_bytes(b)
    print(nume, "cod", cod, "octeți", len(b))
    return ba


gol = {"ex_form_tot": {"sabloane_calcule": {}, "perechi": []}, "ex_calc": [], "ex_chat": [], "formulari_noi": {},
       "examen_social": {}, "interzise": []}
ba_gol = ruleaza("gol", cc.pas_formulari4, gol)
ruleaza("proba", cc.pas_formulari4, proba)
ruleaza("proba_s129", cc.pas_formulari3, proba)

# verificarea finală (aceeași expresie ca în `_pas_amestec_s129`, funcțiile Kronos neschimbate) pe fișierul variantei
# „gol” (are scurgeri față de filtrul de probă), cu examenele de probă: ca numărătorile să nu fie toate 0
ex_form, ex_calc, ex_chat = proba["ex_form_tot"]["perechi"], proba["ex_calc"], proba["ex_chat"]
b6 = cc.bucati_examene_s127([ex_form, ex_calc, ex_chat])
b8 = cc.bucati_examene_s127([ex_form, ex_calc, ex_chat], 8)
scris = [json.loads(r) for r in ba_gol.decode("utf-8").splitlines() if r.strip()]
final = {"bucati_de_6": len(cc.indici_bucati_s127(scris, b6)), "bucati_de_8": len(cc.indici_bucati_s127(scris, b8, 8)),
         "examen_chat_si_calcule": cc.scurgeri_calcule(scris, ex_chat, ex_calc),
         "examen_formulari": {k: len(v) for k, v in cc.scurgeri_formulari(scris, ex_form).items()},
         "nu_scrie_in_text_in_chat": sum(1 for p in scris if p.get("fel", "").startswith("chat") and cc.are_nu_scrie(p))}
(aur / "final_gol_cu_proba.json").write_bytes(json.dumps(final, ensure_ascii=False, indent=1).encode("utf-8"))
print("final", final)
