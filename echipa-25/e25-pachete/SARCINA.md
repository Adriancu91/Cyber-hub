# e25-pachete — unealta care face pachetul de antrenare, fără Python și fără Windows

**De ce:** azi pachetul de antrenare al lui Kronos îl face un program Python pe Windows. În lista Laboratorului (`laborator-tuf/UNELTE-LIPSA.md`, partea b) e primul lucru care ține Kronos legat de Windows.
**Citești (doar citire):** în hub `integrare/kronos/` (formatul și listele pachetelor); în depozitul Kronos unealta Python care scrie pachetul pentru OS (o găsești după `ferestre.bin`); în depozitul OS felul în care e citit pachetul (`antrenare copiaza-pachet`, `--ferestre-pachet`, `--start-pachet`).

## Pașii
1. `FORMAT.md`: formatul pachetului, scris din cod, fișier cu fișier și câmp cu câmp (ordinea octeților, indexul, sumele, numele), cu tot ce e neclar notat ca întrebare.
2. Crate Rust `pachet_kronos` (în `echipa-25/e25-pachete/pachet_kronos/`): scrie și verifică un pachet pornind de la șirul de simboluri și parametri (ferestre, sămânță, lot). SHA-256 scris de tine, cu vectorii de probă publici.
3. **Proba de aur:** pe o intrare mică, pachetul scris de crate e **identic la octet** cu cel scris de unealta Python a lui Kronos (o rulezi în sesiune). Dacă unealta cere fișiere care nu sunt în depozit, scrii exact ce lipsește la Blocaje și faci proba pe partea care se poate.
4. Tokenizarea textului: doar dacă tokenizatorul și vocabularul sunt în depozitele publice; altfel intrarea rămâne „șir de simboluri” și scrii ce lipsește.
5. `PREDARE → cyber-universe` (legarea în OS) și `PREDARE → kronos` (confirmarea formatului).

**Linia de sosire:** `cargo test` verde, cu proba de aur identică la octet; `FORMAT.md` complet.
