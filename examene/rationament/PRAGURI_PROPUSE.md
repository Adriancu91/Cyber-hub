# Pragurile propuse — raționament (doar propuneri; le fixează supraveghetorul Kronos înainte de orice cifră)

Scris 23 dec 2026, **înainte de orice notare**. Sunt ghicitul meu, cu motivul. Odată fixate, nu se schimbă după cifre
(`DECIZII.md`, principiul 27). Toate se citesc din `nota.json` scos de `program/noteaza.py --excluse scurgeri.json`.
„Δ” = cât e mai bun modelul nou decât martorul (la bpb: martor − nou; la acc: nou − martor).

## 0. Martorul (întâi, pe modelul de azi)
Se notează **modelul de azi** (după K-C1, cel care trece; dacă e cazul și cel cu context lung) = martorul. Cifrele lui
intră în pre-înregistrare ca bază. Ghicitul meu pentru martor: R1 `acc_norm` 0,52–0,62; R2 `bpb_rezolvare` 1,6–2,3;
R2 `bpb_calcule` 2,5–3,8 (cifrele sunt greu de ghicit); R2 variante `acc_brut` 0,15–0,30 (poate ieși sub 25 % dacă
modelul preferă numerele din enunț); R3 ușoare 0,28–0,38; R3 grele 0,22–0,27.

## 1. „Valabilă” (altfel proba nu se judecă, se reface)
- Toate sumele „ok”, niciun refuz; scurgeri: după scoaterea itemilor atinși, potrivirile rămase = 0, santinela Global
  PIQA negăsită, și au rămas cel puțin **95** de itemi R1, **1.250** de probleme R2, **2.250** R3 ușoare, **1.100** R3 grele.
- Antrenarea care se judecă nu a folosit niciun fișier din `MANIFEST.json` → `nu_intra_in_antrenare`.

## 2. Modelul antrenat pentru raționament

| verdict | condiția | de ce cifra asta |
|---|---|---|
| **crește** | R2 `bpb_calcule`: Δ ≥ **0,15** **și** Δ(calcule) ≥ Δ(`bpb_rezolvare`) **și** cel puțin una dintre: R2 variante Δ ≥ **0,04**, R3 ușoare Δ ≥ **0,03**, R1 Δ ≥ **0,10** — **plus paza** | 0,15 ≈ 5 % din ~3 biți pe octet pe cifre: cât aduce învățarea adunărilor și înmulțirilor mici; a doua condiție cere ca rezultatele să câștige cel puțin cât restul textului (altfel modelul a învățat doar **stilul** rezolvărilor, nu socoteala); 0,04 la 1.319 probleme ≈ 3 erori standard; 0,03 la 2.376 ≈ 3 erori standard; 0,10 la 100 ≈ 2 erori standard |
| **parțial** | doar condiția R2 calcule (cu paza), **sau** doar una dintre celelalte trei (cu paza) | socoteala crește, dar nu se vede în alegeri — sau invers |
| **nu crește** | niciuna, sau paza picată | — |

**Paza** (toate): româna generală ≤ pragul K1 în vigoare la momentul probei (azi 1,2601); EC-1 N1 ≤ martor + 0,02
(conversația nu se strică); R1 ≥ martor − 0,10 (bun-simțul în română nu scade).

## 3. Doar raportate
- R3 grele: se scriu, nu intră în verdict cât modelul e la ghicit (sub 0,30).
- R2 variante, ca plafon: când trece de **0,35**, se adaugă o notare a raționamentului **generat** (răspunsul final
  extras din ce scrie modelul) — cu praguri noi, scrise înainte.
- Intervalele de 95 % (Wilson) din `nota.json` se scriu lângă fiecare cifră.

## 4. A doua probă
Ca la K1: la cel mult 0,0062 sub un prag de bpb (aproape trecut), a doua probă, nu „picat” (regula din 20 dec).
La pragurile de acc nu se aplică (acolo pragul e deja în erori standard).
