"""e25-note, runda R6 (2): vectorii de probă pentru `biti_item` (biții pe item, fără motor).

Unealta lui Kronos pentru biții pe item nu există încă (o scrie când adoptă examenul: `plan/coada.md` din depozitul lui,
punctul 7); de aceea verdictele le dă un **oracol scris de mine aici, separat de crate**, după aceeași regulă
(`BITI-PE-ITEM.md`), cu un **model de probă determinist**: tokenizator pe octeți UTF-8 cu câteva îmbinări fixe și
probabilități din numărări de perechi (cu +1) pe un text mic scris de mine. Fereastra (simbolurile date modelului și
câte sunt ale răspunsului) se verifică în plus cu `simboluri_notate` ADEVĂRAT din `unelte/examen_ec1.py` (Kronos, doar
citire), la itemii la care regula EC-1 („ ” + raspuns.strip()) dă același șir ca regula examenelor (raspuns neschimbat).

Cazurile: itemi inventați (prompt „Întrebare: …⏎Răspuns:” sau text, răspunsuri scurte „ variantă” sau lungi, diacritice,
prompt gol, prompt peste context, răspuns exact cât contextul sau peste, rânduri goale, `\\r\\n`), contexte 4…512; plus,
dacă se dă un dosar cu ieșiri ale lui `construieste.py` (de la `fa_vectori_construieste.py … dosar-complet`), câteva
`itemi_r4.jsonl` adevărate ale probelor, cu contextul 512. Nimic din subiectele oficiale; nu sunt date de antrenare.

    python3.12 -I vectori/fa_vectori_biti.py <depozitul Kronos> <ieșire.jsonl.z> <sămânța> <câte> [dosar itemi_r4]
(în hub: 7171 × 300, plus 40 de itemi_r4.jsonl din probele 6969)
"""
from __future__ import annotations

import json
import math
import random
import sys
import zlib
from pathlib import Path

KRONOS, IESIRE = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
SAMANTA, CATE = int(sys.argv[3]), int(sys.argv[4])
DOSAR_R4 = Path(sys.argv[5]) if len(sys.argv) > 5 else None
R = random.Random(SAMANTA)
sys.path.insert(0, str(KRONOS))
ec1 = __import__("unelte.examen_ec1", fromlist=["simboluri_notate"])

# ---------------------------------------------------------------- modelul de probă (la fel în testul Rust)
IMBINARI = [(0x72, 0x65), (0x20, 0x61), (0xC4, 0x83), (0xC8, 0x99), (0xC8, 0x9B), (0x61, 0x72), (256, 0x20),
            (0x20, 0x6D), (0xC3, 0xAE), (0x6E, 0x74), (265, 0x72), (0x0A, 0x52)]
TEXT_INVATARE = ("ana are mere și pere în țară; măr, pârâu, câine, întrebare: răspuns. "
                 "Rezolvare: 2 + 3 = 5, iar 12 - 7 = 5. Text: frunza cade, norul trece, luna urcă.\n"
                 "Întrebare: cine are mere?\nRăspuns: ana. Întrebare: ce cade?\nRăspuns: frunza.")


def codifica(s: str) -> list[int]:
    t = list(s.encode("utf-8"))
    for k, (a, b) in enumerate(IMBINARI):
        nou, i = [], 0
        while i < len(t):
            if i + 1 < len(t) and t[i] == a and t[i + 1] == b:
                nou.append(256 + k)
                i += 2
            else:
                nou.append(t[i])
                i += 1
        t = nou
    return t


V = 256 + len(IMBINARI)
_T = codifica(TEXT_INVATARE)
C1: dict[int, int] = {}
C2: dict[tuple[int, int], int] = {}
for x, y in zip(_T, _T[1:]):
    C1[x] = C1.get(x, 0) + 1
    C2[(x, y)] = C2.get((x, y), 0) + 1


def nats(w: list[int]) -> list[float]:
    return [-math.log((C2.get((w[i], w[i + 1]), 0) + 1) / (C1.get(w[i], 0) + V)) for i in range(len(w) - 1)]


# ---------------------------------------------------------------- oracolul (regula din BITI-PE-ITEM.md)
class Refuz(Exception):
    pass


def biti_item(id_: str, prompt: str, raspuns: str, context: int) -> tuple[float, int, list[int], int]:
    if raspuns == "":
        raise Refuz(f"{id_}: răspunsul e gol")
    a = codifica(raspuns)
    if len(a) > context:
        raise Refuz(f"{id_}: răspunsul are {len(a)} simboluri, peste context")
    ids = codifica(prompt) + a
    w = ids[-(context + 1):]
    if len(w) < 2 or not a:
        raise Refuz(f"{id_}: niciun simbol de notat")
    n = min(len(a), len(w) - 1)
    r = nats(w)
    s = 0.0
    for x in r[len(r) - n:]:
        s += x
    return s / math.log(2), len(raspuns.encode("utf-8")), w, n


