# S147 — C-171 „scara bugetelor”, treapta T40, blocul A (laboratorul Kronos, Windows + PyTorch)

Rulări întregi de 40 de minute, lot 12, sămânța 1163, nota = felia judecătorului (`romana_bpb`), toate valide (≤ 6 001 MB, ≤ 64 °C). Raport Kronos: cyberspace `3cd173e`.

| Rulare | Setări | română la 40 min | față de baza-40 | Ghicitul centrului (10:50) |
|---|---|---|---|---|
| (1) a2-6 | adunare 2, rata 6e-4 (de 4 ori mai mulți pași) | **1,5714** | **−0,068** | cea mai bună 1,545 (1,50–1,60) |
| (2) a4-6 | adunare 4, rata 6e-4 | 1,5918 | −0,048 | — |
| (3) baza-40 | adunare 8, rata 6e-4 | 1,6393 | — | **1,64** (1,60–1,69) ✓ |

- **Ținta 1,5343 nu e atinsă la 40 de minute** (ghicit ~40 % că da). **Pașii mai mulți ajută clar**: cu cât adunarea e mai mică, cu atât nota e mai bună (a8 → a4 → a2: 1,639 → 1,592 → 1,571).
- **Estimarea centrului pentru R (nu e măsurătoare):** între baza-40 (1,6393) și baza-60 (1,5343), a2-6 la 40 de minute (1,5714) corespunde bazei la ~53 de minute → **R ≈ 1,3** dacă a2-6 atinge 1,5343 în ~46–50 de minute. Se dovedește doar cu T50.
- **Tabelul C-171 §2:** niciuna nu atinge ținta, dar cea mai bună bate baza-40 cu ≥ 0,03 (−0,068) → **după blocul B: T50 cu cea mai bună rețetă (poarta R = 1,2) + R2 la 40 (`--beta2 0.95` și separat `--scadere 0.05`)**. Blocul B (a2-3, a1-3, scurt-40) rămâne: a1-3 testează dacă și mai mulți pași ajută.

## Blocul B (18:58–~22:00)
| Rulare | Setări | română la 40 min | față de baza-40 |
|---|---|---|---|
| (4) a2-3 | adunare 2, rata 3e-4 | 1,5932 | −0,046 |
| (5) a1-3 | adunare 1, rata 3e-4 (de 8 ori mai mulți pași) | 1,5730 | −0,066 |
| (6) scurt-40 | bucăți scurte în primele 40 % (adunare 8) | **1,5649** | **−0,074** (cea mai bună din T40) |
- Rata 3e-4 cu adunarea 2 e mai slabă decât 6e-4 (1,5932 vs 1,5714) → la pași mai mulți rata nu trebuie scăzută. a1-3 ≈ a2-6.

## Verdict T40 (C-171 §2)
- Toate 5 rețetele bat baza-40; niciuna nu atinge 1,5343 la 40 de minute.
- **Două pârghii diferite ajută, fiecare cu ≥ 0,03:** bucățile scurte la început (scurt-40, −0,074) și adunarea mică (a2-6, −0,068). → **Următoarea rulare: amândouă împreună la 40 de minute** (bucăți scurte în primele 40 % + adunarea 2, rata 6e-4) — cere o setare nouă în unealtă (fișier nou, cu test), apoi T50 cu câștigătoarea.
- Ghicitul centrului: cea mai bună 1,545 → ieșit 1,5649 (prea optimist cu 0,02); baza-40 1,64 → 1,6393 (exact). Estimare R (din interpolare baza-40 / baza-60): scurt-40 ≈ baza la ~55 min → R ≈ 1,35 (estimare, nu măsurătoare).

## S148 — T50 cu scurt-40 (1 dec 23:23 – 2 dec 00:38)
- **română la 50 de minute: 1,5198 ≤ 1,5343** (ținta atinsă; chiar sub nota bazei la 60 de minute), `examen_bpb` **0,5201 ≤ 0,5444**; validă, SHA 21 / 21, 1673 teste.
- **Candidat R ≥ 1,2**: rețeta cu bucăți scurte la început atinge nota bazei în cel mult 50 de minute în loc de 60. După C-171 se dovedește cu **T-conf**: aceeași rulare, sămânța 1164, cu examene. Abia după T-conf intră în `evaluare-investitor`.
- Faptul că la 50 de minute e deja cu 0,0145 sub țintă sugerează că ținta se atinge mai devreme (estimare: ~44–47 min → R ≈ 1,3) — de măsurat cu T40 combinata / T45.

## S149 (1) comb-40 — bucăți scurte + adunare 2, 40 de minute (2 dec 01:12–02:00)
- **română 1,5379** — la 0,0036 de țintă (1,5343) în doar 40 de minute; față de scurt-40 (1,5649) −0,027, sub pragul de 0,03 → după pre-înregistrare „la fel”. Validă.
- Lectura centrului: combinarea ajută (cea mai bună notă la 40 min de până acum: 1,6393 → 1,5379), dar nu e încă dovedit peste prag. La 40 de minute aproape atinge nota bazei la 60 → **R ar putea fi ≈ 1,45** (estimare).
- (2) T-conf scurt-40 la 50 min, sămânța 1164 + examene, pornită 01:59.

## S149 (2) T-conf — scurt-40 la 50 min, sămânța 1164, cu examene (2 dec 01:59–03:09)
- **română 1,5217 ≤ 1,5343, `examen_bpb` 0,5188 ≤ 0,5444** (sămânța 1163: 1,5198 / 0,5201). SHA 21 / 21, 1673 teste.
- **R ≥ 1,2 DOVEDIT** (două semințe, cu examene): rețeta „bucăți scurte la început” aduce Kronos la nota rețetei de bază de la 60 de minute în cel mult 50 de minute, cu examenul neschimbat și chiar mai bun.
- Pe direcția C-170: P = V × R × D ≈ 0,73 × 1,2 × 1 ≈ **0,88** față de Windows (estimare de produs, nu o măsurătoare). Următorul pas al rețetei: R2 la 40 (S150), apoi T45 / T40 pentru combinata (care la 40 min a fost la 0,0036 de țintă).
