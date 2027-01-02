# Predicția 88 (trecerea 91) — scrisă 2027-01-02 02:40, după citirea lui P6-762 (`9de7782b`, `antrenare_pe_stick.rs` r. 165–280 la `740e81f0`), înaintea probei pe procesor

Proba: `reparatii-5/T91/` (Rust, `cargo run`, în afara nucleului): `record` și `recorded` din `antrenare_pe_stick.rs` la
`740e81f0`, rescrise de mine peste un stick închipuit în memorie (fișiere + o greșeală pusă la scriere), azi și cu
reparația RO91-1 (suma scrisă în `<nume>.sha256.part`, apoi redenumită; `.part`-ul propriu șters la greșeală; o sumă străină
care nu e a copiei spusă cu ATENTIE). Fiecare caz: o copie, apoi încă trei rulări ale lui `model-pe-stick`.

Ce cred că iese:
1. Scrierea sumei merge: azi și reparat, `.sha256` bun; rulările 2–4 nu mai recitesc stick-ul. (martor)
2. Scrierea dă greș după ce fișierul a fost creat (eroare de scriere pe stick): **azi rămâne un `.sha256` gol**; rulările 2–4
   recitesc stick-ul întreg de fiecare dată, iar `record` spune „exista deja, nu scriu peste el” la nesfârșit (sumă stricată
   care nu se mai repară); reparat: nimic rămas, rularea 2 scrie suma, 3–4 nu mai recitesc.
3. Tăiere de curent după creare, cu o parte din rând pe stick: ca la 2 (azi sumă stricată pe veci; reparat: rămâne doar
   `.sha256.part`, șters și rescris la rularea 2).
4. Lângă o copie nouă e deja un `.sha256` străin cu altă sumă: azi rândul spune doar „exista deja”; reparat: ATENTIE, nu e suma
   copiei. (Cazul din scenariul QEMU `antrenare-model-pe-stick-suma`.)
5. `.sha256` străin cu suma bună: azi și reparat, fără ATENTIE; rulările 2–4 nu recitesc. (martor)
6. Copia de pe stick stricată după scriere, aceeași mărime, sumă bună lângă ea: azi și reparat „DEJA PE STICK” fără recitire
   (alegerea planului P6-762; nu o schimb, doar o număr).

Total: 6 cazuri; azi 3 greșite (2, 3, 4), reparat 0; cazul 6 la fel la amândouă (spus, nu socotit greșeală).
