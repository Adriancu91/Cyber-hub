"""Suprapunerea surselor noi cu examenul EC-1 al lui Kronos (agentul `examene`, pasul 8).

    python suprapunere.py --ec1 <cyberspace>/docs/conversatie --surse iesire/*.jsonl --iesire SUPRAPUNERE_EC1.json

Doar Python standard, doar citire. Din EC-1 ia: cele 1.500 de replici ținute deoparte (`ec1/conv_tinut_deoparte.jsonl`),
perechile N2 / N3 / N4 (`examen_chat.json`, `examen_calcule.json`, `examen_formulari.json`) și titlurile celor 1.773 de
articole Wikipedia ținute deoparte pentru faptele noi (`chat_deoparte_titluri.json`). Sumele fișierelor EC-1 se
verifică cu `ec1/MANIFEST.json` (refuz dacă nu se potrivesc).

Trei măsuri, fiecare pe înregistrare (un rând JSONL al unei surse):
  1. bucăți de 6 cuvinte comune cu întrebările / răspunsurile EC-1 (ca la N4);
  2. bucăți de 50 de litere comune cu răspunsurile lungi și textele-sursă EC-1 (ca `scurgeri_examen.py`);
  3. subiectele: un titlu ținut deoparte (≥ 2 cuvinte sau ≥ 6 litere) sau un subiect EC-1 care apare întreg în text.
Regula de scoatere (scrisă înainte de cifre): o înregistrare cu oricare din cele trei potriviri se scoate.
Bucățile de 6 cuvinte care apar în ≥ 20 de înregistrări ale aceleiași surse sunt formule obișnuite ale limbii
(„care este numele lui …”) și nu se numără — câte au fost scrie în ieșire.

Pentru rețeta bibliotecii `conversatie-ro` (pasul 3, pe TUF; versiunea 1.1, 25 dec 2026):
    python suprapunere.py --ec1 <cyberspace>/docs/conversatie --surse $D/candidati/set.jsonl \
        --iesire $D/suprapunere.json --ids-scoase $D/examene_ids.txt --numaratori $D/suprapunere_numaratori.json
`--ids-scoase` scrie id-urile scoase, unul pe rând, în forma pe care o citește `aduna_set --examene` (primul câmp;
rândurile cu `#` la început se sar). Refuză (cod 2, nimic scris) dacă o înregistrare scoasă n-are id, dacă un id
începe cu `#` sau conține tab, `·`, `|` ori capăt de rând (`aduna_set` l-ar tăia sau sări) sau dacă două înregistrări
au același id. `--numaratori` scrie aceeași ieșire fără id-uri și fără titlurile EC-1 găsite — doar numere, pentru hub.
Regula de scoatere nu se schimbă.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import SEDILA, bucati_cuvinte, bucati_litere, bucati_litere_toate, citeste_jsonl, pliaza  # noqa: E402

PRAG_FORMULA = 20
FISIERE_EC1 = ["ec1/conv_tinut_deoparte.jsonl", "examen_chat.json", "examen_calcule.json", "examen_formulari.json"]


def _sha(cale: Path) -> str:
    return hashlib.sha256(cale.read_bytes()).hexdigest()


def incarca_ec1(dosar: Path, verifica: bool = True) -> dict:
    dosar = Path(dosar)
    if verifica:
        man = json.loads((dosar / "ec1/MANIFEST.json").read_text("utf-8"))["fisiere"]
        for f in FISIERE_EC1:
            cheie = "docs/conversatie/" + f
            if man[cheie]["sha256"] != _sha(dosar / f):
                raise SystemExit(f"REFUZ: {f} nu are suma din ec1/MANIFEST.json")
    texte_scurte, texte_lungi, subiecte = [], [], set()
    for r in citeste_jsonl(dosar / "ec1/conv_tinut_deoparte.jsonl"):
        texte_scurte += [r.get("intrebare", ""), r.get("raspuns", ""), r.get("prompt", "")]
        texte_lungi.append(r.get("prompt", ""))
        if r.get("subiect"):
            subiecte.add(r["subiect"])
    for f in ["examen_chat.json", "examen_calcule.json", "examen_formulari.json"]:
        for r in json.loads((dosar / f).read_text("utf-8")).get("perechi", []):
            for k in ("intrebare", "raspuns_asteptat", "raspuns"):
                if isinstance(r.get(k), str):
                    texte_scurte.append(r[k])
            if isinstance(r.get("text_sursa"), str):
                texte_lungi.append(r["text_sursa"])
            if r.get("subiect"):
                subiecte.add(r["subiect"])
    titluri = json.loads((dosar / "chat_deoparte_titluri.json").read_text("utf-8"))["titluri"]
    return {"texte_scurte": texte_scurte, "texte_lungi": texte_lungi, "subiecte": sorted(subiecte),
            "titluri": titluri}


def nume_cautabile(nume: list[str]) -> dict:
    """Numele de căutat. Cu ≥ 2 cuvinte: pliate (fără diacritice și majuscule), indexate după primul cuvânt.
    Cu un singur cuvânt (≥ 6 litere): doar cu majuscula lor, în mijlocul propoziției (nume propriu) — altfel
    titluri ca „Aceasta”, „Grădina”, „Perioada” s-ar potrivi cu orice text românesc (vezi `REGULA_UN_CUVANT`)."""
    idx: dict[str, list[str]] = collections.defaultdict(list)
    simple: set[str] = set()
    simple_pliate: set[str] = set()
    for n in nume:
        baza = n.replace("_", " ").split(" (")[0].translate(SEDILA).strip()
        p = pliaza(baza)
        c = p.split()
        if not c:
            continue
        if len(c) >= 2:
            idx[c[0]].append(p)
        elif len(p) >= 6:
            simple_pliate.add(p)
            if baza[:1].isupper():
                simple.add(baza)
    return {"multe": idx, "simple": simple, "simple_pliate": simple_pliate}


REGULA_UN_CUVANT = ("titlurile dintr-un singur cuvânt se caută cu majuscula lor, nu la început de propoziție "
                    "(prima rulare, cu ele pliate, a prins cuvinte obișnuite: „aceasta” în 314 itemi XQuAD)")
_RE_CUV = re.compile(r"[^\W\d_][\w\-]*", re.UNICODE)


def gaseste_nume(text: str, idx: dict, strict: bool = False) -> set[str]:
    p = pliaza(text)
    t = " " + p + " "
    gasite = set()
    for w in set(p.split()):
        for n in idx["multe"].get(w, ()):
            if " " + n + " " in t:
                gasite.add(n)
    if idx["simple"] or strict:
        tt = text.translate(SEDILA)
        for m in _RE_CUV.finditer(tt):
            w = m.group(0)
            if strict:
                if pliaza(w) in idx.get("simple_pliate", ()):
                    gasite.add(pliaza(w))
                continue
            if w in idx["simple"]:
                inainte = tt[:m.start()].rstrip()
                if inainte and inainte[-1] not in ".!?:\"„«\n":
                    gasite.add(w)
    return gasite


def text_inregistrare(r: dict) -> str:
    parti = []
    for k in ("prompt", "raspuns", "text"):
        if isinstance(r.get(k), str):
            parti.append(r[k])
    for rep in r.get("replici", []) or []:
        parti.append(rep)
    return "\n".join(parti)


def masoara(ec1: dict, surse: dict[str, list[dict]]) -> dict:
    c6 = set()
    for t in ec1["texte_scurte"] + ec1["texte_lungi"]:
        c6 |= bucati_cuvinte(t)
    l50 = set()
    for t in ec1["texte_lungi"] + [x for x in ec1["texte_scurte"] if len(x) >= 50]:
        l50 |= bucati_litere(t)
    idx_titluri = nume_cautabile(ec1["titluri"])
    idx_subiecte = nume_cautabile(ec1["subiecte"])
    rezultat = {"ec1": {"bucati_6_cuvinte": len(c6), "bucati_50_litere": len(l50), "titluri_deoparte": len(ec1["titluri"]),
                        "titluri_cautabile": len(idx_titluri["simple"]) + sum(map(len, idx_titluri["multe"].values())), "subiecte": len(ec1["subiecte"]),
                        "subiecte_cautabile": len(idx_subiecte["simple"]) + sum(map(len, idx_subiecte["multe"].values()))},
                "regula_un_cuvant": REGULA_UN_CUVANT,
                "regula": "se scoate orice înregistrare cu o bucată de 6 cuvinte (nu formulă), o bucată de 50 de litere "
                          "sau un titlu ținut deoparte / subiect EC-1 întreg",
                "surse": {}}
    for nume, randuri in surse.items():
        pe_rand = []
        frecv = collections.Counter()
        for r in randuri:
            t = text_inregistrare(r)
            b6 = bucati_cuvinte(t) & c6
            frecv.update(b6)
            pe_rand.append((r, t, b6))
        formule = {b for b, n in frecv.items() if n >= PRAG_FORMULA}
        n6 = n50 = nt = ns = nt_strict = 0
        scoase, exemple_titluri = [], collections.Counter()
        octeti = octeti_ramasi = 0
        for r, t, b6 in pe_rand:
            o = len(t.encode("utf-8"))
            octeti += o
            h6 = bool(b6 - formule)
            h50 = any(b in l50 for b in bucati_litere_toate(t)) if l50 else False
            ht = gaseste_nume(t, idx_titluri)
            hs = gaseste_nume(t, idx_subiecte)
            nt_strict += bool(gaseste_nume(t, idx_titluri, strict=True))
            n6 += h6
            n50 += h50
            nt += bool(ht)
            ns += bool(hs)
            exemple_titluri.update(ht)
            if h6 or h50 or ht or hs:
                scoase.append(r.get("id"))
            else:
                octeti_ramasi += o
        rezultat["surse"][nume] = {
            "inregistrari": len(randuri), "octeti": octeti,
            "cu_6_cuvinte": n6, "cu_50_litere": n50, "cu_titlu_deoparte": nt, "cu_titlu_deoparte_pliat_orice_loc": nt_strict, "cu_subiect_ec1": ns,
            "formule_neluate_in_seama": len(formule),
            "scoase": len(scoase), "raman": len(randuri) - len(scoase), "octeti_raman": octeti_ramasi,
            "titluri_cele_mai_dese": exemple_titluri.most_common(15),
            "id_scoase": scoase,
        }
    return rezultat


_INTERZIS_IN_ID = ("\t", "·", "|", "\n", "\r")


def verifica_id_uri(surse: dict[str, list[dict]]) -> list[str]:
    """Id-urile trebuie să treacă neatinse prin cititorul de listă al `aduna_set` (primul câmp, `#` = comentariu)."""
    greseli, vazute = [], {}
    for nume, randuri in surse.items():
        for i, r in enumerate(randuri, 1):
            idv = r.get("id")
            if not isinstance(idv, str) or not idv.strip():
                greseli.append(f"{nume} rândul {i}: fără id")
                continue
            if idv != idv.strip() or idv.startswith("#") or any(c in idv for c in _INTERZIS_IN_ID):
                greseli.append(f"{nume} rândul {i}: id-ul nu se poate scrie pe listă (spații la capete, `#` la început "
                               "sau tab / · / | / capăt de rând)")
                continue
            if idv in vazute:
                greseli.append(f"{nume} rândul {i}: același id ca {vazute[idv]}")
                continue
            vazute[idv] = f"{nume} rândul {i}"
    return greseli


def scrie_ids_scoase(cale: Path, rez: dict) -> int:
    ids = []
    for s in rez["surse"].values():
        ids += s["id_scoase"]
    cale = Path(cale)
    cale.parent.mkdir(parents=True, exist_ok=True)
    with cale.open("w", encoding="utf-8", newline="\n") as f:
        f.write(f"# scoase de examene/conversatie-2/program/suprapunere.py (EC-1): {len(ids)}\n")
        for i in ids:
            f.write(i + "\n")
    return len(ids)


def doar_numere(rez: dict) -> dict:
    """Ieșirea fără id-uri de înregistrări și fără titlurile EC-1 găsite: poate intra în hub."""
    out = {k: v for k, v in rez.items() if k != "surse"}
    out["surse"] = {n: {k: v for k, v in s.items() if k not in ("id_scoase", "titluri_cele_mai_dese")}
                    for n, s in rez["surse"].items()}
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--ec1", type=Path, required=True, help="dosarul docs/conversatie din cyberspace")
    p.add_argument("--surse", type=Path, nargs="+", required=True)
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--ids-scoase", type=Path, help="lista id-urilor scoase, pentru `aduna_set --examene`")
    p.add_argument("--numaratori", type=Path, help="ieșirea fără id-uri și fără titluri (doar numere, pentru hub)")
    a = p.parse_args(argv)
    ec1 = incarca_ec1(a.ec1)
    surse = {f.stem: citeste_jsonl(f) for f in a.surse}
    if a.ids_scoase:
        greseli = verifica_id_uri(surse)
        if greseli:
            for g in greseli[:20]:
                print("REFUZ:", g, file=sys.stderr)
            print(f"REFUZ: {len(greseli)} probleme cu id-urile; nimic scris", file=sys.stderr)
            return 2
    rez = masoara(ec1, surse)
    a.iesire.write_text(json.dumps(rez, ensure_ascii=False, indent=1), "utf-8")
    if a.ids_scoase:
        n = scrie_ids_scoase(a.ids_scoase, rez)
        print(f"{a.ids_scoase}: {n} id-uri scoase")
    if a.numaratori:
        a.numaratori.write_text(json.dumps(doar_numere(rez), ensure_ascii=False, indent=1), "utf-8")
    for n, s in rez["surse"].items():
        print(f"{n}: {s['inregistrari']} înregistrări; 6 cuv. {s['cu_6_cuvinte']}, 50 lit. {s['cu_50_litere']}, "
              f"titluri {s['cu_titlu_deoparte']}, subiecte {s['cu_subiect_ec1']} → scoase {s['scoase']}, rămân {s['raman']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
