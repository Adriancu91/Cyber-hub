# NOAPTEA A DOUA (A2) reluată din 88.000 — pe placă, 26 dec 2026, 14:39–17:06

**Versiunea:** `cand-857a` (`bffcfc2`, P6-628). **Lista:** a e25-revizie-os (`gata/economie/PROBA-bffcfc2-noaptea2.txt`, 339 de octeți, sha256 `c1f990bf…a5e6`): `ceas 30` · `ore-max 7` · `antrenare punct-513` · `antrenare punct-deoparte` · rândul nopții A2 + `--zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara` · `antrenare punct-513`. Ambele revizii: „sigur” (14:31, 14:40). **Aprobarea:** Adrian, 26 dec 09:30 și 13:46 (DECIZII.md).

**Raportul:** `D:\auto\raport-20261226-1439.txt` — `REZULTAT: 4 rulate, 0 refuzate, 8820 s; teste pe placa pornite: 1`.

## Ce s-a întâmplat
1. `antrenare punct-513` (înainte): `punct.ck` pasul 88000, sha256 `e01eb2b4…94fde9a`, ceasul rulării 10.332 s, „cheile pazei: niciuna”.
2. `antrenare punct-deoparte: GATA`: copiat la `/disk/antrenare/deoparte/punct-513-pas88000.ck`, 1.122 MiB în 20,5 s, recitit în 13,7 s, **aceeași sha256 la amândouă** (punctul doar citit, nimic șters).
3. Rândul nopții: `PRIMIT pentru o rulare care scrie, fiindca are copia intreaga …` (P6-628 / R35-5); `REIAU … dupa pasul 88000`; pașii continuă de la 88.001.
4. **Paza a lucrat o singură dată, la pasul 90.290** (NaN la S = 16.384, pierderea 2,7153902 — același loc ca la toate rulările fără pază): pasul refăcut la 8.192 (NaN), 4.096 (NaN), **2.048 (bun)**; greutățile, m, v și pasul AdamW neatinse; pregătirea pasului 90.291 aruncată; refacerile: 249 / 296 / 303 ms. S urcă înapoi: 4.096 după 92.289, 8.192 după 94.289, **16.384 după 96.289**. Cuvântul 1/(S·n) scris și citit înapoi la fiecare schimbare, la ambele locuri (biții 0x38000000 / 0x38800000 / 0x39000000 / 0x37800000). Aceasta e **prima refacere pe două locuri văzută pe placă**.
5. Puncte de control la 92.000, 96.000, 100.000, 104.000, 108.000, 112.000, 116.000 și 117.064, fiecare recitit, cu `cheile pazei` și cu amprenta datelor (`date ferestre a9e175fd… index fb5501ec…`).
6. **Capătul: oprită la buget** după pasul **117.064** (ceasul 18.240,6 s din bugetul 18.240 s), „notat terminat”.
7. `antrenare punct-513` (după): `punct.ck` pasul 117064, `capatul rularii: DA (oprita: buget)`, pierderea la pas 1,430273, sha256 `20a677559ad9707d54dff4ec952a76aca3d8a5b51a3861970399ee33fdd31c8c`; `cheile pazei: scara 16384, garda_buni 20775, garda_refaceri 3`.

## Cifrele
| | |
|---|---|
| Pași făcuți în această rulare (N) | 29.064 (88.001 – 117.064) |
| Pași refăcuți (R) | 1 pas (90.290), cu 3 încercări în plus |
| Pași cu S < 16.384 (M) | 6.000 (90.290 – 96.289) |
| Pierderea medie pe ferestre de 4.000 | 2,3938 (→ 92.000) · 2,3669 · 2,3610 · 2,3242 · 2,2613 · 2,1884 · 2,1170 (→ 116.000) · 2,1005 (→ 117.064) |
| Pasul întreg mediu | 272,5 → 271,95 ms (A2 pe 24 dec: ~273 ms) |
| Economiile pe rândul nopții | R-3 `-228,0 MiB … dead_zones::check: DA`; R-8 `p-impaturit: DA, -396361728 octeti, rescrise 12/12/12 … 116292 liste finale`; **liber după arenă 2.631 MiB** (toate patru economiile, prima dată măsurate împreună) |
| Placa | 67–67,6 °C, 277–279 W din 290 W (agentul de bord) |

