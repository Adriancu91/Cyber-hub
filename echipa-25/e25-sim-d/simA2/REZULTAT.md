# SIM-A2 — Adam-mini la 8 × 256, de două ori mai lung, cu rețeta lui Kronos — REZULTAT (SIMULARE pe procesor)

**Pe scurt (2026-12-25 03:20): la prag NU TRECE.** La 8 × 256, 4.000 de pași, cu bucățile rețetei lui Kronos, Adam-mini ajunge
pe textul nevăzut la **4,6724** nats pe simbol, AdamW la **4,6542** (3 semințe): Adam-mini e cu **+0,018 mai sus**, iar marja era
**0,005** (2 × zgomotul AdamW, 0,0025, e sub podea). Toate trei perechile de semințe sunt în aceeași parte (+0,025 / +0,016 /
+0,014), deci nu e zgomot. **La vârful ratei (6e-4) amândouă sunt stabile:** niciun NaN, nicio notă care urcă, niciun salt mare.
Starea optimizatorului scade la fel ca la SIM-A: v-urile de la 10.545.664 la 58.048 (−50 % din stare).

Totul e SIMULARE pe un procesor cu 2 fire, pe mașina comună (PyTorch), nu pe placă și nu pe oracol. Model mic (10,5 mil. de
greutăți, 40 % în tabelul de simboluri), 8,2 mil. de simboluri: nu promite nimic pentru Kronos (12 × 768).
Predicția (scrisă înaintea cifrelor): `PREDICTIE.md`. Tabelul: `python3 analizaA2.py` (ieșirea: `analizaA2-rezultat.txt`);
cifrele: `rezultate/<braț>8-s<sămânța>.json`, paza: `rezultate/adamw4-s1.json`. Codul: `antreneazaA2.py`, `../simA/adam_mini.py`
(neschimbat). Verificări: `verifica_reteta.txt`, `verifica_reluare.txt`.

**Pragul (din fișă, neschimbat):** pierderea pe textul ținut deoparte la Adam-mini ≤ AdamW + max(0,005; 2 × zgomotul dintre semințe).

## Paza liniei de bază — TRECE (la limită)
AdamW 4 × 256 față de 8 × 256, aceeași rețetă, același buget, sămânța 1: 8 × 256 pornește mai încet (+0,09 la pasul 1.000),
**ajunge 4 × 256 pe la pasul 3.000** și termină **4,6517 față de 4,6656** (−0,014). Paza cere doar „ajunge și întrece până la capăt”:
trece. Dar câștigul mărimii e mic (am prezis −0,08…−0,20): la 2.048 de simboluri pe pas și 8,2 mil. în total, modelul e departe de
plin, iar jumătate din greutăți sunt în tabel. Pierderea scade lin la toate rulările.

## Tabelul (nats pe simbol pe 997 de ferestre nevăzute, pasul 4.000)
| braț | s1 | s2 | s3 | media | v-uri |
|---|---|---|---|---|---|
| AdamW | 4,65173 | 4,65669 | 4,65408 | **4,65417** (abaterea 0,00248) | 10.545.664 |
| Adam-mini | 4,67671 | 4,67291 | 4,66758 | **4,67240** | 58.048 |
| Adam-mini − AdamW | +0,0250 | +0,0162 | +0,0135 | **+0,0182** | marja 0,0050 → **NU TRECE** |

Biți pe octet (informativ): AdamW 1,7246 / 1,7265 / 1,7255; Adam-mini 1,7339 / 1,7325 / 1,7305.

## Curba (media semințelor)
| pasul | 250 | 1.000 | 2.000 | 3.000 (capătul palierului) | 3.500 | 4.000 |
|---|---|---|---|---|---|---|
| AdamW | 6,922 | 5,815 | 5,253 | 4,952 | 4,770 | 4,654 |
| Adam-mini | 6,977 | 5,843 | 5,285 | 4,981 | 4,795 | 4,672 |
| diferența | +0,055 | +0,028 | +0,032 | +0,030 | +0,025 | +0,018 |

Ca la SIM-A, Adam-mini e în urmă pe palier și recuperează în răcire, dar aici **nu recuperează tot**: răcirea strânge
diferența de la +0,030 la +0,018. La SIM-A (4 × 256, 2.000 de pași) diferența de pe palier era ~+0,02…+0,04 și ajungea −0,005.

## „E stabil la vârf sau cere altă rată?”
- **Stabil la 6e-4**, la ambele: pe palier niciun NaN, nota scade la fiecare fereastră (cel mai mic pas în jos: −0,041), saltul
  cel mai mare al pierderii pe lot peste media ei mișcătoare 0,48–0,58 nats (zgomotul unui lot mic), sub pragul de 1 scris înainte.
