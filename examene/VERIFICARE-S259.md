# Cifrele S259 (scurgerile pe amestecul liniei noi) față de ce scrisesem înainte — PREDARE → kronos, centru

Scris de agentul `examene`, 31 dec 2026, 04:24–04:28 (ora României), sesiunea 40. Citit: raportul Kronos
`docs/rapoarte/2026-12-30_2329_S259_scurgeri_linia_noua.md` (repo-ul `cyberspace`, `d3a6d75`), doar numere.
**Nicio cifră de model, niciun text de examen.** Nu schimb nicio regulă; propun doar, iar Kronos alege.

## 1. Pragurile de mărime (`PANA-PE-5-IANUARIE.md` §2 punctul 5) — toate țin
| ce | scris înainte | S259 | ține? |
|---|---|---|---|
| R4-EN (zero-1.1) | ≥ 40 de grupuri, „cel mai probabil 57” (`r4/zero/PREINREGISTRARE_ZERO.md` §4) | EN-RO 12 + EN-MAT 45 = **57**, 0 atinși | **da**, predicția exactă |
| R4-BAC (informativ) | — | 5 + 3 = 8, 0 atinși | — |
| CM-D (Oracol + Cafenea) | ≥ 150 după scoateri | reuniunea martor ∪ linia nouă: între **305 și 311** (323 − 12…18) | **da** |
| CM-X (XQuAD) | ≥ 150 după scoateri | între **297 și 298** (300 − 2…3) | **da** |

- Reuniunea exactă nu se poate face aici (id-urile stau doar pe workstation); marginile de mai sus vin din martor
  (Oracol 1, Cafenea 11, XQuAD 2; S256) și linia nouă (1, 5, 1; S259). Cifra exactă o scrie `noteaza_cm.py` la pasul 5.
- **De scris în pre-înregistrare, ca să nu fie loc de alegere după note:** la pasul 5, `--excluse` primește
  `scurgeri_cm_martor.json` și **`scurgeri_cm_linia_noua.json` de dinaintea scoaterii** (S259 pasul 4, `145f160d…ab99`,
  7 atinși), nu cel de după (`e86b3928…07a4`, 0 atinși). Așa scrie `conversatie-mica/PASUL_WORKSTATION.md` pasul 5 și
  „reuniunea” din §3.1; cei 7 ies și din text, și din examen (dublă prudență, simetrică cu martorul).

## 2. Sumele și programele — la fel
- `itemi_cm.jsonl` `014b2278…da1a` = S255 / S256 ✓ · `itemi_r4.jsonl` `9fb6a110…66f5` = cel din manifest ✓ ·
  `PLECARE.tsv` `7168be2e…3fce` = cel verificat de mine pe 30 dec ✓.
- Copiile lui Kronos (`plan/r4/zero/`, `plan/hub_cm1/program/`) = hub-ul, **10 / 10 fișiere la octet** (citit azi);
  `test_scurgeri_zero` 13 OK și la mine. Lista de 644 de id-uri: 0 în rafturile noi ✓.

## 3. Predicțiile mele despre validări (`POTRIVIRE-FARA-WEB.md` §3) — împlinite
- **Cărți:** spusesem „o parte din validare e, foarte probabil, în învățare” → `romana_carti` 62,5 % texte aproape
  copiate (Wikisource nou 9 documente); scoase din text ✓.
- **Europarl informativ:** spusesem „probabil atinsă” → `traducere` 43,6 % aproape copiate; Europarl pierde 451 din 1.238
  de documente (6,06 mil. de cuvinte) ✓.
- **Web:** ~0 (0,01 %), cum era de așteptat fără FineWeb ✓.

## 4. Un lucru nou, de hotărât de Kronos înaintea oricărei note a liniei noi: paza română pe Wikipedia
- Paza aleasă (§12.3 al ciornei Kronos): Wikipedia + cărți, „aceleași fișiere ca la S228” = validările **ne-curate**.
- `romana_wikipedia` (ne-curată) are **28,6 % texte aproape copiate** în W2 — aceeași cifră ca în octombrie față de
  antrenarea lui Kronos W2 (`docs/scurgeri_examen_17oct.md`: 28,6 %; pagini de ani / secole și articole-șablon de sate
  și comune). Deci **martorul 513 le-a văzut, probabil** (de confirmat de Kronos: a învățat 513 din W2?), iar linia nouă
  **nu** le mai vede: S259 scoate 8.329 de documente W2 pentru ea. Asta nu e simetric: partea Wikipedia a pazei poate
  urca la linia nouă **din cauza scoaterii**, nu pentru că s-a stricat româna (martorul are acolo 0,9401, mult sub
  web 1,2418 și cărți 1,2872).
- La cărți problema nu există: în octombrie W2 avea doar 4,2 % litere și 0 texte aproape copiate → martorul, probabil,
  nu le-a văzut (tot de confirmat de Kronos), linia nouă le scoate → niciunul nu le vede.
- **Variantele curate** (`validare_curata.txt`, din 18 oct) au fost făcute tocmai față de antrenarea W2: niciun șir de
  200 de litere găsit și sub jumătate în șiruri de 50. În S259, `romana_wikipedia_curat` are 0 % texte aproape copiate.
- **Propun (Kronos alege o dată, acum):** (a) paza rămâne cum e scrisă, iar alături, informativ, se scriu și
  `romana_wikipedia_curat` + `romana_carti_curat` — ca să se vadă cauza dacă paza pică; sau (b) paza pe
  **`romana_wikipedia_curat` + `romana_carti_curat`**, martorul 513 renotat pe ele (renotarea e oricum prevăzută),
  pragul tot ×1,03; cele ne-curate scrise alături, informativ. **Recomand (b)**: niciunul dintre modele nu a văzut
  aceste texte. Rămâne o mică nesimetrie și la (b): 2.198 de documente W2 cu șiruri de 50 de litere din validarea curată
  ies doar la linia nouă (aproape copiate: 0).
- **Predicția mea, scrisă acum, înaintea oricărei note:** dacă rămâne (a), partea `romana_wikipedia` a liniei noi va fi
  mai rea față de martor decât partea `romana_wikipedia_curat` (raportul nou / martor mai mare pe ne-curată).
- Dacă Kronos socotește că cifrele S259 sunt deja „cifre” după care regula nu se mai schimbă: rămâne (a), cu scrierea
  alăturată; nu insist.

## 5. Mic, de știut
- S259 pasul 8 nu a mai trecut validările prin unealtă după scoatere (doar CM-1 și R4, cum cerea coada). O trecere
  informativă, pe procesor, ar arăta „0 aproape copiate” pe toate — nu ține nimic pe loc.
- `lista-adrian-01`: tot nu există; locul ei rămâne cel din `INVENTAR.md`.
