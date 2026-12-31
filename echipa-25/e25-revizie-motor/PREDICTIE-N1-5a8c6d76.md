# Predicția mea pentru NOAPTEA 1 pe pachetul nou (lista `5a8c6d76…d201`, `cc24ac5`) — scrisă înainte

Scrisă de `e25-revizie-motor`, sesiunea 79, 31 dec 2026, 14:32 (ora României), **înainte de pornirea nopții și fără nicio cifră a ei**.
Din cod (OS `cc24ac5`, doar citire), din proba de azi (`ciclu-auto-20261231-1334.txt`, MĂSURAT) și din proba A3 la 16 × 768 (`A3-RAPORT-1910.md`:
pe bucăți mediana 114,7 ms, media 116,3 ms pe pas, MĂSURAT). Cifrele de pași și de timp sunt CALCUL din acestea.
Regula de judecată a nopții nu e a mea (o scriu Kronos / Cyber-GPU / centrul); aici doar ce cred eu că iese.

| # | Ce aștept în raport | Cât de sigur |
|---|---|---|
| N1-1 | `copiaza-pachet`: 43 de fișiere, toate „deja pe disc” (0 copiate), `GATA … PACHET BUN`; sub 1 minut | 85 % |
| N1-2 | `verifica-pachet … --forma 16x768`: `BUN`, în ~4–6 min (azi 268 s, de pe stick), cu același `ATENTIE … 12 x 768` vechi | 90 % |
| N1-3 | `punct-513` (întâi): pasul 117064, `20a67755…1c8c` | 99 % |
| N1-4 | `punct-deoparte`: `GATA: … (pasul 117064) copiat la /disk/antrenare/deoparte/punct-513-pas117064.ck: 1122 MiB …; sha256 20a67755…1c8c la amandoua`, în ~0,5–2 min | 95 % |
| N1-5 | `punct-nou 117064`: `ACORD scris … pasul 117064 …; capatul rularii: DA` | 95 % |
| N1-6 | rândul 1: `forma din reteta pachetului (L2, P6-605): 16 straturi …`, niciun rând `marit`; `acum: faza pe BUCATI (rulare noua …)`; `pornesc de la pasul 1 (…)` + `acordul listei … folosit, mutat in …acord-punct-nou-folosit.txt`; puncte de **1446 MiB** | 90 % |
| N1-7 | pierderea pasului 1 pe datele adevărate: între 9,6 și 10,0 (ln 16384 = 9,70; azi pe loturi sintetice 9,859); apoi scade | 85 % |
| N1-8 | pasul pe bucăți: mediana 113–120 ms (A3: 114,7) | 80 % |
| N1-9 | scrierea unui punct: 58–66 s (12 × 768: ~48 s pentru 1121 MiB; aici 1446 MiB) | 80 % |
| N1-10 | capătul fazei pe bucăți după ~128.000–131.500 de pași (15.000 s de ceas) | 80 % |
| N1-11 | rândul 2: `acum: faza pe SIMBOLURI, din punctul fazei pe bucati` + `trecerea la simboluri (P6-519 pasul 4)`; pasul ~348–352 ms; `liber dupa arena` 1280 MiB ± 2 | 85 % |
| N1-12 | oprirea: `oprita la bugetul retetei dupa pasul N`, N între **192.000 și 196.607** (CALCUL: 193.163 cu mediile, 195.245 cu medianele); nu „toti cei 196607 pasi ceruti au rulat” | 80 % |
| N1-13 | 49–51 de puncte scrise, toate `recitit`, nicio `EROARE la scriere` | 90 % |
| N1-14 | fără pană: lista ține **11 h 20 min – 11 h 45 min** (CALCUL ~11 h 31 min: 625 min de ceas + ~52 min de puncte + ~7 min rândurile de început + ~7 min pornirile celor două rânduri); deci sub `ore-max 12`, rezerva ~15–40 min | 75 % |
| N1-15 | `punct-513` (capăt): pasul N, 16 straturi, `oprit: buget`; `model_513_pas_N.kgr` pe disc; `model-pe-stick` îl copiază (vechile: `DEJA PE STICK`) | 85 % |
| N1-16 | paza: cel mult câteva coborâri ale scării, niciun pas sărit de două ori la rând; toate pierderile și normele numere | 80 % |

Dacă N1-14 iese NU (lista tăiată de `ore-max`): punctul e scris la oprire și lista (c) `f9f48844…bcbd` reia (sigur pe cod, `LISTA-N1-5a8c6d76.md` §3).
