# T91 — RO91-1: o sumă `.sha256` stricată rămâne pe stick pe veci; o sumă străină greșită nu e spusă

**Față de:** `main` `740e81f0` (`git apply --check` trece; `cargo check --release` în `kernel/` trece, fără avertismente noi în
fișier). **Fișiere:** `kernel/src/shell/antrenare_pe_stick.rs` (`record`, r. 265–280), `tests/scenarios.txt` (rândul
`antrenare-model-pe-stick-suma`).

**Ce schimbă:** suma se scrie întâi în `<nume>.sha256.part` și primește numele adevărat doar scrisă întreagă și golită (ca
modelul); la o greșeală `.part`-ul propriu e șters (și unul rămas de la o tăiere, la rularea următoare). Lângă un `.sha256`
care există deja și NU e suma copiei verificate, rândul spune în plus `(ATENTIE: nu e suma acestei copii)`; scenariul QEMU
`antrenare-model-pe-stick-suma` (suma greșită a modelului 4) cere de acum și acest adaos.

**Ce NU schimbă:** un `.sha256` existent tot nu e scris niciodată peste; copia modelului, recitirea ei și verdictul (GATA /
INCOMPLET) neschimbate; sărirea recitirii când suma de lângă copie e bună (P6-762) neschimbată, inclusiv cazul 6 (copia
stricată după scriere, aceeași mărime: tot „DEJA PE STICK” fără recitire — alegerea planului; plasa rămâne suma din raport,
verificată de centru în Windows). Nimic pe discul propriu, nimic pe placă.

**Proba pe procesor:** `sh ruleaza.sh` → `rezultat_t91.txt`: azi 3 / 6 cazuri greșite (2: eroare de scriere după creare →
`.sha256` gol pe veci, rulările 2–4 recitesc stick-ul de fiecare dată; 3: tăiere după creare, la fel; 4: suma străină greșită
nespusă), reparat 0 / 6; martorii 1 și 5 neschimbați. Predicția: `../../PREDICTIE-88.md` (6 / 6).

**Proba în QEMU (a sesiunii OS):** `antrenare-model-pe-stick-suma` cu rândul schimbat din diff (ATENTIE la modelul 4) și
`antrenare-model-pe-stick`, `-mare`, `-ultimul`, `-ultimul-faza` la fel ca azi. Pentru eroarea de scriere: un stick aproape
plin (de ex. `disk-mb` mic, liber = mărimea modelului + rezerva + câțiva KiB) sau o greșeală pusă la scrierea lui `.sha256`:
azi rămâne `model_513_pas_4.kgr.sha256` de 0 octeți (`mdir`), reparat nu rămâne nimic și rularea a doua scrie suma.
