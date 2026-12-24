# Examenul de context lung (C1 + C2 + C3) — cum se folosește

Pregătit de agentul `examene`, 23 dec 2026. Nimic de aici nu e scris de un model: întrebările, variantele și textele
vin din Belebele ron_Latn și din FineWeb-2 ron_Latn (test); programele doar le taie și le pun în ordine.

## Ce e în dosar
| fișier | ce e | licența |
|---|---|---|
| `c1_pasaje.jsonl` | 488 de pasaje FLORES-200 ron_Latn, cum vin în Belebele (doar ș/ț cu sedilă → cu virgulă) | CC BY-SA 4.0 |
| `c1_intrebari.jsonl` | 900 de întrebări Belebele cu 4 variante și indicele celei corecte (`corect`, de la 0) | CC BY-SA 4.0 |
| `c2_documente.json` | cele 60 de documente FineWeb-2 alese: `id`, adresa, data, mărimea, SHA-256 — **fără text** | ODC-By 1.0 (setul) |
| `MANIFEST.json`, `SHA256SUMS` | sumele fișierelor de aici și ale fișierelor desfăcute | — |

Fiecare item poartă proveniența lui: `sursa`, `url` (revizia fixată), `licenta`, `autor`, `data_accesarii`,
`link_original` (articolul din care vine pasajul). Textul documentelor C2/C3 nu stă în hub (e al site-urilor);
se reface din fișierul de test FineWeb-2, verificat la sumă, și fiecare document la SHA-256 lui.

## Pașii, pe workstation (procesor)
1. Fișierul de test FineWeb-2 (75 MB, adresa și suma în `../MANIFEST_SURSE.json`).
2. `python ../program/construieste.py --examen . --parquet 000_00000.parquet --iesire itemi/`
   → `itemi_c1.jsonl` (18.000 de rânduri, 114 MB) + `itemi_c2.jsonl` (1.038 de rânduri, 5,7 MB); programul spune
   „ok” doar dacă sumele lor sunt cele din `MANIFEST.json` → `desfacute`.
3. Scurgerile: `python ../program/scurgeri.py --itemi itemi/ --antrenare <W2 + conversație + hrana> --iesire scurgeri.json`.
4. Unealta Kronos dă, pentru fiecare rând, biții răspunsului (`raspuns`) după prompt (`prompt`):
   `{"id": …, "biti": …, "octeti": …}` într-un JSONL. `format: "intrebare"` = promptul e deja în forma Kronos
   (Text / Întrebare / Răspuns:); `format: "brut"` = text curat, fără șablon. Peste context: **se taie din stânga**.
   La C1, cele 4 rânduri ale unei întrebări au același prompt (se poate calcula o singură dată).
5. `python ../program/noteaza.py --itemi itemi/ --raspunsuri biti.jsonl --excluse scurgeri.json --iesire nota.json`.
   Refuză dacă o sumă, un id sau o lungime nu se potrivește, și dacă lipsește `itemi_c2.jsonl` (C2 / C3 n-ar avea
   notă). Doar C1, anume: `--doar-c1` — atunci nota scrie la `nenotate` că C2 / C3 lipsesc (nu „fără câștig”).

## Condițiile
- **C1** (prompturi „intrebare”): `scurt` = doar pasajul; `departe_4000` / `departe_10000` = pasajul primul, apoi
  pasaje străine (alt articol) până la 4.000 / 10.000 de octeți; `aproape_…` = **aceleași** pasaje străine, pasajul
  ultimul. Alegerea străinilor: `random.Random` cu sămânța din `comun.rng("c1", id, K)` — aceeași pe orice mașină.
- **C2** (brut): ținte de ~500 de octeți la 10.000, 12.000, 14.000, 16.000 de octeți din document (cât are);
  prompt = ultimii 1.000 / 4.000 / 10.000 de octeți dinaintea țintei, tăiați la început de cuvânt.
- **C3** (brut): în fiecare țintă, cel mult 3 nume care apar numai departe în urmă; răspunsul = „ ” + numele.

## Licența (CC BY-SA 4.0 pentru partea Belebele)
Belebele: Bandarkar et al., „The Belebele Benchmark: a Parallel Reading Comprehension Dataset in 122 Language
Variants”, ACL 2024 — https://huggingface.co/datasets/facebook/belebele (licența pe fișa setului: `cc-by-sa-4.0`).
Pasajele: FLORES-200 (NLLB Team, Meta). Schimbările noastre: doar ș/ț cu sedilă → cu virgulă și împărțirea în două
fișiere. Fișierele `c1_*.jsonl` și orice se face din ele rămân sub CC BY-SA 4.0 (atribuire + aceeași licență).
FineWeb-2: Penedo et al., Hugging Face, ODC-By 1.0 (atribuire); textele rămân ale site-urilor de origine.
