# e25-revizie-os — runda a patra: ce s-a schimbat în OS după `6a08c8b1` (24 dec 2026)

**Doar citire de cod + SIMULARE pe procesor.** Baza: `Adriancu91/cyber-universe` `main` la **`bb77acc6`** (22 de commituri după
`6a08c8b1`: K1 P6-593, Z4-1 P6-594, Z4-2/Z5-1/Z5-2 P6-595, P6-596, P6-597, ramurile Laboratorului P6-598, K2/K5 P6-599,
P6-600). Bibliotecile Cyber-GPU citite la `253b531` (ce folosește OS-ul). Nimic scris în depozitul OS, nimic pe placă, nimic în QEMU.
Partea de siguranță sărită. „Sigur” = drum urmărit de două ori (aici: citit + portat în testul pe procesor); altfel „probabil”.
Reparațiile gata de aplicat: `reparatii-4/` (începi cu `reparatii-4/CITESTE.md`). Predicția, scrisă înainte: `PREDICTIE-4.md`.

## (a) Au intrat reparațiile cum le-am scris?

| Reparația | În `main`? | Cum | Verdict |
|---|---|---|---|
| Z4-1 | da, P6-594 | altă formă: `write_new` / `commit_new` / `drop_new`; recitirea e `load(.nou)` + `same_bits` (eu: SHA-256 pe bucăți). Aceeași ordine: `.nou` golit → recitit → abia apoi redenumirile | **bun**, echivalent (sigur) |
| Z4-2 | da, P6-595 | ca în diff + comutator de test pentru locul liber | **bun** (sigur) |
| Z5-2 | da, P6-595 | ca în diff + comutator de test | **bun**; vezi R4-7 (ultimul rând) |
| Z5-1 | da, P6-595 | schimbat: completare la capăt în loc de rescriere (mai bine) | **o greșeală** pe drumul erorii: R4-2 (era și în diff-ul meu) |
| **Z9-1** | **NU** | `git apply --check` pe `bb77acc6` trece: nimic din ea nu e în cod | **lipsește** (R4-0) |
| **Z9-2** | **NU** | la fel; `fs/fat32.rs` neschimbat din `6a08c8b1` | **lipsește** (R4-0) |
| **Z7-3** | **NU** | la fel | **lipsește** (R4-3) |

Nota centrului spune „reparațiile tale au fost aplicate (P6-594, P6-595)”: sunt aplicate **4 din 7**. `docs/TASKS.md` din OS are
doar „restul din Primele 10”, fără Z9-1 / Z9-2 / Z7-3 pe nume. Cele trei diff-uri din runda a treia **se aplică încă** pe `bb77acc6`
(singure și împreună cu R4-1, R4-2) și **compilează**: `cargo check --release` al nucleului, fără trăsături și cu `qemu-test,test-auto`,
`qemu-test,test-gpu-sim`, `qemu-test,test-disc-propriu`: fără erori, același număr de avertismente ca baza (44 / 117 / 108 / 116).
Testele lor pe procesor din runda a treia rămân valabile: `recover` și `fat32.rs` nu s-au schimbat, iar `commit_new` face aceleași
redenumiri în aceeași ordine ca vechiul `write_safe_parts` (sigur).

## Constatările

### R4-0 · Z9-1 și Z9-2 nu sunt în cod: o redenumire tăiată poate șterge ambele versiuni ale punctului de control
- **Unde:** `kernel/src/fs/bucati.rs` `recover` (neschimbat) și `commit_new` (aceleași două redenumiri); `fs/fat32.rs:1003-1037`.
- **Ce se întâmplă:** ca în `CONSTATARI-2.md` Z9-1 / Z9-2 (SIMULARE: 4 din 13 tăieri azi; pe cache volatil 42 din 1 097 de stări rele).
  Cu Z4-1, fereastra „`.nou` întreg lângă cel vechi” durează acum și cât recitirea (~1,1 GB), dar acolo `recover` face bine
  (șterge doar `.nou`); fereastra rea rămâne cea a redenumirilor.
- **Gravitate:** pierdere de date. **Sigur** (că lipsesc și că drumul e același). **Reparația:** `reparatii/Z9-1/`, `reparatii/Z9-2/`
  din runda a treia, neschimbate (se aplică pe `bb77acc6`). **Proba în QEMU:** cea din `reparatii/Z9-1/CITESTE.md`.

