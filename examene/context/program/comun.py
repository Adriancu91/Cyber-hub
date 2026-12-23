"""Bucăți comune pentru examenul de context lung (agentul `examene`, pasul 2).

Doar Python standard. Nimic de aici nu scrie text de examen: totul vine din surse publice scrise de oameni
(Belebele ron_Latn, FineWeb-2 ron_Latn test). Aici stau doar regulile de tăiere, de normalizare și de sume.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
from pathlib import Path
from typing import Iterable

SAMANTA = 20261223

# Lungimile de context, în octeți UTF-8 (nu în simboluri: tokenizerul e al lui Kronos).
# 1.000 o încap sigur în 512 simboluri (~3,6 o pe simbol pe W2), 4.000 și 10.000 nu.
LUNGIMI_C1 = (4_000, 10_000)
CONTEXTE_C2 = (1_000, 4_000, 10_000)
TINTA_C2 = 500          # octeții pe care se măsoară bpb în C2
PAS_C2 = 2_000          # distanța dintre două ținte în același document
TINTE_PE_DOC = 4
CUVINTE_PE_TINTA = 3    # C3: cel mult atâtea nume reapărute pe țintă

SEDILA = str.maketrans({"ş": "ș", "ţ": "ț", "Ş": "Ș", "Ţ": "Ț"})


def sha256_octeti(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_text(t: str) -> str:
    return sha256_octeti(t.encode("utf-8"))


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


def coada_octeti(text: str, k: int) -> str:
    """Ultimii ~k octeți din text, tăiați la un început de cuvânt (niciodată în mijlocul unei litere)."""
    b = text.encode("utf-8")
    if len(b) <= k:
        return text
    rest = b[-k:].decode("utf-8", errors="ignore")
    m = re.search(r"\s", rest)
    return rest[m.end():] if m else rest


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


def prompt_intrebare(context: str, intrebare: str) -> str:
    """Formatul Kronos (`module/model_conversatie.intrebarea`): Text / Întrebare / Răspuns."""
    return f"Text: {context}\nÎntrebare: {intrebare}\nRăspuns:"


def rng(*chei: object) -> random.Random:
    """Un generator determinist pentru fiecare item (aceeași cheie → aceeași alegere, pe orice mașină)."""
    s = "|".join(str(c) for c in (SAMANTA, *chei))
    return random.Random(int(hashlib.sha256(s.encode()).hexdigest()[:16], 16))
