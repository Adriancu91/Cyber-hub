# Predicția 90 (trecerea 93) — scrisă 2027-01-02 între 08:13 și 08:14 (înaintea rulării probei), după citirea lui P6-765 (`62f547b7`) și a lui `copy` / `record` / `drop_name_if_shared` la `62f547b7`

Proba: `reparatii-5/T93/` (Rust, `cargo run`, în afara nucleului): modelul din T92 (stick în memorie, `rename` în doi timpi
ca în `fat32.rs`), cu `heal` **așa cum a intrat în `main`** (P6-765, la literă = `ro92-1.diff`). Întrebarea nouă: ce se
întâmplă dacă a doua tăiere cade **în mijlocul lui `heal`** (rularea 2), după o primă tăiere la redenumire (rularea 1)?
Fiecare caz: rularea 1 tăiată la redenumire, rularea 2 tăiată în `heal`, apoi rulările 3 și 4 fără tăiere.

Ce cred că iese:
- H1. Model tăiat la timpul 1, apoi tăiere în `heal` după ștergerea numelui și înainte de redenumire: rămâne doar `.kgr.part`;
  rularea 3 îl șterge și **copiază din nou** (COPIAT SI RECITIT, o copiere în plus — lent o dată, nimic pierdut); rularea 4
  DEJA PE STICK fără recitire. Bine la capăt.
- H2. Model tăiat la timpul 1, apoi redenumirea din `heal` tăiată tot la timpul 1: iar două nume pe un lanț; rularea 3 vindecă
  din nou, DEJA PE STICK (recitită) + suma; rularea 4 fără recitire. Bine.
- H3. Model tăiat la timpul 2, apoi redenumirea din `heal` tăiată la timpul 2: la fel ca H2. Bine.
- H4. Suma tăiată la timpul 1, apoi tăiere în `heal` după ștergerea numelui: rămâne doar `.sha256.part`; rularea 3 recitește
  copia o dată, `record` șterge `.part`-ul vechi și scrie suma; rularea 4 fără recitire. Bine.
- H5. Suma tăiată la timpul 1, apoi redenumirea din `heal` tăiată la timpul 1: rularea 3 vindecă, DEJA PE STICK fără recitire.
  Bine.
- H6 (pentru criteriul probei `62f547b`, „niciun `.part` rămas”): un `.part` al unui model care nu mai e pe disc
  (`model_513_pas_9.kgr.part`) rămâne pe stick după toate rulările — comanda nu-l atinge (doar al ei). Model 4 și suma bune.

Total: 5 cazuri cu tăiere în `heal`, 0 greșite la capăt (H1 cu o copiere în plus); H6 = un `.part` străin rămas, informativ.
