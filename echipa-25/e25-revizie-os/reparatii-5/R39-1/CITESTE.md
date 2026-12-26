# R39-1 — `tools/verifica-rand.py` nu mai rulează de la P6-633 (`71eb14af`)

**Pe ce se aplică:** OS `main` `71eb14af` (P6-633) și `0c7b63f2` (doar documente după el). `git apply R39-1.diff` din rădăcina depozitului OS.

**Ce se întâmplă azi (sigur, rulat):** P6-633 a adus în `kernel/src/shell/ciclu.rs` constanta `GUARD_GROW_RANGE` (r. 2562, de tip
`core::ops::RangeInclusive<u32>`). `verifica-rand.py` copiază din `ciclu.rs` doar constantele `&str` și cinci `usize` (r. 114–116), deci programul
copiat nu se mai compilează: `cannot find value GUARD_GROW_RANGE`, codul de ieșire 2. **Orice rând**, și cel I16 fără `--garda-creste`, iese
„nu a fost judecat”. Unealta `proba` cu `--pe 71eb14af` (sau orice candidat de după) se oprește la fel. Pe placă nu se strică nimic: e doar unealta
de verificare de dinainte de stick.

**Ce schimbă:** un singur rând în `build_source`: copiază și `GUARD_GROW_RANGE` (aceeași formă ca la constantele `usize`, cu cifre grupate permise).

**Ce NU schimbă:** nimic în nucleu, nicio regulă a rândurilor (programul copiat e tot codul lui `ciclu.rs`).

**Proba pe procesor (`IESIRE.txt`):** pe `71eb14af` neschimbat: codul 2, eroarea de compilare. Cu diff-ul: rândul I16 `PRIMIT`, rândul I16
`--garda-creste 250` `PRIMIT`, `--garda-creste 99` `REFUZAT` cu motivul lui `ciclu.rs`; codul 1 (un rând refuzat, cum trebuie). Pe `2e570969`
(fără P6-633) unealta merge și azi.

**În QEMU:** nu e nevoie (unealta rulează pe gazdă). Sesiunea OS: un rând în CI care rulează `tools/verifica-rand.py --din docs/STATE.md` ar fi prins asta
la commit (probabil că nu e în `ghpush` azi, altfel P6-633 ar fi ieșit roșu).
