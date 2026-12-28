"""Scurgerile unui examen ținut deoparte într-un raft nou al bibliotecii (doar Python standard: merge pe TUF).

Scris de agentul `examene`, 28 dec 2026 (C-216: rafturile noi — Europarl RO, DGT-TM 2012, discuțiile articolelor
Wikipediei RO, `adrian-carti` — verificate față de examene pe măsură ce le apar sumele). Doar citește; în ieșire doar
numere și id-uri (nimic din text).

Două feluri de căutare, fiecare cu regula lui deja scrisă (aici doar puse într-un singur program):

- `--metoda caractere50` (R4, CM-1: `examene/r4/program/scurgeri.py`, `conversatie-mica/program/scoate_din_set.py`):
  bucăți de 50 de caractere din textul normalizat (ș / ț cu virgulă, litere mici, spațiile adunate); o bucată care apare
  în ≥ 3 itemi ai examenului e formulă comună și nu se numără (`--prag-comuna`, implicit 3).
- `--metoda cuvinte6` (lista lui Adrian: `echipa-25/e25-masura-adrian/REGULA.md` §6): cuvintele textului normalizat (NFC,
  ș / ț cu virgulă, litere mici; cuvânt = șir de litere și cifre); bucăți de 6 cuvinte la rând, iar o întrebare mai scurtă
  de 6 cuvinte se caută întreagă (toate cuvintele ei, la rând). Fără formule comune (`--prag-comuna 0`): orice potrivire
  se numără.

Felul examenului (`--fel`): `cm` (itemii CM-1: întrebarea din `prompt` + `raspuns`, ca `scoate_din_set.py`),
`prompt-raspuns` (orice `{id, prompt, raspuns}`), `text` (`{id, text}`, de ex. textul de probă §9), `lista`
(`lista-adrian-NN.txt`: `NN F întrebarea` pe rând, `#` și rândurile goale se sar), `r4` (sr-1.1: `itemi_r4.jsonl`,
pe **grup**, ca `r4/program/scurgeri.texte_examen`: enunțul + toate variantele, sau textul notat la Bac; pasajul dat
spre citire e o unitate a lui, `<grup>#pasaj`, o singură dată pentru același pasaj). La `r4` formulele comune se
socotesc ca la `r4/zero` (bucată în întrebarea a ≥ 3 grupuri), doar din întrebări; o bucată de pasaj e comună doar dacă
e și în lista aceea. Aici un pasaj atins de o singură bucată se numără (mai strict decât pragul de 50 % al R4): e o
verificare de dinainte, pe TUF; regula R4 care hotărăște rămâne `r4/zero/scurgeri_zero.py`, pe workstation.

Raftul (`--raft`, se poate da de mai multe ori): `.jsonl` (toate câmpurile text ale înregistrării, afară de `id`) sau
`.txt` cu documentele despărțite de `<|endoftext|>`; oricare și `.gz` / `.bz2` / `.xz`. Id-ul înregistrării = `id`-ul ei,
altfel `<fișier>:<rând>` / `<fișier>:doc<N>`.

    python3 scurgeri_raft.py --examen itemi_cm.jsonl --fel cm --metoda caractere50 \\
        --raft europarl_ro.jsonl --nume-raft europarl-ro --iesire scurgeri_cm_europarl.json \\
        --ids-scoase europarl_scoase_cm.txt

Ieșirea JSON: câți itemi, câte bucăți proprii / comune, câte înregistrări, câte atinse, **câți itemi atinși (cu id-urile
lor)**; `--ids-scoase`: id-urile înregistrărilor din raft de scos (regula tuturor examenelor: se scoate textul din
învățare, nu itemul din examen). Refuz (cod 2, nimic scris): ieșirea există, examen gol sau cu id dublat, listă în altă
formă, fișier lipsă.
"""

from __future__ import annotations

import argparse
import bz2
import gzip
import hashlib
import json
import lzma
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from typing import Iterator

