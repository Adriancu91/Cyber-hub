"""Biți pe octet (bpO) pe documente întregi, pentru un model străin (Hugging Face) sau pentru un model Kronos.

Scris de agentul `examene` (28 dec 2026) pentru măsurătoarea din ciorna liniei noi a lui Kronos, §9 / §9.10
(`cyberspace/plan/ciorna_preinregistrare_linia_noua.md`): Kronos-ul nou față de un model românesc public de aceeași
mărime, pe același text. Celălalt model e DOAR MĂSURAT: unealta nu scrie text, nu dă note pe răspunsuri, nu învață nimic.

Regula (scrisă și în `<iesire>.meta.json`, la „reguli”; aceeași pentru ambele modele):

(a) Textul fiecărui document se normalizează întâi: Unicode NFC, apoi forma literelor ș / ț (`--forma virgula`,
    principal: ş ţ Ş Ţ cu sedilă → ș ț Ș Ț cu virgulă; `--forma sedila`, informativ: invers). Nimic altceva nu se
    schimbă. `octeti` = octeții UTF-8 ai textului normalizat (cele două forme au aceiași octeți: 2 pe literă).
(b) Fiecare document se codifică singur, cu tokenizerul modelului, fără simboluri speciale adăugate, și se pune după
    **separatorul modelului** (`<|endoftext|>`: la un model Hugging Face simbolul `eos_token_id`, la Kronos
    codificarea textului `<|endoftext|>`). Separatorul nu se notează; el dă doar context primului simbol. Niciun
    document nu primește context din altul.
(c) Ferestre consecutive, fără suprapunere, de W simboluri date (`--fereastra`, principal 512): fereastra care începe
    la s primește simbolurile [s, s + W) și prezice [s + 1, s + W]; s = 0, W, 2W, … Fiecare simbol al documentului
    se notează exact o dată (numărul notat = numărul de simboluri ale documentului, verificat). E același fel ca
    `module/model_gpt.py` `biti_pentru` la Kronos, fără „primul simbol uniform” (îl înlocuiește separatorul).
(d) biți = suma −log₂ p (logits în float32, fără autocast, `cross_entropy` adunat / ln 2). Doar procesor.
(e) Refuz (cod 1, nicio ieșire): ieșirea există deja; id dublat; document fără `id` / `text` (text) sau cu text gol;
    textul conține `<|endoftext|>`; tokenizerul nu întoarce textul exact (decodare ≠ text: biții n-ar fi pe aceiași
    octeți); W mai mare decât contextul modelului; un model Kronos cu poziții (memorie); o sumă din `--sume` nu se
    potrivește; o pierdere care nu e număr finit.
(f) Ieșirea: un rând JSON pe document, în ordinea intrării: {id, biti (6 zecimale), octeti, simboluri}. Nimic din text.

Model Hugging Face (din dosar local, fără rețea: HF_HUB_OFFLINE=1, `local_files_only`, fără cod străin):

    python -X utf8 bpo.py --hf <dosarul_modelului> --sume <SHA256SUMS> --documente proba.jsonl \\
        --fereastra 512 --forma virgula --iesire bpo_neo_w512_virgula.jsonl --fire 6

Model Kronos (rulat din rădăcina repo-ului Kronos, cu încărcarea lui `unelte/masura_deoparte.incarca`, neschimbată):

    python -X utf8 <cale>/bpo.py --kronos lucru/stocare/modele/experiment_NNN.pt \\
        --clasa module.model_gpt:ModelGPT --documente proba.jsonl --fereastra 512 --forma virgula \\
        --iesire bpo_kronos_NNN_w512_virgula.jsonl --fire 6

Comparația și verdictul: `compara_bpo.py` (doar biblioteca standard).
"""

from __future__ import annotations

import os

os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")  # doar pe procesor: placa rămâne a antrenării
os.environ.setdefault("HF_HUB_OFFLINE", "1")  # fără rețea după descărcare
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

import argparse  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import unicodedata  # noqa: E402
from pathlib import Path  # noqa: E402
from typing import Any, Callable, Sequence  # noqa: E402

VERSIUNE = 1
SEPARATOR = "<|endoftext|>"
SEDILA_LA_VIRGULA = {"\u015f": "\u0219", "\u015e": "\u0218", "\u0163": "\u021b", "\u0162": "\u021a"}
VIRGULA_LA_SEDILA = {v: k for k, v in SEDILA_LA_VIRGULA.items()}
FORME = ("virgula", "sedila")

