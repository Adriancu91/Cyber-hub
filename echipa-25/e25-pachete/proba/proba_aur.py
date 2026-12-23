"""Proba de aur (pasul 3): rulează unealta lui Kronos `unelte/pachet_os.py` (din `Adriancu91/cyberspace`, NESCHIMBATĂ,
prin `main()`, ca din linia de comandă) pe câteva rulări și hărți mici făcute aici, apoi scrie ce a ieșit în
`../pachet_kronos/tests/aur/pachete/<caz>/` (plus `caz.txt`: parametrii, pe care testul Rust îi citește).

    python3 -I proba_aur.py <dosarul clonei cyberspace> <dosar de lucru gol>

Fără placă: `--fara-start` (fără greutăți) și `--fara-sume-date` (datele W2 nu sunt aici). Nimic nu se scrie în clona
cyberspace (ieșirile merg în dosarul de lucru, dat cu cale absolută).
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

KRONOS = Path(sys.argv[1]).resolve()
LUCRU = Path(sys.argv[2]).resolve()
AUR = (Path(__file__).resolve().parent / "../pachet_kronos/tests/aur/pachete").resolve()
sys.path.insert(0, str(KRONOS))

import torch  # noqa: E402
from unelte import laborator_date as ld  # noqa: E402
from unelte import pachet_os as po  # noqa: E402

GRUPE = ld.GRUPE

# Hărți mici, inventate (nu sunt datele W2): intervale [început, sfârșit) pe grupe, cum le scrie harta_surse_w2.
HARTA_MARE = {  # numere de mărimea W2 (peste 2^28 și peste 2^32), ca să treacă prin drumul de 64 de biți
    "simboluri_total": 1_350_000_000,
    "grupe": {
        "en": [[0, 400_000_000]], "wiki": [[400_000_000, 520_000_000], [520_000_000, 520_000_300]],
        "web": [[520_000_300, 900_000_000]], "carti": [[900_000_000, 1_000_000_000]],
        "ro_alt": [[1_000_000_000, 1_000_000_100], [1_000_000_100, 1_100_000_000]],
        "cod": [[1_100_000_000, 1_250_000_000]], "numere": [[1_250_000_000, 1_350_000_000]],
    },
    "parte_reala": {"en": 0.2962962962962963, "wiki": 0.0888891111, "web": 0.2814812, "carti": 0.0740740740,
                    "ro_alt": 0.0740741481, "cod": 0.1111111111, "numere": 0.0740740596},
}
HARTA_MICA = {  # sub 2^28: drumul de 32 de biți; surse scurte (unele mai scurte decât fereastra: 0 locuri)
    "simboluri_total": 5000,
    "grupe": {
        "en": [[0, 1500]], "wiki": [[1500, 2500]], "web": [[2500, 2510]], "carti": [[2510, 2530], [2530, 2900]],
        "ro_alt": [], "cod": [[2900, 2905], [2905, 4000]], "numere": [[4000, 5000]],
    },
    "parte_reala": {"en": 0.3, "wiki": 0.2, "web": 0.0, "carti": 0.1, "ro_alt": 0.0, "cod": 0.3, "numere": 0.1},
}

CAZURI = [
    # nume, harta, argumentele laborator_date schimbate, pașii rulării de referință, păstrat întreg în aur?
    ("uniform_mare_r0", HARTA_MARE, {"reteta": 0, "lot": 12, "adunare": 2, "context": 512}, 40, True),
    ("uniform_mic_r1", HARTA_MICA, {"reteta": 1, "k": 4, "minute_bucati": 1.0, "lot": 3, "adunare": 8, "context": 16}, 30, True),
    ("amestec_mare_r1", HARTA_MARE, {"reteta": 1, "k": 4, "minute_bucati": 15.2, "lot": 12, "adunare": 2,
                                     "context": 512, "amestec": "en=0.4,wiki=0.2,cod=0.3,numere=0.1"}, 40, True),
    ("amestec_natural_r0", HARTA_MARE, {"reteta": 0, "lot": 12, "adunare": 2, "context": 512, "amestec": "natural"}, 40, True),
    ("amestec_mic_r1", HARTA_MICA, {"reteta": 1, "k": 4, "minute_bucati": 1.0, "lot": 3, "adunare": 8, "context": 16,
                                    "amestec": "en=0.25, wiki=0.05,carti=0.2,cod=0.3,numere=0.2"}, 50, True),
    ("amestec_lung_r1", HARTA_MARE, {"reteta": 1, "k": 4, "minute_bucati": 15.2, "lot": 12, "adunare": 2,
                                     "context": 512, "amestec": "en=0.5,web=0.1,carti=0.1,ro_alt=0.05,cod=0.15,numere=0.1",
                                     "samanta": 1164}, 3000, False),
    ("uniform_lung_r0", HARTA_MARE, {"reteta": 0, "lot": 12, "adunare": 2, "context": 512, "samanta": 1165}, 3000, False),
]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    if LUCRU.exists() and any(LUCRU.iterdir()):
        raise SystemExit(f"{LUCRU} nu e gol")
    LUCRU.mkdir(parents=True, exist_ok=True)
    if AUR.exists():
        shutil.rmtree(AUR)
    AUR.mkdir(parents=True)
    implicite = vars(ld.parser().parse_args(["--reteta", "0", "--iesire", "x"]))
    rezumat = []
    for nume, h, schimbat, pasi_ref, intreg in CAZURI:
        d = LUCRU / nume
        (d / "rulare").mkdir(parents=True)
        harta = {"verificari": {"toate_ok": True}, "simboluri_total": h["simboluri_total"],
                 "grupe": {g: {"intervale": h["grupe"][g], "parte_reala": h["parte_reala"][g]} for g in GRUPE}}
        (d / "harta.json").write_text(json.dumps(harta), encoding="utf-8")
        argumente = {**implicite, **schimbat, "harta": str(d / "harta.json"), "iesire": f"lucru/laborator/{nume}",
                     "dispozitiv": "cuda"}
        rez = {"argumente": argumente, "versiuni": {"torch": torch.__version__},
               "bucla": {"pasi": pasi_ref, "secunde_bucla": 1.0,
                         "pe_faza": {"bucati": {"pasi": 0}, "simboluri": {"pasi": pasi_ref}}}}
        (d / "rulare" / "rezultat.json").write_text(json.dumps(rez), encoding="utf-8")
        iesire = d / "pachet"
        cod = po.main(["--din-rulare", str(d / "rulare"), "--rulari-referinta", str(d / "rulare"),
                       "--iesire", str(iesire), "--fara-start", "--fara-sume-date"])
        assert cod == 0
        reteta = json.loads((iesire / "reteta.json").read_text(encoding="utf-8"))
        a = reteta["argumente"]
        k = reteta["setari_model"]["k_bucata"]
        sume = {f.name: sha(f) for f in sorted(iesire.iterdir())}
        caz = [f"nume {nume}", f"samanta {a['samanta']}", f"pasi {reteta['ferestre']['pasi']}", f"adunare {a['adunare']}",
               f"lot {a['lot']}", f"context {a['context']}", f"k {k}", f"simboluri_total {h['simboluri_total']}",
               f"amestec {a['amestec'] if a['amestec'] is not None else '-'}",
               "naturale " + ",".join(float(h["parte_reala"][g]).hex() for g in GRUPE)]
        for g in GRUPE:
            caz.append(f"grupa {g} " + " ".join(f"{x}:{y}" for x, y in h["grupe"][g]))
        caz += [f"sha256 {n} {s}" for n, s in sume.items()]
        caz.append(f"intreg {1 if intreg else 0}")
        o = AUR / nume
        o.mkdir()
        (o / "caz.txt").write_text("\n".join(caz) + "\n", encoding="utf-8")
        if intreg:
            for n in ("ferestre.bin", "FORMAT.md", "SHA256SUMS", "reteta.json"):
                shutil.copy(iesire / n, o / n)
        rezumat.append({"caz": nume, "ferestre": reteta["ferestre"]["ferestre"], "pe_grupe": reteta["ferestre"]["pe_grupe"],
                        "sha256": sume})
    (AUR / "REZUMAT.json").write_text(json.dumps({"torch": torch.__version__, "cazuri": rezumat}, indent=1,
                                                 ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(rezumat, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