VERSIUNE = "sr-1.1"
LUNGIME = 50
CUVINTE = 6
SEPARATOR = "<|endoftext|>"
SEDILA = str.maketrans({"ş": "ș", "Ş": "Ș", "ţ": "ț", "Ţ": "Ț"})
_SPATII = re.compile(r"\s+")
_CUVANT = re.compile(r"\w+")
_LISTA = re.compile(r"^(\d{2}) ([SFCJN]) (.+)$")


class Refuz(Exception):
    pass


# ------------------------------------------------------------ normalizarea (aceeași ca la R4 / CM-1)

def normal(t: str) -> str:
    """Ca `examene/r4/program/scurgeri.normal`: ș/ț cu virgulă, litere mici, spațiile adunate."""
    return _SPATII.sub(" ", t.translate(SEDILA).lower())


def cuvinte(t: str) -> list[str]:
    return _CUVANT.findall(unicodedata.normalize("NFC", t).translate(SEDILA).lower())


# ------------------------------------------------------------ examenul

def text_cm(it: dict) -> str:
    """Ca `conversatie-mica/program/scoate_din_set.text_propriu`."""
    p = it["prompt"]
    q = p.rsplit("\nÎntrebare: ", 1)[-1] if "\nÎntrebare: " in p else p.removeprefix("Întrebare: ")
    return q.removesuffix("\nRăspuns:") + "\n" + it["raspuns"].strip()


PASAJ = "#pasaj"


def unitati_r4(randuri: list[dict]) -> list[tuple[str, str]]:
    """Ca `r4/program/scurgeri.texte_examen`, fără numpy: (grup, întrebarea) și (grup#pasaj, pasajul), în ordinea
    din fișier; un pasaj identic cu unul de dinainte nu se mai pune (e același text, citit de mai mulți itemi)."""
    intrebari: dict[str, str] = {}
    pasaje: dict[str, str] = {}
    for r in randuri:
        g = r["grup"]
        if r["conditie"] == "biti":
            intrebari[g] = r["raspuns"]
            continue
        p = r["prompt"]
        if p.startswith("Text: "):
            pas, _, rest = p[len("Text: "):].partition("\nÎntrebare: ")
            pasaje.setdefault(g, pas)
        else:
            rest = p[len("Întrebare: "):] if p.startswith("Întrebare: ") else p
        intrebari[g] = intrebari.get(g, rest.replace("\nRăspuns:", "")) + "\n" + r["raspuns"]
    vazute: set[str] = set()
    unitati = list(intrebari.items())
    for g, pas in pasaje.items():
        if pas not in vazute:
            vazute.add(pas)
            unitati.append((g + PASAJ, pas))
    return unitati


def citeste_examen(cale: Path, fel: str) -> list[tuple[str, str]]:
    """(id, textul propriu) pentru fiecare item."""
    if not cale.is_file():
        raise Refuz(f"„{cale}” nu există")
    itemi: list[tuple[str, str]] = []
    linii = cale.read_text(encoding="utf-8-sig").splitlines()
    if fel == "r4":
        try:
            itemi = unitati_r4([json.loads(r) for r in linii if r.strip()])
        except (KeyError, TypeError, AttributeError) as e:
            raise Refuz(f"r4: lipsește câmpul {e}") from e
    elif fel == "lista":
        for nr, rand in enumerate(linii, 1):
            rand = rand.strip()
            if not rand or rand.startswith("#"):
                continue
            m = _LISTA.match(rand)
            if not m:
                raise Refuz(f"lista, rândul {nr}: nu are forma `NN F întrebarea`")
            itemi.append((m.group(1), m.group(3)))
    else:
        for nr, rand in enumerate(linii, 1):
            if not rand.strip():
                continue
            it = json.loads(rand)
            try:
                if fel == "cm":
                    itemi.append((it["id"], text_cm(it)))
                elif fel == "prompt-raspuns":
                    itemi.append((it["id"], it["prompt"] + "\n" + it["raspuns"]))
                elif fel == "text":
                    itemi.append((it["id"], it["text"]))
                else:
                    raise Refuz(f"felul „{fel}” nu e cunoscut")
            except (KeyError, TypeError) as e:
                raise Refuz(f"rândul {nr}: lipsește câmpul {e}") from e
    if not itemi:
        raise Refuz(f"„{cale}” nu are niciun item")
    ids = [i for i, _ in itemi]
    if len(set(ids)) != len(ids):
        raise Refuz("examenul are un id dublat")
    return itemi


