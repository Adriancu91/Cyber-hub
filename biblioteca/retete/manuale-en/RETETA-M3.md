# Rețeta „ModEL, doar modulele dinainte de 2023” (M3, B6; după Î28) — scrisă 24 dec 2026, de rulat pe TUF după centru

**Sursa:** Modular Electronics Learning (ModEL), Tony R. Kuphaldt, `https://www.ibiblio.org/kuphaldt/socratic/model/`.
**Licența:** CC BY 4.0 pentru toate fișierele proiectului (pagina `…/model/index.html`, citită 24 dec; antetul fiecăruia
din cele 174 de fișiere `.latex` publice o scrie, MĂSURAT). Cere: numele autorului lângă text.
**Hotărârea care o face așa:** Î28 (centrul, 22:07) — copia dinainte de 2023 unde există; altfel doar modulele
neschimbate după 31 dec 2022. **Regulile site-ului:** `ibiblio.org/robots.txt` — `Crawl-delay: 2`, nimic oprit sub `/kuphaldt/`.

## 0. Întâi: există o copie dinainte de 2023? (Laboratorul, 1–2 cereri)
Din cloud n-am putut întreba Internet Archive (429, de două ori azi). De pe TUF: o cerere la
`https://archive.org/wayback/available?url=ibiblio.org/kuphaldt/socratic/model/model.tar&timestamp=20221231`.
Dacă răspunde cu o copie din 2022 sau mai veche: **nu se aduce nimic**, se scrie în manifest data și mărimea ei, și
sesiunea `biblioteca` scrie o rețetă nouă pentru ea (arhiva întreagă are azi 3,6 GB, cele mai multe desene).
Dacă nu: pasul 1.

## 1. Ce se aduce (dacă la pasul 0 nu e copie veche)
Doar cele **15 fișiere** cu „Last update” până la 31 dec 2022, câte unul la 2 secunde, 549.179 o. în total (MĂSURAT
azi). Sumele de mai jos sunt ale fișierelor aduse azi din cloud (MĂSURAT); dacă una diferă, fișierul s-a schimbat de
azi încoace → **nu intră** (s-ar putea să fie revizuit după 2022) și se scrie în manifest.
| fișierul | „Last update” (din antet) | octeți | SHA-256 |
|---|---|---|---|
| `mod_21_relay.latex` | 20 May 2019 | 36601 | `585b638872cec0a832427de29d80b239d1e9aa99d79a314de9d9f8fc86ee4579` |
| `mod_67_relay.latex` | 21 July 2018 | 16540 | `304185f35865b2570ebd4e00281c4b56b87fed761820e1a12bebb5f4e90121af` |
| `mod_79_relay.latex` | 5 November 2018 | 25097 | `9605ab1143c3247eb40bdc7db482c6f2a36b558cc35090922a2de3c83a426b6a` |
| `mod_86_relay.latex` | 25 April 2021 | 15172 | `e8f9407b27123670cd1b0601078ee7898ce302b1793e0acaf7555010a4365d3b` |
| `mod_assembly.latex` | 2 June 2020 | 53401 | `4d55c41ce14706dab26d4fe57617d3e12a93f241c54912f8723b9dfac675c756` |
| `mod_balun.latex` | 14 December 2021 | 14533 | `9585a388f8d82bf5932d2b50a1702586e5a76cbfccd4b821c6da4d8b28b33219` |
| `mod_boolean.latex` | 7 November 2021 | 18689 | `c436842de0c9c9b83c3e92bdae9e1a03572807b51fa2882201490b4e40c63e4e` |
| `mod_cybersecurity.latex` | 29 November 2022 | 160342 | `f41a2ec3019b70d86cc98d71c4da4d5f416055f76631b7e661e1475947f32f41` |
| `mod_linireg.latex` | 9 May 2021 | 48662 | `e84ad8892269f418fd5ad904081a07215464b4d0d09f079036b44bd609863f56` |
| `mod_mutual.latex` | 5 January 2021 | 19405 | `5e7e56d221776ee6ef1a7c528661438d3d36b3fe59c02fc9c28d14091e86795c` |
| `mod_rfmeasure.latex` | 28 October 2020 | 14465 | `c67c6c9ba6f43b468be4eb14413d77cb20caad274be74887e56b4517c6ab1e74` |
| `mod_rfreceive.latex` | 21 November 2020 | 12066 | `8f81975e042a8b54724786887af5f342b3365a779357b1ba7fa9d2d3c56b1ddc` |
| `mod_rftransmit.latex` | 21 November 2020 | 15412 | `e37b232894469aad2b06a66b9715d25c445f04a20e082e66c3e6cfacad1ee14f` |
| `mod_semi.latex` | 9 May 2021 | 74149 | `cfa761a7198f6933d13ca63466239d3afec2ed401d6a4db2d7930b76c917dda1` |
| `mod_symmetrical.latex` | 18 March 2021 | 24645 | `17d589360aadcd3d6c3144ebb49ad1de08f50758952689cd072472f76d3d175d` |

## 2. Cum se curăță
`biblioteca/unelte/latex_text` (R0–R7, R4b), cu toate cele 15 fișiere odată:
`latex_text --iesire <dosar> --sursa ModEL --licenta "CC BY 4.0, Tony R. Kuphaldt" mod_*.latex`.
**Predicția (scrisă acum, din rularea mea pe aceleași fișiere):** 7 module intră, 8 ies ca prea scurte (R3, sub 1.000
de cuvinte), 31.429 de cuvinte; `numaratori.json` → `biblioteca/manifeste/model-vechi.json`, cu sumele.
**Notă (25 dec, 03:50):** pasul 1 n-a mai fost nevoie (pasul 0 a găsit o copie din 2018, `manifeste/model-vechi.json`). Rulat azi din nou
pe aceleași 15 fișiere (sumele bune): cu `latex_text` de acum ies **31.649 de cuvinte** (MĂSURAT); diferența față de 31.429 vine
din schimbările făcute în `latex_text` după scrierea rețetei, înainte de tura de la 03:36 (programul de la 03:05 dă tot
31.649; tura de la 03:36 a schimbat doar „Thevenin” → „Thévenin”), nu din fișiere. Dacă pasul 1 se face vreodată, cifra de așteptat e 31.649.

## 3. Ce intră în hub
Doar manifestul (adresele, licența, data, octeții, SHA-256, numărătorile). Textul rămâne pe TUF. Pe raft intră abia
după citirea întreagă (e mic: ~31 de mii de cuvinte).
