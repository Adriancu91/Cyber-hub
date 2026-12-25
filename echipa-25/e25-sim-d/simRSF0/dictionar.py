# e25-sim-d, SIM-RSF-0: încarcă cele trei dicționare publice și dă mulțimea formelor scrise.
# Scris de noi, după formatul public al fișierelor (Hunspell .dic/.aff, UniMorph, CoNLL-U). Nimic copiat.
#   D1: rospell ro_RO 3.3.10 (LGPL 2.1 / MPL 1.1, din tri-licența scrisă în capul .aff) — formele le desfacem noi din SFX/PFX
#   D2: UniMorph ron (CC BY-SA 3.0)            D3: UD_Romanian-RRT, doar train (CC BY-SA 4.0)
# Fiecare formă primește un „cod de rădăcină” (intrarea D1, lema D2/D3), folosit doar la numărat.
import os
import re
from collections import defaultdict


def _citeste_aff(cale):
    reguli = {}          # steag -> (tip, cross, [(strip, add, regex)])
    with open(cale, encoding="utf-8") as f:
        for rand in f:
            rand = rand.split("#", 1)[0].strip() if not rand.startswith("#") else ""
            p = rand.split()
            if len(p) < 4 or p[0] not in ("SFX", "PFX"):
                continue
            tip, steag = p[0], p[1]
            if len(p) == 4 and p[2] in ("Y", "N"):
                reguli[steag + tip] = (tip, p[2] == "Y", [])
                continue
            strip = "" if p[2] == "0" else p[2]
            add = "" if p[3] == "0" else p[3].split("/", 1)[0]
            cond = p[4] if len(p) > 4 else "."
            rx = re.compile((cond + "$") if tip == "SFX" else ("^" + cond))
            reguli[steag + tip][2].append((strip, add, rx))
    return reguli


def _aplica(cuv, tip, lista):
    out = []
    for strip, add, rx in lista:
        if not rx.search(cuv):
            continue
        if tip == "SFX":
            if strip and not cuv.endswith(strip):
                continue
            out.append(cuv[: len(cuv) - len(strip)] + add)
        else:
            if strip and not cuv.startswith(strip):
                continue
            out.append(add + cuv[len(strip):])
    return out


def d1_forme(dosar):
    reguli = _citeste_aff(os.path.join(dosar, "ro_RO.aff"))
    forme = {}
    with open(os.path.join(dosar, "ro_RO.dic"), encoding="utf-8") as f:
        next(f)  # primul rând = numărul de intrări
        for i, rand in enumerate(f):
            rand = rand.strip()
            if not rand:
                continue
            cuv, _, steaguri = rand.partition("/")
            rad = "d1:" + cuv
            noi = {cuv}
            sfx, pfx = [], []
            for s in steaguri:
                if s + "SFX" in reguli:
                    sfx.append(reguli[s + "SFX"])
                if s + "PFX" in reguli:
                    pfx.append(reguli[s + "PFX"])
            suf = []
            for tip, cross, lista in sfx:
                for x in _aplica(cuv, tip, lista):
                    suf.append((x, cross))
            noi.update(x for x, _ in suf)
            for tip, cross, lista in pfx:
                noi.update(_aplica(cuv, tip, lista))
                if cross:
                    for x, c2 in suf:
                        if c2:
                            noi.update(_aplica(x, tip, lista))
            for x in noi:
                forme.setdefault(x, rad)
    return forme


def d2_forme(cale):
    forme = {}
    with open(cale, encoding="utf-8") as f:
        for rand in f:
            p = rand.rstrip("\n").split("\t")
            if len(p) >= 2 and p[1]:
                for x in p[1].split():         # formele din mai multe cuvinte: fiecare cuvânt separat
                    forme.setdefault(x, "d2:" + p[0])
    return forme


def ud_cuvinte(cale):
    """(formă, lemă, upos, trăsături) pentru fiecare cuvânt sintactic (fără rândurile cu interval, fără PUNCT)."""
    out = []
    with open(cale, encoding="utf-8") as f:
        for rand in f:
            if not rand.strip() or rand.startswith("#"):
                continue
            p = rand.rstrip("\n").split("\t")
            if not p[0].isdigit():
                continue
            out.append((p[1], p[2], p[3], p[5]))
    return out


def d3_forme(cale_train):
    forme = {}
    for forma, lema, upos, _ in ud_cuvinte(cale_train):
        if upos != "PUNCT":
            forme.setdefault(forma, "d3:" + lema)
    return forme


def toate(dosar):
    d1 = d1_forme(dosar)
    d2 = d2_forme(os.path.join(dosar, "ron", "ron"))
    d3 = d3_forme(os.path.join(dosar, "ud", "ro_rrt-ud-train.conllu"))
    return {"D1": d1, "D2": d2, "D3": d3}