def bucati_item(text: str, metoda: str) -> set:
    if metoda == "caractere50":
        t = normal(text)
        return {t[i:i + LUNGIME] for i in range(len(t) - LUNGIME + 1)}
    c = cuvinte(text)
    if not c:
        return set()
    if len(c) < CUVINTE:
        return {tuple(c)}
    return {tuple(c[i:i + CUVINTE]) for i in range(len(c) - CUVINTE + 1)}


def bucati_examen(itemi: list[tuple[str, str]], metoda: str, prag_comuna: int) -> tuple[dict, int]:
    """bucată proprie → id-urile itemilor care o au; și câte bucăți sunt formule comune."""
    al_cui: dict = defaultdict(set)
    in_intrebari: dict = defaultdict(set)  # doar unitățile care nu sunt pasaje (la `r4`); la celelalte = al_cui
    for id_, text in itemi:
        for b in bucati_item(text, metoda):
            al_cui[b].add(id_)
            if not id_.endswith(PASAJ):
                in_intrebari[b].add(id_)
    if prag_comuna <= 0:
        return dict(al_cui), 0
    comune = {b for b, s in in_intrebari.items() if len(s) >= prag_comuna}
    proprii = {b: s for b, s in al_cui.items() if b not in comune}
    return proprii, len(al_cui) - len(proprii)


# ------------------------------------------------------------ raftul

def _deschide(cale: Path):
    if cale.suffix == ".gz":
        return gzip.open(cale, "rt", encoding="utf-8")
    if cale.suffix == ".bz2":
        return bz2.open(cale, "rt", encoding="utf-8")
    if cale.suffix == ".xz":
        return lzma.open(cale, "rt", encoding="utf-8")
    return cale.open(encoding="utf-8")


def texte_inregistrare(o) -> list[str]:
    """Ca `scoate_din_set.texte_inregistrare`: toate șirurile, afară de câmpul `id`."""
    if isinstance(o, str):
        return [o]
    if isinstance(o, list):
        return [t for x in o for t in texte_inregistrare(x)]
    if isinstance(o, dict):
        return [t for k, v in o.items() if k != "id" for t in texte_inregistrare(v)]
    return []


def inregistrari(cale: Path) -> Iterator[tuple[str, list[str]]]:
    if not cale.is_file():
        raise Refuz(f"„{cale}” nu există")
    baza = cale.name
    nume = cale.name.removesuffix(cale.suffix) if cale.suffix in (".gz", ".bz2", ".xz") else cale.name
    with _deschide(cale) as f:
        if nume.endswith(".jsonl"):
            for nr, rand in enumerate(f, 1):
                if not rand.strip():
                    continue
                o = json.loads(rand)
                i = o.get("id") if isinstance(o, dict) else None
                yield (i if isinstance(i, str) and i else f"{baza}:{nr}"), texte_inregistrare(o)
        else:
            bucata, n = "", 0
            for rand in f:
                bucata += rand
                if SEPARATOR not in bucata:
                    continue
                *docs, bucata = bucata.split(SEPARATOR)
                for d in docs:
                    if d.strip():
                        n += 1
                        yield f"{baza}:doc{n}", [d]
            if bucata.strip():
                n += 1
                yield f"{baza}:doc{n}", [bucata]


