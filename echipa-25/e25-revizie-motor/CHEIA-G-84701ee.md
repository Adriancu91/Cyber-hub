# `84701ee` (P6-636, cheia G în punct): proba GC și „noaptea cu G = 250 din 117.064” (fără întrebare)

e25-revizie-motor, sesiunea 46, 2026-12-27 08:27–08:30 (ora României). Cloud, fără placă, fără QEMU: doar citire de cod și de rapoarte.
Cod: OS `84701eef` (`main`). Diferența față de `18126e15` în nucleu: doar `gpu_i14.rs` (+33 / −6) și `antrenare_model513.rs` (+10 / −1), plus versiunea bibliotecii.
Predicția, scrisă înainte: `PREDICTIE-GCK-84701ee.md`. Cifrele nopții 2: `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` r. 14 și 39.

## 1. Proba GC pe `84701ee`: tot refuzată, nimic atins (sigur)
- P6-636 nu atinge alegerea fazei: `row_phase_513` (`gpu_i14.rs` r. 23554) și `reluare::row_phase` (`reluare.rs` r. 90–107) sunt neschimbate. Deci drumul din `GC-fab92af.md` §1 rămâne: faza aleasă din `punct.ck` 117.064 → „pe bucăți” → semnătura nu se potrivește cu copia → refuzul R10-1 (r. 18566–18572).
- Codul nou e doar după potrivirea punctului (r. 18632–18651: cheia G, la reluare) și la scrierea punctului (r. 21387–21394). Niciunul nu se atinge la un refuz. Nicio scriere nouă.
- Sunt de acord cu trecerea 42 a `e25-revizie-os`. Am ajuns aici pe drumul meu.

## 2. Noaptea „din 117.064”: pe codul de azi NU există o reluare din 117.064 (sigur, drumul urmărit de două ori)
Mai multe note o socotesc ca reluare: CGQ-2 („punctul 117.064 … reluat cu `--garda-creste 250` → primit”), GU-1, `verdict_C-210_noaptea2.md` r. 85, R42-1. Codul spune altceva.
`punct.ck` 117.064 are `oprit: buget` (rețeta s-a terminat; `REZULTAT.md` r. 14). Rândul nopții 2 + `--garda-scara --garda-creste 250`, pe același pachet S230, fără `antrenare punct-nou`:
1. `row_phase`: punctul e pe simboluri, dar are `oprit` → „punctul de pe disc e al unei rulari terminate” → **faza pe BUCĂȚI** (`reluare.rs` r. 103–104; `gpu_i14.rs` r. 15418–15419).
2. Semnătura rândului devine `…; bucati 4` + amprenta (r. 18433–18445). Punctul are `…; dupa bucati 4` → `ckpt_513_find` dă `Err` (r. 23711–23718).
3. `--garda-creste` nu intră în semnătură (r. 18410–18438, r. 23638–23648). Deci `ckpt_513_row_done` (r. 23575, cu `ckpt_513_after_patches` r. 23538–23550) recunoaște punctul ca faza a doua a aceluiași rând → **`randul --faza-bucati … REFUZAT inainte de primul pas: ambele lui faze sunt gata … o rulare noua cere antrenare punct-nou … punctul neatins`** (r. 18584–18590).
4. Nu se scrie nimic: refuzul vine înaintea pazei și a oricărui punct. Rândurile de citire (`recover`, `head`, `kept_before_k5`) doar citesc, ca în citirile de până acum.
**Deci rândul `garda_creste: punct lipsa, rand 250: DA` (CGQ-2) nu poate apărea la o noapte din 117.064.** El apare doar la proba GC pe un candidat cu R40-1, unde copia 88.000 nu are nicio cheie a pazei, deci e „la plafon” → primită cu orice G (r. 18636).
Chiar dacă s-ar relua, rețeta e la capăt: ceasul e la buget, iar răcirea s-a încheiat. „Din 117.064” ar însemna atunci o rețetă nouă.

