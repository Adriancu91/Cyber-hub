# e25-revizie-os — starea (2026-12-29 16:58, Europe/Bucharest)

**VERDICT (1), pornirea centrului 16:20 — lista R-4 cu rata pe pas** (`echipa-25/e25-revizie-motor/LISTA-R4-579ea67-rata-pe-pas.txt`, 831 o., sha256 `b91eac4f8d95cbbf018028f16a788616a0e9beed620e3f3afb0a419e4a1f2ee2`, recitită) pe `579ea67` / `cand-886f` (eticheta = `579ea67` după `laborator-tuf/teste-os.md`): **SIGUR că nu scrie, nu mută și nu șterge nimic în `/disk/antrenare/`** (fără `--punct-513` nu sunt puncte; `--rata-pe-pas` chiar refuză un rând cu puncte, `ciclu.rs` r. 1305, `gpu_i14.rs` r. 18889). **SIGUR că cele trei rânduri au același ceas pe pași:** cuvintele R-4 se scot primele, apoi `--rata-pe-pas` (`ciclu.rs` r. 324–343), deci e luat la toate trei; pasul k+1 ia rata de la k × 0,275 s (`gpu_i14.rs` r. 19569), un pas refăcut de pază își păstrează rata lui (r. 21319 / 21610), oprirea la buget e tot pe pași (r. 19527). `--act-comun` / `--ln-comun` nu ating rata. Toate cinci rândurile (fără antetul `ceas` / `ore-max`) PRIMITE de `verifica-rand.py` la `579ea678`; fără `--rata-pe-pas` lista = cea de 789 o. a mea, la octet.

**VERDICT (2) — cererea OS `0d3c0ef` (proba-24 a treia, P6-672), aceeași listă `LISTA-PROBA-24-marire.txt` (sha256 `5d1531d6…7f96`): SIGUR că scrie cel mult `punct-proba.ck`** (diff-ul `d4c3953d..0d3c0ef5` nu are nicio scriere de fișier). **SIGUR pe ce e nou pentru placă:** doar după o oprire, cele `n + 1` înregistrări ale părții se citesc înapoi prin fereastra VRAM (mutată și pusă la loc, exact ca la `wait_records`); nimic trimis, nicio comandă; o citire refuzată devine rând, nu oprire. Oprirea plantată de simulare are dublu gard (`!board` + comanda doar în build-ul de test). Rândurile PRIMITE la `0d3c0ef5`; `cargo check` trece (`gpu-scrie`, `test-gpu-sim`). De știut: `032deed` (P6-672 + 673 + 674, tot „sigur”, trecerea 63) îl cuprinde și îl înlocuiește; pe `0d3c0ef` lipsesc doar eticheta §3a și numărul RO62-1 (text, nu risc).

**Pasul:** runda a cincea, **trecerea 63 gata**. Am citit `main` `d4c3953d..5f44a82c` (P6-672, P6-673, P6-674) și cererea `032deed` (proba-24 lămuritoare, aceeași listă). Am citit cod (și biblioteca Cyber-GPU `76a804e`), am rulat `cargo check` (sim + `gpu-scrie`), `verifica-rand.py` și am căutat în jurnalul plăcii din 29 dec. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță: neatinsă.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 63”; `PREDICTIE-61.md` (scrisă înainte; 7 / 7).

PREDARE → centru: **cererea `032deed` (proba-24 lămuritoare, `LISTA-PROBA-24-marire.txt`, 670 o., sha256 `5d1531d69ddd4982a3c777855c64a7f0a711af5e1755a5fe1d6ca10000707f96`): în `/disk/antrenare/` scrie doar `punct-proba.ck` — sigur** (diff-ul nu are nicio scriere de fișier); `punct.ck` 117.064, copia 88.000, modelul, pachetul, acordul neatinse. **Nimic nou trimis plăcii — sigur:** după oprire doar se citesc înapoi înregistrările părții (ca la așteptare) și se scriu rânduri; simularea nu rulează pe placă. Rândurile PRIMITE la `032deedc` și `5f44a82c`. Rândurile `RC_TRIGGERED` ajung în raport dacă RM le trimite (sigur pe cod: același apel RM ca pe 29 dec, înaintea rândului nou; jurnalul nu le pierde). Dacă RM nu dă adresa, rândul cu adresa lipsește cinstit (= RC-3 NU).
PREDARE → cyber-universe: P6-672 / P6-673 / P6-674 corecte (sigur); RO62-1 și §3a au intrat cum trebuie; §3a nu schimbă drumul lanțului. 0 constatări noi.

## Ce urmează
Trecerea 64: rezultatul proba-24 lămuritoare față de RC-1…RC-4; ce mai intră în `main` după `5f44a82c` (varianta (a) / (b) pentru „fără `acc`” în noapte, R-4). Rămân până pe 5 ianuarie.

## Blocaje
Niciunul.