REGULI = {
    "normalizare": "NFC, apoi ș/ț: --forma virgula (principal: ş ţ Ş Ţ → ș ț Ș Ț) sau sedila (informativ: invers); "
                   "nimic altceva; octeti = UTF-8 al textului normalizat",
    "document": "fiecare document codificat singur (fără simboluri speciale), după separatorul modelului "
                "(HF: eos_token_id; Kronos: codificarea lui <|endoftext|>); separatorul nu se notează",
    "ferestre": "consecutive, fără suprapunere: fereastra s primește [s, s+W), prezice [s+1, s+W]; s = 0, W, 2W, …; "
                "fiecare simbol al documentului notat exact o dată",
    "biti": "−log2 p, logits float32, fără autocast, cross_entropy adunat / ln 2; doar procesor",
    "refuz": "ieșire existentă, id dublat, id/text lipsă sau gol, <|endoftext|> în text, decodare ≠ text, W > context, "
             "model Kronos cu poziții, sumă nepotrivită, pierdere nefinită",
    "iesire": "un rând JSON pe document, în ordinea intrării: {id, biti (6 zecimale), octeti, simboluri}; nimic din text",
}


class Refuz(Exception):
    """Intrări pe care unealta nu le notează (cod 1, nicio ieșire)."""


# ---------------------------------------------------------------- textul

def normalizeaza(text: str, forma: str = "virgula") -> str:
    """NFC, apoi forma literelor ș / ț. Nimic altceva."""
    if forma not in FORME:
        raise Refuz(f"forma „{forma}” nu e una din {FORME}")
    harta = SEDILA_LA_VIRGULA if forma == "virgula" else VIRGULA_LA_SEDILA
    text = unicodedata.normalize("NFC", text)
    text = "".join(harta.get(c, c) for c in text)
    return unicodedata.normalize("NFC", text)


def sha_fisier(cale: Path) -> str:
    h = hashlib.sha256()
    with open(cale, "rb") as f:
        for bucata in iter(lambda: f.read(1 << 20), b""):
            h.update(bucata)
    return h.hexdigest()


def citeste_documente(cale: str | Path) -> list[dict[str, str]]:
    """Documentele, în ordine: {id, text}. Refuză id dublat, câmpuri lipsă, text gol, separatorul în text."""
    cale = Path(cale)
    if not cale.is_file():
        raise Refuz(f"„{cale}” nu există")
    docs: list[dict[str, str]] = []
    vazute: set[str] = set()
    for nr, rand in enumerate(cale.read_text(encoding="utf-8").splitlines(), 1):
        if not rand.strip():
            continue
        try:
            d = json.loads(rand)
        except json.JSONDecodeError as e:
            raise Refuz(f"rândul {nr}: nu e JSON ({e.msg})") from e
        if not isinstance(d, dict):
            raise Refuz(f"rândul {nr}: nu e un obiect JSON")
        for camp in ("id", "text"):
            if not isinstance(d.get(camp), str):
                raise Refuz(f"rândul {nr}: documentul nu are câmpul „{camp}” (text)")
        if d["text"] == "":
            raise Refuz(f"rândul {nr} („{d['id']}”): textul e gol")
        if SEPARATOR in d["text"]:
            raise Refuz(f"rândul {nr} („{d['id']}”): textul conține {SEPARATOR}")
        if d["id"] in vazute:
            raise Refuz(f"rândul {nr}: id dublat „{d['id']}”")
        vazute.add(d["id"])
        docs.append({"id": d["id"], "text": d["text"]})
    if not docs:
        raise Refuz(f"„{cale}” nu are niciun document")
    return docs


def citeste_sume(cale: str | Path) -> dict[str, str]:
    """Un fișier `sha256  nume` (ca sha256sum): nume → sumă."""
    sume: dict[str, str] = {}
    for rand in Path(cale).read_text(encoding="utf-8").splitlines():
        if rand.strip():
            suma, nume = rand.split(maxsplit=1)
            sume[nume.strip().lstrip("*")] = suma.lower()
    return sume


# ---------------------------------------------------------------- notarea

def biti_document(logits: Callable[[Sequence[int]], Any], inceput: Sequence[int], simboluri: Sequence[int],
                  fereastra: int) -> tuple[float, int]:
    """(biții documentului, câte simboluri notate). `logits(x)` dă un tensor [len(x), V] (rândul k prezice x[k+1])."""
    import torch
    import torch.nn.functional as F

    if fereastra < 1:
        raise Refuz("fereastra trebuie să fie cel puțin 1")
    if not inceput:
        raise Refuz("separatorul modelului nu dă niciun simbol")
    sir = list(inceput) + list(simboluri)
    baza = len(inceput)
    nats, notate = 0.0, 0
    with torch.no_grad():
        for s in range(0, len(sir) - 1, fereastra):
            x = sir[s: s + fereastra]
            y = sir[s + 1: s + fereastra + 1]
            x = x[: len(y)]
            randuri = [k for k in range(len(y)) if s + 1 + k >= baza]  # ținta s+1+k e din document
            if not randuri:
                continue
            out = logits(x)
            tinte = torch.tensor([y[k] for k in randuri], dtype=torch.long)
            pierdere = F.cross_entropy(out[randuri].float(), tinte, reduction="sum").item()
            if not math.isfinite(pierdere):
                raise Refuz("o pierdere nu e număr finit")
            nats += pierdere
            notate += len(randuri)
    if notate != len(simboluri):
        raise Refuz(f"notate {notate} ≠ simboluri {len(simboluri)} (greșeală în ferestre)")
    return nats / math.log(2), notate