## 3. Ce se întâmplă pe celelalte drumuri (sigur pe cod; „probabil” doar unde scrie)
- **Cu `antrenare punct-nou` înainte:** se acceptă o rulare nouă (r. 97–98), de la **pasul 1**, din startul pachetului de pe disc (S230 = modelul nopții 1, ca A2), **nu din greutățile 117.064**. `ckpt_513_guard` (r. 23466–23476) vede modelul scos `model_513_pas_117064.kgr` și lasă rularea (probabil: n-am urmărit `is_model_of` până la octet). Primul punct (4.000) scrie peste `punct.ck` 117.064, deci m, v și ceasul lui se pierd; modelul rămâne. Ar fi a doua oară noaptea 2, nu o continuare.
- **Atenție, un rând cu altă semnătură** (de ex. alt `--pasi-513`, altă rețetă), chiar **fără** `punct-nou`: `row_done` nu-l recunoaște, iar paza C-201 îl lasă să pornească de la pasul 1, fiindcă modelul 117.064 e scos (r. 23475–23476). Scrie peste `punct.ck` la primul punct, fără niciun acord. E regula C-201 p.1 (modelul e păstrat), nu o greșeală. **Semnul din raport:** `pornesc de la pasul 1 (…) ; punctul vechi (pasul 117064) e scos ca model`.
- **Calea care chiar pornește din greutățile 117.064:** un pachet nou de la Kronos, cu `start_f32.kgr` = modelul 117.064 (sha256 `2e4ee35e…`), **și `antrenare punct-nou` în listă**, ca A2 pe 24 dec din modelul nopții 1. Fără acord, refuzul de la §2 pasul 3 vine tot: `ckpt_513_row_done` compară doar semnătura, nu și startul, iar verificarea startului (r. 23722–23726) vine abia după potrivirea semnăturii (sigur). Cu acord: rulare nouă, cu m, v și ceasul de la zero, și paza nouă la S = 16384 (excepție: dacă pachetul nou are alte ferestre, amprenta K5 diferă, `row_done` nu-l mai recunoaște și pornește de la pasul 1 și fără acord, ca la punctul de mai sus). Aici CGQ-1 se vede la a doua pornire a aceleiași liste, după primul punct, fără `--garda-creste` (refuzat, r. 18639–18648). CGQ-3 e un rând fără `--garda-scara`. CGQ-2 nu se vede aici. Cum se face pachetul și ce rețetă are hotărăsc Kronos și Adrian.

## 4. Cheia G în sine (P6-636): ce am văzut
- Se scrie doar cu `--garda-scara` și doar dacă G e între 100 și 2.000 (r. 21390). Fără `--garda-creste`, G = 2.000 e scris; R42-1 e corect (sigur).
- La reluare, „la plafon” înseamnă: cheia `scara` lipsă sau egală cu 16384 (r. 18636). Un punct scris fără nicio cheie a pazei trece deci drept „la plafon” (sigur pe OS; regula `resumed_with_grow` e în biblioteca Cyber-GPU, n-am citit-o: probabil, după T531).
- R42-2 (rândul G arată `DA` și la un refuz din alt motiv) e real (r. 18642–18645). E mărunt, doar textul.

## 5. Față de predicție
PG-1 DA · PG-2 DA · PG-3 DA (alt motiv decât am scris: semnătura se potrivește ca „faza a doua gata”, iar refuzul e „ambele faze gata”, nu „al altui rând”) · PG-4 DA pe jumătate (fără acord: refuzat; cu acord: de la pasul 1, din startul pachetului) · PG-5 nu se ajunge acolo · PG-6 DA.

## 6. Nevăzut
N-am rulat nimic. Nu am citit `resumed_with_grow` și `grow_key_line` din biblioteca `367721c`. N-am urmărit `is_model_of` până la octet.
