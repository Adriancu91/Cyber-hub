# Predicția trecerii 24 — scrisă 2026-12-25 08:28 (după `TZ=Europe/Bucharest date`), ÎNAINTEA citirii codului nou

Ce știu doar din titluri: OS `main` = `017a301b` (P6-613 `3c7a01ab`: `--fara-zone-moarte` după `--zone-comune`, `dlogits` + `dwide` scoase din arenă,
fereastra de pază fără pagini la `0x101000000000`, `dead_zones::check`; RP-1: sumele SHA-256 ale pierderilor / normelor / greutăților cu `--rata-pe-pas`;
biblioteca Cyber-GPU `1951888` → `d52979c`; [candidat]; cererea Z / Z-R3 pe 200 de pași, fără `--punct-513`). Legările integratorului: neschimbate de la 06:16.
Ce cred că iese:
1. Z și Z-R3 nu scriu nimic pe disc (nici punct, nici model, nici acord); punctul 88.000 nu e citit (probabil, 90 %).
2. RP-1 citește greutățile pe bucăți și le trece prin SHA-256 fără să scrie; nicio scriere nouă (probabil, 85 %).
3. Paza cuvântului (doar după `--zone-comune [--greutati-o-data]`, nu cu `--mareste-16`) e la fel în `ciclu.rs` și în `verifica-rand.py`; unealta mea `proba`
   scoate lista cererii `3c7a01a` fără nicio reparație (probabil, 60 %; locul de risc: forma „același cu X înainte de Y” e deja știută, dar cuvântul nou poate lipsi din listele ei).
4. Lanțul de patru (R5-1, R8-1, R8-2, R16-1) + 12 legări se aplică pe `017a301b`, `cargo check` 0 erori (probabil, 70 %; risc: `ciclu.rs` / `shell/mod.rs` / `Cargo.lock` atinse).
5. 0 constatări noi cu pierdere de date (probabil, 85 %). Dacă găsesc ceva, cred că e la `TRAIN_513_DEAD_ZONES_OUT` lăsat aprins după un refuz în mijloc
   (rândul următor l-ar moșteni) sau la RP-1 (o margine la 0 pași) — „mărunt” ori „blocaj de rând”.
Pragurile: „sigur” doar pentru un drum urmărit de două ori.

## Ce a ieșit (2026-12-25 08:41)
1. Z și Z-R3 nu scriu nimic pe disc, punctul 88.000 nu e citit: **da** (sigur; P6-613 nu adaugă nicio scriere, grep pe rândurile noi + drumul fără `--punct-513` de la trecerea 22).
2. RP-1 doar citește greutățile pe bucăți: **da** (sigur); la o copie neterminată `stopped` e pus și rândul RP-1 nu apare (nu iese o sumă pe jumătate).
3. Unealta `proba` fără reparație: **nu** — eticheta `(Z-R3)` nu era văzută și lista ieșea „GATA” doar cu (Z) (R24-1, reparat). `verifica-rand.py` și `ciclu.rs` primesc ambele rânduri: da.
4. Lanțul de patru + 12 legări pe `017a301b`: **da**, TOATE TREC, 45 / 116 / 108 = baza.
5. 0 constatări noi cu pierdere de date: **da**. Ce am găsit nu e la steag (steagul se pune la fiecare rând și se stinge la capăt), ci la textul refuzului la lista pasului 2 (R24-2, mărunt). 4 din 5.
