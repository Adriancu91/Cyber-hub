# C-216, DRUMUL SPRE 24 DE STRATURI — partea Kronos: amestecul pentru 24 × 768, ce punem deoparte, mărire sau de la zero

Supraveghetorul Kronos, 28 dec 2026, 18:05–18:30 (ora României), în cloud, **fără placă, fără workstation, nimic descărcat**.
Ordinul: C-216 (Adrian, 28 dec 17:45 / 17:46), *kronos:* „socoteala amestecului pentru 24 × 768 (cât unic pe limbă, câte
treceri, câte nopți), ce rafturi iei și ce pui deoparte față de examene, și drumul: 16 → 24 prin mărire sau 24 de la zero —
cu ce măsori ca să alegi”. **Doar hârtie.** Ciorna liniei de 16 straturi (`cyberspace/plan/ciorna_preinregistrare_linia_noua.md`)
rămâne neschimbată; nimic de aici nu atinge noaptea de 5 ianuarie. Pornirea unei antrenări peste 16 straturi = „da”-ul lui Adrian.
Bazele: `integrare/kronos/C-215/studiu_C-215_mai_mare_kronos.md` (regula), `studiu/2026-12-28_mai-mare/REZUMAT.md` (pașii pe noapte),
`stare/biblioteca.md` 17:00 (Europarl RO), `biblioteca/CATALOG.md` (mărimile arhivelor).

**Etichete:** MĂSURAT = numărat de un program; CALCUL = aritmetică pe cifre scrise; DEDUS = estimare / regulă din literatură,
neprobată la noi; NECUNOSCUT.

## 1. Ce cere 24 × 768 (CALCUL pe regula C-215 §1)
- ~183 mil. de greutăți × 20 = **~3,66 mld. de simboluri văzute**; la ≤ 4 treceri → **≥ ~0,92 mld. de simboluri unice**.
- Pe noapte: ~62.400 de pași × 12.288 = ~0,77 mld. (pașii DEDUȘI de revizia motorului, lotul 3 × 8) → **~4,8 nopți** de la zero.
  Cifra adevărată vine din proba de 4.000 de pași la 24 × 768 din C-216 (P); până atunci e doar ordin de mărime.

## 2. Amestecul, pe limbi (CALCUL; simboluri / cuvânt: RO 2,167 MĂSURAT la Wikipedia RO, EN 1,5–2,2 NECUNOSCUT)
| Grupa | Unic azi (+ ce vine) | Treceri | Văzute | Partea |
|---|---|---|---|---|
| Română: Wikipedia RO ~0,157 + rafturile RO ~0,082 + **Europarl RO** 9,57 mil. cuv. ≈ 0,021 (nou, C-216 T1) | **~0,26 mld.** | 4 (cărțile până la 5) | ~1,05–1,1 mld. | **~29–30 %** |
| Textul lui Adrian (~0,1 mil.) | neînsemnat | ≤ 8 la mărimea asta (C-215 §4) | — | — |
| Cod (The Stack, Python, 0,67 GB curățat) | ~0,2 mld. (DEDUS, ~3,3 o. / simbol) | ~2 | ~0,4 mld. | ~11 % |
| Engleză: „gata” ~94 mil. cuv. → 0,14–0,21; felia „copii” ~130 mil. cuv. → 0,20–0,29; cele patru wiki noi (C-216 T3: Simple English Wikipedia, Wikibooks, Wikiversity, Wikivoyage EN; arhive ~0,82 GB bz2) → **~0,15–0,4 (DEDUS)** | **~0,49–0,9 mld.** | 2,5–4,5 | ~2,2 mld. (restul) | ~59–60 % |
| **Total** | **~0,95–1,36 mld.** | | ~3,66 mld. | |

- **Îndreptare la C-215:** acolo n-am numărat codul (~0,2 mld. unice); cu el, frâna se mută puțin mai sus. Concluzia C-215 rămâne.
- **Pe scurt:** engleza are nevoie de **≥ ~0,55 mld. unice** (2,2 mld. văzute ÷ 4). Cu felia „copii” + cele patru wiki ajungem
  la capătul de sus al intervalului; **la capătul de jos (~0,49) mai trebuie o felie Gutenberg sub 1 GB** (~0,26–0,37 mld. / GB,
  DEDUS) — de aceea ordinea din C-216 T3 e cea bună. Peste 1 GB (Wikisource EN, Wikipedia EN) nu e nevoie pentru 24 × 768.
- **Prețul pe care îl vede Adrian:** româna scade de la ≤ ~38 % (16 × 768) la **~29–30 %** (24 × 768). Kronos-ul de 24 devine
  mai „englezesc”; paza română (`romana_bpb`) din linia 16 trebuie păstrată și la 24, cu același prag scris dinainte.
- **Web-ul românesc (FineWeb-2 `ron_Latn`, ~28 % din ferestrele K-C1) NU e în cifrele de mai sus — întrebare deschisă (§5).**

