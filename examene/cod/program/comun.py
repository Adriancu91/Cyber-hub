"""Bucăți comune pentru examenul de cod COD-1 (agentul `examene`, pasul 5).

Doar Python standard. Nimic de aici nu scrie text de examen: problemele, soluțiile și testele vin din HumanEval
(OpenAI, scrise de mână de oameni, 2021, MIT) și MBPP (Google, scrise de oameni prin crowdsourcing, 2021, CC BY 4.0).
Aici stau doar sursele fixate (adresă, sumă), schimbările mecanice ale unei soluții („mutanții”: un singur semn
schimbat în codul omului, de exemplu `<` în `<=`), programul care rulează testele și împărțirea în bucăți de cod.
Un mutant intră în examen doar dacă **testele autorilor pică** pe el: „greșit” îl spun testele, nu eu.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import tokenize
from pathlib import Path
from typing import Iterable

SAMANTA = 20261223
DATA_ACCESARII = "2026-12-23"
REVIZIE_HUMANEVAL = "b9453e8f1865df0a0057a1383767caa400acfbcf"
REVIZIE_GOOGLE = "b58316bfe718ba898b4a6f332624186b17140061"
REVIZIE_MBPP_HF = "4bb6404fdc6cacfda99d4ac4205087b89d32030c"

SURSE = {
    "humaneval": {
        "url": f"https://raw.githubusercontent.com/openai/human-eval/{REVIZIE_HUMANEVAL}/data/HumanEval.jsonl.gz",
        "sha256": "b796127e635a67f93fb35c04f4cb03cf06f38c8072ee7cee8833d7bee06979ef",
        "octeti": 44877,
        "licenta": "MIT (Copyright (c) OpenAI; fișierul LICENSE din depozit, citit 23 dec 2026; textul în "
                   "EXAMEN/LICENTE.md)",
        "autor": "Chen et al., „Evaluating Large Language Models Trained on Code” (OpenAI, iulie 2021): 164 de "
                 "probleme scrise de mână (enunț, soluție, teste)",
    },
    "humaneval_licenta": {
        "url": f"https://raw.githubusercontent.com/openai/human-eval/{REVIZIE_HUMANEVAL}/LICENSE",
        "sha256": "bcba3de214851cce46ed5af42d6698044616eeace887c3231bc7a20474ab639e",
        "octeti": 1083,
        "licenta": "MIT (textul licenței însuși)",
        "autor": "OpenAI",
    },
    "mbpp": {
        "url": f"https://raw.githubusercontent.com/google-research/google-research/{REVIZIE_GOOGLE}/mbpp/mbpp.jsonl",
        "sha256": "ccf64ceae9c5403bf50a044cb6d505bfd2a2963ee58338ba268fd65beab92a9f",
        "octeti": 563743,
        "licenta": "CC BY 4.0 (fișa setului la Google pe Hugging Face, google-research-datasets/mbpp, revizia "
                   f"{REVIZIE_MBPP_HF[:10]}: „license: cc-by-4.0”); depozitul google-research în întregime: "
                   "Apache-2.0 (LICENSE din rădăcină). Ambele citite 23 dec 2026; ambele permit folosirea cu atribuire",
        "autor": "Austin et al., „Program Synthesis with Large Language Models” (Google, august 2021): 974 de "
                 "probleme scrise de oameni (crowdsourcing), fiecare cu soluție și 3 teste",
    },
    "mbpp_readme": {
        "url": f"https://raw.githubusercontent.com/google-research/google-research/{REVIZIE_GOOGLE}/mbpp/README.md",
        "sha256": "02d63a4ffdad806c3c87b5ea2aa91e946f6eec0c2869643b09831650883f41be",
        "octeti": 1422,
        "licenta": "Apache-2.0 (depozitul google-research)",
        "autor": "autorii MBPP (împărțirea: 11–510 test, 1–10 exemple, 511–600 validare, 601–974 antrenare; "
                 "formatul promptului din articol)",
    },
}

# Ce intră și cum (fixat înainte de orice notare).
MBPP_TEST = range(11, 511)              # împărțirea autorilor: 11–510 = test (examen); restul poate fi antrenare
MUTANTI_MAX = 3                         # variante greșite pe problemă
INCERCARI_MAX = 60                      # câți mutanți se încearcă cel mult pe o problemă
TIMP_TEST = 10.0                        # secunde pentru o rulare a testelor
DATA_MODELE = "2022-11-30"              # nimic de după lansarea modelelor de chat (sursele sunt din 2021)

# Formatul MBPP din articolul autorilor (README): „…[BEGIN]\n{code}\n[DONE]”.
PROMPT_MBPP = ("You are an expert Python programmer, and here is your task: {text} Your code should pass these "
               "tests:\n\n{tests}\n[BEGIN]\n")
OPRIRI_HUMANEVAL = ["\nclass", "\ndef", "\n#", "\nif", "\nprint"]     # cele din articolul HumanEval
OPRIRI_MBPP = ["[DONE]"]

# Schimbările mecanice (un singur semn). Fiecare fel are o listă fixă de înlocuiri.
SCHIMBARI_OP = {"<": "<=", "<=": "<", ">": ">=", ">=": ">", "==": "!=", "!=": "==",
                "+": "-", "-": "+", "*": "+", "//": "/", "/": "//", "%": "//", "+=": "-=", "-=": "+="}
FEL_OP = {"<": "comparatie", "<=": "comparatie", ">": "comparatie", ">=": "comparatie", "==": "comparatie",
          "!=": "comparatie"}
SCHIMBARI_NUME = {"and": "or", "or": "and", "True": "False", "False": "True", "min": "max", "max": "min"}


def sha256_octeti(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_fisier(cale: Path) -> str:
    h = hashlib.sha256()
    with cale.open("rb") as f:
        for bucata in iter(lambda: f.read(1 << 20), b""):
            h.update(bucata)
    return h.hexdigest()


def scrie_jsonl(cale: Path, randuri: Iterable[dict]) -> int:
    n = 0
    with cale.open("w", encoding="utf-8", newline="\n") as f:
        for r in randuri:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
            n += 1
    return n


def citeste_jsonl(cale: Path) -> list[dict]:
    with cale.open(encoding="utf-8") as f:
        return [json.loads(r) for r in f if r.strip()]


def rng(*chei: object) -> random.Random:
    s = "|".join(str(c) for c in (SAMANTA, *chei))
    return random.Random(int(sha256_octeti(s.encode("utf-8"))[:16], 16))


def normal_cod(text: str) -> str:
    """Doar CRLF → LF (MBPP are rânduri Windows); restul codului omului rămâne cum e."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


