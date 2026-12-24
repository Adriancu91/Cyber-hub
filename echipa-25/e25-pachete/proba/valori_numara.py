"""Runda a douăsprezecea (1a): numărările lui S229 (`unelte/a2_memoria_numarata.py`, funcția `numara`, neschimbată) pe
pachetele mici de probă, cu TOATE contextele cerute, ca să numere tot. Scrie, pentru fiecare pachet, SHA-256 al textului
canonic al numărărilor + câte rânduri are fiecare nivel (fișier mic, în hub); textul întreg doar cu --text <dosar>.

Textul canonic (același în testul Rust `tests/numara.rs`): rânduri `u <y> <număr>` (unigramele, crescător după y), apoi
pentru k = 1 … 4 rânduri `<k> <c1,…,ck> <y> <număr>` (c1 cel mai vechi), sortate după (k, contextul ca tuplu, y); doar
numerele > 0; fiecare rând se termină cu \n.

Folosire: python3 -I valori_numara.py <clona cyberspace> <dosarul tests/aur/pachet_intreg> <ieșire.json> [--text <dosar>]
Cere numpy (2.5.x).
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

kronos, aur, iesire = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
text_dosar = Path(sys.argv[sys.argv.index("--text") + 1]) if "--text" in sys.argv else None
sys.path.insert(0, str(kronos))
from unelte import a2_memoria_numarata as a2  # noqa: E402
try:
    from unelte import pachet_os as po  # noqa: E402
    citeste_ferestre = po.citeste_ferestre
except ModuleNotFoundError:  # fără torch: KFE1 citit aici, după FORMAT.md §2 (antetul, numele grupelor, începuturile)
    import struct

    def citeste_ferestre(cale):
        b = Path(cale).read_bytes()
        assert b[:4] == b"KFE1"
        versiune, pasi, adunare, lot, context, k, n_grupe = struct.unpack_from("<IQIIIII", b, 4)
        assert versiune == 1
        poz = 36
        for _ in range(n_grupe):
            poz += 4 + struct.unpack_from("<I", b, poz)[0]
        total = pasi * adunare * lot
        assert poz + 9 * total == len(b)
        return {"context": context, "k": k, "inceputuri": np.frombuffer(b, dtype="<i8", count=total, offset=poz)}

CAZURI = [("s219_10", "w2conv"), ("s219_12_5", "w2conv"), ("s219_50", "w2conv"),
          ("amestec", "w2_amestec_be12"), ("natural", "w2_amestec_be12"), ("uniform", "w2_amestec_be12")]
V = 1 << a2.V_BITI


def cereri_toate(t):
    """Toate contextele și perechile șirului (pozițiile p ≥ k), în forma lui `Cereri.pentru_lucrator`."""
    n = len(t)
    ctx, per = {}, {}
    for k in range(1, a2.ORDIN_MAX + 1):
        poz = np.arange(k, n, dtype=np.int64)
        ch = a2.chei_context(t, poz, k)
        u, inv = np.unique(ch, return_inverse=True)
        ctx[k] = u
        per[k] = np.unique(inv * V + t[poz])
    return {"ctx": ctx, "per": per, "h12": np.zeros(0, dtype=np.uint64)}


def decodeaza(ch, k):
    return tuple(int((int(ch) >> (a2.V_BITI * (j - 1))) & (V - 1)) for j in range(k, 0, -1))


rez = {"unealta": "unelte/a2_memoria_numarata.py (numara, neschimbată)", "numpy": np.__version__, "cazuri": []}
for pachet, sir in CAZURI:
    fe = citeste_ferestre(aur / "pachete" / pachet / "ferestre.bin")
    inceputuri = np.sort(fe["inceputuri"])
    lungime = fe["context"] + fe["k"]
    dosar = aur / "bucati" / sir
    index = json.loads((dosar / "index.json").read_text(encoding="utf-8"))
    t_tot = a2.citeste_sir(dosar, 0, index["simboluri_total"])
    cer = cereri_toate(t_tot)
    bucati = []
    for bu in index["bucati"]:  # exact ca `_lucrator`
        a, b = int(bu["inceput"]), int(bu["inceput"]) + int(bu["simboluri"])
        start = max(0, a - (a2.VAZUT_LUNG + 1))
        t = a2.citeste_sir(dosar, start, b)
        lo = np.searchsorted(inceputuri, a - a2.VAZUT_LUNG - lungime - 2)
        hi = np.searchsorted(inceputuri, b)
        r = a2.numara(t, start, a, b, np.asarray(inceputuri[lo:hi]), lungime, cer)
        if r:
            bucati.append(r)
    num = a2.aduna(bucati)
    randuri = [f"u {y} {int(c)}\n" for y, c in enumerate(num["uni"]) if c > 0]
    pe_nivel = {}
    for k in range(1, a2.ORDIN_MAX + 1):
        lin = []
        for j, c in enumerate(num[f"per{k}"]):
            if c > 0:
                ci, w = divmod(int(cer["per"][k][j]), V)
                lin.append((decodeaza(cer["ctx"][k][ci], k), w, int(c)))
        lin.sort()
        pe_nivel[str(k)] = len(lin)
        # totalul contextelor = suma perechilor lui (verificat, ca să știm că `ctx{k}` spune același lucru)
        for i, c in enumerate(num[f"ctx{k}"]):
            ci_per = cer["per"][k] // V == i
            assert int(c) == int(num[f"per{k}"][ci_per].sum())
        randuri += [f"{k} {','.join(map(str, c))} {w} {n}\n" for c, w, n in lin]
    text = "".join(randuri).encode("ascii")
    if text_dosar:
        text_dosar.mkdir(parents=True, exist_ok=True)
        (text_dosar / f"{pachet}.txt").write_bytes(text)
    rez["cazuri"].append({"pachet": pachet, "sir": sir, "ferestre": int(len(inceputuri)), "lungime": int(lungime),
                          "vederi": int(num["uni_N"]), "unigrame": sum(1 for c in num["uni"] if c > 0),
                          "perechi": pe_nivel, "sha256": hashlib.sha256(text).hexdigest()})
    print(pachet, rez["cazuri"][-1]["vederi"], pe_nivel)
iesire.write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
