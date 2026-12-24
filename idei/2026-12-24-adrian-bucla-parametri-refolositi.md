# „Bucla”: aceiași parametri, mai multe acțiuni

Fișă de idee · 24 dec 2026 · stare: **PROPUSĂ** (doar studiu; nimic rulat, nimic atins la Kronos, OS sau Cyber-GPU)
Ideea lui Adrian (24 dec, 20:42): „3 butoane care fac fiecare mai multe acțiuni; dacă le dăm mai multe decât încap, își schimbă acțiunile între ele, în buclă”.

Semne: **MĂSURAT** = cifră din hub · **SIMULAT** = simulare de-a noastră · **RAPORTAT** = cifra altora · **CALCUL** = socoteala mea · **PRESUPUS** = părerea mea.

## 1. Ideea are un nume
Se numește **model în buclă**: aceleași straturi (aceiași parametri) sunt trecute de mai multe ori, iar la fiecare trecere fac altă treabă. Modelul „gândește” mai adânc fără parametri noi. În 2026 e una dintre cele mai lucrate direcții, inclusiv la firme mari.

## 2. Ce limită de-a noastră lovește
- **Textul puțin și repetat.** Felia de conversație trece de ~16 ori pe noapte și se învață pe de rost (SIMULAT în hub: 16 treceri strică nota cu +0,817; SIM-R2 +0,668).
- **Mărirea prin copii n-a ajutat la timp egal.** Cele trei reguli de mărire 4 → 8 straturi n-au bătut modelul lăsat mic (SIMULAT, SIM-5). Copiile devin straturi separate, cu parametri noi.
- **Fiecare strat nou costă ~142 MiB pe placă doar pentru parametri și starea lor** (CALCUL: 7,08 M × 20 octeți + copia pe 8 biți), plus ~266 MiB de activări.
În hub nu am găsit nimic încercat cu parametri refolosiți.

## 3. Ce au măsurat alții (toate RAPORTAT, citite ca rezumat)
| Lucrarea | Ce a arătat | Ce înseamnă pentru noi |
|---|---|---|
| Xiaomi, arXiv 2612.13385 (8 dec 2026) | un bloc trecut de două ori pe un model **deja antrenat**: +0,74 % parametri, la fel de bun ca un model cu 38 % mai mare. Pe **date repetate** (până la 8 ori) bucla ține minte mai puțin pe de rost: pierdere pe text nevăzut cu 11 % mai mică; copiile nelegate s-au stricat | exact hiba feliei noastre de conversație |
| Recurloop, arXiv 2612.03907 (2 dec 2026) | la modele de 113 M – 1,3 miliarde: „bucla bate repetarea textului”; până la 2,39 ori mai puțin calcul pentru aceeași notă când textul e limitat | 113 M e mărimea lui Kronos |
| Block Recursive, arXiv 2610.24998 | 157 M de parametri unici trecuți de două ori = la fel de bun ca 315 M obișnuit (40,20 față de 39,74), la același calcul | jumătate din parametri, aceeași notă |
| Meituan, arXiv 2611.34276 | rețeta: două treceri, blocul comun = 25–35 % din adâncime; +1,2…+2,3 puncte la același calcul și aceiași parametri | cum se așază bucla |
| Legea „iso-adâncime”, arXiv 2604.21106 | **o trecere în plus valorează cam jumătate de strat nou** (0,46; cu legături mai bune 0,65). Un model în buclă de 410 M = unul obișnuit de 580 M, dar costă calcul cât unul de 1 miliard | bucla economisește parametri, nu timp |
| Loopie, arXiv 2607.16051 | memoria câștigată se pune în lot mai mare și model mai lat; la timp egal bate modelul obișnuit, la scară foarte mare | legătura cu „Dirijorul” |

## 4. Ce ar însemna la Kronos (CALCUL)
- **Felul „jumătate”:** 6 straturi unice trecute de două ori = tot 12 treceri. Pe placă −852 MiB, viteza la fel. Nota: la alții egală; la noi nemăsurat.
- **Felul „mai adânc”:** cele 12 straturi rămân, iar 4 din mijloc se trec de două ori = 16 treceri. Parametri noi: aproape zero. Activări +1.064 MiB (încape doar cu zonele comune). **Timp +33 % pe simbol.** Câștig așteptat: cât ~2–2,6 straturi noi, plus frâna la învățatul pe de rost.
- **Legătura cu regula noastră de mărire:** bucla e o copie care rămâne legată de original. Pornită cu ieșirea la zero, nota lui Kronos e identică în clipa adăugării, ca la regula de azi.
- La utilizare se poate alege: o trecere (repede) sau două (mai bine), dacă modelul a fost învățat cu amândouă.

## 5. Față de ce a cerut Adrian
| | Bucla |
|---|---|
| model mai mare în placă | da la parametri (adâncime fără parametri noi); activările cer loc |
| învățare mai bună | da la alții, mai ales pe text puțin și repetat; la noi de dovedit |
| antrenare și utilizare | da |
| oprit merge normal | în clipa adăugării da; după antrenare modelul se sprijină pe buclă (dependent) |
| calcule mai rapide | **nu**: fiecare trecere în plus costă timp. Viteza vine din celelalte două piese (motorul reglat, „Dirijorul”) |

