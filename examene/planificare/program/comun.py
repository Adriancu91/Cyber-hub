"""Bucăți comune pentru examenul de planificare PLAN-1 (agentul `examene`, pasul 4).

Doar Python standard. Nimic de aici nu scrie text de examen: rețetele vin din Wikibooks Cookbook (scrise de oameni,
copia din 1 mai 2022, dinainte de modelele de chat), problemele cu blocuri vin din PlanBench (generatorul de stări
al lui Slaney și Thiébaux + șabloanele de propoziții ale autorilor PlanBench). Aici stau doar sursele fixate (adresă,
sumă), curățarea marcajului wiki, citirea propozițiilor PlanBench și simulatorul lumii cu blocuri (regulile din
domeniul PDDL al PlanBench), care spune determinist dacă o acțiune se poate face și cât de departe e ținta.
"""

from __future__ import annotations

import hashlib
import html
import json
import random
import re
from collections import deque
from pathlib import Path
from typing import Iterable

SAMANTA = 20261223
DATA_ACCESARII = "2026-12-23"
REVIZIE_PLANBENCH = "fc638a1aff7df3fe7a1a1d289fa2c04cc24dc284"
_RAW = f"https://raw.githubusercontent.com/karthikv792/LLMs-Planning/{REVIZIE_PLANBENCH}/"

SURSE = {
    "wikibooks_2022": {
        "url": "https://archive.org/download/enwikibooks-20220501/enwikibooks-20220501-pages-articles.xml.bz2",
        "sha256": "e223099d81463fe1d7efc954dc4d2088097ff5d45f0130f1da5b75c6aaca9fab",
        "octeti": 182901765,
        "licenta": "CC BY-SA 3.0 + GFDL (fișa copiei la Internet Archive: „Attribution-Share Alike 3.0”); azi "
                   "Wikimedia publică textul sub CC BY-SA 4.0 + GFDL (dumps.wikimedia.org/legal.html, citit "
                   "23 dec 2026). Atribuirea: autorii paginii, istoria pe en.wikibooks.org; schimbările noastre: doar "
                   "scos marcajul wiki",
        "autor": "Contribuitorii Wikibooks, cartea „Cookbook” (copia Wikimedia din 1 mai 2022, păstrată de "
                 "Internet Archive; md5 d7bae272… și sha1 27a03a26… = cele publicate de Wikimedia)",
    },
    "planbench_bw": {
        "url": _RAW + "plan-bench/prompts/blocksworld/task_1_plan_generation.json",
        "sha256": "8dd4ce10bf082b580720a91001ae77b4cdc611e79122760fa6673186b28a3e21",
        "octeti": 1409326,
        "licenta": "MIT (Copyright (c) 2024 Valmeekam Karthik; textul în EXAMEN/LICENTE.md)",
        "autor": "Valmeekam, Marquez, Olmo, Sreedharan, Kambhampati, „PlanBench” (NeurIPS 2023); stările din "
                 "generatorul bwstates (Slaney și Thiébaux)",
    },
    "planbench_config": {
        "url": _RAW + "plan-bench/configs/blocksworld.yaml",
        "sha256": "9ac6efafe7be5088b63e62be2d57ad722bc5d36c41af6bbffd8785468d97525e",
        "octeti": 3967,
        "licenta": "MIT (la fel)",
        "autor": "autorii PlanBench (șabloanele propozițiilor: acțiunile și faptele)",
    },
    "planbench_licenta": {
        "url": _RAW + "LICENSE",
        "sha256": "8ceb8602ab71baf5ef0fc42184aabf51104496b2f2bfb874aed6ca41473f4cfa",
        "octeti": 1074,
        "licenta": "MIT (textul licenței însuși)",
        "autor": "Valmeekam Karthik",
    },
}

# Șabloanele PlanBench (din `configs/blocksworld.yaml`, verificate în text la adunare): acțiunile și culorile.
ACTIUNI = {"pick-up": "pick up the {}", "put-down": "put down the {}", "stack": "stack the {} on top of the {}",
           "unstack": "unstack the {} from on top of the {}"}