# ---------------------------------------------------------------- mutanții (schimbări de un semn în codul omului)

def candidati_mutanti(text: str, de_la: int = 0) -> list[dict]:
    """Toate schimbările de un semn posibile în `text[de_la:]` (pozițiile sunt în `text`, de la 0).

    Fiecare: {"poz": poziția în caractere, "vechi": textul înlocuit, "nou": textul nou, "fel": …}.
    Se schimbă doar semne de cod (nu șiruri, nu comentarii): operatori, `and`/`or`/`not`, `True`/`False`,
    `min`/`max` și numerele întregi scrise în zecimal (n → n + 1).
    """
    linii = text.splitlines(keepends=True)
    start_linie = [0]
    for ln in linii:
        start_linie.append(start_linie[-1] + len(ln))

    def poz(rc: tuple[int, int]) -> int:
        return start_linie[rc[0] - 1] + rc[1]

    tok = [t for t in tokenize.generate_tokens(io.StringIO(text).readline)]
    out: list[dict] = []
    for i, t in enumerate(tok):
        p = poz(t.start)
        if p < de_la:
            continue
        if t.type == tokenize.OP and t.string in SCHIMBARI_OP:
            fel = FEL_OP.get(t.string, "aritmetica")
            out.append({"poz": p, "vechi": t.string, "nou": SCHIMBARI_OP[t.string], "fel": fel})
        elif t.type == tokenize.NAME and t.string in SCHIMBARI_NUME:
            fel = "logica" if t.string in ("and", "or", "True", "False") else "nume"
            out.append({"poz": p, "vechi": t.string, "nou": SCHIMBARI_NUME[t.string], "fel": fel})
        elif t.type == tokenize.NAME and t.string == "not" and i + 1 < len(tok):
            urm = poz(tok[i + 1].start)
            vechi = text[p:urm]
            if vechi.strip() == "not":
                out.append({"poz": p, "vechi": vechi, "nou": "", "fel": "logica"})
        elif t.type == tokenize.NUMBER and re.fullmatch(r"[0-9]+", t.string) and not (
                len(t.string) > 1 and t.string.startswith("0")):
            out.append({"poz": p, "vechi": t.string, "nou": str(int(t.string) + 1), "fel": "numar"})
    return out


def aplica(text: str, m: dict) -> str:
    p, v = m["poz"], m["vechi"]
    if text[p:p + len(v)] != v:
        raise ValueError(f"mutantul nu se potrivește la {p}: aștept {v!r}, găsesc {text[p:p + len(v)]!r}")
    return text[:p] + m["nou"] + text[p + len(v):]


def se_compileaza(cod: str) -> bool:
    try:
        compile(cod, "<mutant>", "exec")
        return True
    except (SyntaxError, ValueError):
        return False


# ---------------------------------------------------------------- rularea testelor

def program_humaneval(prompt: str, solutie: str, test: str, entry_point: str) -> str:
    return f"{prompt}{solutie}\n\n{test}\n\ncheck({entry_point})\n"


def program_mbpp(setup: str, cod: str, teste: list[str]) -> str:
    return f"{setup}\n{cod}\n\n" + "\n".join(teste) + "\n"


def ruleaza(program: str, timp: float = TIMP_TEST) -> str:
    """Rulează programul într-un proces separat, într-un dosar gol, fără rețea cerută, cu limită de timp.

    Întoarce „trece” (ieșire 0), „pica” (orice eroare, inclusiv un `assert` picat) sau „timp” (prea lung).
    """
    with tempfile.TemporaryDirectory(prefix="cod1_") as d:
        cale = Path(d) / "program.py"
        cale.write_text(program, encoding="utf-8")
        env = {"PATH": os.environ.get("PATH", ""), "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1",
               "SYSTEMROOT": os.environ.get("SYSTEMROOT", "")}
        try:
            r = subprocess.run([sys.executable, "-I", "-B", str(cale)], cwd=d, env=env, stdin=subprocess.DEVNULL,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timp)
        except subprocess.TimeoutExpired:
            return "timp"
        return "trece" if r.returncode == 0 else "pica"


# ---------------------------------------------------------------- bucăți de cod (pentru scurgeri)

_TOK = re.compile(r"\w+|[^\w\s]")


def bucati_cod(text: str) -> list[str]:
    return _TOK.findall(text)


def docstring_humaneval(prompt: str) -> str:
    """Textul în limbă naturală din enunțul HumanEval (docstring-urile), pentru scurgeri."""
    return " ".join(a or b for a, b in re.findall(r'"""(.*?)"""|\'\'\'(.*?)\'\'\'', prompt, flags=re.S))