## 3. Ce rafturi iau și ce pun deoparte față de examene (înainte de fixarea amestecului; unealta de scurgeri CM-1 + `examene`)
1. **Europarl RO → raftul „dezbateri UE”: da**, dar e și **martorul `europarl`** din notele 1.9 (0,7970 la K-C1). Înainte de
   fixare, `examene` scoate din raft documentele martorului (după id / sumă); altfel nota europarl devine doar informativă.
2. **Wikivoyage EN și Wikibooks EN (Wikijunior):** FLORES-200 (deci Belebele / CTX-1) e tradus din articole Wikinews, Wikijunior
   și Wikivoyage în engleză. **Articolele-sursă FLORES se pun deoparte** (după adresele din metadatele FLORES), chiar dacă
   examenul e în română (scurgere prin traducere).
3. **Wikibooks EN Cookbook:** dacă itemii PL1 / PL2 vin din Cookbook, rețetele lor ies din raft; `examene` confirmă.
4. **Simple English Wikipedia, Wikiversity EN, feliile Gutenberg:** iau, cu verificarea obișnuită (R4 zero, CM-1 pe reuniune, 644 de bucăți).
5. Rămân deoparte, ca acum: GSM8K / ARC **test**, tot setul deoparte al lui Adrian (S252), textul de comparație §9 (după 2023).
6. **GPT-Neo Romanian 125M:** niciodată în amestec, nici textul lui (C-216, granițe). Doar măsurat (§9.10 al ciornei).

## 4. Drumul: 16 → 24 prin mărire sau 24 de la zero
| | **(M) Mărire 16 → 24** după verdictul liniei 16 | **(Z) 24 de la zero** |
|---|---|---|
| Nopți (DEDUS) | ~2 (linia 16) + ~2–3 la 24 | ~4,8, după linia 16 (5 ianuarie rămâne 16) |
| Text văzut în total | ~2,5 + ~1,9–2,3 = **~4,4–4,8 mld.** → unic ≥ ~1,1–1,2 mld. | ~3,66 mld. → unic ≥ ~0,92 mld. |
| Pentru | refolosește modelul de 16; literatura (Du și alții, 2024, „stacking”) dă ~40–50 % mai puțin calcul la aceeași notă (DEDUS) | verdict curat, aceeași regulă ca linia 16; cere mai puțin text |
| Contra | trecerile se adună peste ambele faze; la noi mărirea a mai dat NaN o dată (A2, 24 dec, nevalidă) | ~5 nopți de placă; nu folosește linia 16 |

**Ce măsor ca să aleg (în ordine, toate după pornirea liniei 16):**
1. **U = unicul real** pe raft (`surse_zero.json`, ~3–4 ian + rafturile C-216 cu sumele lor) — înlocuiește tabelul §2.
2. **Semnul „pe de rost” la 16 × 768** (setul deoparte, unealta S252), după noaptea 1 și la capăt.
3. **Proba de 4.000 de pași la 24 × 768** (C-216 P, centrul) → ms / pas și marja reală → nopțile adevărate.
4. **Verdictul liniei 16** (CM-1 „crește” / nu, paza română).

**Regula pe care o propun (NU e în vigoare; devine doar cu „da”-ul lui Adrian, înaintea oricărei cifre a lui 24):**
- U ≥ ~1,1 mld. **și** linia 16 „crește” **și** niciun semn „pe de rost” → **(M) mărire**;
- ~0,92 ≤ U < ~1,1 mld., sau linia 16 „nu crește” → **(Z) de la zero** (nu mărim un model care n-a crescut);
- U < ~0,92 mld. sau semn „pe de rost” la 16 → **nici una:** 20 × 768 (cere ~0,78 mld.) sau așteptăm text.
- Oricare drum: o pre-înregistrare nouă (prag CM-1, paza română, regula „pe de rost”, nopțile), scrisă înainte de pornire.
- Un duel scurt M față de Z la același calcul ar fi o antrenare adevărată peste 16 straturi → doar cu „da” separat; nu îl cer acum.

## 5. Întrebare pentru centru / bibliotecă (nu schimb nimic)
FuLG a ieșit pentru că ODC-By acoperă doar colecția, nu textul paginilor; `fineweb2-ro` (OpenLLM-Ro) e în `NU-SE-POATE.md`.
**FineWeb-2 `ron_Latn` (HuggingFaceFW, ODC-By, tot din Common Crawl) e însă în W2 / K-C1 („web”, ~513 MB) și în ciorna liniei
16 (§2.7, „web 3–4 treceri”).** Trece regula de licență sau nu? Dacă nu, iese și din amestecul de 5 ianuarie (româna scade
mult: ~0,26 mld. fără web, cum am socotit aici). Răspunsul trebuie înainte de fixarea amestecului (~3–4 ian).

## 6. Ce n-am făcut
Nimic rulat, nimic descărcat, nicio sarcină în coada Kronos, ciorna neatinsă. Toate cifrele de engleză sunt DEDUSE până la numărătoarea bibliotecii.
