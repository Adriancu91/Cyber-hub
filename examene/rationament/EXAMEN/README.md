# Examenul de raționament RAT-1 (R1 + R2 + R3) — cum se folosește

Pregătit de agentul `examene`, 23 dec 2026. Nimic de aici nu e scris de un model: propozițiile, problemele, rezolvările
și variantele vin din Global PIQA (ron_latn), GSM8K și ARC, scrise de oameni; programele doar le curăță și le pun
în ordine. Variantele greșite de la R2 nu sunt scrise de nimeni: sunt **numere care apar deja în aceeași problemă**.

## Ce e în dosar
| fișier | ce e | limba | licența |
|---|---|---|---|
| `r1_piqa_ron.jsonl` | 100 de situații de zi cu zi, fiecare cu 2 continuări (una corectă) — bun-simț fizic și cultural | română (scrise de vorbitori nativi; `llm_used = 0` la toate) | CC BY-SA 4.0, doar evaluare |
| `r2_gsm8k.jsonl` | 1.319 probleme de aritmetică în 2–8 pași, cu rezolvarea pas cu pas scrisă de om și răspunsul final; plus 4 variante de răspuns | engleză | MIT |
| `r3_arc_easy.jsonl`, `r3_arc_challenge.jsonl` | 2.376 + 1.172 de întrebări de știință din teste școlare, cu 3–5 variante | engleză | CC BY-SA 4.0 |
| `PROVENIENTA.json` | pentru fiecare sursă: adresa la revizia fixată, SHA-256, licența, autorii, data | — | — |
| `LICENTE.md` | atribuirile și textul licenței MIT | — | — |
| `MANIFEST.json`, `SHA256SUMS` | sumele fișierelor de aici, ale programelor și ale fișierului desfăcut | — | — |

Fiecare item are `id`, `examen`, `sursa` (cheia din `PROVENIENTA.json`) și `id_sursa` / `rand_sursa` (unde e în sursă).
Orice item se poate reface din sursă cu `../program/aduna.py` (descarcă la revizia fixată și verifică suma).

## Pașii, pe workstation (procesor)
1. `python ../program/construieste.py --examen . --iesire itemi/` → `itemi_rat.jsonl` (25.676 de rânduri, ~10,5 MB);
   spune „ok” doar dacă suma lui e cea din `MANIFEST.json` → `desfacute`.
2. Scurgerile: `python ../program/scurgeri.py --examen . --antrenare <W2 + conversație + hrana> --iesire scurgeri.json`.
3. Unealta Kronos dă, pentru fiecare rând, biții răspunsului (`raspuns`) după prompt (`prompt`):
   `{"id": …, "biti": …, "octeti": …}` într-un JSONL. `format: "intrebare"` = promptul e deja în forma Kronos
   (`Întrebare: …⏎Răspuns:`); `format: "brut"` = propoziția R1, fără șablon. Peste context: **se taie din stânga**.
   Rândurile cu același `grup` și aceeași condiție au același prompt (se poate calcula o singură dată).
4. `python ../program/noteaza.py --examen . --itemi itemi/ --raspunsuri biti.jsonl --excluse scurgeri.json --iesire nota.json`.
   Refuză dacă o sumă, un id sau o lungime nu se potrivește.

## Ce se măsoară (rândurile din `itemi_rat.jsonl`)
- **R1** (`r1-NNNN-v0/v1`): propoziția + „ ” + continuarea. Alegerea = continuarea cu mai puțini biți pe octet
  (ca în forma „cloze” a autorilor). Ghicitul = 50 %.
- **R2 rezolvare** (`r2-NNNN-rez`): biți pe octet pe toată rezolvarea omului, după enunț.
- **R2 calcule** (`r2-NNNN-cK`, 4.693 de rânduri): promptul = enunțul + rezolvarea până la un „=”; răspunsul = numărul
  scris de om imediat după „=” (cu spațiul / „$” de dinainte). Biți pe octet doar pe rezultate = **cât de bine socotește
  modelul pasul**, cu pașii de dinainte în față. E nota principală la R2.
- **R2 variante** (`r2-NNNN-v0…v3`): după enunț, direct răspunsul final (fără pași); varianta corectă + 3 numere din
  aceeași problemă (rezultate intermediare, apoi numere din enunț, apoi răspunsuri ale altor probleme). Alegerea = cei
  mai puțini biți în total. Ghicitul = 25 %; un model care doar „copiază un număr din enunț” poate ieși **sub** ghicit.
- **R3** (`r3e-…`, `r3c-…`): întrebarea + o variantă; alegerea = cei mai puțini biți pe octet. Ghicitul ≈ 25 %.

## De ce două limbi
Surse publice de **probleme rezolvate pas cu pas în română**, scrise de oameni și cu licență curată, nu am găsit
(`../SURSE.md`, „Ce lipsește”). R1 e singura parte în română; R2 și R3 sunt în engleză (W2 are engleză: TinyStories).
Când apare o sursă românească bună, intră ca R4, fără să schimbe R1–R3.