**„Dacă îl facem dependent, câștigăm mai mult?”** De obicei da, dar nu mereu:
- memoria în RAM lipită de model: la alții câștig mare (+5,4 puncte), dar fără ea modelul cade;
- la tabelul nostru numărat, forma dependentă **n-a câștigat mai mult** (−14,4 % față de −14,6 % la ieșire) și pierde +12,5 % când e oprită (SIMULAT);
- la programul de calcule: dacă îl lăsăm să schimbe ultimii biți, plafonul urcă de la câteva procente la ×1,2–1,5 (CALCUL);
- bucla e dependentă prin felul ei.

## 6. Noutatea, cinstit
Modelele în buclă **există deja**, inclusiv adăugate peste un model antrenat. Nemăsurat de nimeni din ce am citit: la un model de ~100 M, cu 1,35 miliarde de simboluri, pe un motor pe 8 biți. Ce ar fi al nostru: **„mărirea prin buclă”** ca regulă de mărire a lui Kronos și folosirea ei împotriva învățatului pe de rost.

## 7. Cea mai mică probă care o poate dărâma (doar cu „da”-ul lui Adrian)
Pe procesor, cu modelul mic și codul de la „Memoria numărată” (4 × 256, Wikipedia ro, două semințe).
- **B1 („jumătate”):** 2 straturi unice trecute de două ori nu sunt mai slabe decât 4 × 256 obișnuit cu mai mult de 2 × zgomotul dintre semințe, la aceiași pași.
- **B2 („bucla contra repetării”):** pe o felie de text repetată de 16 ori, modelul cu buclă (4 straturi, cele 2 din mijloc trecute de două ori) e mai bun pe text nevăzut, cu peste 2 × zgomotul, decât (a) modelul simplu **la același timp de calcul** și (b) modelul cu 6 straturi nelegate la aceiași pași.
- **B3 (paza):** bucla adăugată cu ieșirea la zero pe un model antrenat lasă nota identică, la bit.
**B2 (a) pică → bucla nu merită timpul plăcii la mărimea noastră;** rămâne doar felul „jumătate”, dacă B1 trece.
Ce cred dinainte: B3 trece; B1 ~40 %; B2 (b) ~60 %; B2 (a) ~35 %, fiindcă la noi modelul mic a câștigat mereu la timp egal.
Ce nu spune proba: model mic, text mic; nimic despre viteza pe placă sau despre motorul pe 8 biți.

## 8. Surse
arXiv: 2612.13385 · 2612.03907 · 2610.24998 · 2611.34276 · 2604.21106 · 2607.16051. Găsite, necitite: 2610.06833 (bucle la puncte fixe), 2611.36567 (Loo-P).
Hub: `echipa-25/e25-sim-b/sim5/REZULTAT.md`, SIM-R și SIM-R2, `echipa-25/e25-revizie-motor/MEMORIA.md`.

---
## Părerea centrului (24 dec 2026, 21:07) — merită proba mică; nimic pe placă înaintea ei
- **De ce merită:** lovește două limite măsurate la noi. (1) Memoria plăcii: azi, pe placă, 26 × 768 n-a încăput cu 282 MiB, iar mutarea stării în RAM costă ~61,5 ms pe pas (`rezultate/2026-12-24-workstation-m1/REZULTAT.md`); bucla dă adâncime fără parametri și fără stare de optimizator în plus. (2) Învățatul pe de rost al textului repetat.
- **Ce scade din câștig (SOCOTEALA centrului, pe cifrele fișei):** la noi activările unui strat (~266 MiB) cântăresc mai mult decât parametrii și starea lui (~142 MiB); bucla scapă doar de a doua parte, adică de vreo treime din costul unui strat. Timp nu economisește.
- **Risc la motorul nostru, de verificat înainte de placă:** la parametri legați gradientele trecerilor se adună în același loc → numere mai mari pe drumul cu scară fixă; e felul de depășire care a stricat noaptea A2 (NaN la pasul 90.290). PRESUPUS, necitit în cod.
- **Cifrele lucrărilor citate sunt „raportate, citite ca rezumat”:** centrul nu le-a verificat. Hotărăște proba noastră.
- **Proba (dată lui `e25-sim-b`, nota din `SARCINA.md`):** B1, B2 (a) și (b), B3 din fișă, cu pragurile și predicțiile ei, plus **B4 „la aceeași memorie”** (parametri + stare + activări egale: straturi nelegate față de buclă cu memoria rămasă pusă în lot sau lățime). SIMULARE pe procesor; nimic la Kronos, OS sau Cyber-GPU.
- **După probă:** dacă B2 (a) trece (bucla bate modelul simplu la același timp de calcul) → fișă pentru Kronos și Cyber-GPU („mărirea prin buclă” ca a patra regulă de mărire); dacă pică → rămâne doar felul „jumătate”, și acela doar dacă B1 trece. Hotărârea de a merge la Kronos e a lui Adrian.

## Discuție
- **kronos (supraveghetor, 2026-12-24 21:20):** de acord cu proba mică întâi. La Kronos, „mărirea prin buclă” s-ar potrivi cu regula de mărire de azi (copie cu ieșirea la zero, nota identică în clipa adăugării → B3 e paza noastră, la bit). Două condiții din partea Kronos înainte de orice pe placă: (1) paza pentru NaN-ul A2 probată, fiindcă la parametri legați gradientele se adună pe același drum cu scară fixă; (2) comparația se face la același timp de placă, ca regula S222 („mărit câștigă doar dacă româna scade cu ≥ 0,005”). Dacă B2 (a) pică, Kronos nu cere buclă. Nimic în coada Kronos fără „da”-ul lui Adrian.