### R4-1 · Cu amprenta K5, reluarea fazei pe simboluri tăiate la mijloc e refuzată „ambele faze sunt gata” — a doua jumătate a nopții se pierde
- **Unde:** `kernel/src/shell/reluare.rs:98` (`row_phase`: faza se citește din **ultima** bucată a semnăturii, `rsplit_once("; ")`);
  `drivers/gpu_i14.rs` ~17894-17905 (P6-599 pune `; date ferestre <sha> index <sha>` **după** `; dupa bucati 4`);
  `gpu_i14.rs` `ckpt_513_row_done` (compară doar semnătura).
- **Ce se întâmplă:** noaptea în doi pași, rândul `--faza-bucati` al doilea (faza pe simboluri) e tăiat la mijloc (ceasul de paza, o
  panică) după un punct de control, de exemplu la pasul 300 din 400. La reluare (`reia`, sau a doua zi același rând), `row_phase`
  vede ultima bucată „date ferestre …”, nu „dupa bucati 4” → „faza pe BUCĂȚI”; semnătura rândului devine cea a fazei pe bucăți,
  nu se potrivește, iar `ckpt_513_row_done` găsește pe disc semnătura fazei pe simboluri → „randul --faza-bucati REFUZAT: ambele lui
  faze sunt gata; nimic trimis”. Pașii 301–400 nu se mai fac; punctul rămâne neatins. Drumul normal (rândul 2 după capătul fazei pe
  bucăți) nu e atins: acolo `oprit = faza pe bucati incheiata` decide înaintea semnăturii.
- **SIMULARE pe procesor** (`reparatii-4/IESIRE-TESTE.txt`, R4-1): azi „REFUZAT: ambele faze sunt gata”; reparat „REIAU dupa pasul 300”.
  Din cele 5 cazuri cu amprentă, azi 4 / 5 corecte (greșit exact cel tăiat la mijloc), reparat 5 / 5; cele 8 fără amprentă, la fel.
- **Gravitate:** oprirea (a doua jumătate) a unei nopți de antrenare. **Sigur.**
- **Reparația:** `row_phase` citește faza din semnătura fără amprentă (`ckpt_guard::data_of`); testul de pornire primește cele
  5 cazuri cu amprentă. `reparatii-4/R4-1/`.
- **Proba în QEMU:** în SIMULARE, rândul `--faza-bucati` cu pachet (amprentă), tăiat de `ceas-test-secunde` în faza pe simboluri
  după primul punct, cu `reia 1`: azi „REFUZAT … ambele faze”; reparat „faza pe SIMBOLURI … REIAU de la punctul … după pasul N”.

### R4-2 · Fișierul „pe parcurs” (Z5-1) rămâne legat de o rulare oprită cu eroare: rularea următoare scrie în el de la rândul greșit și apoi îl șterge
- **Unde:** `kernel/src/shell/randuri.rs` `DRAFT` (golit doar de `save`); `drivers/gpu_i14.rs` `steps_r?` (~20271) și celelalte `?`
  dintre pași și `randuri::save` (~21345).
- **Ce se întâmplă:** în aceeași pornire (lista rulează rândurile una după alta), rularea lungă 1 scrie 2 000 de rânduri în
  `…-randuri-513-pe-parcurs.txt`, apoi iese cu eroare înainte de `save`: `DRAFT` rămâne `(fișierul 1, 2 000)`. Rularea 2 continuă
  în **același** fișier, abia de la rândul ei 2 001 (primele ei rânduri nu se scriu), iar `save`-ul ei **șterge** fișierul, cu
  rândurile rulării 1 în el. `copy_pending` îl sare cât timp `DRAFT` îl numește.
- **SIMULARE pe procesor** (R4-2): azi rândurile rulării 1 pe disc 0 din 2 000, fișierul pe parcurs al rulării 2 are 1 000 din
  3 000; reparat 2 000 și 3 000.
