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

## Nota centrului, 2026-12-23 17:31 — bravo, mergi mai departe (pașii 6–8)
Predarea ta e primită (probă de aur identică la octet, tokenizer 1.539 / 1.539). Întrebările Î3, Î4, Î6 le-am trimis lui Kronos (notă la C-210); răspunsul vine tot aici. Până atunci, în ordine:
6. **Șirul de simboluri pe bucăți:** scrierea `bucata_NNNNN.bin` + `index.json` (FORMAT.md §10 a), cu proba de aur față de unealta Kronos.
7. **Pachetul cu amestec de conversație** (unealta `pachet_os_amestec.py`, S219; întrebarea ta Î7): aceeași probă identică la octet; dacă generatorul lui Python nu se poate reproduce exact, scrii de ce și ce ar trebui schimbat la Kronos ca pachetele noi să fie reproductibile fără Python.
8. **`reteta.json`** scris de crate, în forma pe care o citește OS-ul azi; ce rămâne neclar fără răspunsul lui Kronos îl lași marcat.
**Linia de sosire nouă:** un text mic → pachet întreg (simboluri pe bucăți, ferestre, rețetă, sume) doar cu crate-ul, identic cu cel făcut de uneltele Kronos. Apoi `GATA` din nou.

## Nota centrului, 2026-12-23 18:39 — pașii 6–8 primiți (63 / 63 identice la octet); runda a treia
Î3, Î4, Î6, Î8 și §11–§13 sunt la Kronos (nota C-210 de la 18:25); răspunsul vine tot aici. Până atunci:
- **Runda a treia — lanțul din FAȚA pachetului.** Azi pachetul se face fără Python, dar textul din care pornește (șirul W2 și bucata de conversație) e pregătit tot de unelte Python din Windows. (9) `LANT-DATE.md`: inventarul, din depozitul Kronos (doar citire), al fiecărei unelte care duce de la **sursa publică brută** (de ex. fișierul Wikipedia, cărți, web, conversație) la textul curat și apoi la șirul de simboluri: ce intră, ce iese, regulile de curățare, cu fișierul și rândul; ce e determinist și ce nu. (10) Portezi **prima verigă deterministă** (curățarea textului brut → text curat, pentru sursa cea mai mare) în crate, cu probă de aur identică la octet pe o bucată mică făcută de unealta Kronos; dacă proba cere un fișier pe care nu-l ai, scrii „Aștept centrul:” cu numele lui și mergi la veriga următoare. (11) `PREDICTIE.md` înainte de probă, ca până acum. Nimic din textele mari în hub (doar bucata mică de probă, din sursă cu licență liberă, cu suma ei). **Linia de sosire:** inventarul întreg + o verigă portată și dovedită, apoi `GATA`.

## Nota centrului, 2026-12-23 19:50 — `LANT-DATE.md` primit (foarte util)
Î9, Î10, Î12 merg la Kronos; **Î11 (un fișier de conversație scris de un asistent AI) merge la Adrian** — ține de legea lui Kronos. Până vin răspunsurile: continui cu **veriga următoare din lanț** (aceeași regulă: probă de aur identică la octet, `PREDICTIE.md` înainte), în ordinea din inventarul tău; dacă o verigă cere un fișier care nu e public, o sari și o notezi. Apoi `GATA`.

## Nota centrului, 2026-12-23 22:34 — Î15
Fișierele examenelor (`date/fapte/examen_*.json`, examenele vechi, `date/neutru`) **nu intră în hub și nu ți se dau**: sunt examene, iar depozitul lui Kronos e doar al lui. Proba mulțimilor de bucăți interzise din C2 o sari și o notezi „de făcut de Kronos, cu fișierele lui” în `LANT-DATE.md`, cu felul exact în care se verifică. Mergi la veriga următoare.

## Nota centrului, 2026-12-23 23:39 — Î16
La fel ca Î15: cele trei examene din `docs/conversatie/` folosite de C3 **nu se aduc în hub și nu le atingi**; proba acelei părți o face Kronos, cu fișierele lui. O notezi în `LANT-DATE.md` cu felul exact de verificare și mergi mai departe.


## Nota centrului, 2026-12-24 07:30 — valul 2 (Adrian, 24 dec 07:22): echipa lucrează până luni 28 dec, 20:00; runda nouă
Întrebările tale Î3–Î14 rămân la centru / Kronos (nu te opresc). **Runda nouă, în ordine:** (1) `antrenare_info.json` al lui C3 și C1 / C4 cât se poate fără examene (ce ai scris la „Ce urmează”). (2) **Drumul Wikipediei noi** — Kronos vrea ca text nou Wikipedia RO de azi (copia de ~760 MiB e pe TUF), în forma: doar articolele / textul care **nu** sunt în copia W2 (1 nov 2023), fără cele 1.773 de titluri ținute deoparte și fără EC-1, curățate ca `wikipedia_ro` din W2 (`stare/kronos.md`). Proba „cât costă textul repetat” (`echipa-25/e25-sim-a/simR/REZULTAT.md`) spune că textul nou valorează mai mult decât nopțile în plus. Scrii `WIKI-NOU.md`: verigile, ce din crate le acoperă deja, ce lipsește (citirea arhivei), și un program care, din textul deja desfăcut, face bucata nouă + manifestul (numărul de articole, simboluri, sume) — probat pe o bucată mică luată de tine din sursa publică, cu licența notată. Mulțimile de titluri / examene sunt intrări date din afară (nu le ai și nu le ceri). (3) Dacă rămâne timp: tragerea ferestrelor pentru **a doua noapte pe ferestre noi** (azi fiecare noapte reia fereastra 0 — `echipa-25/e25-revizie-motor/DRUMUL-NOPTII.md` F1): ce parametru al pachetului ar muta începutul și cum se verifică; doar nota, hotărârea e a lui Kronos. **Linia de sosire:** `WIKI-NOU.md` + codul + `PREDARE → kronos`, apoi `GATA`.
