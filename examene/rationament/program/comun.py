"""Bucăți comune pentru examenul de raționament RAT-1 (agentul `examene`, pasul 3).

Doar Python standard. Nimic de aici nu scrie text de examen: itemii vin din surse publice scrise de oameni
(Global PIQA ron_latn, GSM8K, ARC). Aici stau doar sursele fixate (adresă, revizie, sumă), regulile de curățare
și formatul promptului.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
from pathlib import Path
from typing import Iterable

SAMANTA = 20261223
DATA_ACCESARII = "2026-12-23"

# Sursele examenului, la revizia fixată (sumele = SHA-256 al fișierului, verificate la descărcare).
SURSE = {
    "piqa_ron": {
        "url": "https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel/resolve/"
               "7394a871c9257746234b2f189bc585734862aa18/data/nonparallel_ron_latn.tsv",
        "sha256": "fd3257d9846db8f2f768e7c5df2289377af245c3f4157aec521fbc0948a7a4cb",
        "octeti": 106406,
        "licenta": "CC BY-SA 4.0 (fișa setului; folosire doar pentru evaluare, fără antrenare pe el)",
        "autor": "Chang et al., „Global PIQA” (2025), grupurile 0006 și 0143 (vorbitori nativi de română)",
    },
    "gsm8k_test": {
        "url": "https://huggingface.co/datasets/openai/gsm8k/resolve/"
               "740312add88f781978c0658806c59bc2815b9866/main/test-00000-of-00001.parquet",
        "sha256": "ee7b8da9e381df27b9e3f7758a159ab2bdaa4dbaa910546cbbc47e0cb44e4f59",
        "octeti": 419088,
        "licenta": "MIT (Copyright (c) 2021 OpenAI; textul licenței în EXAMEN/LICENTE.md)",
        "autor": "Cobbe et al., „Training Verifiers to Solve Math Word Problems” (2021), scrise de oameni",
    },
    "arc_easy_test": {
        "url": "https://huggingface.co/datasets/allenai/ai2_arc/resolve/"
               "210d026faf9955653af8916fad021475a3f00453/ARC-Easy/test-00000-of-00001.parquet",
        "sha256": "4160597d618ae851c7eb04e281574f3f654776216ac6b6641588d64527b47177",
        "octeti": 346257,
        "licenta": "CC BY-SA 4.0 (fișa setului, Allen Institute for AI)",
        "autor": "Clark et al., „Think you have Solved Question Answering? Try ARC” (2018)",
    },
    "arc_challenge_test": {
        "url": "https://huggingface.co/datasets/allenai/ai2_arc/resolve/"
               "210d026faf9955653af8916fad021475a3f00453/ARC-Challenge/test-00000-of-00001.parquet",
        "sha256": "62f03257e737aed263f55c6abf87c7bb0028a44a6bdd2a26eb1279eb42c1d1e9",
        "octeti": 203808,
        "licenta": "CC BY-SA 4.0 (fișa setului, Allen Institute for AI)",
        "autor": "Clark et al., „Think you have Solved Question Answering? Try ARC” (2018)",
    },
}

# Șirul-santinelă al Global PIQA (îl pun autorii, ca scurgerile să se poată căuta). Nu trebuie să apară în antrenare.
CANARY_PIQA = "fa79314b-967a-47f1-884a-ce768a1970be"

SEDILA = str.maketrans({"ş": "ș", "ţ": "ț", "Ş": "Ș", "Ţ": "Ț"})
_CALC = re.compile(r"<<[^<>]*>>")
_NUMAR = re.compile(r"-?\d[\d,]*(?:\.\d+)?")


def sha256_octeti(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_fisier(cale: Path) -> str:
    h = hashlib.sha256()
    with Path(cale).open("rb") as f:
        for bucata in iter(lambda: f.read(1 << 20), b""):
            h.update(bucata)
    return h.hexdigest()


def normalizeaza(text: str) -> str:
    """Ca la W2: ș/ț cu virgulă în loc de sedilă; capetele de rând unificate; spațiile de la capete scoase."""
    text = text.translate(SEDILA).replace("\r\n", "\n").replace("\r", "\n")
    return "\n".join(r.rstrip() for r in text.split("\n")).strip()


def fara_calculator(rezolvare: str) -> str:
    """GSM8K: scoate adnotările de calculator `<<16-3-4=9>>` (puse pentru unealta autorilor, nu fac parte din text)."""
    return _CALC.sub("", rezolvare)


def calcule(rezolvare: str) -> list[str]:
    """GSM8K: rezultatele intermediare din adnotările `<<a=b>>`, în ordine (b-urile)."""
    rez = []
    for m in _CALC.finditer(rezolvare):
        interior = m.group(0)[2:-2]
        if "=" in interior:
            rez.append(interior.rsplit("=", 1)[1].strip())
    return rez


def numar_canonic(s: str) -> str | None:
    """'1,200' → '1200'; '18.0' → '18'; '0.50' → '0.5'. None dacă nu e un număr."""
    s = s.strip().replace(",", "").replace("$", "")
    if not re.fullmatch(r"-?\d+(?:\.\d+)?", s):
        return None
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s


def numere_din(text: str) -> list[str]:
    rez = []
    for m in _NUMAR.finditer(text):
        c = numar_canonic(m.group(0))
        if c is not None:
            rez.append(c)
    return rez


def prompt_intrebare(intrebare: str) -> str:
    """Formatul Kronos (`module/model_conversatie.intrebarea`), fără partea „Text:” (aici nu e un text dat)."""
    return f"Întrebare: {intrebare}\nRăspuns:"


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