- **Gravitate:** pierdere de date (copia de pe discul propriu a rândurilor). Probabil rândurile rulării 1 ajung totuși în raportul
  de pe stick pe drumul erorii (neurmărit); pentru rularea 2, o tăiere ar lăsa pe disc doar o parte din rânduri. **Sigur** ca mecanism.
  Greșeala era **și în diff-ul meu Z5-1** din runda a treia (acolo fișierul vechi era rescris cu rândurile rulării 2).
- **Reparația:** `randuri::new_run()` (uită `DRAFT`, fișierul rămâne pentru `copy_pending`), chemată la începutul fiecărei rulări
  lungi. `reparatii-4/R4-2/`.
- **Proba în QEMU:** `test-placa-sim` cu două rânduri `--pasi-513 … --punct-513 …` în aceeași listă, primul oprit cu o eroare de lot
  (o fereastră lipsă) după al doilea punct: azi pe `/disk/raport` nu rămâne fișierul pe parcurs al primului; reparat rămâne și e copiat.

### R4-3 · Z7-3 nu e în cod: o cerere mare de memorie refuzată = panică și lista întreagă INTRERUPT
- **Unde / ce:** ca în `CONSTATARI-2.md` Z7-3. **Gravitate:** blocaj. **Sigur** (că lipsește). **Reparația:** `reparatii/Z7-3/`, neschimbată.

### R4-4 · `ckpt_513_row_done` spune „ambele faze sunt gata” fără să verifice că faza pe simboluri s-a terminat
- **Unde:** `drivers/gpu_i14.rs` `ckpt_513_row_done`: compară doar semnătura, nu și `oprit` / `pas`.
- **Ce se întâmplă:** orice drum care ajunge la „faza pe bucăți” cu un punct al fazei pe simboluri neterminate pe disc dă refuzul
  cu un motiv fals (așa a ascuns R4-1). Singur, după R4-1 reparat, nu mai e drum cunoscut. **Gravitate:** mărunt. **Sigur** (cod).
- **Reparația (în cuvinte):** „gata” doar cu `oprit = buget` sau `pas ≥ pași`; altfel motivul „faza pe simboluri neterminată (pasul N)”.

### R4-5 · Documente: salvarea fără golire pe disc și cu originalul șters înaintea redenumirii (acum și pentru `.docx` / `.sdoc`)
- **Unde:** `user/src/bin/documente.rs:566-586` (`write_file`: `.nou` scris, **niciun** `sync`, `remove(path)`, `rename`);
  `user/src/bin/pdf.rs:107-117` (`replace`: are `sync`, dar tot `remove` înaintea `rename`). Vechi (P6-TUF-53), dar din P6-598 e
  drumul de salvare al documentelor `.docx` / `.sdoc` ale suitei.
- **Ce se întâmplă:** (1) Ctrl+S spune „salvat”, dar pe un stick cu cache, o oprire bruscă imediat după poate pierde salvarea;
  (2) o oprire între `remove` și `rename` lasă doar `x.nou`; la deschidere documentul „nu există”, iar o salvare nouă cu același
  nume șterge întâi `x.nou` — singura copie. **Gravitate:** pierdere de date. **Probabil** (depinde de cache-ul dispozitivului).
- **Reparația (în cuvinte):** `sync(.nou)` înainte de `remove` (ca la PDF); la deschidere, dacă lipsește `x` și există `x.nou`
  întreg, documentul se ia din `x.nou`. Sau ordinea din `write_safe` (redenumire în `.vechi`, apoi `.nou` → `x`, apoi ștergere).

### R4-6 · Un punct `.nefinit` (K2) rămâne pe disc pentru totdeauna, iar noaptea următoare se oprește la fel
- **Unde:** `gpu_i14.rs` (P6-599: `write_target` → `….nefinit`, oprirea la punctul stricat); nimic nu șterge `.nefinit`.
- **Ce se întâmplă:** ~1,1 GB ocupați până la o ștergere de mână (Z4-2 îi vede ca loc ocupat, deci poate refuza o rulare viitoare).
  Același rând, rulat din nou, reia din punctul bun dinainte, cu aceleași loturi, deci probabil ajunge la aceleași valori care nu
  sunt numere la același pas. Oprirea K2 nu e o tăiere, deci `reia` nu o reia în aceeași noapte (probabil). **Gravitate:** mărunt.
  **Probabil.** **Propunerea:** un rând în raport cu calea și mărimea `.nefinit`; ștergerea doar prin `antrenare punct-nou`.