class Tok:
    def codifica(self, s: str) -> list[int]:
        return codifica(s)


VERIFICATE_EC1 = 0


def biti_jsonl(itemi_text: str, context: int) -> str:
    global VERIFICATE_EC1
    out = []
    for linie in itemi_text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if not linie.strip():
            continue
        r = json.loads(linie)
        b, o, w, n = biti_item(r["id"], r["prompt"], r["raspuns"], context)
        if r["raspuns"] == " " + r["raspuns"].strip():
            w2, n2 = ec1.simboluri_notate(Tok(), r, context)        # Kronos, adevărat
            assert (w2, min(n2, len(w2) - 1)) == (w, n), r["id"]
            VERIFICATE_EC1 += 1
        out.append(json.dumps({"id": r["id"], "biti": b, "octeti": o}, ensure_ascii=False) + "\n")
    return "".join(out)


# ---------------------------------------------------------------- cazurile
CUV = ["ana", "are", "mere", "țară", "școală", "înger", "câine", "pâine", "măr", "frunza", "norul", "luna", "2", "13",
       "=", "+", "„citat”", "Ω", "😀", "ﬁ", "răspuns", "întrebare", "re", "ar", "nt", "\t", "x"]


def text(a: int, b: int) -> str:
    return " ".join(R.choice(CUV) for _ in range(R.randint(a, b)))


def un_item(k: int) -> dict:
    fel = R.random()
    if fel < 0.5:
        prompt = f"Întrebare: {text(1, 12)}\nRăspuns:"
        raspuns = " " + text(1, 4)
    elif fel < 0.7:
        prompt = f"Text: {text(5, 60)}\nÎntrebare: {text(1, 8)}\nRăspuns:"
        raspuns = " " + text(1, 3)
    elif fel < 0.85:
        prompt = "Enunț:\n" + text(3, 30) + "\nRezolvare:\n"
        raspuns = text(2, 12) if R.random() < 0.8 else text(20, 80)
    elif fel < 0.93:
        prompt = ""
        raspuns = R.choice([" ", "a", " a", text(1, 5), "ab", text(1, 2), text(1, 3), text(2, 4), " " + text(1, 2)])
    elif fel < 0.99:
        prompt = text(0, 200)
        raspuns = R.choice(["  x  ", " " + text(1, 2) + " ", text(1, 3)])
    else:
        prompt = text(0, 20)
        raspuns = R.choice(["", text(30, 120)])
    return {"id": f"it-{k:03d}", "examen": "PROBA", "grup": f"g-{k // 4}", "prompt": prompt, "raspuns": raspuns}


def main() -> int:
    linii = []
    feluri = {"ok": 0, "refuz": 0}
    cazuri = []
    for i in range(CATE):
        itemi = [un_item(k) for k in range(R.randint(1, 8))]
        sep = "\r\n" if R.random() < 0.1 else "\n"
        t = sep.join(json.dumps(x, ensure_ascii=R.random() < 0.5, sort_keys=True) for x in itemi) + sep
        if R.random() < 0.1:
            t = "\n" + t + "  \n"
        cazuri.append((f"P{SAMANTA}-{i:04d}", t, R.choice([4, 8, 16, 33, 33, 64, 64, 128, 512, 512, 512, 512])))
    if DOSAR_R4 is not None:
        for p in sorted(DOSAR_R4.glob("*/itemi_r4.jsonl"))[:200]:
            t = p.read_text(encoding="utf-8")
            if t and len(cazuri) < CATE + 40:
                cazuri.append((f"R4-{p.parent.name}", t, 512))
    for nume, t, ctx in cazuri:
        try:
            rez = {"ok": biti_jsonl(t, ctx)}
            feluri["ok"] += 1
        except Refuz as e:
            rez = {"refuz": str(e)}
            feluri["refuz"] += 1
        linii.append(json.dumps({"nume": nume, "context": ctx, "itemi": t, "iesire": rez}, ensure_ascii=False))
    IESIRE.write_bytes(zlib.compress(("\n".join(linii) + "\n").encode("utf-8"), 9))
    print(f"{len(cazuri)} cazuri: {feluri}; ferestre verificate cu simboluri_notate (Kronos): {VERIFICATE_EC1}; "
          f"{IESIRE.stat().st_size} octeți", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
