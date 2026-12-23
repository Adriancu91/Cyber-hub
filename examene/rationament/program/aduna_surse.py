"""Adună sursele de ANTRENARE pentru raționament (nu examenul). Rulează la Kronos, pe workstation; nimic de aici nu
intră în hub, doar manifestul (câte documente, câți octeți, SHA-256).

    python aduna_surse.py gsm8k --dosar descarcari/ --iesire gsm8k_train.txt
    python aduna_surse.py arc --dosar descarcari/ --iesire arc_train.txt
    python aduna_surse.py fineweb --parquet 000_00001.parquet [...] --iesire fineweb_rationament.txt
    (gsm8k și arc scot singure documentele care seamănă cu RAT-1; după fiecare, verificarea:
     python scurgeri.py --examen ../EXAMEN/ --antrenare <ieșirea> → trebuie 0 itemi de scos)

`gsm8k`: cele 7.473 de probleme de antrenare GSM8K (MIT, scrise de oameni), adnotările de calculator scoase, în formatul
Kronos „Întrebare: …⏎Răspuns: …”, separate printr-un rând gol. Niciun cuvânt adăugat în afară de cele două etichete.
`arc`: ARC train + validation (CC BY-SA 4.0, 4.239 de întrebări), întrebarea și varianta corectă.
`fineweb`: din FineWeb-2 ron_Latn (ODC-By 1.0; textele rămân ale site-urilor) doar documentele care seamănă cu o
problemă rezolvată, după regula fixă `REGULA_FINEWEB` (mai jos). Fișierul de test FineWeb-2 e refuzat (e al CTX-1).
Cere pyarrow.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import SEDILA, fara_calculator, normalizeaza, prompt_intrebare, sha256_fisier  # noqa: E402

AICI = Path(__file__).resolve().parent


class Paza:
    """Scoate din sursa de antrenare orice document care are măcar o bucată de 50 de caractere comună cu RAT-1
    (aceeași regulă ca `scurgeri.py`, aplicată dinspre antrenare: examenul rămâne întreg)."""

    def __init__(self, examen: Path):
        import numpy as np
        from scurgeri import amprente, normal, texte_examen
        self.np, self.amprente, self.normal = np, amprente, normal
        tot = [amprente(normal(t)) for t in texte_examen(examen).values()]
        self.examen = np.unique(np.concatenate(tot))
        self.scoase = 0

    def curat(self, text: str) -> bool:
        if self.np.isin(self.amprente(self.normal(text)), self.examen).any():
            self.scoase += 1
            return False
        return True

GSM8K_TRAIN = {
    "url": "https://huggingface.co/datasets/openai/gsm8k/resolve/"
           "740312add88f781978c0658806c59bc2815b9866/main/train-00000-of-00001.parquet",
    "sha256": "ea82612ea9582142387730c793eb67d3b12849002bc0b7fa6f8efafa7351419d",
    "octeti": 2306545,
}
_ARC = "https://huggingface.co/datasets/allenai/ai2_arc/resolve/210d026faf9955653af8916fad021475a3f00453/"
ARC_TRAIN = {   # doar train + validation (testul e al RAT-1)
    "ARC-Easy/train-00000-of-00001.parquet": "b315db8a4be597dc7daa50a4e70d48dd7c990c32085629e6ccd8c926beaa80b5",
    "ARC-Easy/validation-00000-of-00001.parquet": "ed890ff1e4cef7a7140d3a30dcea3ed2c9d467c6458f447ad9ef0176d8dcbb74",
    "ARC-Challenge/train-00000-of-00001.parquet": "e488c1587ffdcfc8443f916c53488a95cd471c5790e0746c6bfe4cecf20962cb",
    "ARC-Challenge/validation-00000-of-00001.parquet": "395a5c88d1580d69855fbaee9450270578df1ad5af6259771cd0a42c20e99f05",
}
TEST_FINEWEB_SHA = "60401c34"   # începutul sumei fișierului de test FineWeb-2 (rezervat CTX-1)

# Regula de alegere a documentelor „cu raționament” din FineWeb-2 (fixată înainte de măsurare):
_CALCUL = re.compile(r"\d+(?:[.,]\d+)?\s*[-+×x*·:/]\s*\d+(?:[.,]\d+)?\s*=\s*-?\d")
_CUVINTE = re.compile(r"\b(rezolv\w*|soluți\w*|demonstr\w*|problem\w*|exercițiu\w*|exerciți\w*|calcul\w*|"
                      r"rezultă|deci|aflați|determinați|verificare)\b", re.IGNORECASE)
MIN_CALCULE, MIN_CUVINTE, MIN_OCTETI = 3, 3, 500
REGULA_FINEWEB = (f"document ≥ {MIN_OCTETI} octeți, cu ≥ {MIN_CALCULE} calcule scrise cu rezultat („a op b = c”) "
                  f"și ≥ {MIN_CUVINTE} cuvinte de rezolvare (rezolvare, soluție, demonstrație, problemă, exercițiu, "
                  "calcul, rezultă, deci, aflați, determinați, verificare); ș/ț cu sedilă → cu virgulă")


def e_rationament(text: str) -> bool:
    t = text.translate(SEDILA)
    if len(t.encode("utf-8")) < MIN_OCTETI:
        return False
    if len(_CALCUL.findall(t)) < MIN_CALCULE:
        return False
    return len(_CUVINTE.findall(t)) >= MIN_CUVINTE


def gsm8k(dosar: Path, iesire: Path, paza: Paza) -> dict:
    import pyarrow.parquet as pq
    dosar.mkdir(parents=True, exist_ok=True)
    cale = dosar / "gsm8k_train.parquet"
    if not cale.exists():
        urllib.request.urlretrieve(GSM8K_TRAIN["url"], cale)
    if sha256_fisier(cale) != GSM8K_TRAIN["sha256"]:
        raise SystemExit("REFUZ: gsm8k_train.parquet nu are suma fixată")
    n = 0
    with iesire.open("w", encoding="utf-8", newline="\n") as f:
        for r in pq.read_table(cale).to_pylist():
            doc = (prompt_intrebare(normalizeaza(r["question"])) + " "
                   + normalizeaza(fara_calculator(r["answer"])))
            if paza.curat(doc):
                f.write(doc + "\n\n")
                n += 1
    return {"sursa": "gsm8k_train", "url": GSM8K_TRAIN["url"], "licenta": "MIT", "documente": n,
            "scoase_ca_seamana_cu_RAT1": paza.scoase}


def arc(dosar: Path, iesire: Path, paza: Paza) -> dict:
    """ARC train + validation (CC BY-SA 4.0): întrebarea și doar varianta corectă, în formatul Kronos."""
    import pyarrow.parquet as pq
    dosar.mkdir(parents=True, exist_ok=True)
    n = 0
    with iesire.open("w", encoding="utf-8", newline="\n") as f:
        for nume, suma in ARC_TRAIN.items():
            cale = dosar / nume.replace("/", "_")
            if not cale.exists():
                urllib.request.urlretrieve(_ARC + nume, cale)
            if sha256_fisier(cale) != suma:
                raise SystemExit(f"REFUZ: {cale.name} nu are suma fixată")
            for r in pq.read_table(cale).to_pylist():
                corect = r["choices"]["text"][list(r["choices"]["label"]).index(r["answerKey"])]
                doc = prompt_intrebare(normalizeaza(r["question"])) + " " + normalizeaza(corect)
                if paza.curat(doc):
                    f.write(doc + "\n\n")
                    n += 1
    return {"sursa": "arc_train_validation", "url": _ARC, "licenta": "CC BY-SA 4.0", "documente": n,
            "scoase_ca_seamana_cu_RAT1": paza.scoase}


def fineweb(parchete: list[Path], iesire: Path) -> dict:
    import pyarrow.parquet as pq
    pe_fisier, total = [], 0
    with iesire.open("w", encoding="utf-8", newline="\n") as f:
        for cale in parchete:
            if sha256_fisier(cale).startswith(TEST_FINEWEB_SHA):
                raise SystemExit(f"REFUZ: {cale.name} e fișierul de test FineWeb-2, rezervat examenului CTX-1")
            pf = pq.ParquetFile(cale, memory_map=True)
            alese = citite = octeti = 0
            for g in range(pf.num_row_groups):
                for t in pf.read_row_group(g, columns=["text"], use_threads=False).column(0).to_pylist():
                    citite += 1
                    if e_rationament(t):
                        t = normalizeaza(t)
                        f.write(t + "\n\n")
                        alese += 1
                        octeti += len(t.encode("utf-8")) + 2
            pe_fisier.append({"fisier": cale.name, "documente_citite": citite, "alese": alese, "octeti": octeti})
            total += alese
            print(f"  {cale.name}: {alese} / {citite} documente, {octeti / 1e6:.1f} MB", flush=True)
    return {"sursa": "fineweb2_ron_rationament", "licenta": "ODC-By 1.0 (setul); textele rămân ale site-urilor",
            "regula": REGULA_FINEWEB, "pe_fisier": pe_fisier, "documente": total}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("sursa", choices=["gsm8k", "arc", "fineweb"])
    p.add_argument("--dosar", type=Path, default=Path("descarcari"))
    p.add_argument("--parquet", type=Path, nargs="*", default=[])
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--examen", type=Path, default=AICI.parent / "EXAMEN", help="RAT-1, ca să-l țină deoparte")
    a = p.parse_args()
    if a.sursa == "gsm8k":
        man = gsm8k(a.dosar, a.iesire, Paza(a.examen))
    elif a.sursa == "arc":
        man = arc(a.dosar, a.iesire, Paza(a.examen))
    else:
        man = fineweb(a.parquet, a.iesire)
    man.update({"iesire": a.iesire.name, "octeti_iesire": a.iesire.stat().st_size,
                "sha256_iesire": sha256_fisier(a.iesire)})
    a.iesire.with_suffix(".manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n",
                                                       encoding="utf-8")
    print(json.dumps(man, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
