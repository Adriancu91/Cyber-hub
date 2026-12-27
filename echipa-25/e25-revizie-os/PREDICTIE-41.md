# PREDICTIE-41 — trecerea 43 (2026-12-27 11:20), scrisă după ce am văzut lista commit-urilor și diff-urile, înainte de model

Întrebarea: OS `main` `84701eef..ecb937d6` (P6-637 = R40-1, P6-638 = R41-1, P6-640 = R42-2) și cererea nouă `a9819f2` (proba scurtă `--garda-creste 250`).
Cinstit: unealta `proba` pe `a9819f2` am rulat-o înaintea acestui fișier (o dată, ca să văd dacă pornește), deci punctul 5 nu se numără.
1. P6-637 e reparația mea R40-1 literă cu literă (aceleași 6 rânduri, același loc). Cred: DA (90 %).
2. P6-638 e reparația mea R41-1 literă cu literă. Cred: DA (90 %).
3. P6-640 (R42-2) arată rândul cheii G doar când cheia G e motivul refuzului, în toate combinațiile (cheie lipsă / bună / alt G / stricată, la plafon / sub plafon, alt motiv de refuz da / nu). Cred: DA (85 %).
4. Nici P6-637, nici P6-638, nici P6-640 nu adaugă vreo scriere în `/disk/antrenare/`. Cred: DA (95 %).
5. (nu se numără) Unealta `proba` pe `a9819f2`: lista aceeași, 304 B, `4325c7b4…`, GATA.
6. Pentru proba scurtă, `ecb937d6` (`main`) e la fel de bun ca `a9819f2`: deosebirile sunt doar testul QEMU (P6-638) și textul refuzului (P6-640). Cred: DA (90 %).

## După (11:16)
1. DA: diff-ul din `a9819f24` în `gpu_i14.rs` e identic cu `reparatii-5/R40-1/reparatie.diff` (doar numerele de rând mutate cu 21).
2. DA: diff-ul din `ad38aec3` are chiar aceleași indexuri de fișier (`f9e1f0dc..4ae38a3e`) ca `reparatii-5/R41-1/reparatie.diff`.
3. DA: `reparatii-5/T43/model_t43.py`, 94 de refuzuri modelate: înainte de P6-640, 14 cu `… : DA` lângă un refuz din alt motiv; după, 0.
4. DA: P6-637 doar mută calea din care se citește faza (`head`, `agreed`, ambele citiri; `recover` nu rulează cu `--nefinit-unde`); P6-638 e doar testul QEMU; P6-640 doar textul.
6. DA: `a9819f2..ecb937d6` = P6-638 (`gpu_i6.rs`, testul consolei) + P6-640 (un `filter` pe textul refuzului) + documente.
Nou, neprevăzut: o ERATĂ la trecerea 42 (punctul 4 din `PREDICTIE-40.md`), vezi `RUNDA-5.md` „Trecerea 43”.