class ModelHF:
    """Un model Hugging Face dintr-un dosar local (fără rețea, fără cod străin)."""

    fel = "hf"

    def __init__(self, dosar: str | Path) -> None:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.dosar = Path(dosar)
        if not self.dosar.is_dir():
            raise Refuz(f"dosarul modelului „{dosar}” nu există")
        self.tok = AutoTokenizer.from_pretrained(self.dosar, local_files_only=True, trust_remote_code=False)
        try:
            self.retea = AutoModelForCausalLM.from_pretrained(self.dosar, local_files_only=True, trust_remote_code=False,
                                                              dtype=torch.float32)
        except TypeError:  # transformers mai vechi
            self.retea = AutoModelForCausalLM.from_pretrained(self.dosar, local_files_only=True, trust_remote_code=False,
                                                              torch_dtype=torch.float32)
        self.retea.eval()
        self.context = int(self.retea.config.max_position_embeddings)
        if self.tok.eos_token_id is None:
            raise Refuz("tokenizerul nu are separator (eos_token_id)")
        self.inceput = [int(self.tok.eos_token_id)]

    def codifica(self, text: str) -> list[int]:
        return list(self.tok(text, add_special_tokens=False, verbose=False)["input_ids"])

    def decodeaza(self, simboluri: list[int]) -> str:
        return self.tok.decode(simboluri, clean_up_tokenization_spaces=False)

    def logits(self, x: Sequence[int]) -> Any:
        import torch

        return self.retea(input_ids=torch.tensor([list(x)], dtype=torch.long)).logits[0].float()

    def sume(self) -> dict[str, Any]:
        return {f.name: {"sha256": sha_fisier(f), "octeti": f.stat().st_size}
                for f in sorted(self.dosar.iterdir()) if f.is_file()}


class ModelKronos:
    """Un model Kronos (.pt), încărcat cu `unelte.masura_deoparte.incarca` din repo-ul Kronos (dosarul curent)."""

    fel = "kronos"

    def __init__(self, fisier: str | Path, clasa: str, model: Any = None) -> None:
        self.fisier = Path(fisier)
        if model is None:
            if str(Path.cwd()) not in sys.path:
                sys.path.insert(0, str(Path.cwd()))
            try:
                from unelte.masura_deoparte import incarca
            except ImportError as e:
                raise Refuz(f"rulează din rădăcina repo-ului Kronos ({e})") from e
            model = incarca(self.fisier, clasa, "cpu")
        if getattr(model, "tok", None) is None:
            raise Refuz("modelul Kronos nu are tokenizer pe bucăți de cuvinte")
        if bool(getattr(model, "_are_pozitii", lambda: False)()):
            raise Refuz("modelul Kronos are poziții (memorie): ferestrele nu sunt tratate pentru el")
        self.model = model
        self.context = int(model.setari["context"])
        self.inceput = list(model.tok.codifica(SEPARATOR))

    def codifica(self, text: str) -> list[int]:
        return list(self.model.tok.codifica(text))

    def decodeaza(self, simboluri: list[int]) -> str:
        return self.model.tok.decodeaza(simboluri)

    def logits(self, x: Sequence[int]) -> Any:
        import torch

        self.model.retea.eval()
        dispozitiv = getattr(self.model, "dispozitiv", "cpu")
        return self.model.retea(torch.tensor([list(x)], dtype=torch.long, device=dispozitiv), None)[0].float()

    def sume(self) -> dict[str, Any]:
        if not self.fisier.is_file():
            return {}
        return {self.fisier.name: {"sha256": sha_fisier(self.fisier), "octeti": self.fisier.stat().st_size}}