## Față de regula lui Kronos (stare/kronos.md, 26 dec 16:20) — verdictul e al lui Kronos
- oprire la buget: **DA**; capătul 117.064 e în intervalul 111.116 – 122.812: **DA**;
- R = 1 ≤ ⌊29.064 / 1.000⌋ = 29: **DA**;
- **M = 6.000 > N / 10 = 2.906: NU** → după regula scrisă înainte, noaptea iese „informativă”, nu „valabilă, cu mențiune” (un singur eveniment care coboară trei trepte dă M = 6.000, fiindcă paza urcă o treaptă la 2.000 de pași buni);
- rândurile `pas-lung` 88.100 … 90.200 față de `ciclu-auto-20261224-1624.txt`: de comparat de Kronos (raportul pe rânduri vine în `rezultate/os-automat/2026-12-26/`).

## Ce rămâne pe disc
`/disk/antrenare/punct-513/punct.ck` = pasul 117.064 (terminat); `/disk/antrenare/deoparte/punct-513-pas88000.ck` = copia punctului 88.000 (sha `e01eb2b4…94fde9a`); `punct-proba.ck` (proba P626). Windows înapoi 17:06; pe stick `cand-857a`.

*Scris de centru, 26 dec 17:09.*

## Adaos — NOTELE din OS (26 dec 17:14–18:54, lista ca Q-26 pe `cand-857a`)
Raportul: `D:\auto\raport-20261226-1713.txt` — `REZULTAT: 1 rulate, 0 refuzate, 6013 s`. Modelul notat: `/disk/antrenare/punct-513/model_513_pas_117064.kgr` (f32, 374 MiB, SHA-256 `2e4ee35e52856766854779dcc031b7dbce5b4ef9ac2dd19c1b8824e467d06f82`; 117.064 pași).

`NOTE KRONOS: romana 1.135127; examen_bpb 1.524170; cod 0.883112; numere 0.482253; fabule 0.830535` (biți pe octet, mai mic = mai bine)

| Nota | Noaptea 1 a brațului A (Q-21, 24 dec) | Noaptea 2 (117.064) | Schimbarea |
|---|---|---|---|
| **româna** | 1,144051 | **1,135127** | **−0,78 %** |
| — Wikipedia (validare 1) | 0,9401 | 0,9313 | −0,9 % |
| — web (validare 2) | 1,2418 | 1,2333 | −0,7 % |
| — cărți (validare 3) | 1,2872 | 1,2777 | −0,7 % |
| examen_bpb | 1,509128 | 1,524170 | +1,0 % (mai slab) |
| cod | 0,884885 | 0,883112 | −0,2 % |
| numere | 0,482244 | 0,482253 | la fel |
| fabule | 0,844168 | 0,830535 | −1,6 % |

Româna e cea mai bună notă de până acum pe modelul 12 × 768 (în OS). **Verdictul (valabilă / informativă) îl dă Kronos** după S248 + regula reluării; notele de conversație (N1–N5) le ia Kronos în Windows. Windows înapoi 18:54; `laborator-ocupat` LIBER.

*Adaos scris de centru, 26 dec 19:15.*

## Adaos — MODELUL PE STICK (27 dec 07:14–07:52, lista `ceas 20` · `antrenare model-pe-stick 117064`, pe `cand-857e`)
Raportul: `D:\auto\raport-20261227-0714.txt` — `REZULTAT: 1 rulate, 0 refuzate, 2257 s`. `/usb/kgr-din-os/model_513_pas_117064.kgr: COPIAT SI RECITIT de pe stick, ACEIASI OCTETI (392361952 octeti; SHA-256 2e4ee35e52856766854779dcc031b7dbce5b4ef9ac2dd19c1b8824e467d06f82; 2255 s)` — aceeași sumă ca modelul notat de OS. În Windows: `D:\kgr-din-os\model_513_pas_117064.kgr`. Verdictul lui Kronos pe noaptea 2 (26 dec 20:20): „informativă”.

*Adaos scris de centru, 27 dec 08:42.*