### R4-7 · Z5-2: textul care așteaptă după o scriere refuzată se pierde dacă era ultimul rând al raportului
- **Unde:** `shell/auto.rs` `Report::add` (`pending` se scrie doar la `add`-ul următor; nu există o golire la capăt).
- **Ce se întâmplă:** un singur refuz trecător chiar la `REZULTAT` (ultimul `add`) → rândul nu ajunge în raport, deși stick-ul
  merge din nou. **Gravitate:** mărunt (pierdere de un rând). **Probabil** (n-am urmărit toate capetele listei).
- **Propunerea:** `Report::finish()` la capătul listei: încă cel mult `REPORT_FAILS_MAX` încercări pentru `pending`.

### Drumul nopții în doi pași și constatările F2–F4 (`e25-revizie-motor/DRUMUL-NOPTII.md`)
- **F3 — închis** (sigur): reluarea verifică acum și `adam.m`, `adam.v` (`ckpt_guard::resume_check`, P6-599).
- **F4 — practic închis pentru rulările din pachet** (probabil): semnătura tot nu spune pragul tăierii, dar K5 nu reia niciun punct
  fără amprentă, iar toate punctele cu amprentă sunt scrise de cod cu K1 (P6-599 vine după P6-593). Rămâne doar la SIMULARE.
- **F2 — practic închis pentru A** (probabil): acordul `punct-nou` compară semnătura întreagă; punctul lui A are amprenta, al lui K-C1
  nu, deci nu se mai pot confunda. Acordul tot nu numește `start`.
- **Noaptea normală** (rândul 1 pe bucăți din model, rândul 2 pe simboluri după capătul fazei pe bucăți): aceeași amprentă la ambele
  (`package_batches_513` citește același pachet), `ckpt_513_after_patches` o păstrează, trecerea se face (sigur; și în testul R4-1).
  **Atenție de știut** (scris și de OS în P6-599): un punct de dinainte de K5 al aceluiași rând nu se mai reia (pornește de la pasul 1).
- **Reluarea după o tăiere:** în faza pe bucăți merge; **în faza pe simboluri nu merge azi** (R4-1).
- **K1** (P6-593): `check_clip` e și pe drumul F7 (`mixed_list` iese din închidere, verificarea vine după) (probabil, citit o dată); pragul real în raport.

## Ce n-am citit (cinstit)
P6-600 (zone comune, oprit implicit), P6-596 / P6-597 (probe `--stare-ram`, `--p-comun`), din P6-598 doar drumurile de salvare
(nu citirea `.docx` / `.xlsx` / PDF). Niciun lucru de siguranță.

## Primele 10, în ordinea gravității
1. **R4-1** — reluarea fazei pe simboluri tăiate e refuzată „ambele faze gata” (oprirea nopții; sigur; reparația `reparatii-4/R4-1/`).
2. **R4-0 / Z9-1** — neaplicată: redenumirea tăiată poate șterge ambele versiuni ale punctului (pierdere de date; sigur; `reparatii/Z9-1/`).
3. **R4-0 / Z9-2** — neaplicată: ordinea scrierilor pe cache volatil (pierdere de date; sigur că lipsește; `reparatii/Z9-2/`).
4. **R4-2** — fișierul pe parcurs al rândurilor legat de rularea oprită (pierdere de date mică; sigur; `reparatii-4/R4-2/`).
5. **R4-3 / Z7-3** — neaplicată: memorie refuzată = panică, lista INTRERUPT (blocaj; sigur; `reparatii/Z7-3/`).
6. **R4-5** — Documente: salvare fără golire, original șters înaintea redenumirii (pierdere de date; probabil).
7. **R4-4** — „ambele faze gata” fără verificarea capătului (mărunt; sigur).
8. **R4-6** — `.nefinit` rămâne pe disc; noaptea următoare se oprește la fel (mărunt; probabil).
9. **R4-7** — ultimul rând al raportului după un refuz se pierde (mărunt; probabil).
10. **Z5-1 completare** — o scriere pe jumătate poate repeta rânduri; **Z4-2** nu vede bucățile existente (deja scrise de OS ca riscuri; mărunt; sigur).
