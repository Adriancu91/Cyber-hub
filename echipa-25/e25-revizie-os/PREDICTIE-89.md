# Predicția 89 (trecerea 92) — scrisă 2027-01-02 între 05:10 și 05:16 (înaintea rulării probei), după citirea lui P6-763 (`1bab5c45`) și a lui `fat32::rename` (r. 1022–1067 la `80a227a5`), înaintea probei pe procesor

Proba: `reparatii-5/T92/` (Rust, `cargo run`, în afara nucleului): `copy` (partea cu numele deja pe stick) și `record` din
`antrenare_pe_stick.rs` la `80a227a5`, rescrise de mine peste un stick închipuit în memorie în care un nume arată spre un lanț
(ca în FAT: două nume pot arăta spre același lanț), cu `rename` în doi timpi ca în `fat32.rs` (întâi numele nou cu mărimea 0,
apoi mărimea, apoi numele vechi șters) și o tăiere de curent pusă după timpul 1 sau după timpul 2. „Reparat” = cu RO92-1
(`heal`: când `<nume>` și `<nume>.part` sunt același fișier, numele `<nume>` pleacă și redenumirea se face din nou, ca în
`bucati::recover`). Fiecare caz: rularea tăiată, apoi încă trei rulări ale lui `model-pe-stick`.

Ce cred că iese:
1. Fără tăiere (martor): azi și reparat, model + sumă bune; rulările 2–4 „DEJA PE STICK”, fără recitire.
2. Tăiere la redenumirea modelului, după timpul 1: **azi** `model_…kgr` are 0 octeți și `.kgr.part` rămâne; rulările 2–4 spun
   „pe stick e alt fisier cu acelasi nume (0 octeti); nu scriu peste el” la nesfârșit (INCOMPLET în fiecare noapte, până la
   curățenia din Windows). **Reparat:** rularea 2 reface numele, recitește copia întreagă o dată și scrie suma; 3–4 fără recitire.
3. Tăiere la redenumirea modelului, după timpul 2: azi modelul are mărimea bună și e recitit bine, dar `.kgr.part` rămâne pe
   veci (două nume pe un lanț — `fsck.fat` îl vede); reparat: nu rămâne `.part`.
4. Tăiere la redenumirea sumei (P6-763), după timpul 1: **azi** `.sha256` are 0 octeți pe veci, rulările 2–4 spun ATENTIE și
   recitesc stick-ul de fiecare dată, `.sha256.part` rămâne; reparat: rularea 2 reface suma, 3–4 fără recitire.
5. Tăiere la redenumirea sumei, după timpul 2: azi suma e bună, dar `.sha256.part` rămâne pe veci; reparat: nu rămâne.
6. Martor de siguranță: un `.part` străin (alt lanț) lângă un model străin de altă mărime: azi și reparat nimic atins, „alt
   fisier”.

Total: 6 cazuri; azi 4 greșite (2, 3, 4, 5), reparat 0; cazurile 1 și 6 la fel la amândouă.