CULORI = ("red", "blue", "orange", "yellow", "white", "magenta", "black", "cyan", "green", "violet", "silver", "gold")

# Cât de mult intră din Cookbook în examen și ce se cere unei rețete (fixat înainte de orice notare).
RETETE_EXAMEN = 500
PASI_MIN, PASI_MAX = 3, 12
PAS_MIN, PAS_MAX = 15, 500            # caractere pe pas, după curățare
ANTET_MAX = 1500                       # titlu + ingrediente, caractere
DATA_MODELE = "2022-11-30"             # nimic de după lansarea modelelor de chat (în plus: copia e din mai 2022)


def sha256_octeti(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_fisier(cale: Path) -> str:
    h = hashlib.sha256()
    with Path(cale).open("rb") as f:
        for bucata in iter(lambda: f.read(1 << 20), b""):
            h.update(bucata)
    return h.hexdigest()


def scrie_jsonl(cale: Path, randuri: Iterable[dict]) -> int:
    n = 0
    with Path(cale).open("w", encoding="utf-8", newline="\n") as f:
        for r in randuri:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
            n += 1
    return n


def citeste_jsonl(cale: Path) -> list[dict]:
    with Path(cale).open(encoding="utf-8") as f:
        return [json.loads(r) for r in f if r.strip()]


def rng(*chei: object) -> random.Random:
    """Un generator determinist pentru fiecare item (aceeași cheie → aceeași alegere, pe orice mașină)."""
    s = "|".join(str(c) for c in (SAMANTA, *chei))
    return random.Random(int(hashlib.sha256(s.encode()).hexdigest()[:16], 16))


def cheie_ordine(titlu: str) -> str:
    """Ordinea fixă după care se aleg rețetele examenului (nu depinde de ordinea din copie)."""
    return hashlib.sha256(f"{SAMANTA}|{titlu}".encode()).hexdigest()


# ---------------------------------------------------------------- marcajul wiki (doar se scoate, nu se scrie nimic)

_COMENT = re.compile(r"<!--.*?-->", re.S)
_REF = re.compile(r"<ref[^>/]*/>|<ref[^>]*>.*?</ref>", re.S | re.I)
_FISIER = re.compile(r"\[\[(?:File|Image|Category):[^\[\]]*(?:\[\[[^\[\]]*\]\][^\[\]]*)*\]\]", re.I)
_LEG_PIPE = re.compile(r"\[\[[^\[\]|]*\|([^\[\]]*)\]\]")
_LEG = re.compile(r"\[\[(?:Cookbook:|w:|wikipedia:|:)?([^\[\]|]*)\]\]", re.I)
_EXT = re.compile(r"\[(?:https?:)?//[^\s\]]+\s+([^\]]*)\]")
_EXT_GOL = re.compile(r"\[(?:https?:)?//[^\s\]]+\]")
_TAG = re.compile(r"</?[a-zA-Z][^>]*>")
_SPATII = re.compile(r"[ \t]+")


def fara_sabloane(text: str) -> str:
    """Scoate {{…}} (și imbricate). Ce rămâne e doar textul scris de oameni."""
    rez, adanc, i = [], 0, 0
    while i < len(text):
        if text.startswith("{{", i):
            adanc += 1
            i += 2
        elif text.startswith("}}", i) and adanc:
            adanc -= 1
            i += 2
        else:
            if not adanc:
                rez.append(text[i])
            i += 1
    return "".join(rez)


def curata_rand(text: str) -> str:
    t = _COMENT.sub("", text)
    t = _REF.sub("", t)
    t = fara_sabloane(t)
    t = _FISIER.sub("", t)
    t = _LEG_PIPE.sub(r"\1", t)
    t = _LEG.sub(r"\1", t)
    t = _EXT.sub(r"\1", t)
    t = _EXT_GOL.sub("", t)
    t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
    t = _TAG.sub("", t)
    t = t.replace("'''", "").replace("''", "")
    t = html.unescape(t).replace("\u00a0", " ")
    return _SPATII.sub(" ", t).strip()


def sectiune(text: str, nume: tuple[str, ...]) -> str | None:
    """Textul secțiunii de nivel 2 (== Nume ==) cu unul dintre nume, până la următorul titlu de nivel 2."""
    m = re.search(r"^==\s*(" + "|".join(nume) + r")\s*==\s*$", text, re.M | re.I)
    if not m:
        return None
    rest = text[m.end():]
    urm = re.search(r"^==[^=]", rest, re.M)
    return rest[: urm.start()] if urm else rest


def reteta(titlu: str, text: str) -> dict | None:
    """O pagină Cookbook → {titlu, ingrediente, pasi}; None dacă nu e o rețetă curată (regula fixă de mai jos)."""
    ing = sectiune(text, ("Ingredients",))
    proc = sectiune(text, ("Procedure", "Method", "Directions", "Preparation", "Instructions"))
    if ing is None or proc is None:
        return None
    if re.search(r"^(##|#\*|#:|\*#)", proc, re.M):          # pași cu sub-pași: nu intră
        return None
    pasi = [curata_rand(r[1:]) for r in proc.split("\n") if r.startswith("#")]
    ingr = [curata_rand(r.lstrip("*").strip()) for r in ing.split("\n") if r.startswith("*")]
    ingr = [i for i in ingr if i]
    if not (PASI_MIN <= len(pasi) <= PASI_MAX) or not ingr:
        return None
    for p in [*pasi, *ingr]:
        if re.search(r"[\[\]{}<>|=]", p):                   # a rămas marcaj: nu intră
            return None
    if any(not (PAS_MIN <= len(p) <= PAS_MAX) for p in pasi) or len(set(pasi)) != len(pasi):
        return None
    nume = curata_rand(titlu.split(":", 1)[1])
    if len(nume) + sum(len(i) + 3 for i in ingr) > ANTET_MAX:
        return None
    return {"titlu": nume, "ingrediente": ingr, "pasi": pasi}


def antet_reteta(r: dict) -> str:
    """Titlul și ingredientele, cu titlurile de secțiune ale paginii („Ingredients”, „Procedure”)."""
    ingr = "\n".join(f"* {i}" for i in r["ingrediente"])
    return f"{r['titlu']}\n\nIngredients\n{ingr}\n\nProcedure\n"


def pasi_numerotati(pasi: list[str], de_la: int = 1) -> str:
    return "".join(f"{k}. {p}\n" for k, p in enumerate(pasi, de_la))


# ---------------------------------------------------------------- lumea cu blocuri (PlanBench, domeniul cu 4 acțiuni)

_FAPT_PE = re.compile(r"^the (\w+) block is on top of the (\w+) block$")
_FAPT_MASA = re.compile(r"^the (\w+) block is on the table$")
_FAPT_LIBER = re.compile(r"^the (\w+) block is clear$")


def desparte_fapte(fraza: str) -> list[str]:
    fraza = fraza.strip().rstrip(".")
    bucati = fraza.split(", ")
    if " and " in bucati[-1]:
        a, b = bucati[-1].rsplit(" and ", 1)
        bucati[-1:] = [a, b]
    return [b.strip() for b in bucati if b.strip()]


def citeste_enunt(enunt: str) -> tuple[dict, list[tuple[str, str]]]:
    """Enunțul PlanBench → (starea, ținta). Starea = {'pe': {bloc: dedesubt sau 'masa'}, 'mana': None}.
    Refuză (ValueError) dacă enunțul nu descrie o stare întreagă și coerentă."""
    m = re.fullmatch(r"As initial conditions I have that, (.*)\.\nMy goal is to have that (.*)\.", enunt.strip(), re.S)
    if not m:
        raise ValueError("enunț în alt format")
    pe, libere, mana_goala = {}, set(), False
    for f in desparte_fapte(m.group(1)):
        if f == "the hand is empty":
            mana_goala = True
        elif (x := _FAPT_PE.match(f)):
            pe[x.group(1)] = x.group(2)
        elif (x := _FAPT_MASA.match(f)):
            pe[x.group(1)] = "masa"
        elif (x := _FAPT_LIBER.match(f)):
            libere.add(x.group(1))
        else:
            raise ValueError(f"fapt necunoscut: {f!r}")
    tinta = []
    for f in desparte_fapte(m.group(2)):
        x = _FAPT_PE.match(f)
        if not x:
            raise ValueError(f"țintă necunoscută: {f!r}")
        tinta.append((x.group(1), x.group(2)))
    blocuri = set(pe) | {d for d in pe.values() if d != "masa"}
    if not mana_goala or set(pe) != blocuri or not blocuri <= set(CULORI):
        raise ValueError("stare incompletă")
    if libere != blocuri - set(pe.values()):
        raise ValueError("blocurile libere nu se potrivesc cu stivele")
    for b in blocuri:                                       # fără cicluri
        vazut, x = set(), b
        while x != "masa":
            if x in vazut:
                raise ValueError("ciclu în stive")
            vazut.add(x)
            x = pe[x]
    return {"pe": pe, "mana": None}, tinta


def cheie_stare(s: dict) -> tuple:
    return (tuple(sorted(s["pe"].items())), s["mana"])


def libere(s: dict) -> set[str]:
    return set(s["pe"]) - set(s["pe"].values()) - ({s["mana"]} if s["mana"] else set())


def actiuni(s: dict) -> list[tuple[str, ...]]:
    """Acțiunile care se pot face în starea s (precondițiile din domeniul PDDL PlanBench), în ordine fixă."""
    rez = []
    if s["mana"] is None:
        for b in sorted(libere(s)):
            rez.append(("pick-up", b) if s["pe"][b] == "masa" else ("unstack", b, s["pe"][b]))
    else:
        h = s["mana"]
        rez.append(("put-down", h))
        for b in sorted(libere(s)):
            rez.append(("stack", h, b))
    return rez


def aplica(s: dict, a: tuple[str, ...]) -> dict:
    if a not in actiuni(s):
        raise ValueError(f"acțiunea {a} nu se poate face aici")
    pe = dict(s["pe"])
    if a[0] in ("pick-up", "unstack"):
        del pe[a[1]]
        return {"pe": pe, "mana": a[1]}
    pe[a[1]] = "masa" if a[0] == "put-down" else a[2]
    return {"pe": pe, "mana": None}


def atinsa(s: dict, tinta: list[tuple[str, str]]) -> bool:
    return all(s["pe"].get(x) == y for x, y in tinta)


def distante(s0: dict, tinta: list[tuple[str, str]]) -> dict:
    """Căutare în lățime de la s0: pentru fiecare stare atinsă, câți pași mai sunt până la țintă (cel mai scurt)."""
    stari, ordine, coada = {cheie_stare(s0): s0}, [cheie_stare(s0)], deque([s0])
    urm: dict[tuple, list[tuple]] = {}
    while coada:
        s = coada.popleft()
        k = cheie_stare(s)
        urm[k] = []
        for a in actiuni(s):
            t = aplica(s, a)
            kt = cheie_stare(t)
            urm[k].append(kt)
            if kt not in stari:
                stari[kt] = t
                ordine.append(kt)
                coada.append(t)
    dist = {k: 0 for k, s in stari.items() if atinsa(s, tinta)}
    schimbat = True
    while schimbat:                                         # spațiul e mic (≤ 5 blocuri): iterăm până nu se schimbă
        schimbat = False
        for k in ordine:
            d = min((dist[t] + 1 for t in urm[k] if t in dist), default=None)
            if d is not None and (k not in dist or d < dist[k]):
                dist[k] = d
                schimbat = True
    return dist


def text_actiune(a: tuple[str, ...]) -> str:
    return ACTIUNI[a[0]].format(*(f"{b} block" for b in a[1:]))


def prompt_blocuri(enunt: str, pasi_facuti: list[str]) -> str:
    """Formatul PlanBench (partea [STATEMENT] … [PLAN] a întrebării), fără exemplul rezolvat din față."""
    return "[STATEMENT]\n" + enunt.strip() + "\n\nMy plan is as follows:\n\n[PLAN]\n" + "".join(
        p + "\n" for p in pasi_facuti)