def noteaza(model: Any, docs: list[dict[str, str]], fereastra: int, forma: str) -> list[dict[str, Any]]:
    """Rândurile ieșirii, în ordinea documentelor. Refuză înainte de orice notare dacă vreun document nu se
    întoarce exact din tokenizer."""
    if fereastra > model.context:
        raise Refuz(f"fereastra {fereastra} > contextul modelului {model.context}")
    pregatite = []
    nefideli = []
    for d in docs:
        text = normalizeaza(d["text"], forma)
        simboluri = model.codifica(text)
        if not simboluri or model.decodeaza(simboluri) != text:
            nefideli.append(d["id"])
        pregatite.append((d["id"], text, simboluri))
    if nefideli:
        raise Refuz(f"{len(nefideli)} documente nu se întorc exact din tokenizer (primele: {nefideli[:5]})")
    randuri = []
    for id_, text, simboluri in pregatite:
        biti, notate = biti_document(model.logits, model.inceput, simboluri, fereastra)
        randuri.append({"id": id_, "biti": round(biti, 6), "octeti": len(text.encode("utf-8")), "simboluri": notate})
    return randuri


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    p = argparse.ArgumentParser(description="Biți pe octet pe documente întregi (model HF local sau Kronos), procesor.")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--hf", help="dosarul local al unui model Hugging Face (config, greutăți, tokenizer)")
    g.add_argument("--kronos", help="modelul salvat de Kronos (.pt); rulează din rădăcina repo-ului Kronos")
    p.add_argument("--clasa", default="module.model_gpt:ModelGPT", help="doar cu --kronos")
    p.add_argument("--sume", help="fișier sha256sum cu sumele așteptate ale fișierelor modelului (se verifică toate)")
    p.add_argument("--documente", required=True, help=".jsonl cu {id, text} pe rând")
    p.add_argument("--fereastra", type=int, default=512)
    p.add_argument("--forma", choices=FORME, default="virgula")
    p.add_argument("--iesire", required=True, help="fișierul .jsonl scris (lângă el: <iesire>.meta.json)")
    p.add_argument("--fire", type=int, default=0, help="cel mult atâtea fire pe procesor (0 = cât dă PyTorch)")
    a = p.parse_args(argv)

    iesire = Path(a.iesire)
    meta = iesire.with_name(iesire.name + ".meta.json")
    inceput = time.monotonic()
    try:
        for f in (iesire, meta):
            if f.exists():
                raise Refuz(f"„{f}” există deja: nu scriu peste")
        docs = citeste_documente(a.documente)  # înainte de a încărca modelul
        if a.hf and a.sume:  # sumele înainte de încărcare
            asteptate = citeste_sume(a.sume)
            for nume, suma in asteptate.items():
                f = Path(a.hf) / nume
                if not f.is_file() or sha_fisier(f) != suma:
                    raise Refuz(f"suma lui „{nume}” nu se potrivește cu „{a.sume}” (sau fișierul lipsește)")
        import torch

        if a.fire > 0:
            torch.set_num_threads(a.fire)
        model = ModelHF(a.hf) if a.hf else ModelKronos(a.kronos, a.clasa)
        sume_model = model.sume()
        if a.kronos and a.sume:
            asteptate = citeste_sume(a.sume)
            for nume, suma in asteptate.items():
                if sume_model.get(nume, {}).get("sha256") != suma:
                    raise Refuz(f"suma lui „{nume}” nu se potrivește cu „{a.sume}”")
        randuri = noteaza(model, docs, a.fereastra, a.forma)
    except Refuz as e:
        print(f"REFUZ: {e}", file=sys.stderr)
        return 1
    date = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in randuri).encode("utf-8")
    iesire.parent.mkdir(parents=True, exist_ok=True)
    iesire.write_bytes(date)
    biti = sum(r["biti"] for r in randuri)
    octeti = sum(r["octeti"] for r in randuri)
    informatii = {
        "unealta": "bpo", "versiune": VERSIUNE, "reguli": REGULI,
        "setari": {"fel": model.fel, "fereastra": a.fereastra, "forma": a.forma, "context_model": model.context,
                   "separator": list(model.inceput), "clasa": a.clasa if a.kronos else None,
                   "fire": a.fire, "torch": torch.__version__},
        "model": sume_model,
        "documente": {"fisier": Path(a.documente).name, "sha256": sha_fisier(Path(a.documente)), "cate": len(docs)},
        "iesire": {"sha256": hashlib.sha256(date).hexdigest(), "octeti": len(date)},
        "total": {"biti": round(biti, 6), "octeti": octeti, "simboluri": sum(r["simboluri"] for r in randuri),
                  "bpo": round(biti / octeti, 6)},
        "secunde": round(time.monotonic() - inceput, 1),
    }
    meta.write_bytes((json.dumps(informatii, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    print(f"{len(docs)} documente · {octeti} octeți · bpO {biti / octeti:.6f} (W = {a.fereastra}, {a.forma})")
    print(f"Rândurile: {iesire} · sumele: {meta}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
