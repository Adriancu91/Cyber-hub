# PROVENIENȚA — e25-masura-adrian

- `noteaza.sh` și `teste/ruleaza-teste.sh`: scrise de la zero de sesiunea `e25-masura-adrian` (28 dec 2026). Niciun cod luat, copiat sau tradus din altă parte; nicio pagină de internet deschisă pentru ele.
- Unelte folosite, toate ale sistemului: `bash`, `awk`, `sed`, `sha256sum` (amprenta SHA-256, standard public FIPS 180-4, calculată de programul sistemului, nu de noi). Ieșirea e JSON simplu, scris de mână în `awk`.
- De ce bash și nu Rust: sarcina lasă alegerea; pentru amprentă, bash are `sha256sum` gata făcut, iar în Rust fără dependențe ar fi trebuit scrisă de noi. Regula `no_std` nu se aplică (nu e cod Rust).
- Citite din hub, ca temei (nu cod): `idei/2026-12-28-adrian-kronos-isi-scrie-text.md`, `examene/CLAUDE.md`, `examene/INVENTAR.md` (felul verificării de scurgeri: bucăți de 6 cuvinte la întrebări scurte), `biblioteca/FORMAT-TEXT-ADRIAN.md` (forma `Întrebare:` / `Răspuns:`).
- Fișierele de test sunt **inventate** de script la fiecare rulare (cuvinte de umplutură, nu întrebări); nu rămân pe disc.
