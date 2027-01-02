# T92 — RO92-1: o redenumire `.part` → nume tăiată la jumătate pe stick rămâne așa pe veci

**Față de:** `main` `80a227a5` (`git apply --check` trece; `cargo check --release` în `kernel/` trece, 48 de avertismente ca
baza, niciunul în fișier). **Fișier:** `kernel/src/shell/antrenare_pe_stick.rs` (`copy`, r. 168; funcția nouă `heal`, 12 rânduri).

**De ce:** `fat32::rename` (r. 1022–1067) face trei scrieri: numele nou **cu mărimea 0** (dar cu lanțul fișierului), apoi mărimea
(golit), apoi numele vechi șters. O tăiere după prima scriere lasă `<nume>` de 0 octeți lângă `<nume>.part` întreg; după a doua,
un fișier cu două nume (același lanț). La `model-pe-stick` asta se vede așa: la model, `<nume>` de 0 octeți → „pe stick e alt
fisier cu acelasi nume (0 octeti); nu scriu peste el” în fiecare noapte (INCOMPLET până la curățenia din Windows); la sumă
(P6-763), `.sha256` de 0 octeți → ATENTIE și recitirea copiei întregi în fiecare noapte. În ambele cazuri `.part` rămâne pe veci
(niciun drum nu-l mai șterge când numele există). Aceeași formă ca R21-1 (`ec1`); `bucati::recover` o tratează deja așa.

**Ce schimbă:** la începutul lui `copy`, `heal(<model>)` și `heal(<model>.sha256)`: dacă `<nume>` și `<nume>.part` sunt același
fișier (`fs::drop_name_if_shared`, Z9-1), numele `<nume>` pleacă și redenumirea se face din nou. E sigur: pe drumul de azi,
`.part` primește redenumirea doar după ce a fost scris întreg și golit (modelul și recitit de pe stick), deci un `.part` care
împarte lanțul cu numele e întotdeauna cel bun.

**Ce NU schimbă:** un fișier străin (alt lanț) nu e atins niciodată, nici `.part`-ul străin de lângă el; nimic nu se scrie peste
un fișier existent; copia, recitirea, suma, verdictul (GATA / INCOMPLET) și ATENTIE-ul din P6-763 neschimbate. Nimic pe discul
propriu (doar nume sub `/usb/kgr-din-os`), nimic pe placă.

**Proba pe procesor:** `sh ruleaza.sh` → `rezultat_t92.txt`: azi 4 / 6 cazuri greșite (2: model 0 octeți, refuzat la nesfârșit;
3, 5: `.part` rămas pe veci; 4: sumă 0 octeți, recitire în fiecare noapte), reparat 0 / 6; martorii 1 și 6 neschimbați.
**Prima formă a reparației** (`heal` pentru sumă în `record`) a dat reparat 1 / 6 (`rezultat_t92_varianta1.txt`, cazul 5: o sumă
bună face `copy` să iasă înainte de `record`); forma din diff e a doua. Predicția: `../../PREDICTIE-89.md` (azi 4 / 6 nimerit;
reparat 0 / 6 nimerit doar cu a doua formă).

**Proba în QEMU (a sesiunii OS):** cu `test-disc-propriu`, `fat32::RENAME_CUT = 1` la redenumirea `model_513_pas_4.kgr.part` →
`model_513_pas_4.kgr` pe stick, apoi `antrenare model-pe-stick 4` încă o dată: azi „alt fisier cu acelasi nume (0 octeti)” și
un `.part` rămas (`mdir`); reparat `DEJA PE STICK, aceiasi octeti (… ; suma in model_513_pas_4.kgr.sha256)`, niciun `.part`,
`fsck.fat -n` curat. La fel cu `RENAME_CUT = 2`, și la redenumirea sumei (`.sha256.part` → `.sha256`). (`RENAME_CUT` e în `fat32.rs` și
prinde următoarea redenumire pe orice volum FAT, dar azi îl pune doar proba de sine din `main.rs` r. 1701–1738: pentru rândul de
shell trebuie un cârlig mic în același build de probă.)
Scenariile vechi `antrenare-model-pe-stick`, `-suma`, `-mare`, `-ultimul`, `-ultimul-faza` trebuie să treacă neschimbate.