- **Tăierea lucrează aproape tot timpul:** norma medie urcă de la ~0,97 (pasul 500) la ~1,17 (AdamW) / ~1,20 (Adam-mini) și pe
  palier sunt tăiați **77–83 % din pași** (după pasul 2.000, aproape toți). Cu loturi de 2.048 de simboluri, zgomotul gradientului
  ține norma peste 1. La Kronos (24 de ferestre × 512 pe pas) normele nopții 23 dec au fost 0,35–0,44, deci acolo tăierea e rară:
  **aici rețeta nu e în același regim** — o deosebire importantă față de Kronos.
- **„Cere altă rată?” — brațele informative (sămânța 1, nu intră în verdict; `rezultate/informativ/tabel.txt`):**

  | varianta (8 × 256, 4.000 de pași) | AdamW | Adam-mini | Adam-mini − AdamW |
  |---|---|---|---|
  | rețeta (6e-4, β2 0,999) | 4,6517 | 4,6767 | +0,025 |
  | vârf dublu 1,2e-3 | **4,5820** | 4,6186 | +0,037 |
  | β2 = 0,95 (ca la SIM-A) | 4,9741 | 4,9752 | **+0,001** |

  La vârf dublu amândouă rămân stabile (niciun NaN, nota scade lin) și **amândouă câștigă mult** (AdamW −0,070): la acest model mic
  și cu loturi mici, 6e-4 e sub rata cea mai bună, deci rata potrivită de aici nu se mută la Kronos. Distanța lui Adam-mini nu se
  închide, ci crește (+0,037). Cu β2 = 0,95 distanța **dispare** (+0,001, sub zgomotul de 0,0025), dar ambele învață mult mai prost
  (+0,32): bănuiala de mai jos se întărește — **pierderea lui Adam-mini vine împreună cu β2 = 0,999** (v-ul pe bloc, lent) —, dar
  la o singură sămânță e doar un semn, nu o dovadă.

## Față de predicție
- AdamW 4,85–5,15 → **4,654**: mai bun decât am crezut (**nu**). Zgomotul 0,004–0,02 → 0,0025 (**nu**, mai mic).
- Paza: 8 × 256 sub 4 × 256 **da**, dar încrucișarea la ~3.000 (am zis 1.000–2.000) și câștigul −0,014 (am zis −0,08…−0,20): **nu**.
- Adam-mini − AdamW în [−0,02; +0,04] → +0,018 **da**; „în urmă pe palier, recuperat în răcire”: doar pe jumătate.
- Stabilitatea: niciun NaN **da**; „sub 10 % tăiați pe palier” **nu** (77–83 %). **Verdictul prezis TRECE (~60 %): nu.**

## Abateri și ce n-a mers
- **Ceasul pe pași, nu pe secunde** (hotărât în predicție, înaintea cifrelor): pe un procesor împărțit, secundele ar fi dat bugete
  diferite. Rulările au avut 3.277–3.885 s de antrenare fiecare (procesorul n-a fost mereu liber; nu contează pentru pași).
- **SIM-A2 schimbă față de SIM-A mai mult decât mărimea și lungimea:** am luat din rețeta lui Kronos și **β2 = 0,999** (SIM-A: 0,95),
  **scăderea pe toate greutățile** (SIM-A: fără poziții, abateri, LayerNorm), vârful **6e-4** (SIM-A: 1e-3), adunarea pe 4 micro-loturi
  și răcirea până la 0. Deci „trece la SIM-A, nu trece la SIM-A2” **nu se poate pune doar pe mărime**. Bănuiala mea (nemăsurată):
  β2 = 0,999 face v-ul pe bloc lent, iar Adam-mini împarte același v la tot rândul. Diagnosticul: brațul informativ cu β2 = 0,95
  (`lantA2c.sh`, adăugat **după** verdict, nu intră în el): distanța dispare acolo (tabelul de mai sus).
- Fereastra de notare 1–250 cuprinde și încălzirea (200 de pași): am scos-o din socoteala palierului (`analizaA2.py`), după prima citire.
- **Informativul:** centrul a cerut oprirea lui la 2026-12-25 13:02 (nota din `../SARCINA.md`); rulările se terminaseră deja (ultima, Adam-mini β2 0,95, la ~13:05, înainte să citesc nota). Cifrele lor rămân doar ca semn, nu schimbă verdictul.

## Ce nu spune proba
- Nimic despre placă, despre 12 × 768 sau despre lotul lui Kronos: aici tăierea e activă aproape mereu, la Kronos rar.
- Nimic despre viteză (pe procesor n-ar spune nimic) și nimic despre biți ficși pe placă.
- Nu spune că Adam-mini „nu merge”: spune că **cu rețeta lui Kronos, la 8 × 256 și la acest buget, pierde 0,018** — puțin, dar
  peste marja fișei. La un model mic cu 40 % din greutăți în tabel, partea „un v pe simbol” cântărește mult.

## Cum se reface
Din `echipa-25/e25-sim-d/simA2/`: `python3 aduceA2.py /home/claude/simA2-date` (fișierul public, SHA-256 din `MANIFEST.json`, ~2 min),
apoi `bash lantA2.sh` (7 rulări × ~60 min, pe rând, în bucăți de 18 min) și `python3 analizaA2.py`.