def potriviri(texte: list[str], proprii: dict, metoda: str) -> set:
    """Id-urile itemilor atinși de această înregistrare (gol = curată)."""
    gasiti: set = set()
    # sr-1.1: întrebările scurte se caută pe lungimi (o fereastră de k cuvinte, căutată în mulțime), nu una câte una;
    # același rezultat (testul `test_scurte_ca_inainte`), de sute de ori mai repede pe un raft mare.
    lungimi = sorted({len(b) for b in proprii if len(b) < CUVINTE}) if metoda == "cuvinte6" else []
    for t in texte:
        if metoda == "caractere50":
            t = normal(t)
            for i in range(len(t) - LUNGIME + 1):
                s = proprii.get(t[i:i + LUNGIME])
                if s:
                    gasiti |= s
        else:
            c = cuvinte(t)
            for i in range(len(c) - CUVINTE + 1):
                s = proprii.get(tuple(c[i:i + CUVINTE]))
                if s:
                    gasiti |= s
            for k in lungimi:  # întrebările scurte: toate cuvintele, la rând
                for i in range(len(c) - k + 1):
                    s = proprii.get(tuple(c[i:i + k]))
                    if s:
                        gasiti |= s
    return gasiti


def sha_fisier(cale: Path) -> str:
    h = hashlib.sha256()
    with cale.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--fel", choices=("cm", "prompt-raspuns", "text", "lista", "r4"), required=True)
    p.add_argument("--metoda", choices=("caractere50", "cuvinte6"), required=True)
    p.add_argument("--prag-comuna", type=int, help="implicit: 3 la caractere50, 0 (fără formule) la cuvinte6")
    p.add_argument("--raft", type=Path, action="append", required=True)
    p.add_argument("--nume-raft", default="")
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--ids-scoase", type=Path)
    a = p.parse_args(argv)
    prag = a.prag_comuna if a.prag_comuna is not None else (3 if a.metoda == "caractere50" else 0)
    try:
        for f in [a.iesire] + ([a.ids_scoase] if a.ids_scoase else []):
            if f.exists():
                raise Refuz(f"„{f}” există deja: nu scriu peste")
        itemi = citeste_examen(a.examen, a.fel)
        proprii, comune = bucati_examen(itemi, a.metoda, prag)
        total, scoase, atinsi = 0, [], set()
        for cale in a.raft:
            for id_, texte in inregistrari(cale):
                total += 1
                g = potriviri(texte, proprii, a.metoda)
                if g:
                    scoase.append(id_)
                    atinsi |= g
    except Refuz as e:
        print(f"REFUZ: {e}", file=sys.stderr)
        return 2
    ordine = [i for i, _ in itemi]
    rez = {
        "unealta": "scurgeri_raft", "versiune": VERSIUNE, "metoda": a.metoda, "fel": a.fel, "prag_comuna": prag,
        "raft": a.nume_raft, "fisiere_raft": [{"nume": c.name, "sha256": sha_fisier(c)} for c in a.raft],
        "examen": {"nume": a.examen.name, "sha256": sha_fisier(a.examen), "itemi": len(itemi)},
        "bucati_proprii": len(proprii), "bucati_comune": comune,
        "inregistrari": total, "inregistrari_atinse": len(scoase),
        "itemi_atinsi": len(atinsi), "ids_itemi_atinsi": [i for i in ordine if i in atinsi],
    }
    a.iesire.parent.mkdir(parents=True, exist_ok=True)
    a.iesire.write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if a.ids_scoase:
        a.ids_scoase.write_text(f"# {VERSIUNE}: înregistrări din „{a.nume_raft}” atinse de {a.examen.name}\n"
                                + "".join(x + "\n" for x in scoase), encoding="utf-8", newline="\n")
    print(f"{a.nume_raft or 'raft'}: {total} înregistrări, {len(scoase)} atinse; itemi atinși {len(atinsi)} din "
          f"{len(itemi)} ({a.metoda})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
