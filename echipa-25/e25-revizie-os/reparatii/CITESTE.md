# Reparațiile constatărilor de pierdere de date (runda a treia, 23 dec 2026)

Pentru sesiunea OS. **Nimic nu e aplicat în depozitul OS**: aici sunt doar fișiere de diferențe; sesiunea OS hotărăște.

- **Baza:** `Adriancu91/cyber-universe` `main` la **`6a08c8b1`** (neschimbat de la runda a doua).
- **Dosarele**, în ordinea cerută: `Z9-1/`, `Z4-1/`, `Z5-1/`, `Z5-2/`, `Z9-2/`, `Z4-2/`, `Z7-3/`. În fiecare:
  `reparatie.diff` (față de `6a08c8b1`) și `CITESTE.md` (ce schimbă, ce NU schimbă, proba în QEMU care mai trebuie).
- **Cum se aplică:** din rădăcina depozitului OS, `git apply <dosar>/reparatie.diff` (fiecare singur) sau toate odată:
  `git apply reparatii/*/reparatie.diff` (verificat: se aplică împreună, fără conflicte).
- **Ce am verificat aici (SIMULARE / compilare, nimic pe placă, nimic în QEMU):**
  - `cargo check --release` al nucleului (nightly, ținta `x86_64-unknown-none`) pe fiecare reparație singură și pe toate
    șapte împreună, fără trăsături și cu `qemu-test,test-auto`, `qemu-test,test-gpu-sim`, `qemu-test,test-disc-propriu`:
    **fără erori, același număr de avertismente ca baza** (44 / 116 / 108 / 116). Nu am legat imaginea și n-am rulat QEMU.
  - Testele pe procesor: `teste/` (Rust, fără dependențe; `cargo run --release` în acel dosar). Logica fiecărei bucăți de
    cod e portată de mână, în aceeași ordine a pașilor (modelul discului FAT în `teste/src/disc.rs`). Fiecare test rulează
    codul de azi și pe cel reparat; trece doar dacă azi pică și reparat merge. Ieșirea: `IESIRE-TESTE.txt`
    (**TOATE TREC**). Predicția, scrisă înainte: `../PREDICTIE-3.md`.
- **Predicția față de rezultat (cinstit):** Z9 azi, disc în ordine: 4 stări rele (prezis 4–6) — da; cache volatil azi:
  42 din 1 097 (prezisesem „peste jumătate”) — **predicția a greșit cantitatea**: modelul de aici numără fiecare
  submulțime de scrieri dintre două goliri, cel din runda a doua număra stări pe pași mari (93 din 162); concluzia rămâne
  (> 0 azi, 12 doar cu Z9-1, 0 cu ambele). Restul ca în predicție. La Z4-2 am schimbat după prima rulare doar cifrele
  scenariului (din 275 M parametri / 5 GiB în 92 M / 2 GiB, mărimea reală a punctului #513 din CONSTATARI Z4-1); prima
  rulare trecea și ea; pragul n-a fost atins.
- **Unde se ating fișierele:** Z9-1 și Z9-2 ating amândouă `fat32.rs`, Z9-1 și Z4-1 amândouă `bucati.rs`, Z4-2 / Z5-1 /
  Z7-3 locuri diferite din `gpu_i14.rs`; bucăți diferite, se aplică în orice ordine.
- Partea de siguranță n-am atins-o (`acasa::check` rămâne pe drumul noii funcții `fs::drop_name_if_shared`, ca la `rename`).
