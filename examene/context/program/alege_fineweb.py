"""C2/C3: alege documentele lungi din FineWeb-2 ron_Latn, fișierul de TEST (nu cele de antrenare din care vine W2).

Textul NU se pune în hub (rămâne al site-urilor): în hub stau doar `id`-ul FineWeb-2, adresa, data, mărimea și
SHA-256 al textului normalizat. Textul îl reface `construieste.py` din același fișier parquet, verificat la sumă.

Regula de alegere (fixată înainte de orice notare, nu se schimbă după cifre):
  1. adunat de Common Crawl cel târziu în CC-MAIN-2022-40 (înainte de 30 nov 2022, deci înainte de ChatGPT);
  2. domeniul în lista de publicații editoriale de mai jos (presă, reviste culturale, biserici, instituții);
     scoase: Wikipedia și copiile ei (sunt deja în W2), depozitele de documente (scribd, issuu, muhaz…);
  3. 12.000–60.000 de octeți după normalizare; fără adrese de e-mail și fără numere de telefon;
  4. cel puțin 2 % litere românești (ă â î ș ț) din litere; rândurile au în medie cel puțin 80 de caractere;
     language_score ≥ 0,90; cel mult 1 % cuvinte englezești uzuale (pagini sparte cu reclame în engleză);
     scoase și site-urile cu hotărâri judecătorești (nume de persoane private în procese)
  5. cel mult 2 documente pe domeniu; ordinea = SHA-256(sămânța|id); se iau primele 60.

    python alege_fineweb.py --parquet 000_00000.parquet --iesire ../EXAMEN/c2_documente.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import SAMANTA, normalizeaza, sha256_fisier, sha256_text  # noqa: E402

REVIZIA = "af9c13333eb981300149d5ca60a8e9d659b276b9"
URL = f"https://huggingface.co/datasets/HuggingFaceFW/fineweb-2/resolve/{REVIZIA}/data/ron_Latn/test/000_00000.parquet"
SHA256_PARQUET = "60401c344d627f037349ad66539185d9146106fcc9025c6c70491fbb4b2588dd"
LICENTA = "ODC-By 1.0 (setul FineWeb-2); textele rămân ale site-urilor (termenii Common Crawl)"
ULTIMUL_DUMP = (2022, 40)
MINIM, MAXIM = 12_000, 60_000
CATE = 60
PE_DOMENIU = 2

EDITORIALE = frozenset("""
ziare.com adevarul.ro timpul.md alba24.ro monitorulneamt.ro caleaeuropeana.ro bancherul.ro ziarulprofit.ro
business24.ro radardemedia.ro ziaruldevrancea.ro crestinortodox.ro cuvantul-ortodox.ro prahovamea.ro
ziarulnatiunea.ro evz.ro citypressconstanta.ro hartaiasului.ro radiometafora.ro atelier.liternet.ro ordinea.ro
revistapolis.ro defenseromania.ro ortodox.md tribuna.ro formula-as.ro limbaromana.md historia.ro wall-street.ro
replicaonline.ro convorbiri-literare.ro convorbiri-literare.dntis.ro confluente.ro rador.ro lumea.catholica.ro
crisana.ro ipn.md gorjeanul.ro revistacariere.ro enciclopedia-dacica.ro culturadesambata.ro ortodoxia.md
enciclopediaromaniei.ro ziarulapulum.ro scientia.ro antena3.ro mitropoliaolteniei.ro
basarabialiterara.com.md bihorstiri.ro romanialibera.ro revista-apostrof.ro pressone.ro studentpress.ro
marturisireaortodoxa.ro bankingnews.ro agrointel.ro stirileprotv.ro dilemaveche.ro scena9.ro turnulsfatului.ro
iqads.ro newmoney.ro cotidianul.ro revistacultura.ro zdg.md jurnalul.ro agora.md investigatii.md
vox.publika.md promemoria.md politeia.org.ro semneletimpului.ro bzi.ro ziuanews.ro uab.ro revistasferapoliticii.ro
ebihoreanul.ro timispress.ro pemptousia.ro ziuaconstanta.ro capitalcultural.ro alephnews.ro jurnal.md
universuledu.ro financialintelligence.ro ziuaveche.ro news-mehedinti.ro energie.gov.ro insp.gov.ro ziarullumina.ro
revistafermierului.ro moldova.europalibera.org europalibera.org
""".split())

_ENGLEZA = frozenset("the and of to is for with that you this".split())
_EMAIL_TEL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+|\b0\d{9}\b|\+40|\+373")
_DUMP = re.compile(r"CC-MAIN-(\d{4})-(\d{2})")


def domeniu(url: str) -> str:
    d = re.sub(r"^https?://", "", url).split("/")[0].lower()
    return re.sub(r"^(www\.|m\.)", "", d)


def potrivit(r: dict) -> tuple[bool, str]:
    m = _DUMP.match(r["dump"])
    if not m or (int(m[1]), int(m[2])) > ULTIMUL_DUMP:
        return False, "dump prea nou"
    if domeniu(r["url"]) not in EDITORIALE:
        return False, "domeniu"
    if float(r.get("language_score") or 0) < 0.90:
        return False, "limba"
    t = normalizeaza(r["text"])
    n = len(t.encode("utf-8"))
    if not MINIM <= n <= MAXIM:
        return False, "mărime"
    if _EMAIL_TEL.search(t):
        return False, "e-mail/telefon"
    litere = [c for c in t if c.isalpha()]
    ro = sum(c in "ăâîșțĂÂÎȘȚ" for c in litere)
    if not litere or ro / len(litere) < 0.02:
        return False, "fără diacritice"
    cuvinte = re.findall(r"[a-z]+", t.lower())
    if sum(w in _ENGLEZA for w in cuvinte) > 0.01 * max(1, len(cuvinte)):
        return False, "engleză"
    randuri = [x for x in t.split("\n") if x.strip()]
    if sum(len(x) for x in randuri) / max(1, len(randuri)) < 80:
        return False, "rânduri scurte (meniuri, liste)"
    return True, ""


def alege(randuri: Iterable[dict]) -> tuple[list[dict], dict[str, int]]:
    motive: dict[str, int] = {}
    buni = []
    for r in randuri:
        ok, de_ce = potrivit(r)
        if not ok:
            motive[de_ce] = motive.get(de_ce, 0) + 1
            continue
        t = normalizeaza(r["text"])
        buni.append({"id": r["id"], "url": r["url"], "domeniu": domeniu(r["url"]), "dump": r["dump"],
                     "data": r.get("date"), "octeti": len(t.encode("utf-8")), "sha256": sha256_text(t)})
    buni.sort(key=lambda d: sha256_text(f"{SAMANTA}|{d['id']}"))
    ales, pe_dom = [], {}
    for d in buni:
        if pe_dom.get(d["domeniu"], 0) >= PE_DOMENIU:
            continue
        pe_dom[d["domeniu"]] = pe_dom.get(d["domeniu"], 0) + 1
        ales.append(d)
        if len(ales) == CATE:
            break
    motive["potrivite"] = len(buni)
    return ales, motive


def citeste_parquet(cale: Path) -> list[dict]:
    import pyarrow.parquet as pq  # doar aici; restul programelor nu au nevoie de el
    return pq.read_table(cale).to_pylist()


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--parquet", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args(argv)
    if sha256_fisier(a.parquet) != SHA256_PARQUET:
        print(f"REFUZ: suma lui {a.parquet} nu e {SHA256_PARQUET}", file=sys.stderr)
        return 2
    ales, motive = alege(citeste_parquet(a.parquet))
    a.iesire.write_text(json.dumps({"sursa": "FineWeb-2 ron_Latn, test/000_00000.parquet", "url": URL,
                                    "sha256_parquet": SHA256_PARQUET, "licenta": LICENTA, "data_accesarii": "2026-12-23",
                                    "regula": __doc__.split("Regula de alegere")[1].split("    python")[0].strip(),
                                    "respinse_si_potrivite": motive, "documente": ales},
                                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(ales)} documente; {motive}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
