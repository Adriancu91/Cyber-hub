# e25-revizie-os — runda a cincea (o trecere pe oră, până luni)

**Doar citire de cod + `cargo check` + teste pe procesor.** Nimic în depozitul OS, nimic pe placă, nimic în QEMU. Siguranța sărită.
„Sigur” = drum urmărit de două ori; altfel „probabil”. Predicția, scrisă înainte: `PREDICTIE-5.md`.

## Trecerea 1 — 24 dec 2026, 09:28–10:00 · OS `main` `d6a92c82` (de la `bb77acc6`: P6-601 + documente)

### (1) Legările lui `e25-integrator` → `LEGARI-CITITE.md`
Amândouă se aplică și se compilează pe `d6a92c82`, singure și împreună. Cele mai importante: **EC1-3** (notarea EC-1 într-o listă:
un ceas de cel mult 120 min pe toată lista, nimic nu-l împinge, totul se scrie la capăt → la depășire nu rămâne nimic; mecanism sigur,
depășirea probabilă) și **EC1-1** (cele 20 scrise înaintea verificărilor de la capăt: raportul următor poate numi răspunsurile altei
rulări; sigur, reparat). Codorul `CEC3`: nimic de reparat în OS; TC-1 (pagina în fundal) de probat.

### (2) Drumul brațului B (`DRUMUL-B.md`)
**L2, L3 (8 micro-loturi), L4 la 8, L5 — niciun commit în `main`.** Ce a intrat e o piesă a drumului **O** (mărirea în OS): P6-601.
`docs/plans/P6-601.md` anunță P6-602 (`--adunare-loturi-8`) ca următorul. Nimic de citit pentru W încă.

### (3) Ce mai e nou: P6-601 `--mareste-16` (`88908448`)
Citit tot diff-ul (`gpu_i14.rs` +137, `ciclu.rs`, `mod.rs`, `gpu_tur.rs`) și `model_mare` din Cyber-GPU `253b531`. Bine făcut, pe scurt:
refuzurile înainte de orice mapare; harta „printre” = cea a uneltei Kronos S221 (straturi noi după 2, 5, 8, 11 numărate de la 0,
copii cu `out_proj` și `mlp.2` la zero — `unelte/mareste_model.py` la `df6b791`); semnătura punctelor are „marit 12 -> 16 printre”,
deci un punct mărit nu se amestecă cu unul de 12 sau cu unul din pachetul W; reluarea după tăiere reface mărirea pe start și ia punctul
(potrivire pe semnătură + startul pachetului); `judge_grow_probe(r, a, b)` chemat cu rularea pe locul lui (a) — corect; liberul DP-2 e
măsurat după **ultima** mapare (`map_vram` nu mai apare după r. ~17800; sigur); pierderile reluate vin cu tot istoricul (r. 18306),
deci „pasul 1” e pasul 1 și după o reluare.

| # | Fișier:rând (`d6a92c82`) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **R5-1** | `gpu_i14.rs:20482` | `ciclu.rs:1118-1132` primește `--zone-comune --mareste-16` și **fără** `--adunare-loturi-4` (cere doar `--pas-q8-adunare-2`), adică adunarea 2. Rândul DP scrie atunci „bratul (a) 3 x 8” și judecă DP-4 față de 411 ms: un rând care nu e un braț al probei apare ca brațul (a). Cu P6-602 (8 micro-loturi) eticheta „(a)” ar fi bună doar la 8. | mărunt (citire greșită a probei) | **sigur** (ciclu + gpu, de două ori) | `reparatii-5/R5-1/reparatie.diff`: 4 → (b), 8 → (a), altfel „-” și DP-4 „-”. Compilează (44 de avertismente). Test: `reparatii-5/teste` (azi pică, reparat trece). |
| **R5-2** | `gpu_i14.rs:15563` | `--mareste-16` refuză faza pe bucăți („nu cu faza pe bucati”). Drumul O nu poate face noaptea în doi pași (bucăți, apoi ferestre) și nici proba L11 la 16 straturi. Nu e o greșeală, e o margine a planului: dacă noaptea B trebuie să aibă faza pe bucăți, rămâne doar drumul W. | blocaj al planului (nu al codului) | **sigur** | de hotărât de centru: B pe O = doar faza pe simboluri; altfel W. |
| **R5-3** | `gpu_i14.rs:15582-15594` | Suma SHA-256 a greutăților mărite e peste **șirul tensorilor** (f32 LE, ordinea OS-ului). Kronos S221 dă sume de **fișiere** (`.pt`, `.kgr`) și a mărit alt model (S214), nu startul pachetului. Verificarea (7) din `DRUMUL-B.md` („greutățile mărite în OS = cele ale uneltei Kronos, la octet”) nu se poate face cu sumele de azi. | mărunt (o verificare care nu se poate face) | sigur că sumele sunt de alt fel; probabil că nimeni n-a calculat încă suma comparabilă | în cuvinte: Kronos mărește **același** `start_f32.kgr` și scrie suma aceluiași șir (tensorii F32 LE, în ordinea KGR1), sau OS-ul scrie modelul mărit ca `.kgr` F32 și se compară fișierele. |
| R5-4 | `gpu_i14.rs:15574-15624` | Mărirea (≈ 482 MiB alocați și copiați, apoi SHA-256 pe 126 de milioane de valori, câte 4 octeți pe apel) se face **înainte** de împingerea ceasului de după citirea startului; în RAM stau deodată vechiul model (~340 MiB) și cel mărit. Cu ceasul de 5 min și heap-ul de 8 GiB e foarte probabil în regulă. | mărunt | probabil (CALCUL: câteva secunde) | nimic acum; dacă proba arată timp mare între rânduri: împingerea ceasului mutată după mărire. |
| R5-5 | `antrenare_model513.rs:461-473` + `gpu_i14.rs` (cheile startului) | Modelul scos după o rulare mărită are 16 straturi, dar `start` = cheile pachetului de 12 (A). Verificarea W (1) „startul din raport = `start_f32.kgr` B” ar citi startul lui A la un model de 16. Semnătura spune „marit”, deci se poate deosebi. | mărunt | probabil | rândul modelului să spună „start: <pachetul A>, marit 12 -> 16”. |

**Ce nu s-a schimbat de la runda a patra:** Z9-1, Z9-2, Z7-3, R4-1, R4-2 tot **neaplicate** (`main` s-a mișcat doar cu P6-601,
care nu atinge `fs/`, `reluare.rs`, `randuri.rs`); diff-urile lor se aplică încă pe `d6a92c82` (`git apply --check`, verificat la fiecare din cele cinci).

### Primele 10, acum (gravitate, apoi siguranță)
1. **Z9-1** — `recover` după o redenumire tăiată șterge ambele versiuni ale punctului (runda a doua; neaplicat; `reparatii/Z9-1/`).
2. **R4-1** — după K5, reluarea fazei pe simboluri refuzată „ambele faze sunt gata” (`reparatii-4/R4-1/`; neaplicat).
3. **EC1-3** — notarea EC-1 într-o listă: un ceas pe toată lista, nimic salvat până la capăt (sigur ca mecanism; fără diff).
4. **Z9-2** — FAT: redenumirea tăiată (`reparatii/Z9-2/`; neaplicat).
5. **R4-2** — fișierul „pe parcurs” rămas legat de o rulare oprită (`reparatii-4/R4-2/`; neaplicat).
6. **EC1-1** — cele 20 ale altei rulări numite în raport (`reparatii-5/EC1-1-2/`).
7. **Z7-3** — tampoanele mari: panică în loc de eroare, lista pierdută (`reparatii/Z7-3/`; neaplicat).
8. **R5-2** — `--mareste-16` fără faza pe bucăți: B pe drumul O = doar simboluri (hotărâre de plan).
9. **R5-3** — suma greutăților mărite nu se poate compara cu Kronos.
10. **R5-1** — rândul DP la adunarea 2 etichetat „(a) 3 x 8” (`reparatii-5/R5-1/`). (Apoi: EC1-2, R5-5, TC-1.)

PREDARE → cyber-universe: `RUNDA-5.md` (trecerea 1) + `LEGARI-CITITE.md` + `reparatii-5/CITESTE.md`; se verifică cu `git apply --check`
(R5-1 pe `d6a92c82`; EC1-1-2 pe `d6a92c82` + `note-ec1/legare.diff`) și `cargo run --release` în `reparatii-5/teste/` (= `IESIRE-TESTE.txt`).

## Trecerea 2 — 2026-12-24 10:28
- OS `main` tot la **`d6a92c82`** (`git log d6a92c82..origin/main` gol): nimic din brațul B (L2–L5), nici K2 / K5 / T5.
- Legările lui `e25-integrator`: neschimbate de la trecerea 1 (`note-ec1`, `telecomanda/cec3`); `intrari/` și `schimb/` încă nu există.
- Deci, după nota centrului: doar (1), fără nimic nou de citit; primele 10 de mai sus rămân valabile, diff-urile se aplică tot pe `d6a92c82`.

## Trecerea 3 — 2026-12-24 11:30–11:34
- OS `main` tot la **`d6a92c82`**: nimic din brațul B (L2–L5), nici K2 / K5 / T5. Z9-1, Z9-2, Z7-3, R4-1, R4-2 tot neaplicate.
- **(1) Legări noi ale integratorului** (`telecomanda/intrari`, `telecomanda/schimb`, `pachet`) citite → `LEGARI-CITITE.md`, trecerea 3.
  Toate cinci se aplică în ordine pe `d6a92c82` și se compilează (0 erori, 44). Noi: **PK-1** (sigur, blocaj al predării: `aduce.sh`
  refuză pe hub-ul de azi; crate-ul se ia din hub `c76ae3783`), **PK-2** (sigur, mărunt: panică la un mesaj de refuz; `reparatii-5/PK-2/`),
  SC-1, SC-2, IN-1 (probabil, mărunte / lent). Fișierele primite prin `schimb`: fără pierdere de date găsită.

### Primele 10, acum
1. **Z9-1** · 2. **R4-1** · 3. **EC1-3** · 4. **Z9-2** · 5. **R4-2** · 6. **EC1-1** · 7. **Z7-3** · 8. **PK-1** (pasul 3 nu se poate
aplica cum e predat) · 9. **R5-2** · 10. **R5-3**. (Apoi: R5-1, PK-2, SC-2, EC1-2, SC-1, IN-1, R5-5, TC-1.)

## Trecerea 4 — 2026-12-24 12:28–12:35 · OS `main` `4022d32b` (de la `d6a92c82`: P6-602 `ca2d9466`, P6-603 `dbf5ae46`, documente)
Predicția, scrisă înainte: `PREDICTIE-7.md`. Legările integratorului: neschimbate de la trecerea 3 (nimic de citit la (1)).

### (a) Reparațiile mele în `main`
- **R4-1 a intrat neschimbat** (P6-603): diff-ul din `main` = `reparatii-4/R4-1/reparatie.diff` la caracter (aceleași rânduri, același index
  `98724861..5e0101f3`); `git apply --check -R` trece pe `4022d32b`. **Sigur.** Iese din primele 10.
- **Tot neaplicate:** Z9-1, Z9-2, Z7-3, R4-2, R5-1 — diff-urile lor trec `git apply --check` pe `4022d32b` (verificat la fiecare).

### (2) Brațul B: P6-602 `--adunare-loturi-8` (L3 + L4 la 8) — citit tot diff-ul (`gpu_i14.rs`, `ciclu.rs`, `mod.rs`, `gpu_tur.rs`)
Bine făcut. Ce am urmărit de două ori (cod + o socoteală pe procesor, `reparatii-5/verificari-602/`, ieșirea în `IESIRE.txt`, toate DA):
ferestrele 3 × 8 = cele 24 ale lui Kronos 12 × 2, în aceeași ordine (forma trece prin aceeași condiție din `window_starts_513`; 4 × 8 și
5 × 8 rămân refuzate); semnătura punctelor are „adunare 8” și „loturi diferite in adunare 8” (`gpu_i14.rs:17987`, `17995`), deci un punct
de 6 × 4 nu se reia ca 3 × 8; tăierea la 1,0 pe media celor 8 (`clip_threshold(…, acc_n)` + `check_clip`); paginile de înregistrări ale pasului
(`n_parts_rec`, r. 17278) ajung exact și la 8 (aceeași socoteală care a mers la 2 și 4); limita rândurilor în așteptare 64 × 8 = 512 < 1.024.
Fără `--zone-comune` rândul e refuzat cu motivul și la citire, și în nucleu. **Nicio greșeală cu pierdere de date sau cu oprirea nopții găsită.**

| # | Fișier:rând (`4022d32b`) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **R6-1** | `tests/scenarios.txt` r. 256–266 | Noaptea B în doi pași la 3 × 8 = rândul `… --adunare-loturi-8 --ferestre-pachet --faza-bucati --zone-comune` (citirea îl primește: `ciclu.rs:309-345`, `1103-1131`). Combinația **faza pe bucăți + zonele comune** nu e în niciun scenariu: cele cu bucăți au 2 micro-loturi fără zone comune, cele cu zone comune n-au bucăți. Dacă ceva nu se potrivește (planul pe bucăți peste zonele comune), se vede abia pe placă, în noaptea B. | blocaj posibil al nopții B | probabil (n-am găsit o greșeală, doar lipsa probei) | un scenariu `kronos-gpu-antrenare-513-bucati-adunare-8`: `gpu bucati513-sim` + `gpu loturi2-sim 8` + `gpu zone-comune-sim 1`, oracolul la fiecare pas, și trecerea la simboluri (ca `-trecere`), înainte de orice probă pe placă. |
| R6-2 | `shell/antrenare_ferestre.rs:88-91` | Unealta `ferestre-bucati` (verificarea listei) citește tot „lot 12 × 2 ca 6 × 4” și scrie „citite ca 4 loturi de 6” și pentru o noapte 3 × 8. Ferestrele sunt aceleași (deci verificarea rămâne bună), doar textul nu e al rulării. | mărunt | sigur | în cuvinte: `split` să primească forma rulării (3 × 8) sau textul să spună „ca la 6 × 4; aceleași ferestre la 3 × 8”. |
| R6-3 | `shell/antrenare_mini.rs:1249` | Mesajul de refuz al unei forme greșite sfătuiește doar `--lot-513 6` cu `--adunare-loturi-4`, nu și `--lot-513 3` cu `-8` + `--zone-comune`. | mărunt | sigur | o propoziție în plus în mesaj. |
| R5-1 | `gpu_i14.rs:20489` (era 20482) | Neschimbat: la adunarea 2 cu `--mareste-16` rândul DP tot scrie „(a) 3 x 8”. La 8 eticheta e acum corectă. | mărunt | sigur | `reparatii-5/R5-1/reparatie.diff` (se aplică pe `4022d32b`). |
| — | `antrenare_mini.rs:1170-1173`; `gpu_i14.rs:4207`, `4433` | **L2** (forma din rețetă) și **L5** (poarta de memorie în bucla nopții) tot lipsesc: un pachet de 16 straturi e refuzat la start, `model_mare::gate` e doar în probe. Planul P6-602 spune L2 = sarcina următoare. | oprește B (cunoscut) | sigur | ale sesiunii OS. |

### Primele 10, acum
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R6-1** (proba bucăți + zone comune la 8 lipsește,
înaintea nopții B) · 8. **PK-1** · 9. **R5-3** · 10. **R5-1**. (Apoi: PK-2, R5-2, SC-2, EC1-2, R6-2, R6-3, SC-1, IN-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 4 de mai sus — R6-1 (scenariul care lipsește, înaintea nopții B); `reparatii-5/verificari-602/`
(`cargo run --release` = `IESIRE.txt`, toate DA); Z9-1, Z9-2, Z7-3, R4-2, R5-1 se aplică tot curat (`git apply --check` pe `4022d32b`).

## Trecerea 5 — 2026-12-24 13:29–13:34 · OS `main` tot la `4022d32b`
Predicția: `PREDICTIE-8.md` (4 / 4 DA). Brațul B (L2, L5), K2 / K5, T5: nimic nou în `main`. Z9-1, Z9-2, Z7-3, R4-2, R5-1 se aplică tot curat.
- **(1) Legări:** `desfacere` (nou), `intrari` + `schimb` aduse la zi, `pachet` cu `aduce.sh` legat de commit → `LEGARI-CITITE.md`, trecerea 5.
  Toate șase se aplică și se compilează pe `4022d32b`. **PK-1 rezolvat** (iese din primele 10). Nou: **DS-1** (sigur: ieșirea lui `desface` în
  `/usb/./raport` ocolește paza; reparația + testul în `reparatii-5/DS-1/`, `reparatii-5/teste/`), DS-2 și DS-3 mărunte.

### Primele 10, acum
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R6-1** · 8. **DS-1** (textele examenului pot ajunge
în hub; reparația e gata) · 9. **R5-3** · 10. **R5-1**. (Apoi: PK-2, R5-2, SC-2, EC1-2, R6-2, R6-3, DS-2, SC-1, IN-1, DS-3, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 5 — DS-1 (`reparatii-5/DS-1/reparatie.diff`, după `desfacere/legare.diff`; `cargo run --release` în
`reparatii-5/teste/` = `IESIRE-TESTE.txt`); PK-1 nu mai blochează pasul 3.

## Trecerea 6 — 2026-12-24 14:28–14:28
- OS `main` tot la **`4022d32b`** (`git log 4022d32b..origin/main` gol): nimic din brațul B (L2 forma din rețetă, L5 poarta de memorie), nici K2 / K5 / T5.
- Legările lui `e25-integrator`: neschimbate de la 12:59 (`desfacere`, `note-ec1`, `pachet`, `telecomanda`), citite toate în trecerea 5.
  Următoarea care vine: `antrenare verifica-pachet` (integratorul lucrează la ea de la 13:56); o citesc când apare.
- Deci, după nota centrului: doar (1), fără nimic nou; primele 10 și predările trecerii 5 rămân valabile. Z9-1, Z9-2, Z7-3, R4-2, R5-1 tot neaplicate.

## Trecerea 7 — 2026-12-24 15:28–15:38 · OS `main` tot la `4022d32b`
Predicția: `PREDICTIE-9.md` (4 / 4 DA). Brațul B (L2, L5), K2 / K5, T5: nimic nou în `main` (`git log 4022d32b..origin/main` gol).
- **(1) Legări:** două noi, `verifica-pachet` (`antrenare verifica-pachet`) și `note-r4` (`run note-r4`) → `LEGARI-CITITE.md`, trecerea 7. Toate opt se
  aplică pe `4022d32b` și se compilează (nucleul 0 erori / 44, programele 0 erori). Citite tot; punctele cerute de integrator verificate: căile,
  citirea scurtă, antetul ca pe Linux, nimic scris; `leaks` = `scurgeri::principal`, fără `.part` pe drumurile de eroare, „lipsă” doar la `E_NOT_FOUND`.
  Proba pe procesor: `reparatii-5/verificari-vp/` (sumele pe bucăți 2 000 / 2 000, `start_head` 73 / 73). **Nimic cu pierdere de date.**
  Mărunte: VP-1, VP-2 (lent, de știut înaintea nopții B), NR-1, NR-2.
- Z9-1, Z9-2, Z7-3, R4-2, R5-1, DS-1: tot neaplicate în `main`.

### Primele 10, acum (neschimbate)
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R6-1** · 8. **DS-1** · 9. **R5-3** · 10. **R5-1**.
(Apoi: PK-2, R5-2, SC-2, EC1-2, R6-2, R6-3, DS-2, SC-1, NR-1, IN-1, DS-3, VP-2, NR-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 7 — `verifica-pachet` și `note-r4` citite de al doilea cititor, se pot aplica așa (`LEGARI-CITITE.md`, trecerea 7);
proba: `cargo run --release` în `reparatii-5/verificari-vp/` = `IESIRE.txt`.

## Trecerea 8 — 2026-12-24 16:28–16:45 · OS `main` **`fa2e17d0`** (de la `4022d32b`: P6-604, **P6-605 = brațul B L2 + L5**, P6-606; `8b2923cc` documente)
Predicția: `PREDICTIE-10.md` (4 / 4 DA). Proba pe procesor: `reparatii-5/verificari-605/` (bibliotecile Cyber-GPU `253b531`, ca nucleul; `IESIRE.txt`, TOATE DA).

### (2) Brațul B: L2 (forma din rețetă) și L5 (poarta) — citit tot diff-ul (`gpu_i14.rs` +132, `antrenare_mini.rs` +69)
**Bine făcut, sigur (drum urmărit de două ori):**
- `recipe_arch_513` citește forma cu același cititor strict ca restul pachetului (`KronosArgs::from_command`: opțiune necunoscută = refuz,
  ultima valoare câștigă, `--reteta` obligatoriu). Proba cu cititorul adevărat: 11 / 11 (12, 16 luate; 20, 24, alte capete, alt E, alt context,
  `--straturi=16`, fără `--reteta` refuzate). `reteta.json` verificată față de `SHA256SUMS` înainte, ca în `package_start_513`.
- Toți cei de după iau `a` cel nou: `package_start_513` (cere rețeta = `a`, apoi `start_params_513` cheile `n_straturi` … = `a`), ferestrele
  (`a.ctx`), planul, arena, oracolul, Z4-2 (din `plan0.n_params`), semnătura punctelor („straturi 16”: un punct de 12 nu se reia), modelul scos
  (`arch_of_signature`, generic). Nicio altă folosire a lui `train::M513` pe drumul nopții (căutat în tot nucleul).
- 16 straturi fără `--zone-comune` = refuz înainte de orice; `--mareste-16` peste o rețetă de 16 = refuz.
- **L5:** poarta `model_mare::budget` + `preflight` rulează la `board && pkg_start && 16 straturi`, înainte de `map_vram`, pe liberul MĂSURAT;
  `NU INCAPE` = refuz, `LA LIMITA` doar la probă. La 16 × 768, 3 × 8, zone comune: **4.793 MiB** (proba; = cifra Cyber-GPU 4.794). Bugetul
  e pe contextul 512 și în faza pe bucăți (128 de poziții): acolo e mai mare decât arena fazei 1, deci poarta judecă din faza 1 forma fazei 2
  (mai mare la A de 2,2 ori) — prudent, bine.

| # | Fișier:rând (`fa2e17d0`) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **R8-1** | `gpu_i14.rs:15441-15490` (planul la r. 15454) față de `15566` | Verificarea `--lot-513 N` (P6-208) face planul arenei pe `a` **înainte** ca L2 să-l facă de 16 straturi. La B rândul „lot 3 x 128 (--lot-513 3): arena … incap” arată arena modelului de 12: **1.807 MiB în loc de 2.321** (faza 2: 3.092 în loc de 3.957; −22 %, proba). E rândul pe care îl citește foaia B, „7. Memoria” (`e25-revizie-motor/B-PORNIRE.md`). Nu strică nimic: poarta L5 și `batch_fits` văd 16 straturi. | mărunt (citire greșită a memoriei, chiar în noaptea B) | **sigur** (cod de două ori + proba) | `reparatii-5/R8-1/reparatie.diff`: blocul L2 mutat înaintea verificării `--lot-513`. Se aplică pe `fa2e17d0`; nucleul 0 erori / 44 (= baza), build-ul de test 0 erori. Până se aplică: la B, memoria se citește din rândul „forma din reteta (L5, P6-605): poarta …”, nu din rândul `lot`. |
| R8-2 | `antrenare_mini.rs:1180` | Rândul startului scrie „196 tensori = forma #513 si a retetei” la un model de 16 straturi. | mărunt (text) | sigur | `reparatii-5/R8-1/reparatie-R8-2.diff`: „= forma retetei (16 straturi)” / „(12 straturi, #513)”. 0 erori. |
| R8-3 | `shell/auto.rs:70-73`, `gfx/console.rs:369-401`, `log.rs:130` | Banda P6-606 e desenată peste ecran, iar consola derulează tot ecranul (`scroll_up`) cu 22 px la fiecare rând nou când cursorul e jos (după pornire ecranul e plin). Primul rând după bandă e chiar al ei („ecran: randul mare … pus”, `info!` pe ecran); proba: titlul „PLACA VIDEO LUCREAZĂ” are 28 / 28 px la 0 rânduri, 26 la 1, **4 la 2, 0 la 3**. Dacă placa „îngheață” monitorul după 2–3 rânduri (de ex. „auto: [i/n] …” și primul `pe parcurs`), imaginea rămasă nu mai are titlul. | mărunt (scopul benzii, nu datele) | mecanismul: sigur; că ecranul e plin și câte rânduri vin până îngheață: probabil | în cuvinte: (1) `info!` înaintea desenului; (2) cât lucrează placa, consola derulează doar sub bandă (o zonă de derulare care începe la înălțimea benzii, 128 px) sau banda se redesenează după fiecare derulare. Proba QEMU: `screendump` după primul `pe parcurs` al lui `auto-placa`, pixeli roșii în y 20–48. |
| R8-4 | `antrenare_mini.rs:1213-1231`, `gpu_i14.rs:15571-15586` | `package_arch_513` (citirea din fișiere, sumele, refuzul „cere zonele comune”) rulează **doar pe placă**: în QEMU se încearcă numai `recipe_arch_513` pe rețete din memorie. Prima rulare a acestor rânduri va fi noaptea B (și orice rulare `--start-pachet` de 12, care trece acum tot pe aici). Riscul e mic: aceleași căutări ca `package_start_513`, care a rulat de 3 ori pe placă. | mărunt (lipsă de probă) | probabil | în cuvinte: `package_arch_513` împărțit într-o funcție pură (octeții lui `SHA256SUMS` și ai rețetei → formă / refuz) încercată în SIMULARE și cu o sumă greșită și cu 16 straturi fără zone comune. |

**P6-604 (M-1 / M-2 `pe parcurs`):** citit; nimic greșit. `GenHold` ține doar rândurile jurnalului gpu, nu raportul listei (`gpu_i6.rs:85-108`),
deci rândurile `pe parcurs` ajung pe stick pe loc; rutina e scoasă și la erori (rezultatul e păstrat, nu `?`); proba nu împinge ceasul (`progress` nu-l atinge).
**K2 / K5, T5:** nimic nou în `main`. **Tot neaplicate, dar se aplică curat pe `fa2e17d0`:** Z9-1, Z9-2, Z7-3, R4-2, R5-1 (`git apply --check`; DS-1 după `desfacere`).

### (1) Legări: `desface-parquet` și `memoria` (noi) → `LEGARI-CITITE.md`, trecerea 8. Toate zece se aplică în ordine pe `fa2e17d0` și se compilează. Nimic cu pierdere de date.

### Primele 10, acum
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R6-1** · 8. **DS-1** · 9. **R8-1** (rândul de memorie al lui B
socotit pe 12 straturi; reparația gata) · 10. **R5-3**. (Apoi: R5-1, PK-2, R5-2, SC-2, EC1-2, R8-3, R6-2, R6-3, R8-4, DS-2, SC-1, NR-1, IN-1, DS-3,
VP-2, NR-2, R8-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 8 — L2 + L5 citite de al doilea cititor: corecte pentru noaptea B; R8-1 + R8-2 (`reparatii-5/R8-1/`,
`git apply`, 0 erori), R8-3 (banda) și R8-4 (probă lipsă) în cuvinte; proba: `cargo run --release` în `reparatii-5/verificari-605/` = `IESIRE.txt`.
PREDARE → e25-revizie-motor (prin centru): la `B-PORNIRE.md` „7. Memoria”, pe `fa2e17d0` rândul de citit e „forma din reteta (L5, P6-605): poarta … = 4793 MiB …”;
rândul `lot 3 x 128 (--lot-513 3)` arată arena de 12 straturi până se aplică R8-1.

## Trecerea 9 (2026-12-24 17:34) — OS `main` la `8b2923cc`
`git log fa2e17d0..main`: doar `8b2923cc` (STATE, jurnal, coadă, `[skip ci]`) — niciun cod nou; legările integratorului neschimbate
de la 15:58 (toate citite). Predările trecerii 8 rămân valabile; R8-1 neaplicat încă.
**Nota centrului 16:45** (punctul 88.000): răspunsul în `PUNCT-88000.md` — rândurile DP (r), (b), (m), (a) pe `ca2d946` și M-1 / M-2 pe
`fa2e17d0` **nu** scriu, nu redenumesc și nu șterg `punct.ck`, acordul, modelele din `punct-513/` sau pachetul (sigur; fără `--punct-513`
nu există `ckpt_on`, iar la ≤ 26.000 de pași ar fi oricum `punct-proba.ck`); pornirea cu altă versiune de OS nu face nimic cu punctul (sigur).
Proba recomandată, doar citire: `antrenare punct-513` primul și ultimul rând al listei → același `pasul 88000` și același sha256.

## Trecerea 10 (2026-12-24 18:38) — OS `main` la `be9219b7` (P6-607: `--nefinit-unde`, Cyber-GPU `bed4c46`, rândul bugetului, repornirea cozii)
Predicția: `PREDICTIE-11.md` (scrisă înainte). Ieșit: 1 DA, 2 DA, 3 DA, **4 NU** (legarea `pachet` nu se mai aplică, vezi (1)).
Am citit tot diff-ul (`gpu_i14.rs`, `ciclu.rs`, `coada.rs`, `mod.rs`, `gpu_tur.rs`, `Cargo.*`). Siguranța sărită.

**Ce e bine (sigur, drumul urmărit de două ori):** cu `--nefinit-unde` toate locurile care scriu pe disc în `train_513_resident` sunt închise:
punctul (`save_with`) și modelul de la capăt (`write_model`) stau amândouă în blocul `ckpt_at`, iar `ckpt_at` are acum `!nf_where`; tăierea
simulată nu există pe placă (`ckpt_cut = 0`); celelalte `save_with` sunt doar în testele QEMU. Niciun pas trimis înainte (`!nf_where` la
`next_prep`). Rândul bugetului primește `losses.len()`, care la o reluare include pașii din punct: la A2 ar scrie „după pasul 90.289 din
170.000” — corect. Cuvântul e scos primul și în `board_command_form`, și în `board_test`, deci restul rândului se citește ca înainte.
Memoria: `g` + `acc` = 2 × ~368 MiB în RAM, mai puțin decât punctul obișnuit (w + m + v) care a trecut deja în aceeași rulare.
**La rândul exact din CERERE DE PROBĂ `be9219b`** (rândul Q-25 + `--nefinit-unde`, fără `antrenare punct-nou` și fără `copiaza-pachet` în
listă): semnătura e a punctului 88.000 → reia de acolo; `punct.ck`, acordul, modelele și pachetul **neatinse — sigur** (completează `PUNCT-88000.md`).

| # | Fișier:rând (`be9219b7`) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **R10-1** | `gpu_i14.rs:18147-18205`, `22237-22264`; semnătura la `22381` | Semnătura punctului conține `pasi {N}` (și rata, pachetul, fazele). Un rând cu `--nefinit-unde` care diferă de A2 cât de puțin (de ex. `--pasi-513 91000` ca „să fie scurt”) nu e refuzat pe motivul opțiunii: trece la `ckpt_513_guard`. Cu modelul punctului 88.000 scos → **pornește de la pasul 1**, fără puncte, și nu ajunge la 90.290 în `ceas 30` (o noapte de probă pierdută); cu un acord `antrenare punct-nou` pentru 88.000 → acordul e **mutat** în `…-folosit` (o scriere în `punct-513/`, exact ce nota 16:27 nu voia). Fără model și fără acord: refuz, nimic atins. | blocaj (proba pierdută) + mărunt pe disc | **sigur** (cod de două ori + modelul pe procesor) | `reparatii-5/R10-1/reparatie.diff`: cu `--nefinit-unde`, fără reluare = refuz înainte de primul pas, înaintea pazei. 0 erori / 45. Până se aplică: rândul probei = rândul tăiat, cuvânt cu cuvânt, plus `--nefinit-unde`. |
| R10-2 | `coada.rs:220-232`, `283-292` | `coada: REPORNITA dupa Q-<nr>` ridică oprirea și numărătoarea eșecurilor pentru toate rândurile ≤ `<nr>`, și pentru cele încă **nerulate**. Un număr scris prea mare (de ex. Q-28 când abia Q-25 a căzut) lasă Q-26 … Q-28 să cadă la rând fără ca coada să se oprească (proba: 2 eșecuri noi, oprita = NU). Fiecare rând rulează o singură dată, deci paguba are capăt. | mărunt | sigur (cod + modelul pe procesor) | în cuvinte: `restarted_after` folosește cel mult cel mai nou rând din fișierul de stare (`min(nr, newest)`), sau rândul repornirii e refuzat dacă `<nr>` nu a rulat încă. Proba QEMU: în `coada::self_test` 8b, `REPORNITA dupa Q-7` cu Q-6 / Q-7 nerulate, apoi două `ESUAT` → `Stopped`. |
| R10-3 | `gpu_i14.rs:20538-20543`, `22138` | Cu `--nefinit-unde`, dacă rularea se oprește din hub, raportul scrie „punctul de control scris după el”; dacă ajunge la bugetul rețetei, „ultimul punct de control = după pasul N, notat terminat”. Niciunul nu e adevărat (nu se scrie nimic). Rândul de la capăt „puncte de control scrise … 0” îl contrazice, dar cine citește doar rândul opririi se înșală. | mărunt (text) | sigur | `reparatii-5/R10-1/reparatie-R10-3.diff`. 0 erori / 45. |
| R10-4 | `gpu_i14.rs:19689-19704`, `20531`; `pierderi_ferestre.rs:192-221` | Cu `--pierderi-ferestre` în rând, jurnalul pierderilor pe fereastră se scrie și cu `--nefinit-unde` (`/disk/antrenare/pierderi-ferestre/<semnătura>/p000088001.kpf` + `semnatura.txt`, rescrise). Rândul A2 (Q-25) **nu** are `--pierderi-ferestre`, deci azi nu se întâmplă; „nimic scris” din P6-607 e adevărat doar pentru `punct-513/`. | mărunt | sigur (drumul); probabil fără efect (rândul de azi) | în cuvinte: `win_losses = None` când `nf_where`, sau propoziția din P6-607 restrânsă la „niciun punct, niciun model”. |
| R10-5 | `gpu_i14.rs:18204-18235` (Z4-2) | Cu `--nefinit-unde` se cere tot locul pentru puncte noi + model, deși nu se scrie nimic: pe un disc aproape plin proba e refuzată fără motiv. | mărunt | sigur | în cuvinte: `need = 0` când `nf_where`. |

**`--nefinit-unde` în `ciclu.rs`:** primit doar ca ultim cuvânt, o dată, cu `--pasi-513`; refuzurile au motivul (testele din `self_test`
acoperă cele trei forme greșite). Nimic greșit. **Coada (`coada.rs`, testul 8b):** fără rândul repornirii totul e ca înainte (`after = 0`
→ orice `OPRITA` ține); o repornire mai veche nu ridică o oprire mai nouă; două eșecuri noi o opresc iar — corect; singura gaură e R10-2.
**Tot neaplicate, dar se aplică curat pe `be9219b7`:** Z9-1, Z9-2, Z7-3, R4-2, R5-1, R8-1 (+ R8-2) (`git apply --check`).

### (1) Legări: `LEGARI-TOATE.md`, `aplica-toate.sh` și `aduna-pachet` (noi) → `LEGARI-CITITE.md`, trecerea 10
### Primele 10, acum
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R10-1** (o probă `--nefinit-unde` cu alt rând:
de la pasul 1 sau acordul mutat; reparația gata) · 8. **R6-1** · 9. **DS-1** · 10. **R8-1**. (Apoi: R5-3, R5-1, PK-2, R5-2, SC-2, EC1-2,
R8-3, R10-2, R6-2, R6-3, R8-4, DS-2, SC-1, NR-1, IN-1, DS-3, VP-2, NR-2, R10-3, R10-4, R10-5, R8-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 10 — P6-607 citit: corect la rândul CERERII; R10-1 + R10-3 (`reparatii-5/R10-1/`, `git apply`,
0 erori / 45), R10-2, R10-4, R10-5 în cuvinte; proba pe procesor: `cargo run --release` în `reparatii-5/R10-1/test/` = `IESIRE.txt`.
PREDARE → centru: rândul probei `--nefinit-unde` trebuie să fie rândul Q-25 **cuvânt cu cuvânt** + `--nefinit-unde` (cum e în CERERE);
lista fără `antrenare punct-nou` și fără `antrenare copiaza-pachet`.

## Trecerea 11 (2026-12-24 19:40) — OS `main` tot la `be9219b7`; legarea nouă `note-examene`; unealta `proba` (C-213)
Predicția: `PREDICTIE-12.md` (scrisă înainte). Ieșit: 1 DA, 2 DA, 3 NU (cum am prezis: NE-1), 4 DA, 5 DA pentru DP; a doua parte a lui 5
**NU**: listele unealtei sunt la literă cele ale centrului (DP 700 de octeți, M-1), nicio deosebire.
**`main`:** niciun commit nou după `be9219b7`; R10-1, R8-1, Z9-1, Z9-2, Z7-3, R4-2, R5-1 tot neaplicate.
**Nota 18:43, întrebările (2) și (3)** (completează trecerea 10, același drum din `be9219b7`):
(2) dacă NaN-ul nu apare și rularea trece de 92.000 înainte de `ceas 30`: **nu** se scrie punctul de la 92.000 — `ckpt_at` are `!nf_where`,
deci niciun `save_with` și niciun model, oricâți pași (sigur). (3) oprire de ceas: rularea e oprită de listă, pe disc nimic nou (probabil:
oprirea de ceas n-am urmărit-o a doua oară în trecerea asta); tăiere de curent: pe disc nimic nou (sigur, nu se scrie nimic pe disc în rulare);
cu `reia 2` în listă, la pornirea următoare proba **se reia din același punct 88.000** (punctul e „neterminat”, aceeași semnătură), de cel mult
2 ori, tot fără nimic scris (probabil: din descrierea lui `reluare.rs` și `auto.rs:184`; `decide` n-am urmărit-o rând cu rând); fără `reia`: INTRERUPT și lista redenumită, pe stick.
Rândul care dovedește: `puncte de control scrise in aceasta rulare: 0` + `antrenare punct-513` la început și la sfârșit, același sha256.

### (1) Legări: `note-examene` (nouă) și `pachet` (refăcută pe `be9219b7`) → `LEGARI-CITITE.md`, trecerea 11
Toate unsprezece (fără `memoria`) se aplică în ordine pe `be9219b7` (`aplica-toate.sh --doar-aplica`); **LG-1 închis**. `cargo check` al
programului `note-examene` și al nucleului cu `qemu-test`: 0 erori. `proba/fa_cazuri.py` refăcut de mine: aceleași 60 de cazuri, la octet.
Nimic cu pierdere de date (programul scrie doar `--iesire`). NE-1 (sigur, mărunt) și NE-2 (probabil, mărunt) mai jos.

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| NE-1 | `user/src/bin/note-examene.rs:130`, `134-139` (după legare) | `write_out` șterge `.part` la scrierea scurtă și la sync, dar **nu** când recitirea dă eroare de disc (`read_opt(&part)?` iese direct) și nici când redenumirea pică; la redenumirea picată, vechiul `nota.json` a fost deja șters (`remove(path)`), deci rămâne doar `nota.json.part` și mesajul numește `nota.json`, nu `.part`. Contrazice „o rulare tăiată nu lasă `.part`” din CITESTE. Nota se reface (nimic pierdut din date). | mărunt | sigur (urmărit de două ori) | în cuvinte: eroarea recitirii trecută prin `remove(&part)` ca celelalte; la redenumirea picată, mesajul spune „nota a rămas în `<iesire>.part`”. Proba QEMU: `--iesire` = un dosar existent → azi cod 4, `.part` rămas, mesajul fără `.part`. |
| NE-2 | `note-examene.rs:230-240`, `273`, `352` | Răspunsurile (`biti.jsonl`) sunt toate traduse în `Raspuns` (cu `biti`, `octeti`) **înainte** de verificarea id-ului dublu; Python verifică întâi id-ul, rând cu rând, și citește `biti` / `octeti` abia la notare. Un rând stricat (fără `biti`) în biți → aici `KeyError` (cod 1), Python `REFUZ: id dublu` sau chiar o notă, dacă rândul e al unui id care nu e în itemi. Doar pe fișiere stricate; biții vin azi din unealta de pe Windows, nu din `desface`. | mărunt | probabil (n-am rulat Python pe un astfel de caz) | în cuvinte: `answers` să ia doar `id` la indexare și `biti` / `octeti` doar pentru id-urile cerute de itemi; sau deosebirea trecută la „mai strict decât Python” în CITESTE. |

### (C-213) Unealta `proba` → `gata/economie/` (`CITESTE.md`, `proba.py`, `PROBA-AZI.txt`, `teste/`)
Pe cererile de azi dă listele centrului: DP (r)(b)(m)(a) cu `ceas 90` = **700 de octeți, ca lista de la 17:56**, și **refuzate dinainte**
(„pe disc reteta 1 are faza pe bucati: randul va fi REFUZAT pe placa”, din raportul `…-1624`, adică cu ce era în hub la 17:55); M-1 = lista de la 18:41;
NaN (`be9219b`) = Q-25 + `--nefinit-unde`, `ceas 30`, `punct-513` primul și ultimul, cu R10-1 verificat. Teste pe un hub inventat: 18 / 18.

### Primele 10, acum (neschimbate de la trecerea 10)
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R10-1** · 8. **R6-1** · 9. **DS-1** · 10. **R8-1**.
(Apoi: R5-3, R5-1, PK-2, R5-2, SC-2, EC1-2, R8-3, R10-2, R6-2, R6-3, R8-4, DS-2, NE-1, SC-1, NR-1, IN-1, DS-3, VP-2, NR-2, NE-2, R10-3, R10-4,
R10-5, R8-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 11 — `note-examene` citit (NE-1, NE-2 în cuvinte); predările trecerii 10 rămân (R10-1 + R10-3 gata de aplicat).
PREDARE → centru: unealta `proba` în `echipa-25/e25-revizie-os/gata/economie/` (`CITESTE.md`; proba: `PROBA-AZI.txt`, `teste/IESIRE.txt`).

## Trecerea 12 (2026-12-24 20:45) — OS `main` = `b04649d1` (P6-608 `638d03c3`, `--scara-513`); legarea nouă `construieste-r4`
Predicția: `PREDICTIE-13.md` — **abatere: scrisă după probe** (notat acolo); rezultatele de mai jos nu au predicție.
**Nou în `main`:** `638d03c3` (P6-608: `--scara-513 S`, Cyber-GPU `bed4c46` → `1951888`) și `b04649d1` (doar documente).
R10-1, R8-1, Z9-1, Z9-2, Z7-3, R4-2, R5-1 tot neaplicate (diferențele lor se aplică în continuare: nu ating ce schimbă P6-608).

**Rândul cererii `638d03c` (proba (b), S = 8192) și punctul 88.000:** nu atinge `punct-513/` (punctul, acordul, modelele) și nici pachetul.
Semnătura punctului (`ckpt_513_signature` + adaosurile, `gpu_i14.rs:18112-18140`) nu conține S, deci rândul = rândul (a) + două cuvinte reia
din 88.000 ca (a); `--scara-513` trece pe placă doar împreună cu `--nefinit-unde` (`ciclu.rs` la citire, `board_test` la comutator,
`gpu_i14.rs:16175` la rulare), iar cu `--nefinit-unde` nu se scrie nimic (trecerile 10–11). Refuzul de la `16175` vine înaintea căutării
punctului (`18166`) și a pazei, deci un rând greșit nu mută nici acordul. **Sigur** (citit în diferență și în fișier; restul din trecerea 10).
Ce așteaptă cererea se potrivește cu calculul: 1/(8192·4) = 3,0517578e-5, biții 0x38000000. S ajunge la toate listele, la toate cuvintele
1/(S·n) și la împărțirea normei (`gpu_i14.rs:20110`, `20218`); nicio altă constantă 16384 în drumul rulării (nici în biblioteca `1951888`).

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **R12-1** | `ciclu.rs:307`, `1218` (P6-608); `tools/verifica-rand.py` | `ciclu.rs` cheamă acum biblioteca (`nefinit::probe_scale`); copia lui `verifica-rand.py` n-o are → **nu se mai compilează: codul 2 pentru orice rând**. Pe `be9219b7` același rând e PRIMIT (0). Pică pașii CI `ci.yml:295-309` (candidatul nu iese verde) și centrul nu-și mai poate verifica rândurile (nici cu `proba`). | blocaj | **sigur** (rulat pe ambele versiuni) | `reparatii-5/R12-1/reparatie.diff`: regula în `ciclu.rs` (`scale_513_ok`, legată de bibliotecă în `self_test`) + o linie în unealtă. 0 erori / 45; unealta reparată primește rândul (b), refuză 12000 și forma fără `--nefinit-unde`; `test/`: 0 diferențe față de `probe_scale` pe 0…1.000.000. |
| **R12-2** | unealta mea `gata/economie/proba.py` (verificarea R10-1) | Pe rândul (b) unealta compara coada rândului **cu** `--scara-513 8192` cu rândul reluat și spunea greșit „semnătura punctului diferă” (R10-1) → refuz. | blocaj (al listei), al meu | **sigur** (cazul 19 pică pe unealta veche, trece pe cea nouă) | Reparat în `proba.py` (cele două cuvinte scoase înainte de comparație, ca `--nefinit-unde`); teste 19 / 19. Cu R12-1 (commit local `6e037e2b`, nepublicat) dă lista cererii: `PROBA-638d03c.txt`. |
| R12-3 | `ciclu.rs:4627` (`board_test`, textul raportului) | Rândul care descrie pasul mixt spune tot „scara erorii S = 16384 (LOSS_SCALE_513)” și la proba cu `--scara-513`; rândurile din `gpu_i14.rs` spun S cel adevărat. Cine citește doar antetul se înșală. | mărunt (text) | probabil (n-am urmărit dacă antetul apare la rândul cu `--baza`) | În cuvinte: cu `--scara-513`, antetul să spună „S de la --scara-513”. |

### (1) Legări: `construieste-r4` (nouă) → `LEGARI-CITITE.md`, trecerea 12
LG-2 (sigur, mărunt): pe `638d03c3` lanțul se oprește iar la `pachet/legare.diff` (contextul `Cargo.lock` / `Cargo.toml` cu `bed4c46`);
cu doar contextul schimbat în `1951888`, **toate 13** se aplică, `cargo check` și testele crate-urilor trec. CR-1 … CR-3 mărunte.

### Primele 10, acum
1. **Z9-1** · 2. **EC1-3** · 3. **Z9-2** · 4. **R4-2** · 5. **EC1-1** · 6. **Z7-3** · 7. **R10-1** · 8. **R12-1** (nou: unealta rândurilor și CI-ul
căzute pentru orice rând) · 9. **R6-1** · 10. **DS-1**.
(Apoi: R8-1, R12-2 (reparat la mine), R5-3, R5-1, PK-2, R5-2, SC-2, EC1-2, LG-2, R8-3, R10-2, R6-2, R6-3, R8-4, DS-2, NE-1, CR-1, SC-1, NR-1, IN-1,
DS-3, VP-2, NR-2, NE-2, R12-3, CR-2, CR-3, R10-3, R10-4, R10-5, R8-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 12 — R12-1 gata de aplicat (`reparatii-5/R12-1/`, `git apply`, 0 erori / 45, `IESIRE.txt`); R12-3 în cuvinte.
PREDARE → centru: rândul (b) nu atinge punctul 88.000 (sigur); până intră R12-1, `verifica-rand.py` / `proba` nu rulează pe `638d03c3`
(se verifică pe o copie reparată, ca în `gata/economie/PROBA-638d03c.txt`).

## Trecerea 13 — 2026-12-24 21:38 (nota centrului 21:08: punctul 88.000 fără amprentă K5)
- OS `main` nemișcat (`b04649d1`); nicio legare nouă citită în trecerea aceasta.
- Răspunsul: `PUNCT-FARA-AMPRENTA.md` (lipsește doar coada K5, sigur; calea OS-ului nou cu excepție îngustă e mai sigură; K2 și Z4-2 pot opri,
  probabil nu). Se potrivește cu `e25-revizie-motor`.
- **R14-1 (sigur, blocaj al probei de diagnostic):** `be9219b` / `b04649d1` nu poate relua niciodată punctul 88.000 (scris de `36dee32`), nici
  cu `--nefinit-unde`, care nu scrie nimic. Reparația: `reparatii-5/R14-1/` (singură sau peste R10-1), `cargo check` 0 erori, test 8 / 8.

## Trecerea 14 — 2026-12-24 22:35 — OS `main` = `49ad1288` (P6-609 `1661ffeb`: R4-2, Z9-1, Z9-2, Z7-3)
Predicția: `PREDICTIE-15.md` (scrisă înaintea primei comenzi). Doar citire și `cargo check` pe procesor; nimic în QEMU, nimic pe placă.

**(a) Au intrat reparațiile cum le-am scris? DA — sigur.** Am pus cele patru diferențe ale mele (`reparatii-4/R4-2`, `reparatii/Z9-1`, `Z9-2`,
`Z7-3`) pe `b04649d1` (părintele lui P6-609; toate se aplică) și am comparat arborele cu `1661ffeb`: în `bucati.rs`, `fs/mod.rs`, `vfs.rs`,
`randuri.rs` și în cele patru locuri `zeroed` din `gpu_i14.rs` **nicio deosebire**. Ce are P6-609 în plus e numai probă: `fat32::RENAME_CUT`
(sub `test-disc-propriu`, care nu e în construirea normală: `kernel/Cargo.toml:44`), `zeroed_self_test` (sub `qemu-test`; `HEAP_MAX + PAGE`
e refuzat în `heap.rs:217` înainte de orice mapare, deci proba nu ia memorie), cele două redenumiri tăiate din `test_own_disk`, rularea
„dinainte” din `sim_chain` și verificarea din `tools/after-auto-randuri.sh`. Nimic pierdut pe drum.
`new_run()` e chemat o singură dată în cod adevărat (`gpu_i14.rs:15403`, `if long`), ca în diferența mea.

**(b) Greșeli noi cu pierdere de date sau oprirea unei nopți:** niciuna în P6-609. Locurile rămase cu `vec![0u8; …]` în `gpu_i14.rs`
(3759, 5355, 7809, 9407, 21329) sunt mici și mărginite de zona probei (nu de arenă): nu țin de Z7-3.

**Reparațiile mele încă neaplicate, pe `49ad1288`:** R10-1, R10-3, R14-1 (peste R10-1), R12-1, R5-1, R8-1, R8-2 se aplică **toate șapte
împreună**, în ordinea aceasta; `cargo check --release` 0 erori, avertismente 45 / 116 / 108 = baza (fără trăsături / `qemu-test` /
`qemu-test,test-gpu-sim`). Sigur (rulat).

**(1) Legările lui `e25-integrator` (refăcute la 22:11):** toate 12 se aplică pe `49ad1288` cu `aplica-toate.sh --fara-qemu`; avertismente
45 / 116 / 108 = baza; testele crate-urilor trec. Detaliile: `LEGARI-CITITE.md`, trecerea 14.

| # | Fișier:rând (cu legările) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R15-1 | `user/src/bin/construieste-r4.rs:66-67`, `note-examene.rs:112-113`, `note-r4.rs:92-93` (CR-1 / NE-1 puse de integrator) | Dacă redenumirea `.part → nume` pică după ce vechiul a fost șters (sau curentul cade între cele două), mesajul spune „fișierul nou a rămas ca `X.part`”. Dar **primul lucru** al rulării următoare e `remove(&part)`: singura copie întreagă e ștearsă înainte să se scrie alta. Se reface din aceleași intrări, deci nu se pierde ceva de neînlocuit. | mărunt | sigur (urmărit în toate trei) | În cuvinte: vechiul redenumit întâi în `X.vechi`, apoi `.part → X`, apoi `X.vechi` șters (ca `bucati::write_safe`), ca numele să nu lipsească niciodată; sau, la pornire, dacă `X` lipsește și `X.part` există, mesaj în loc de ștergere. |

### Primele 10, acum (Z9-1, Z9-2, R4-2, Z7-3 ies: sunt în `main`)
1. **R14-1** (proba de diagnostic NaN nu poate relua punctul 88.000) · 2. **EC1-3** · 3. **R10-1** · 4. **R12-1** · 5. **R6-1** · 6. **R8-1** ·
7. **EC1-1** (acum în legarea `note-ec1`) · 8. **DS-1** (acum în legarea `desfacere`) · 9. **R5-3** · 10. **R5-1**.
(Apoi: PK-2 (în legarea `pachet`), R5-2, SC-2, EC1-2, R8-3, R10-2, R6-2, R6-3, R8-4, DS-2, NE-1, CR-1, R15-1, SC-1, NR-1, IN-1, DS-3, VP-2, NR-2,
NE-2, R12-3, CR-2, CR-3, R10-3, R10-4, R10-5, R8-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 14 — P6-609 verificat (cele patru reparații întregi); de aplicat, în ordine, pe `49ad1288`:
`reparatii-5/R10-1/reparatie.diff`, `R10-1/reparatie-R10-3.diff`, `R14-1/reparatie-peste-R10-1.diff`, `R12-1/reparatie.diff`,
`R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff` (`git apply`; 0 erori, avertismentele bazei).

## Trecerea 15 — 2026-12-24 23:38 — OS `main` tot `49ad1288`; reparația R15-1 a lui `e25-integrator` (23:08)
Predicția: `PREDICTIE-16.md` (scrisă înaintea primei comenzi). Doar citire, `cargo check` și un model pe procesor; nimic în QEMU, nimic pe placă.
- `main` nu s-a mișcat: cele 7 reparații ale mele rămân de aplicat, neschimbate (trecerea 14).
- **Legările (22:55) + R15-1:** `aplica-toate.sh --fara-qemu --cu-memoria` pe `49ad1288`: TOATE TREC, 13 legări; apoi
  `legari/reparatii/R15-1/reparatie.diff` se aplică și `cargo check --release` în `user/` dă **0 erori, niciun avertisment** în cele trei
  programe (ce integratorul n-a putut rula). Proba lui pe Linux (`repede`) dă la mine aceleași cifre ca la el. Logica R15-1 urmărită de două ori: o copie întreagă după fiecare pas, **dacă o redenumire e
  întreagă sau deloc** — exact presupunerea probei ei. Pe discul OS-ului nu e așa:

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R16-1 | `kernel/src/fs/fat32.rs:991-1012` (`remove`), cu `rename` 1016-1050; în `user/`: `note-r4.rs`, `note-examene.rs`, `construieste-r4.rs` (`remove(&part)` primul) | Tăiere de curent între cele două goliri ale lui `rename(X.part → X)` → un fișier cu două nume. Rularea următoare face `remove(X.part)`, care eliberează **și** datele lui `X`; apoi fișierul nou le reia, iar `remove(X)` eliberează lanțul celui nou. Model: legările de azi **3 din 29** stări rele (`X` pe aceleași clustere cu un fișier scris după), cu R15-1 **3 din 34** (`X` spre clustere libere). Pe același disc poate atinge și alt fișier (de exemplu un raport). E mecanismul Z9-3, pe un drum nou; nucleul se apără doar în `recover` (Z9-1). | pierdere de date, rară (fereastra unei redenumiri) | sigur pentru mecanism (urmărit de două ori + model); probabil pentru atingerea altui fișier pe placă (depinde de ordinea alocării) | `reparatii-5/R16-1/reparatie.diff`: `remove` nu eliberează lanțul când alt nume de fișier din același dosar are același prim cluster. 0 erori, 45 / 116 / 108; testul `R16-1/test/` pică azi, trece reparat (`IESIRE.txt`). |
| R16-2 | `legari/reparatii/R15-1/reparatie.diff`, `if n < 0 {` după `rename(&part, path)` (toate trei) | Fără fișier vechi (`there < 0`), dacă redenumirea `.part → X` pică, `.part` (întreg, recitit) e acum **șters**; înainte rămânea, cu numele spus. Se reface rulând din nou; mesajul nu mai spune unde e. | mărunt | sigur | În cuvinte: păstrat `.part` și mesajul vechi când `there < 0`, ori scris în `CITESTE` că s-a schimbat. |

### Primele 10, acum
1. **R14-1** · 2. **EC1-3** · 3. **R10-1** · 4. **R12-1** · 5. **R16-1** (nou) · 6. **R6-1** · 7. **R8-1** · 8. **EC1-1** (în legarea `note-ec1`) ·
9. **DS-1** (în legarea `desfacere`) · 10. **R5-3**.
(Apoi: R5-1, PK-2, R5-2, SC-2, EC1-2, R8-3, R10-2, R6-2, R6-3, R8-4, DS-2, NE-1, CR-1, R15-1 (reparat de integrator, se sprijină pe R16-1), R16-2,
SC-1, NR-1, IN-1, DS-3, VP-2, NR-2, NE-2, R12-3, CR-2, CR-3, R10-3, R10-4, R10-5, R8-2, VP-1, R5-5, TC-1.)

PREDARE → cyber-universe: trecerea 15 — de aplicat pe `49ad1288`, în ordine: cele șapte din trecerea 14, apoi `reparatii-5/R16-1/reparatie.diff`
(toate opt se aplică împreună, 0 erori); proba QEMU propusă în `R16-1/CITESTE.md`.
PREDARE → e25-integrator: R15-1 citit și compilat pe OS; se sprijină pe R16-1 (în nucleu); R16-2 mărunt.

## Trecerea 16 — 2026-12-25 00:34 — OS `main` tot `49ad1288`; legările cu R15-1 + R16-2 ale lui `e25-integrator` (00:09)
Predicția: `PREDICTIE-17.md` (scrisă înaintea primei comenzi; 4 din 4). Doar citire, `cargo check` și proba lui pe procesor; nimic în QEMU, nimic pe placă.
- `main` nu s-a mișcat: cele opt reparații (trecerea 15) rămân de aplicat, neschimbate.
- **Răspuns la întrebarea 1 a integratorului** (`LEGARI-TOATE.md`, a patra tură): pe o clonă `49ad1288` + `reparatii-5/R16-1/reparatie.diff` (cu commit),
  `aplica-toate.sh <hub> <OS> --fara-qemu --cu-memoria`: **TOATE TREC, 13 legări**, avertismente 45 / 116 / 108 = baza, `user/` 0 erori, niciun
  avertisment în `note-r4`, `note-examene`, `construieste-r4` (forma finală, cu R16-2); scriptul nu mai scrie `ATENTIE: R16-1` când ea e pusă. 130 s.
- **R16-2 închis:** funcția de scriere urmărită de două ori, aceeași în toate trei (diferă doar textul de eroare și golirea dosarului la capăt, care la
  `construieste-r4` e `sync(dest)` după toate fișierele). Fără fișier vechi, la redenumirea picată `.part` rămâne și mesajul îi spune numele.
  Cu R16-1 în nucleu, tăierile din mijlocul celor trei redenumiri (`X → X.vechi`, `X.part → X`, `X.vechi → X` la pornire) lasă două nume pe un lanț,
  iar `remove`-urile de după (`.part`, `.vechi`) șterg doar numele: nicio stare fără copie întreagă (sigur, drum urmărit de două ori).
  Proba lui pe Linux (`proba/ruleaza.sh … repede`, 18 s) dă la mine aceleași cifre: nou + R16-1 0 din 123 disc stricat, 0 din 735 fără copie; martorul vechi 21 din 432.
- **DS-2, DP-1, AP-1, VP-1** (scrise de integrator, cerute de el la recitire): corecte, fără observații.
  DS-2: `.part` șterse după refuzul „exista deja” și înaintea locului liber (`desface.rs` 218-221). DP-1: `definition_level_encoding` = câmpul 3 al
  antetului v1, refuz cu nume dacă ≠ 3 (RLE). AP-1: refuzul spune `.incomplet` și „alege alt dosar”. VP-1: `/` rămâne `/` (`folder_arg`).

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R17-1 | `user/src/bin/construieste-r4.rs` `write_file`, `remove(&part)` la început (la fel în `note-r4`, `note-examene`) | Cazul R16-2 (nu exista fișier vechi, redenumirea `.part → X` a picat): `.part` păstrat e singura copie, iar rularea următoare îl șterge prima, înainte să scrie noul `.part`. Dacă și ea cade înainte de redenumire, nu rămâne nicio copie — dar fișierul e o ieșire refăcută din aceleași intrări, iar mesajul primei rulări a spus numele. | mărunt | sigur (mecanismul) | Niciuna cerută; de scris în `CITESTE` „mutați `.part` dacă îl vreți păstrat”. |

### Primele 10, acum (neschimbate)
1. **R14-1** · 2. **EC1-3** · 3. **R10-1** · 4. **R12-1** · 5. **R16-1** · 6. **R6-1** · 7. **R8-1** · 8. **EC1-1** (în legarea `note-ec1`) ·
9. **DS-1** (în legarea `desfacere`) · 10. **R5-3**. (R16-2 iese: închis în legări. R17-1 la coadă.)

PREDARE → cyber-universe: trecerea 16 — neschimbat față de trecerea 15: pe `49ad1288`, în ordine, cele opt reparații (`R16-1` ultima), apoi
`aplica-toate.sh` (probat aici pe exact această ordine, TOATE TREC). Rămâne doar QEMU: `tools/test.sh note-r4 note-examene construieste-r4` + proba din `R16-1/CITESTE.md`.
PREDARE → e25-integrator: întrebarea 1 — da, trece pe `49ad1288` + R16-1; R16-2 închis; DS-2, DP-1, AP-1, VP-1 fără observații; R17-1 mărunt.

## Trecerea 17 — 2026-12-25 01:28–01:29 — OS `main` tot `49ad1288`
- `git log 49ad1288..origin/main` gol: cele opt reparații predate la trecerea 16 tot neaplicate; nimic din K2 / T5.
- Legările lui `e25-integrator`: neschimbate de la 00:09 (citite și probate în trecerea 16); integratorul e `ocupat` de la 00:57 (tura 4). `telecomanda/` neschimbată de la 12:59.
- Nicio notă nouă a centrului în `SARCINA.md` (ultima 21:08, răspunsă în trecerea 13). Deci, după nota de la 08:53: doar (1), fără nimic nou; trecere scurtă, ca să nu ard consum (C-213).
- Primele 10 și predarea trecerii 16 rămân valabile, neschimbate.

## Trecerea 18 — 2026-12-25 02:28–02:30 — OS `main` tot `49ad1288`; al doilea cititor pentru proba QEMU a lui R16-1 (`e25-integrator`, tura 5)
- `git log 49ad1288..origin/main` gol: cele opt reparații tot neaplicate; nimic din K2 / T5. Nicio notă nouă a centrului (ultima 21:08). Predicția: `PREDICTIE-19.md` (4 din 4).
- **Citit:** `e25-integrator/legari/reparatii/R16-1-qemu/proba.diff` (un bloc în `test_own_disk`, `kernel/src/main.rs`, doar sub `test-disc-propriu`, + rândul
  așteptat al scenariului `disc-propriu` din `tests/scenarios.txt`). Se aplică pe `49ad1288` + cele opt (ordinea din stare); `cargo check --release
  --features test-disc-propriu` în `kernel/`: 0 erori, avertismente 117 = aceeași bază fără probă.
- **Corectă față de `R16-1/CITESTE.md` (sigur, drum urmărit de două ori):** `RENAME_CUT = 2` oprește `rename` după ce numele nou are mărimea și a fost golit,
  cu numele vechi încă acolo (`fat32.rs` 1039-1045 la `49ad1288`) — exact starea „două nume pe un lanț”; `rename_cut_at(1)` nu se declanșează (valoarea e 2, se pune 0 o singură dată).
  Fișierul de 20.000 de octeți are mai multe clustere, deci martorul se vede imediat: fără R16-1, `free_chain` pune 0 în FAT, iar `next` (191-203) întoarce
  `None` pentru 0 → `read_all(a)` iese scurt la prima verificare de după `remove` — se potrivește cu căderea raportată de integrator. Ordinea rândurilor
  `info!` = ordinea din rândul așteptat al scenariului. `r16a.txt` și `r16b.bin` sunt șterse la capăt: nu schimbă verificările care urmează (`flush_all`, `self_check`).
- **Lipsuri (mărunte, nu cer reparație):** fără `fsck.fat -n` (discul pornește cu `snapshot=on`; integratorul o spune); doar ordinea „`.part` șters primul”
  — R16-1 e simetrică în cod (orice alt nume din dosar cu același prim cluster), dar ordinea inversă (`remove(a)` întâi, `.part` rămas) nu e probată.

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R18-1 | `R16-1-qemu/proba.diff` (blocul R16-1 din `test_own_disk`) | Proba acoperă doar ștergerea lui `.part`; dacă cineva ar schimba mai târziu R16-1 să caute doar nume cu sufix, ordinea inversă (numele bun șters primul, din greșeală sau de un program) n-ar mai fi prinsă de niciun test. Azi nu se pierde nimic. | mărunt | sigur (ce acoperă proba) | Opțional: încă două rânduri — a doua tăiere la treapta 2, `remove(a)` întâi, apoi `read_all(part)` neschimbat după un fișier nou. |

### Primele 10, acum (neschimbate)
1. **R14-1** · 2. **EC1-3** · 3. **R10-1** · 4. **R12-1** · 5. **R16-1** · 6. **R6-1** · 7. **R8-1** · 8. **EC1-1** · 9. **DS-1** · 10. **R5-3**. (R17-1, R18-1 la coadă.)

PREDARE → cyber-universe: neschimbat — pe `49ad1288`, în ordine, cele opt reparații (`R16-1` ultima), apoi `aplica-toate.sh`; proba QEMU a lui R16-1 e acum
gata scrisă de integrator (`e25-integrator/legari/reparatii/R16-1-qemu/proba.diff`, citită aici: corectă, se aplică, compilează). QEMU rulat doar de integrator (cloud).
PREDARE → e25-integrator: proba R16-1 citită — corectă; R18-1 opțional (ordinea inversă).

## Trecerea 19 — 2026-12-25 03:29–03:38 — OS `main` = `432463b0` (P6-610: CI roșu, `verifica-rand.py` + `--scara-513`)
Predicția: `PREDICTIE-20.md` (scrisă înaintea primei comenzi; 3 din 4 — R12-1 n-a intrat ca atare). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă.
- **Nou în `main`:** doar `432463b0` (P6-610): `tools/verifica-rand.py` copiază acum `probe_scale` (+ `S_MIN`, `LOSS_SCALE_513`) din biblioteca
  Cyber-GPU de la commitul fixat în `kernel/Cargo.toml` (`1951888`), în loc să se bazeze pe o regulă scrisă a doua oară. Nucleul neatins.
- **Verificat (sigur, rulat):** pe 10 rânduri, răspunsurile sunt aceleași ca ale reparației mele R12-1 (`reparatii-5/R12-1/IESIRE.txt`):
  `--scara-513` 1024 / 8192 / 16384 PRIMITE; 0 / 512 / 12000 / 32768 și `--scara-513` fără `--nefinit-unde` REFUZATE, cu motivul; rândul vechi din CI PRIMIT.
  Pasul întreg din `ci.yml` (jobul `stick`, rândurile 293-330) rulat local pe `432463b0`: **trece** (cod 0).
- **R12-1 închis de P6-610, pe alt drum, cu același efect** (sigur). Diferența mea R12-1 se mai aplică peste P6-610 și nici nu strică nimic
  (pasul CI trece și cu ea), dar e de prisos: **o scot din lanț**. Drumul P6-610 e chiar mai bun: o singură regulă, cea din bibliotecă.
- **Lanțul nou, șapte reparații** pe `432463b0`, în ordine: `R10-1/reparatie.diff`, `R10-1/reparatie-R10-3.diff`, `R14-1/reparatie-peste-R10-1.diff`,
  `R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff`, `R16-1/reparatie.diff`: toate se aplică; `cargo check --release` 0 erori,
  45 avertismente (= baza); pasul CI `stick` trece; apoi `e25-integrator/legari/aplica-toate.sh --fara-qemu --cu-memoria`: **TOATE TREC, 13 legări**,
  45 / 116 / 108, `user/` 0 erori, testele crate-urilor 0 pică (105 s). Proba QEMU `R16-1-qemu/proba.diff` se aplică și ea peste lanț.
- **R14-1:** sesiunea OS îl pune acum (P6-611, `ocupat` din 02:38). Când intră, îl citesc față de `R14-1/CITESTE.md` (trecerea următoare).

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R19-1 | `tools/verifica-rand.py` `nefinit_mod` (glob `cyber-gpu-*/<rev>/`) | Cargo numește dosarul copiei după hash-ul scurt al commitului (azi 7 semne, la fel ca `rev = "1951888"`). Dacă cineva fixează biblioteca cu hash-ul întreg (sau cu 8+ semne), dosarul nu se mai potrivește, `cargo fetch` nu ajută și unealta iese cu codul 2 („biblioteca nu se găsește”) pentru orice rând: CI roșu din nou, deși nimic nu e greșit. Nu primește niciodată greșit. | mărunt (blocaj zgomotos) | probabil (numele dosarului nu l-am probat cu un hash lung) | Caută dosarul al cărui nume e început al lui `rev` sau invers (sau ia hash-ul întreg din `Cargo.lock`). |

### Primele 10, acum
1. **R14-1** · 2. **EC1-3** · 3. **R10-1** · 4. **R16-1** · 5. **R6-1** · 6. **R8-1** · 7. **EC1-1** · 8. **DS-1** · 9. **R5-3** · 10. **R5-1**.
(R12-1 iese: închis de P6-610. R17-1, R18-1, R19-1 la coadă.)

PREDARE → cyber-universe: pe `432463b0`, în ordine, cele **șapte** reparații de mai sus (fără R12-1, de prisos după P6-610), apoi `aplica-toate.sh`
(probat aici pe exact această ordine, TOATE TREC). Dacă R14-1 intră în `main` prin P6-611, al treilea fișier din listă se sare. R19-1 opțional.

## Trecerea 20 — 2026-12-25 04:28–04:40 — OS `main` = `09b9240d` (P6-611 `39556887`: R14-1 + R10-1 + R10-3); EC1-3 al lui `e25-integrator`
Predicția: `PREDICTIE-21.md` (scrisă înaintea primei comenzi; (5) adăugată înainte să citesc `ec1_reluare.rs`; 5 din 5). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă.
- **P6-611 = reparațiile mele, la octet (sigur, rulat):** `432463b0` + `R10-1/reparatie.diff` + `R10-1/reparatie-R10-3.diff` + `R14-1/reparatie-peste-R10-1.diff`
  dă `kernel/` identic cu `39556887`. Restul: scenariul `-513-nefinit` refăcut în trei rulări (refuz fără punct, pană după pasul 3, reluare din 2 cu NaN la 3 și 0 puncte),
  cum cere R10-1. Cazul R14-1 (punct fără amprentă) e doar în proba de sine de la `boot`, cum l-am scris. Cele trei ies din lanț.
- **Lanțul rămas, patru:** `R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff`, `R16-1/reparatie.diff` pe `09b9240d`: se aplică; apoi
  `aplica-toate.sh --fara-qemu --cu-memoria`: **TOATE TREC, 13 legări**, 45 / 116 / 108 = baza, `user/` 0 erori (12 avertismente), 111 s — la fel ca tura 7 a integratorului.
- **CEREREA DE PROBĂ `3955688`, „cine a scris punctul și ce cere cel care îl citește”:** scris de `36dee32` (fără amprenta K5). Cititorul (`ckpt_513_find` cu `nf_where`)
  cere: punctul fără amprentă, semnătura lui = cea a rândului de azi fără amprentă, același start, fără `oprit`, plus pasul, mărimile, K2 și locul pe disc (Z4-2).
  Rândul cererii = rândul `be9219b` neschimbat, iar refuzul de la 21:02 a ieșit din ramura „fără amprentă, restul egal” → semnătura se potrivește (**sigur**, ca în
  `PUNCT-FARA-AMPRENTA.md`). **Proba (b) `--scara-513 8192` pe același punct (sigur, citit de două ori):** semnătura (`ckpt_513_signature` + adaosurile de la r. 18140–18187)
  nu are S, iar `--scara-513` e primit doar cu `--nefinit-unde` (r. 16206) → același punct e primit și la (b), tot fără nicio scriere. Rămân „probabil”: K2 și Z4-2 (~1,7 GiB).
- **EC1-3 (`note-ec1/legare.diff`), al doilea cititor:** logica reluării corectă (sigur; model pe procesor 300 / 300 cu tăieri, scrieri rupte și biți stricați), vezi
  `LEGARI-CITITE.md`. Două constatări:

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R20-1 | `user/src/ec1.rs` r. 286 (cheia `of`) → `ec1_reluare.rs` `Journal::open` | Notarea tăiată de ceas pe OS-ul A; pe stick vine OS-ul B cu alt `kgr.rs` / alt `gpu-compute`; același rând ia toate răspunsurile lui A din jurnal (cheia are doar modelul, manifestul, lista și modul) → nota amestecă două motoare, cu un singur semn: „reluata: N rezultate”. Ștergerea de mână a `.partial`-urilor nu o face nicio listă. | rezultat greșit tăcut (rar) | mecanism sigur; cât de des schimbă un motor nou un răspuns: probabil rar | `reparatii-5/R20-1/`: amprenta surselor programelor + `Cargo.lock` în `build.rs`, un rând `motor <amprenta>` în cheie. Model: azi 0 / 50, reparat 50 / 50. `cargo check` 0 erori, 12 = baza; se aplică și peste lanț + 13 legări. |
| R20-2 | `user/src/ec1.rs` r. 251 și 396 | O tăiere între `rename` + `sync` și `journal.remove()` lasă `.partial`-urile (cu răspunsuri, ca numere de simboluri) lângă raport pentru totdeauna: rularea următoare iese la „exista deja” înainte să deschidă jurnalul. | mărunt | sigur | Un rând la „exista deja” care le numește ca de șters (sau ștergerea lor, dacă biblioteca are listarea dosarului). |

### Primele 10, acum
1. **EC1-3** (acum cu reluare în legare; rămâne „nu împinge ceasul” — a se pune singur într-o listă cu `ceas 120`) · 2. **R16-1** · 3. **R6-1** · 4. **R8-1** · 5. **EC1-1** · 6. **DS-1** · 7. **R5-3** · 8. **R5-1** · 9. **R20-1** · 10. **R8-2**.
(R14-1 și R10-1 ies: în `main` prin P6-611. R17-1, R18-1, R19-1, R20-2 la coadă.)

PREDARE → cyber-universe: pe `09b9240d`, în ordine, cele **patru** rămase (`R5-1`, `R8-1`, `R8-1/reparatie-R8-2.diff`, `R16-1`, sub `echipa-25/e25-revizie-os/reparatii-5/`), apoi
`aplica-toate.sh` (probat aici, TOATE TREC); după `note-ec1/legare.diff`, `reparatii-5/R20-1/reparatie.diff` (`git apply`; proba: `tools/test.sh kronos-note-ec1`).
PREDARE → e25-integrator: EC1-3 citit — corect; R20-1 cu reparația peste legare, R20-2 mărunt (`LEGARI-CITITE.md`, trecerea 20).

## Trecerea 21 — 2026-12-25 05:29–05:45 — OS `main` tot `09b9240d`; `note-ec1` în forma turei 8 a lui `e25-integrator`
Predicția: `PREDICTIE-22.md` (scrisă înaintea primei comenzi; 5 din 5). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă.
- **`main` nemișcat** (`git log 09b9240d..main` gol). `stare/cyber-universe.md` tot cea de la 04:00; nicio CERERE DE PROBĂ nouă.
- **Lanțul de patru + legările pe `09b9240d`:** R5-1, R8-1, R8-2, R16-1 se aplică; `aplica-toate.sh --fara-qemu`: **TOATE TREC, 12 legări** (cu `note-ec1` nou),
  45 / 116 / 108 = baza, `user/` 0 erori (12 avertismente); `memoria` se aplică peste (`--check`).
- **R20-1 în `note-ec1`, la octet** (sigur); R20-2 corect. `write_whole` corect pe drumul obișnuit (sigur). Proba integratorului refăcută aici: 4.608 / 4.608.
- **O constatare nouă** (detalii: `LEGARI-CITITE.md`, trecerea 21):

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R21-1 | `user/src/ec1.rs` (legarea, r. ~378, `stat(&twenty_path) < 0`) + `kernel/src/fs/fat32.rs` `rename` (`add_entry` cu mărimea 0, apoi `update_entry`) | O tăiere de curent între cele două scrieri ale redenumirii `20_raspunsuri_<m>.md.part` → `…md` lasă numele nou cu 0 octeți. Rularea următoare îl vede „existent, cu ALTE răspunsuri”, nu-l mai scrie, raportul iese fără `douazeci`; fișierul rămâne gol pentru totdeauna. Nicio notă pierdută (toate sunt în raport). | mărunt (rar) | mecanism sigur (proba de sine Z9-1 (2) a OS-ului arată starea; drumul din `ec1.rs` urmărit de două ori) | `reparatii-5/R21-1/`: un fișier al celor 20 gol se șterge și se scrie din nou (5 rânduri). Probă pe procesor: azi 4.607 / 4.608 (1 gol), reparat 4.608 / 4.608; `cargo check` 0 erori, 12 = baza. **Cere R16-1 întâi.** |

### Primele 10, acum (neschimbate la vârf; R20-1 iese: în legare)
1. **EC1-3** (rămâne „nu împinge ceasul”: singur într-o listă cu `ceas 120`) · 2. **R16-1** (acum și condiția lui R21-1 și a ramurii „era gol” din `note-ec1`) · 3. **R6-1** · 4. **R8-1** ·
5. **EC1-1** · 6. **DS-1** · 7. **R5-3** · 8. **R5-1** · 9. **R8-2** · 10. **R21-1**.
(R17-1, R18-1, R19-1 la coadă; R20-2 închis în legare.)

PREDARE → cyber-universe: pe `09b9240d`, în ordine: `R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff`, `R16-1/reparatie.diff` (sub
`echipa-25/e25-revizie-os/reparatii-5/`), apoi `e25-integrator/legari/aplica-toate.sh` (probat aici, TOATE TREC); după legări, opțional `reparatii-5/R21-1/reparatie.diff`
(proba: `tools/test.sh kronos-note-ec1`). `R20-1/reparatie.diff` **nu** se mai pune separat (e în `note-ec1`).
PREDARE → e25-integrator: `note-ec1` tura 8 citit — R20-1 la octet, `write_whole` corect; R21-1 (cele 20 goale după o redenumire tăiată) cu reparația și
lărgirea probei voastre (`reparatii-5/R21-1/proba-fat32.diff`); întrebarea 2: R16-1 întâi, da.

## Trecerea 22 — 2026-12-25 06:28–06:45 — OS `main` = `767590ae` (P6-612 `8da513c4`: `--rata-pe-pas`); `note-ec1` + `desfacere` în tura 9 a lui `e25-integrator`
Predicția: `PREDICTIE-23.md` (scrisă înaintea citirii codului). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă.
- **P6-612 citit întreg** (`gpu_i14.rs`, `gpu_tur.rs`, `ciclu.rs`, `shell/mod.rs`, scenariul `-513-rata-pas`). Pasul k ia rata de la (k − 1) × 0,275 s
  (`prepare(k)`: `c.at(k × LR_STEP_S_513)`, k de la 0; r. 18731) și oprirea la buget e `pași făcuți × 0,275 ≥ sfârșitul` (r. 18707): **sigur** (urmărit de două ori).
  Aceeași rețetă (`reteta.json` din S230, doar citită) → aceleași rate la M / Z / O, **sigur**. Steagul se pune la fiecare rând (r. 4107) și se stinge la capăt (r. 4908).
- **Rândurile cererii `8da513c` (M / Z / O) nu ating punctul 88.000, acordul, modelele sau pachetul — sigur.** Fără `--punct-513`: `ckpt_every = 0` →
  `ckpt_off_why = Some("")` → `ckpt_on = false` → `ckpt_at` fals la orice pas, deci nici punct, nici modelul de la capăt (se scrie doar în blocul punctului,
  r. 18127–18136, 18538, 20318). `--rata-pe-pas` nu adaugă nicio scriere. **Cine a scris ce citește proba:** pachetul S230 (pus de `copiaza-pachet`, citit de
  `--start-pachet` și `--rata-kronos`), la fel ca la V4 de la 21:33 (`be9219b`), care a rulat pe S230 fără refuz; fără `--ferestre-pachet`, deci paza „faza pe bucăți”
  (`package_windows_513`) nu e pe drum. Punctul nu e citit deloc.
- `tools/verifica-rand.py` (copiază codul lui `ciclu.rs`) primește M / Z / O și refuză ce trebuie (verificat aici: 6 primite, `--faza-bucati … --rata-pe-pas` refuzat cu motiv).
- **`ceas`** e unul pe toată lista (`auto.rs` r. 542: ultimul `ceas N` câștigă). La V4 cele trei rânduri + două `punct-513` au ținut 18 min → încap în `ceas 30` (cifra din `REZULTAT.md` V4).
- **Lanțul de patru + legările pe `767590ae`:** R5-1, R8-1, R8-2, R16-1 se aplică; `aplica-toate.sh --fara-qemu`: **TOATE TREC, 12 legări**, 45 / 116 / 108 = baza,
  `user/` 0 erori (12 avertismente), 123 s. **R21-1 e în `note-ec1` la octet** (tura 9) → nu se mai pune separat.
- **`desfacere` tura 9** (aceeași reparație R21-1 la `desface`): corectă — un nume bun cu 0 octeți (manifestul cere > 0) se șterge, apoi tot refuzul „există deja” de dinainte,
  cu mesaj mai clar la „unul există, altul lipsește”; `.part`-urile vechi se șterg înainte de scriere (r. 230). „probabil” (citit o dată), nimic de reparat.

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R22-1 | `gata/economie/proba.py` (unealta mea, `os_sources`) | De la P6-610 (`432463b0`) `verifica-rand.py` citește `kernel/Cargo.toml` (versiunea bibliotecii Cyber-GPU, `probe_scale`); `proba` nu-l copia → pe orice OS de azi fiecare rând ieșea „nu a fost judecat” și `antrenare punct-513` „nu e pe lista albă”: unealta refuza tot (pe `8da513c`: lista nu ieșea). | lent (centrul face lista de mână) | sigur (testul 19 pe `8da513c4`: pică azi, trece reparat) | reparat în `gata/economie/proba.py`: copiază și `kernel/Cargo.toml`, `Cargo.lock`. |
| R22-2 | `gata/economie/proba.py` (`rows_of`) | Cererea `8da513c` scrie „(Z) același cu `--zone-comune` înainte de `--rata-pe-pas`”; unealta știa doar „același + …” → „cererea nu are rândul (Z)”. | lent | sigur | reparat: „același cu X înainte de Y” pune X înaintea capătului Y (altfel refuz cu motiv). Testul 20 nou; **20 / 20 trec** (`gata/economie/teste/IESIRE.txt`). |
| R22-3 | `kernel/src/drivers/gpu_i14.rs` r. 20280 și 20629 | Cu `--rata-pe-pas`, rândul „pierderea medie pe minut” (P6-574, „ceasul rețetei”) e socotit tot pe ceasul de perete: la M și O (aceleași rate) iese alt rând. La 200 de pași nu se vede (55 s, minutul 5 neatins); la `--pasi-513 2000` (primit) da. Nicio pierdere. | mărunt | sigur (mecanism) | `reparatii-5/R22-3/reparatie.diff` (2 rânduri): minutul pe ceasul pașilor când e `--rata-pe-pas`. Probă pe procesor (`test/proba.sh`, `Minutes513` scos din sursă): azi M ≠ O (220 / 222 pași în minutul 5), reparat la fel; `cargo check` 0 erori, 45 / 108 = baza. |

**Lista pentru cererea `8da513c` (M / Z / O), scoasă de `proba` reparată:** `ceas 30` · `antrenare punct-513` · M · Z · O · `antrenare punct-513`, LF, **511 octeți,
sha256 `ac6f3e06daeba546115d72f1565732d8294a5b1b1e830357f0b34759a8a837dc`**; toate trei PRIMIT de `ciclu.rs` din `8da513c4`; nimic oprit (`gata/economie/PROBA-8da513c.txt`).

### Primele 10, acum (neschimbate la vârf; R21-1 iese: în legare)
1. **EC1-3** · 2. **R16-1** · 3. **R6-1** · 4. **R8-1** · 5. **EC1-1** · 6. **DS-1** · 7. **R5-3** · 8. **R5-1** · 9. **R8-2** · 10. **R22-3**.
(R17-1, R18-1, R19-1 la coadă.)

PREDARE → cyber-universe: pe `767590ae`, în ordine: `R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff`, `R16-1/reparatie.diff` (sub
`echipa-25/e25-revizie-os/reparatii-5/`), apoi `e25-integrator/legari/aplica-toate.sh` (probat aici, TOATE TREC); opțional `R22-3/reparatie.diff` (se aplică singur pe `767590ae`).
`R20-1` și `R21-1` **nu** se mai pun separat (sunt în `note-ec1`).
PREDARE → centru: unealta `proba` reparată (R22-1, R22-2); pe `8da513c` dă lista de mai sus. Rândurile M / Z / O nu ating punctul 88.000 (sigur).

## Trecerea 23 — 2026-12-25 07:27–07:32 — OS `main` tot `767590ae` (trecere scurtă)
- `git log 767590ae..origin/main` gol: lanțul de patru + legările, predate la trecerea 22, tot neaplicate; nimic din K2 / T5.
- Legările lui `e25-integrator`: neschimbate de la tura 9 (06:16, citită la trecerea 22); tura 10 (06:57) a scris doar `LEGARI-TOATE.md`. Integratorul e oprit de Adrian (06:57, `echipa-25/PLAN.md`).
- **Proba de pe placă acum** (diagnosticul NaN pe `cand-834c`, pornit 07:14): `39556887..09b9240d` atinge doar `docs/STATE.md` și `docs/jurnal/2026-12.md`
  (`git diff --stat`) → codul din candidat e la octet cel citit la trecerea 20 (sigur). „Cine a scris punctul și ce cere cel care îl citește”: punctul 88.000 e
  scris de `36dee32` (fără amprenta K5); `39556887` îl primește doar pentru o rulare cu `--nefinit-unde`, care nu scrie niciun punct, model sau acord (trecerile 13 și 20, sigur).
  Nimic nou de adăugat la ce are centrul de citit în raport (`placa/COADA.md`, 04:37).
- Fără predicție: singura verificare a fost `git diff --stat`, nu o probă. Nicio constatare nouă; primele 10 și predarea trecerii 22 rămân valabile, neschimbate.
- Regula nouă a lui Adrian (`REGULI.md` §5b, C-214) citită: mesajul final e „Raportat centrului.”; tot ce am de spus stă aici și în `stare/e25-revizie-os.md`.

## Trecerea 24 — 2026-12-25 08:28–08:41 — OS `main` = `017a301b` (P6-613 `3c7a01ab`: `--fara-zone-moarte` + RP-1); legările neschimbate
Predicția: `PREDICTIE-24.md` (scrisă înaintea citirii codului). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă. Siguranța sărită.
- **P6-613 citit întreg** (`ciclu.rs`, `gpu_tur.rs`, `shell/mod.rs`, `gpu_i14.rs`, biblioteca Cyber-GPU `d52979c` `dead_zones.rs`). Cuvântul e primit doar imediat după
  `--zone-comune [--greutati-o-data]`, niciodată cu `--mareste-16`; ordinea în care îl scoate `board_test` (rata → scara → nefinit → mărește → zone moarte → zone comune)
  e inversul celei în care îl scrie `board_command_form`: **sigur**. Steagul `TRAIN_513_DEAD_ZONES_OUT` se pune la fiecare rând și se stinge la capăt, ca celelalte: nu se moștenește.
  `--baza` aduce GELU' lipit, iar `--pas-q8` aduce implicit `--pas-q8-v10` + `--pas-q8-cap` (P6-316 / P6-319) → pe placă rândul Z-R3 trece de refuzurile de la pornire (probabil: restul îl hotărăște `check`).
- **Rândurile cererii `3c7a01a` (Z, Z-R3) nu ating punctul 88.000, acordul, modelele sau pachetul — sigur.** P6-613 nu adaugă nicio scriere (rândurile noi: doar RAM și raport);
  fără `--punct-513` nu se scrie punct sau model (trecerea 22). **Cine a scris ce citește proba:** pachetul S230 (pus de `copiaza-pachet`), citit de `--start-pachet` și `--rata-kronos`,
  ca la M / Z / O; punctul nu e citit deloc; fără `--ferestre-pachet`, paza fazei pe bucăți nu e pe drum.
- **RP-1:** sumele SHA-256 ale pierderilor și normelor, apoi ale greutăților citite pe bucăți (fără copie în RAM); dacă o copie a greutăților nu se termină, `stopped` e pus și rândul nu apare (corect).
- **Lanțul de patru + legările pe `017a301b`:** R5-1, R8-1, R8-2, R16-1 se aplică; `aplica-toate.sh --fara-qemu`: **TOATE TREC, 12 legări**, 45 / 116 / 108 = baza, 144 s. R22-3 și R24-2 se aplică peste ele.

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R24-1 | `gata/economie/proba.py` (`rows_of`, unealta mea) | Eticheta `(Z-R3)` nu era citită ca etichetă (doar o literă): pe cererea `3c7a01a` unealta scotea lista **doar cu (Z)** și spunea „GATA” — proba R-3 s-ar fi pierdut (Z fără martor). | lent (un loc de probă pierdut) | sigur (testul 21: pică azi, trece reparat) | reparat: `(X-Y)` e etichetă; cuvintele de după „același cu / +” fără etichetă opresc unealta (testul 22). **22 / 22 trec.** |
| R24-2 | `kernel/src/drivers/gpu_i14.rs` r. ~19798 și ~20642 | Cu `--doua-locuri` (în `--baza`) `check` rulează și pe lista pasului 2, pregătită după ce pasul 1 a fost trimis. Un refuz acolo scrie tot „NU A RULAT, nimic trimis”. Nicio pierdere de date. | mărunt | sigur (drumul `prepare(k + 1)` urmărit de două ori) | `reparatii-5/R24-2/reparatie.diff` (15 rânduri): la lista pasului 2 textul spune „OPRIT … pasul 1 a rulat”; la pasul 1 textul e cel de azi. `cargo check` 0 erori, avertismente = baza. |

Rămâne „probabil”, nedovedit nici aici, nici în QEMU (sesiunea OS o spune singură): dacă toate QMD-urile pasului cad în zonele adunate pentru `check` (copiile prin RAM, `acc = g`); altfel refuz curat la pasul 1.

**Lista pentru cererea `3c7a01a` (Z, Z-R3), scoasă de `proba` reparată:** `ceas 30` · `antrenare punct-513` · Z · Z-R3 · `antrenare punct-513`, LF, **373 de octeți,
sha256 `065d006863d9937832b3005f6e253928ceab1ddff209fd9bae4c55af82c8908a`**; ambele PRIMIT de `ciclu.rs` din `3c7a01ab` (`gata/economie/PROBA-3c7a01a.txt`).

### Primele 10, acum (neschimbate la vârf)
1. **EC1-3** · 2. **R16-1** · 3. **R6-1** · 4. **R8-1** · 5. **EC1-1** · 6. **DS-1** · 7. **R5-3** · 8. **R5-1** · 9. **R8-2** · 10. **R22-3**.
(R24-2, R17-1, R18-1, R19-1 la coadă; R24-1 închis în unealtă.)

PREDARE → cyber-universe: pe `017a301b`, în ordine: `R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff`, `R16-1/reparatie.diff` (sub
`echipa-25/e25-revizie-os/reparatii-5/`), apoi `e25-integrator/legari/aplica-toate.sh` (probat aici, TOATE TREC); opționale: `R22-3/reparatie.diff`, `R24-2/reparatie.diff`.
PREDARE → centru: unealta `proba` reparată (R24-1); pe `3c7a01a` dă lista de mai sus, cu ambele rânduri. Z și Z-R3 nu ating punctul 88.000 (sigur).

## Trecerea 25 — 2026-12-25 09:29–09:45 — OS `main` tot `017a301b`; al doilea cititor pentru L-1 / L-3 (`e25-revizie-motor`, `R3-LEGAT-OS.md`)
Predicția: `PREDICTIE-25.md` (scrisă înaintea codului). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă. Siguranța sărită.
Legările integratorului neschimbate de la 06:57; biblioteca legată de OS tot `d52979c` (verificarea `dl < dw` a sesiunii Cyber-GPU 505 nu e încă în OS; azi fără efect).
- **L-1 confirmat, independent: sigur.** `k` e pasul din toată antrenarea, bucla pornește de la `start = r.done`; `dead_now = k < 1 / 2` nu e adevărat la nicio reluare.
- **Aceeași formă, mai grav (nou, sigur):** cu `--greutati-o-data`, profilul și masca copiilor se fac doar la `k == 0` → **orice reluare și orice rând de fază a doua
  se oprește la primul pas** („lipsesc semnele copiilor”). Contează când `--zone-comune --greutati-o-data` intră în rândul nopții (C-210 22:05): azi ar opri noaptea.
- **L-3 confirmat: sigur** (`patch_k > 0 || after_k > 0` refuză `--fara-zone-moarte`): R-3 nu poate intra azi în rândul nopții.
- Probabil: `--pas-v10-opt` reluat nu trimite lista de pornire (copiile f16); azi pe niciun rând.

| # | Fișier:rând | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| R25-1 | `gpu_i14.rs` `prepare` (28 × `k == 0`, `dead_now` r. 19531), `run_steps` r. 20076 / 20096, rândul r. 16237 | (a) `--greutati-o-data` + reluare / faza a doua → „NU A RULAT” la primul pas (noaptea pierdută); (b) `--fara-zone-moarte` reluat → `check` sărit, rândul spune „verificata”; (c) `--pas-v10-opt` reluat → copiile f16 netrimise | blocaj (a); mărunt (b); probabil pierdere (c), neatinsă azi | sigur (a, b); probabil (c) | `reparatii-5/R25-1/`: `k == 0` → `k == start`, `dead_now` cu `start +`, rândul „va fi verificata”; rulare nouă = același cod. Test: azi 4 greșite, reparat 0; `cargo check` 0 erori, 45 / 116 / 108; 12 legări TREC. |

Predicțiile: P1 DA, P2 DA, P3 DA, P4 DA (și mai larg: faza a doua), P5 pe jumătate (compilează, 0 erori; dar 35 de rânduri schimbate, nu ≤ 30), P6 DA.

### Primele 10, acum
1. **EC1-3** · 2. **R16-1** · 3. **R6-1** · 4. **R8-1** · 5. **R25-1** (nou) · 6. **EC1-1** · 7. **DS-1** · 8. **R5-3** · 9. **R5-1** · 10. **R8-2**.
(R22-3, R24-2, R17-1, R18-1, R19-1 la coadă.)

PREDARE → cyber-universe: pe `017a301b`, în ordine: `R5-1/reparatie.diff`, `R8-1/reparatie.diff`, `R8-1/reparatie-R8-2.diff`, `R16-1/reparatie.diff`, **`R25-1/reparatie.diff`**
(sub `echipa-25/e25-revizie-os/reparatii-5/`), apoi `e25-integrator/legari/aplica-toate.sh` (probat: TOATE TREC); opționale `R22-3`, `R24-2`, apoi `R25-1/reparatie-peste-R24-2.diff`.
PREDARE → centru: înainte ca `--zone-comune --greutati-o-data` să intre într-un rând cu `--punct-513` (noaptea, faza a doua), trebuie R25-1 (sau ceva echivalent); altfel rândul se oprește la primul pas, fără să strice ceva.

## Trecerea 26 — 2026-12-25 10:29–10:36 — OS `main` = `738dd068` (P6-614: `a13e5d7a` reparațiile, `722c0343` cele 12 legări)
Predicția: `PREDICTIE-26.md` (scrisă înaintea codului). Doar citire, rulări pe procesor, `cargo check`; nimic în QEMU, nimic pe placă. Siguranța sărită.
- **(a) Reparațiile au intrat cum le-am scris: sigur.** `017a301b` + `git apply` R5-1, R8-1, R8-2, R16-1 în ordine = arborele lui `a13e5d7a`, **0 rânduri diferență**.
- **Legările la fel: sigur.** `a13e5d7a` + `aplica-toate.sh --doar-aplica` (12 legări, fără `memoria`) + `R16-1-qemu/proba.diff` = `722c0343` în tot codul
  (nucleu, `pachet_kronos/`, `user/`, `tools/`); diferă doar `docs/`, fișierele `Cargo.lock` (făcute de cargo) și un rând din `tests/scenarios.txt` (mai jos).
- **R26-1 (al meu, mărunt, sigur, închis de sesiunea OS):** R8-1 a mutat rândul „forma din reteta (L2 …)” înaintea rândului „rata dupa ceasul retetei” (în
  `017a301b` era după), dar diff-ul meu n-a schimbat și ordinea din scenariul `kronos-gpu-antrenare-513-start`. Sesiunea OS a îndreptat-o în `722c0343`, corect
  (în `738dd068` codul scrie „forma” la r. ~15500, „rata” la r. 15574). De acum, la fiecare reparație care schimbă un text sau o ordine caut și în `tests/scenarios.txt`.
- **Ce rămâne de pus se aplică pe `738dd068`: sigur.** R25-1, R22-3, R24-2, apoi `R25-1/reparatie-peste-R24-2.diff`: toate `git apply` fără conflict;
  `cargo check --release` 0 erori, avertismente 45 / 116 / 108 = baza (fără funcții / `qemu-test` / `qemu-test,test-gpu-sim`). Testul R25-1: tot „azi 4 greșite, reparat 0”.
  Textele schimbate de R25-1 / R24-2 nu sunt cerute de niciun scenariu (`-513-zone-moarte-refuz` caută „NU A RULAT, nimic trimis (paza R-3, …)”, care rămâne) — probabil (căutare de text, fără QEMU).
- R20-1 și R21-1 (în `note-ec1`) sunt în `main` (diff-ul invers se aplică). R6-1 tot deschis: niciun scenariu cu faza pe bucăți + zonele comune.
- Unealta `gata/economie/proba.py` merge cu regulile lui `738dd068`: testele 22 / 22 (`test_proba.py <os> 738dd068 …`); cererea `3c7a01a` dă aceeași listă (373 octeți, `065d0068…`).
- Raportul probei Z / Z-R3 nu e încă în hub; nicio CERERE DE PROBĂ nouă.

Predicțiile: P1 DA, P2 DA (+ fișierele `Cargo.lock`), P3 DA, P4 DA, P5 DA, P6 DA.

### Primele 10, acum (cele intrate în `main` cu P6-614 ies: EC1-3, R16-1, R8-1, EC1-1, DS-1, R5-1, R8-2)
1. **R25-1** (blocaj la reluare / faza a doua) · 2. **R6-1** (scenariul bucăți + zone comune) · 3. **R5-3** · 4. **R24-2** · 5. **R22-3** ·
apoi, nereverificate la această trecere: R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1.

PREDARE → cyber-universe: pe `738dd068`, `git apply` `reparatii-5/R25-1/reparatie.diff` (sub `echipa-25/e25-revizie-os/`); opționale `R22-3`, `R24-2`,
apoi `R25-1/reparatie-peste-R24-2.diff`. Probat aici: se aplică, 0 erori, avertismentele = baza. Proba QEMU rămâne a sesiunii OS (oprire + reluare cu `--greutati-o-data`).

## Trecerea 27 — 2026-12-25 11:11–11:17 — OS `main` tot `738dd068`; proba M / Z / O + R-3 pornită pe placă la 11:09 (`cand-834e`)
Predicția: `PREDICTIE-27.md` (scrisă înaintea rulărilor). Doar citire și rulări pe procesor; nimic în QEMU, nimic pe placă. Siguranța sărită.
- `main` nemișcat, legările lui `e25-integrator` neschimbate de la 06:57: nimic nou de citit acolo. R25-1 tot nepus.
- **Codul de pe `cand-834e` = `3c7a01ab` (citit la trecerea 24), la octet: sigur** (`git diff 3c7a01ab cand-834e` gol).
- **Cele 4 rânduri ale probei (M, Z, O, Z-R3) nu ating punctul 88.000, acordul, modelele sau pachetul: sigur.** `--rata-pe-pas` e primit doar cu `ckpt_every = 0`
  și fără `--nefinit-unde` (`gpu_i14.rs` r. 18243–18250: altfel „NU A RULAT, nimic trimis”), deci fără reluare: `start = 0` (r. 18363). Drumul urmărit a doua oară (după trecerile 22, 24).
- **Rândul (O) cu `--greutati-o-data` nu e atins de R25-1: sigur.** Blocajul R25-1 cere `start > 0` (reluare / faza a doua); aici `start = 0`, deci `k == 0` e chiar primul pas.
- **R27-1 (unealta mea `proba`, mărunt, sigur, reparat):** `3c7a01a:Z-R3` era refuzat pe linia de comandă (cratima lipsea din expresie), deci lista
  „M / Z / O + Z-R3” nu se putea scoate cu unealta. Reparat (`gata/economie/proba.py`, un caracter); testele 23, 24 noi: azi picau, acum **24 / 24**.
  Lista probei de acum, scoasă cu unealta: `gata/economie/PROBA-834e.txt` — `ceas 30` · `punct-513` · M · Z · O · Z-R3 · `punct-513`, LF, **683 octeți, `60dfd93e…`**,
  toate 4 PRIMIT de `ciclu.rs` din `3c7a01ab`. Centrul o poate pune lângă `D:\auto\teste.txt` (dacă sha256 diferă, diferă rândurile sau ordinea).

Predicțiile: P1 DA, P2 DA, P3 DA, P4 DA.

### Primele 10, acum (neschimbate)
1. **R25-1** (blocaj la reluare / faza a doua) · 2. **R6-1** · 3. **R5-3** · 4. **R24-2** · 5. **R22-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1, R27-1 (reparat în unealtă).

PREDARE → cyber-universe: neschimbată — pe `738dd068`, `git apply` `reparatii-5/R25-1/reparatie.diff`; opționale `R22-3`, `R24-2`, apoi `R25-1/reparatie-peste-R24-2.diff`.
PREDARE → centru: `gata/economie/PROBA-834e.txt` = lista probei pornite la 11:09, ca martor; unealta `proba` acceptă acum etichete cu cratimă (`<commit>:Z-R3`).

## Trecerea 28 — 2026-12-25 14:12–14:35 — întrebarea centrului 13:03 (cererea `c579448`: O + R-3 cu `--punct-513 200`, `reia 1`, `ceas 9`)
Predicția: `PREDICTIE-28.md` (scrisă înaintea citirii). Doar citire de cod pe `c579448` și rulări pe procesor; nimic în QEMU, nimic pe placă. Siguranța sărită.
Fiecare „sigur” = drumul urmărit de două ori (o dată căutând toate scrierile, o dată condiția care le deschide).

**(1) Poate rândul să scrie, mute, redenumească sau șteargă `punct.ck`? NU — sigur.**
- Rândul are 1.600 ≤ 26.000 de pași → `probe = true` (`gpu_i14.rs` r. 18194; `TRAIN_513_PROBE_MAX` = 26.000 pe placă, `gpu_tur.rs` r. 750–753; doar build-ul de test îl schimbă).
- Singurul loc care alege fișierul rulării: `ckpt_513_place(board, probe)` (r. 18195) → `punct-proba.ck`. Tot ce scrie rularea folosește acest `ckpt_path`:
  căutarea (r. 18269), scrierea punctului (`write_target` + `save_with`, r. 20494–20495; `.nefinit` la K2 = `punct-proba.ck.nefinit`).
  În `punct_control::save_inner` și `fs::bucati` toate numele vin din calea dată (`.nou`, `.vechi`, `.g<N>.000`, r. 290–291 / 116–121): nimic nu se uită în dosar după alt nume.
- Paza care mută acordul (`ckpt_513_guard`) se cheamă doar pentru `!probe` (r. 18321–18325); `ckpt_513_row_done` doar `!probe` (r. 18312); modelul de la capăt doar `!probe` (r. 20478).
- Pornire, eroare, capăt, oprire de urgență: aceleași căi. `antrenare punct-513` (primul și ultimul rând) citește doar capul și suma lui `punct.ck` (`antrenare_model513.rs` r. 727–750, `head` nu repară nimic, `punct_control.rs` r. 601–602).
- Diferența `738dd068 → c579448` în nucleu = doar R25-1/R22-3/R24-2 (`gpu_i14.rs`, nicio operație pe disc).

**(2) `reia 1` reia din `punct-proba.ck`, nu din `punct.ck` — sigur** (dacă are loc o reluare, vezi R28-1). La pornire `reluare::point_on_disk` citește capul de la
`ckpt_513_path_for(1600)` = `punct-proba.ck` (`reluare.rs` r. 153–156; testul de la r. 333–336); rularea reluată caută tot acolo (r. 18195, 18269).

**(3) Un `punct-proba.ck` mai vechi, cu altă semnătură: nimic stricat — sigur.** `ckpt_513_find` îl refuză („al altui rand”, r. 22732–22750; rândul n-are
`--ferestre-pachet`, deci fără K5), proba pornește de la pasul 1 („proba: punctele ei stau separat, punct.ck neatins”) și îl scrie peste el la pasul 200.
O tăiere înainte de pasul 200 → la pornire „al altui rand; randul taiat nu apucase sa scrie unul”, lista nu se reia (INTRERUPT curat).
Cu **aceeași** semnătură și neterminat ar fi reluat de la el, nu de la pasul 1 (semnătura nu are `--zone-comune / --greutati-o-data / --fara-zone-moarte`,
r. 22673–22684); în hub nu e nicio rulare de 1.600 de pași, deci **probabil** nu e cazul. Locul pe disc nu e o problemă: ultima măsură 216.227 MiB liberi
(`rezultate/os-automat/2026-12-25/ciclu-auto-20261225-0737.txt`; „1,7 GiB” din cererea `3955688` era ce cere rularea, nu ce e liber).

**(4) `punct-proba.ck` rămas după probă nu încurcă reluarea nopții A2 — sigur.** Rândul A2 (170.000 > 26.000) e „rulare care contează”: `punct.ck` la scriere,
la căutare și la reluarea după pană (r. 18195, `reluare.rs` r. 155). Nici paza, nici `antrenare punct-513` nu se uită la `punct-proba.ck`.

**(5) R25-1 e intrat la octet — sigur.** Pe `738dd068` am aplicat `reparatii-5/R25-1/reparatie.diff`, `R22-3`, `R24-2`, `R25-1/reparatie-peste-R24-2.diff`:
`git diff c579448 -- kernel` = **gol**. Restul diferenței: `docs/`, o literă în `tests/scenarios.txt` (`-513-rata-pas` cere „1.1 s”, cum scrie predarea), `boot.png`.

**R28-1 (sigur, „probă pierdută”, nu stricăciune): `ceas 9` NU taie rândul, deci reluarea nu se probează.** Ceasul listei doar se împinge înainte, niciodată înapoi
(`auto.rs` r. 1126–1134 `keep_alive`): pornirea unui test pe placă îl pune la +20 min (`board_start`, r. 763–765, `BOARD_TEST_MS` r. 819), iar fiecare pas
și fiecare punct de control la +5 min (`gpu_i14.rs` r. 20552, 20647, `STEP_SAFETY_MS` r. 22121). Rândul ține ~18 min (pornirea ~4,8 min ca la proba de la 11:14;
1.600 × ~0,27 s = 7,2 min; 8 puncte × ~48 s = 6,4 min, cât a scris un punct de 1.121 MiB pe 21 dec) și face progres tot timpul → nu e tăiat;
`reia 1` rămâne nefolosit, rândul „== RELUARE 1 din 1” nu apare și R25-1 la reluare (`k == start > 0`) nu e atins. Dovada de pe placă: lista de la 11:14
(fără `ceas`, deci 10 min) a rulat 1.365 s fără tăiere, iar raportul ei scrie „ceasul de siguranta al listei impins dupa fiecare pas”.
`ore-max` nu ajută (cel puțin o oră). **Cum se poate proba reluarea:** (a) o tăiere de mână (reset) după rândul „punct de control dupa pasul 400”, cu `reia 1` —
cere omul de lângă calculator; sau (b) două liste: în prima, oprirea de urgență nivelul 1 (proba C-206 p. 6) după pasul 400 — punctul acelei opriri **nu** e marcat
terminat (r. 18760–18762, 20473), deci a doua listă, cu **același** rând, îl reia singură din `punct-proba.ck` (fără `reia`) — **probabil**, n-am urmărit tot drumul
opririi de urgență. Pentru proba de azi, fără tăiere: P-2 (R-3 `check … DA` la capăt) și P-3 (`punct.ck` neatins) se pot citi; P-1 nu.
Unealta `proba` spune acum asta singură (NOTA R28-1, `gata/economie/`, testele 25 / 25); lista cererii: `gata/economie/PROBA-c579448.txt` (247 octeți, `4a69535a…`).

Predicțiile: P1 DA, P2 DA, P3 DA, P4 DA, P5 DA. Ce n-am prezis: R28-1.

### Primele 10, acum
1. **R28-1** (proba de reluare nu se face cu `ceas`) · 2. **R6-1** · 3. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1 (R25-1, R22-3, R24-2 intrate în `c579448`).

PREDARE → centru: răspunsul la nota 13:03, mai sus; pe scurt în `stare/e25-revizie-os.md`.

## Trecerea 29 — 2026-12-25 ~17:30 (OS `main` = `e96a8e54`; raportul probei `c579448`)

**Ce s-a mișcat.** `c579448..e96a8e54` = doar `docs/` (STATE, TASKS, jurnal; P6-615 bifat cu QEMU 5 / 5). Nimic de citit în nucleu. Paza `--garda-scara` (P6-616) încă nu e în `main`.
Raportul probei `c579448` (`rezultate/2026-12-25-workstation-reluare/REZULTAT.md`): P-2 DA, P-3 DA (`punct.ck` = `e01eb2b4…` la ambele capete), P-1 NEDECIS — ceasul nu a tăiat, cum spusese R28-1.
Centrul cere o probă nouă în care rularea chiar e întreruptă. Predicția înainte: `PREDICTIE-29.md`. Totul de mai jos e citire de cod pe `e96a8e54`; nimic rulat pe placă sau în QEMU.

**Q1. `punct-proba.ck` terminat (1.600 / 1.600) rămas pe disc nu încurcă nimic — sigur.** Același rând pornit iar: `ckpt_513_find` dă „al unei rulari terminate … il rescriu”
(`gpu_i14.rs` r. 22763) → proba pornește de la pasul 1 și îl scrie peste el (r. 18312–18325). La pornirea după o pană, `reluare::decide` îl refuză la fel (`reluare.rs` r. 144).
Un rând cu alt `--pasi-513` are altă semnătură (pașii sunt în ea, `ckpt_513_signature`), deci „al altui rand” → tot de la pasul 1. Predicția mea Q1 (60 %: „reia după 1.600 și nu rulează nimic”) a fost **greșită**.

**Q2–Q3 → R29-1 (sigur): după o oprire de urgență nivelul 1, `reia N` nu reia nimic; restul rulează doar dintr-o a doua listă cu același rând.** Drumul, urmărit de două ori:
(a) oprirea (din hub, prin punte sau `ore-max`, `urgenta.rs` r. 782) pune `STOP`; bucla #513 o vede ca pe buget (`over_budget`, `gpu_i14.rs` r. 18762–18766), `budget_last` = pasul în lucru,
deci `last_step()` = acel pas (r. 18783) și punctul se scrie după el (r. 20450), **fără** semnul „terminat” (`at_budget … && !urgent_stop`, r. 20473);
(b) lista: bucla din `auto.rs` (r. 268–284) nu mai rulează niciun rând și `close_list` (r. 1111) **redenumește lista și șterge semnul `in-lucru.txt`**; la fel `finish` → `close_for_emergency` (`urgenta.rs` r. 550);
(c) la pornirea următoare reluarea pleacă doar de la semnul `in-lucru.txt` (`reluare.rs`, capul fișierului), care nu mai e → nicio „== RELUARE”.
Deci în trecerea 28 calea (b) „două liste” era bună, dar fără `reia`: a doua listă, cu **același** rând literă cu literă, găsește punctul neterminat cu aceeași semnătură și scrie
`REIAU de la punctul din /disk/antrenare/punct-513/punct-proba.ck (dupa pasul K din N …)` (r. 18287) — acesta e rândul care dovedește reluarea, nu „== RELUARE”.
Și: ultimul `antrenare punct-513` al primei liste **nu rulează** (lista se închide după rândul în curs); sha256-ul de după vine din primul rând al listei a doua.
Ce corectez din trecerea 28: acolo scrisesem „`ore-max` nu ajută”. Ajută: e singura tăiere **automată** (fără om, fără hub), dar doar pe un rând lung (> 4.000 de pași, `ciclu.rs` r. 2491) și de cel puțin o oră.

**Propunerea pentru cerere (sesiunea OS hotărăște):** două liste la fel, `gata/economie/PROBA-TAIERE-ore-max.txt` (253 octeți, sha256 `a36e3d45…`, LF):
`ceas 30` · `ore-max 1` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 13000 --punct-513 1000 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --fara-zone-moarte` · `antrenare punct-513`.
Rândul e PRIMIT de `tools/verifica-rand.py` pe `e96a8e54`; 13.000 ≤ 26.000 → probă, totul în `punct-proba.ck`, fără model, `punct.ck` neatins (drumul din trecerea 28, neschimbat).
Socoteala (din raportul de la 14:39: 0,27 s pe pas, ~54 s pe punct, ~5 min până la primul pas): lista 1 e tăiată de `ore-max 1` pe la pasul ~10.200–11.400; lista 2 reia de acolo și se termină în ~13–20 min.
Bugetul rețetei (18.240 s) nu e atins în nicio listă, deci punctul tăierii nu e „terminat”. Cu `--punct-513 200` (ca la `c579448`) punctele ar mânca jumătate din oră (100 × ~54 s): de aceea 1.000.
Ce se citește: lista 1 — `OPRIRE DE URGENTA (C-200, limita automata a listei)`, `OPRITA DE URGENTA … dupa pasul K … punctul de control scris dupa el`; lista 2 — `REIAU … dupa pasul K din 13000`,
fără `NU A RULAT: greutati o data …` (R25-1), la capăt `R-3 … check: … DA` și pașii până la 13.000; `punct.ck` = `e01eb2b4…` la primul `antrenare punct-513` din lista 1 și la ambele din lista 2.
Probabil (n-am urmărit coada din hub): aceeași listă de două ori nu e refuzată (n-am găsit nicio verificare de sha256 a listelor rulate în `coada.rs` / `coada_lista.rs`).
Calea mai scurtă rămâne oprirea de urgență nivelul 1 cerută de centru după pasul ~400 (aceeași a doua listă, rândul de la `c579448`); n-o descriu mai mult, e partea centrului.

**Unealta `proba`:** NOTA R29-1 — când `ore-max N` e mai scurt decât rândul (socoteala de mai sus), spune pe la ce pas taie, că lista se închide și că restul vine doar dintr-o a doua listă
cu același rând. Testul 26 nou; **26 / 26 trec** pe regulile lui `e96a8e54` (`teste/IESIRE.txt`).

Predicțiile: Q1 NU (punctul terminat e rescris de la pasul 1), Q2 DA (niciun cuvânt de tăiere pe placă; `--taie-la` doar în SIMULARE), Q3 NU (`reia` nu reia după oprirea de urgență: lista e închisă), Q4 DA.

### Primele 10, acum
1. **R29-1** (reluarea se probează doar cu a doua listă) · 2. **R6-1** · 3. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1.

PREDARE → centru: propunerea de probă a reluării, mai sus (`gata/economie/PROBA-TAIERE-ore-max.txt`).

## Trecerea 30 — 2026-12-25 ~20:30 (OS `main` = `b9451173`; nota centrului 18:30, cererea `0bdc50d`)
Predicția: `PREDICTIE-30.md` (G1–G5), scrisă înaintea citirii.
**Răspunsul la nota 18:30:** `GARDA-0bdc50d.md`. Pe scurt, toate **sigur**: (1) rândul cu `--garda-scara --nefinit-unde` nu scrie, nu mută și nu șterge nimic în `punct-513/` (pornire, refacere, `ore-max`, capăt); (2) pasul refăcut pornește din aceleași w, m, v (tăietura chiar înaintea lui `opt_step`, singurul care le scrie; `acc` și `res[0]` sunt suprascrise la fiecare pas); (3) cuvântul 1/(S·n) e rescris, citit înapoi și verificat cu lista la fiecare schimbare a lui S, în jos și în sus; (4) lista `gata/economie/PROBA-0bdc50d.txt`, `ore-max 1` e de ajuns (G1–G4 cer ~2.400 de pași) și dă în plus urcarea înapoi a lui S pe la 92.290.
**Proba reluării (lista 1 de la 18:33, lista 2 de la 19:43, `cand-834f`):** tăiată la pasul 10.628 (în intervalul ~10.200–11.400 din trecerea 29), reluată de lista a doua (`REIAU … punct-proba.ck (dupa pasul 10628 din 13000 …)`), cum spunea R29-1.
**R30-1 (unealta `proba`, sigur, reparat):** după proba reluării, unealta compara rândul nopții cu raportul reluat din `punct-proba.ck` și refuza lista pazei; acum alege raportul reluat din același fișier de punct și scoate `--nefinit-unde`, `--scara-513 S`, `--garda-scara` de pe ambele rânduri. **R30-2 (sigur, reparat):** nota `ore-max` pentru un rând `--nefinit-unde` nu mai spune „punctul de control scris”. Testele: **29 / 29** pe `0bdc50d1`; 27 și 29 pică pe unealta veche.
**Restul lui `main`:** P6-617 (Navigator: `js/`, `pagina/`, `media/`) nu atinge nucleul de antrenare; P6-618 = Z7-4 al meu (`kronos verify` rând cu rând, `user/src/bin/kronos.rs`): citit, corect, nimic cu pierdere de date.
Predicțiile: G1 DA, G2 DA (fără al doilea risc: `acc` e rescris de micro-lotul 0), G3 DA, G4 DA (~97.500–97.900), G5 DA.

### Primele 10, acum
1. **R6-1** · 2. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1, R30-1 (închis aici). R29-1 închis de proba reluării.

PREDARE → centru: `GARDA-0bdc50d.md` (nota 18:30: „nu atinge — sigur”, w / m / v neatinse la refacere, cuvântul citit înapoi la fiecare schimbare) + lista `gata/economie/PROBA-0bdc50d.txt`.

## Trecerea 31 — 2026-12-25 ~23:20 (OS `main` = `ca7f5cf9`: P6-619, R-3 pe faza pe bucăți; cererea `ca7f5cf`)
Predicția: `PREDICTIE-31.md`, scrisă înaintea citirii. Proba pazei (`0bdc50d`): niciun raport în hub la 23:17 — nimic de comparat.
**P6-619 (`0b9b9b0f`, 45 de rânduri în `gpu_i14.rs`), toate sigur:** (1) scoate doar refuzul „nu merge pe faza pe bucati” (fostul r. 15963) și adaugă texte (faza în rândurile R-3, zona și programul în refuzul lui `check`, calculat doar pe drumul de eroare); nicio scriere nouă pe disc. (2) Fereastra de pază e în afara spațiului de adrese (`DEAD_GUARD_513 = VA_BASE + VA_SIZE`, r. 14927), deci ferestrele și listele fazei pe bucăți, puse după capătul arenei, n-o pot atinge. (3) Fiecare fază e o rulare a ei (faza se alege la pornire din punct: `row_phase_513`, r. 22920; `after_k`, r. 15386), iar `check` rulează pe prima listă a rulării (`k < start + …`, r. 19622, R25-1). QEMU-ul sesiunii OS: n-am rulat nimic.

**R31-1 (sigur, PIERDERE DE DATE — punctul 88.000 al nopții A2): cererea `ca7f5cf` așa cum e scrisă.** Cererea vrea rândul „cât să treacă de schimbarea fazei”, cu `antrenare punct-nou` înainte.
- Pe S230 faza pe bucăți ține 7.296 s din ceasul rețetei (în noaptea A2 trecerea a fost după pasul 77.139, `e25-revizie-motor/NOAPTEA-A2.md`). Chiar la 0,27 s pe pas (cel mai lent pas măsurat azi), 26.000 de pași = 7.020 s < 7.296 s: ca să treacă de schimbare, rândul cere **peste 26.000 de pași** = nu mai e probă (`probe`, r. 18217; `ckpt_513_place`, r. 22837–22840) → punctele lui merg în **`punct.ck`**.
- `antrenare punct-nou` scrie acordul **mereu pentru `punct.ck`** pe placă (`antrenare_model513.rs` r. 605–617), adică pentru punctul 88.000. Rândul lung trece prin `ckpt_513_guard` (r. 18346–18347), care găsește acordul exact pentru acel punct, îl folosește (r. 22862–22870) și pornește de la pasul 1: **primul punct (pasul M) scrie peste punctul 88.000**.
- Și cu N ≤ 26.000 e rău: o probă sare peste `ckpt_513_guard` (r. 18342–18345), deci acordul **rămâne pe disc nefolosit**. Prima rulare a rândului nopții (`--faza-bucati`, 170.000, fără `--nefinit-unde`) vede `agreed = true` (r. 22927) → `row_phase` spune „rulare nouă” (`reluare.rs` r. 92–93) → faza pe bucăți de la pasul 1; semnătura nu e a punctului (88.000 e pe simboluri), `ckpt_513_row_done` cere `!agreed` (r. 22938) → `ckpt_513_guard` folosește acordul → peste punct la pasul 4.000. Cu `--nefinit-unde` (proba pazei) rândul e refuzat curat (r. 18318), dar proba nu mai rulează. Drumul urmărit de două ori.
- **Reparația, în listă (azi):** fără `antrenare punct-nou` și cu `--pasi-513 N` ≤ 26.000. O astfel de probă scrie doar în `punct-proba.ck`; cel de pe disc (13.000 / 13.000, al unui rând fără bucăți) are altă semnătură, deci rularea pornește de la pasul 1 și îl rescrie, fără acord (r. 18342–18345; trecerea 29). Ea arată doar faza pe bucăți (`R-3 … (faza pe bucati)`, -57 MiB, `check` la primul pas).
- **Faza a doua („după bucăți”) nu se poate vedea pe S230 într-o probă.** O cale fără nicio scriere (**probabil**, de verificat de sesiunea OS cu `verifica-rand.py` și de Cyber-GPU pentru placă): rândul reluat al nopții A2 + `--zone-comune --greutati-o-data --fara-zone-moarte` + `--nefinit-unde`. Aceste cuvinte nu intră în semnătura punctului (`ckpt_513_signature`, r. 22998, și adaosurile de la r. 18219–18252), deci rândul reia din 88.000, care e pe simboluri după bucăți → `R-3 … (faza pe simboluri, dupa bucati)`, -228 MiB, `check` la primul pas reluat; `--nefinit-unde` nu scrie niciun punct (r. 18658).
- **În cod (propunere, nu diff: schimbă un cuvânt de listă, deci e hotărârea centrului):** `antrenare punct-nou` să refuze un punct neterminat fără model (cum e A2), afară de cazul în care lista numește pasul; sau acordul nefolosit să fie șters la capătul listei care l-a scris.
- **Proba în QEMU:** un `punct.ck` mic neterminat, apoi o listă cu `antrenare punct-nou` + o probă scurtă (`gpu proba513-sim`), apoi rândul lung al punctului: azi rândul lung pornește de la pasul 1 și rescrie punctul; reparat: refuzat sau reluat.

**R31-2 (sigur, unealta `proba`, reparat):** un rând cu `--punct-513` și peste 26.000 de pași trecea cu `--permite --punct-513`, fără să spună că scrie în `punct.ck`. Acum e refuzat și cere în plus `--permite punct.ck`. Testul 30 e nou, iar cazurile 11, 25 și 26 cer acum și `--permite punct.ck`; **30 / 30 trec** pe regulile lui `ca7f5cf9` (`gata/economie/teste/IESIRE.txt`). Cererea `ca7f5cf` are `<N>` / `<M>` în rând, deci unealta spune „niciun rând” (cod 2): lista nu se poate face din ea așa cum e.

Predicțiile: 1 DA, 2 DA, 3 DA în sens: punctul 88.000 nu e mutat de `punct-nou`, ci rescris de rândul care folosește acordul (și peste 26.000 de pași), 4 DA pentru diff (R31-1 e în cerere, nu în cod).

### Primele 10, acum
1. **R31-1** · 2. **R6-1** · 3. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1.

PREDARE → centru, cyber-universe: R31-1. Lista L-3 pe placă e **fără `antrenare punct-nou`** și cu **N ≤ 26.000**. Faza a doua se vede doar pe calea fără scriere de mai sus (probabil), după răspunsul sesiunii OS.

## Trecerea 32 — 2026-12-26 02:16 (OS `main` = `dec23d74` = `cand-834i`; nota centrului 26 dec 01:04, cererea `dec23d7`)
Răspunsul întreg: `GARDA-dec23d7.md`. Predicția: `PREDICTIE-32.md`.
- P6-620 schimbă un singur lucru: cu `--garda-scara`, `slots_on` devine fals (`gpu_i14.rs` r. 16129–16132), plus un rând de raport. Nu adaugă nicio cale de fișier, iar semnătura punctului nu conține locurile (r. 23011–23022). Deci rândul nu atinge `punct-513/` (sigur). Un acord rămas pe disc nu duce la nicio scriere. Dacă ar numi pasul 88.000, rândul ar fi refuzat curat la R10-1, iar raportul ar spune „faza pe BUCATI (rulare noua …)” (sigur).
- Refuzul GR-8 de la pornire a dispărut: `guard_flags_ok(false, false)` dă Ok (sigur). Lista e la octet cea de la `0bdc50d` (`5ab37fac…`, unealta `proba` pe `dec23d7`).
- Nicio constatare nouă cu pierdere de date. Mai e un refuz curat posibil (probabil): drumul cu un singur loc + adunarea + faza pe simboluri n-a rulat nici pe placă, nici în QEMU.
Predicțiile: 1 DA, 2 DA, 3 DA (al doilea loc nici nu se mai alocă: planul se face fără `with_batch_slots`, r. 16140), 4 DA, 5 DA, 6 DA.

### Primele 10, acum (neschimbate)
1. **R31-1** · 2. **R6-1** · 3. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1.

## Trecerea 33 — 2026-12-26 05:18 (OS `main` = `b0448213`; nota centrului 26 dec 04:05, cererea `bc5d60d` = `cand-834j`, R8P)
Răspunsul întreg: `R8P-bc5d60d.md`. Predicția: `PREDICTIE-33.md`.
- P6-622 nu adaugă nicio funcție de fișier. Rândurile R8P n-au `--punct-513`, deci `ckpt_on` e fals (`gpu_i14.rs` r. 18327–18336) și nimic din `punct-513/` nu se caută, nu se citește și nu se scrie, nici `punct-proba.ck` (sigur).
- Dovada la bit: aceleași două sume RP-1 la martor și la `--p-impaturit`. Martorul e la literă rândul „O” de ieri (11:30, `49ac83a9…` / `33b6bf2d…`, liber 2024 MiB): un al treilea martor (probabil).
- Lista `PROBA-bc5d60d.txt` (404 octeți, `d19661cb…`), fără `ore-max`, ca să ruleze și ultimul `antrenare punct-513`. Unealta 30 / 30.
- P6-623 (`b0448213`): `antrenare punct-nou` refuză acum punctul 88.000 fără pasul numit — R31-1 legat în `main`, neprobat pe placă; `antrenare punct-513` doar citește și pe el (sigur).
- Nicio constatare nouă cu pierdere de date.
Predicțiile: 1 DA, 2 DA (mai mult: nici `punct-proba.ck` nu se scrie), 3 DA, 4 NU (fără `ore-max`; al doilea rând nu rescrie nimic), 5 NU (fără `--ferestre-pachet` nu e risc de refuz), 6 DA.

### Primele 10, acum
1. **R31-1** (legat în `main` ca P6-623, neprobat pe placă) · 2. **R6-1** · 3. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1.

## Trecerea 34 — 2026-12-26 ~08:18 (OS `main` = `8e6c77a2`; nota centrului 26 dec 07:06, cererea `8e6c77a` = `e8e88a3`, P624)
Răspunsul întreg: `P624-8e6c77a.md`. Predicția: `PREDICTIE-34.md`.
- P6-624 schimbă doar `gpu_i14.rs`, fără niciun `fs::`. Rândurile n-au `--punct-513`: `ckpt_on` fals (r. 18344–18355), iar `--rata-pe-pas` ar refuza oricum un punct (r. 18411). Nimic în `punct-513/`, nici `punct-proba.ck`, nici acordul (sigur).
- Pornirea e primită: `guard_two` (r. 16180), GR-8 întrebat fără două locuri (r. 16359); martorul merge pe drumul de ieri (r. 16181). S nu poate urca peste 16.384 (`nefinit.rs` r. 375): fără NaN, 1 + 1 scrieri, 0 pregătiri aruncate. Pregătirea aruncată ia același lot (lotul după număr, fără stare).
- Dovada: P624-1 = RP-1 egal cu martorul de azi (nu cu sumele R8P: alte rânduri); P624-2 = `mediana` din `pasul intreg pe pasii 2..1000`. Așteptat N = 7.992 de părți trimise după verdict (probabil).
- R34-1 (mărunt, sigur): la o schimbare a lui S perechea GG-1 se verifică doar pe locul pasului următor.
- Lista `PROBA-8e6c77a.txt` (342 de octeți, `21bb8df0…`): `ceas 40`, fără `ore-max`.
Predicțiile: 1 DA, 2 DA, 3 DA, 4 DA, 5 parțial (`ceas 40`, nu 30; ~20 min, nu 10), 6 DA.

### Primele 10, acum
1. **R31-1** (legat în `main` ca P6-623, neprobat pe placă) · 2. **R6-1** · 3. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1, R19-1. (R34-1 e mărunt, în afara celor 10.)

## Trecerea 35 — 2026-12-26 ~11:30 (OS `main` = `9cc7becb`; nota centrului 26 dec 10:16, cererile `9cc7bec`: P626b, P626, noaptea A2 reluată)
Răspunsul întreg: `NOAPTE-9cc7bec.md`. Predicția: `PREDICTIE-35.md`. P6-626 nu adaugă nicio scriere (un rând de raport + citiri în `antrenare punct-513`).
- (1) P626b, cu `--nefinit-unde`: nimic scris în `punct-513/`. Singurele scrieri sunt la r. 21197 / 21221, sub `ckpt_at`, care cere `!nf_where` (r. 18798). R10-1 refuză înaintea pazei acordului. `--p-impaturit` nu intră în semnătură, deci se reia — sigur.
- (2) P626: probă, deci doar `punct-proba.ck` (r. 18357–18358). La o probă nu se cheamă `ckpt_513_guard`. Rândul cu paza pornește tot de la 1: găsește punctul terminat al martorului, „il rescriu” — sigur.
- (3) O singură pornire: `PROBA-9cc7bec.txt`, 781 de octeți, `4c3ba7de…`, `ceas 30`, `ore-max 2`, P626 întâi, P626b la urmă (`ore-max` închide lista). Variantele cu două porniri au și ele sha.
- (4a) Rândul nopții fără `--nefinit-unde` **nu reia** 88.000. E refuzat curat la `after_k > 0` (r. 18466): „fara amprenta datelor”. Nu pornește de la 1 și nu atinge punctul — sigur, și pe raportul `0447`.
- (4b) Azi nu există niciun rând de listă care copiază punctul (sigur). **R35-5** în `reparatii-5/R35-5/`: `antrenare punct-pastreaza` + primirea îngustă cu copia; `git apply --check` și `cargo check` trec; modelul trece 12 / 12.
- (4c) Reluarea după `ore-max` cu cheile pazei: probabil merge, dar n-a fost văzută nici în QEMU, nici pe placă.
- (4d) Încă nevăzute: R35-5; refacerea pe două locuri la NaN-ul de la 90.290 (înainte de 92.000); paza + economiile + R-8 cu trimiterea înainte pe simboluri; puncte cu chei.
- Unealta: R35-1 (cuvintele din afara semnăturii), R35-2 (rândul nopții pe un punct fără amprentă), R35-3 (două cereri pe un commit), R35-4 (notele dublate). 37 / 37; cu unealta de ieri pică 4.
Predicțiile: 1 DA, 2 DA, 3 (rândul cu paza de la zero) DA, 4 DA (`ceas 30` ajunge, R28-1), 5 DA, 6 DA, 7 probabil (nevăzut), 8 DA.

### Primele 10, acum
1. **R35-5** (fără el noaptea A2 nu poate porni din 88.000) · 2. **R31-1** (legat ca P6-623, neprobat pe placă) · 3. **R6-1** · 4. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1.

## Trecerea 36 (2026-12-26 14:12–14:30) — nota centrului 13:38 (`bffcfc2`, `punct-deoparte`) și 13:24 (de la capăt)
Răspunsul întreg: `NOAPTE-bffcfc2.md`. Listele: `gata/economie/PROBA-bffcfc2-*.txt`.
- (A1) `antrenare punct-deoparte`: doar citiri pe `punct.ck`, copia `.nou` → golită → recitită (sha) → redenumită. Disc plin sau tăiere = un `.nou` rămas, punctul neatins, rândul refuzat curat. Loc: 216.207 MiB. **Sigur.**
- (A2) Rândul e primit și REIA din 88.000, pe simboluri: aceleași condiții ca la P626b, care a trecut pe placă, iar paza nu intră în semnătură. Primul punct are amprenta și cheile pazei; copia rămâne. Condiția: niciun acord pentru 88.000 pe disc. **Sigur.**
- (A3) `ore-max 7` ajunge (bugetul 18.240 s, deci ~2,4 h). Capătul e probabil ~108–110 mii de pași, nu 116 mii. Notele și modelul merg ca la A2, în liste separate.
- (A4) QEMU a văzut doar testul de pornire; drumul întreg nu. Pe placă nevăzute: copia, reluarea care scrie, paza pe două locuri + R-8 + refacerea la 90.290.
- (B) **R36-1:** `punct-nou` simplu e refuzat (R31-1), deci lista „de la capăt” ar relua. Cu `punct-nou 88000` pornește de la 1, iar copia rămâne. `ore-max 8`.
- **R36-2** (pierdere, rar): o tăiere între cele două redenumiri ale unei rescrieri, apoi pornirea de la 1. Reparația e în `reparatii-5/R36-2/`. **R36-3:** unealta `proba --pastreaza` scoate acum `antrenare punct-deoparte`; 38 / 38.
Predicțiile: 1 DA, 2 DA, 3 NU (verificarea e după sumă), 4 DA, 5 greșită (R36-1), 6 NU (R36-2).

### Primele 10, acum
1. **R36-2** · 2. **R36-1** (doar la varianta B) · 3. **R31-1** (legat, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1.

## Trecerea 37 (2026-12-26 17:12–17:20) — raportul nopții 2 (`cand-857a` = `bffcfc2`) și OS `main` `b855e3a..01d203a`
Am citit `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`, `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-1704.txt` și codul `main` la `01d203ac`. Doar citire, nimic rulat pe placă sau în QEMU.
**Noaptea față de răspunsul meu de la trecerea 36 (`NOAPTE-bffcfc2.md`):**
- (A1) copia doar a citit punctul, aceeași sumă la amândouă: **a ținut** (REZULTAT p. 2).
- (A2) PRIMIT + REIAU după 88.000, puncte cu amprenta și cheile pazei, copia rămasă: **a ținut** (raport r. 337–338, REZULTAT p. 3, 5; rândurile `antrenare punct-513` ale listei nu sunt în hub, le știu doar din REZULTAT).
- (A3) `ore-max 7` ajunge: **a ținut** (oprită de buget, nu de `ore-max`). **Capătul „~108–110 mii”: GREȘIT** — a ieșit 117.064. Am împărțit ceasul întreg al probei P626b (867,7 s) la 2.289 de pași (379 ms). În 867,7 s intră însă ~245 s fixe, nu pași: din ele, ~66 s sunt golirea cuvintelor VRAM de la pornire (P6-631); restul nu l-am urmărit. Pasul adevărat e ~272 ms (7.908,6 s / 29.064). Lecția: ritmul se ia între două puncte de control (aici 92.000 → 96.000: 1.139 s pe 4.000 de pași, cu scrierea punctului), nu dintr-o probă scurtă.
- (A4) refacerea pe două locuri la 90.290 s-a văzut acum pe placă, o dată, până la S = 2.048, și a ținut (REZULTAT p. 4).
**Ce urmează pe placă (lista notelor pornită 17:10, apoi modelul pe stick):**
- `ultimul-513` din lista notelor ia `model_513_pas_117064.kgr` — **sigur**. `last_model` (`antrenare_model513.rs` r. 461–473) cere punctul terminat (`oprit` = buget) și caută modelul după `sursa` = pasul + semnătura + startul punctului; modelul de la capăt e scris cu aceeași semnătură și același start (`gpu_i14.rs` r. 21299 și 21310), iar raportul îl arată scris (r. 781). Notele nu scriu nimic în `punct-513/`.
- `antrenare model-pe-stick 117064` cu `ceas 20` — **sigur**: ceasul listei e împins după fiecare bucată copiată (`antrenare_pe_stick.rs` r. 103). Pe 24 dec aceeași listă a mers 1.725 s sub `ceas 20` și a trecut. De socotit: ~29 de minute (stick-ul tot ~0,23 MB/s, zona 1).
**`main` după `b855e3a`:**
- P6-630 (`8efde41`) = R36-2 **intrat la literă**, doar alte numere de rând; testul de pornire cerut e acolo (`ckpt_513_guard_self_test`) — sigur.
- P6-629 (`b791036`): în afara simulării, singurul lucru nou e un rând de citire în `antrenare punct-513` (`kept_aside`, r. 912–926: două `file_sha`, nicio scriere). Amprenta din simulare cere `!board` (`gpu_i14.rs` r. 15721) — sigur.
- P6-631 (`24d04f6`): numai rânduri de raport. Rata se calculează la fel ca înainte: aceeași formulă, doar mutată (r. 19086–19093) — sigur.
Nicio constatare nouă cu pierdere de date sau cu oprirea unei nopți.

### Primele 10, acum
1. **R31-1** (legat ca P6-623, neprobat pe placă) · 2. **R36-2** (legat ca P6-630, neprobat pe placă) · 3. **R6-1** · 4. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R17-1, R18-1. (R36-1 a căzut: varianta B n-a fost folosită.)

## Trecerea 38 (2026-12-26 20:11–20:12) — OS `main` tot `01d203ac` (trecere scurtă)
- `git log 01d203a..origin/main` gol: nimic nou de citit după trecerea 37 (P6-629 … P6-631 citite acolo).
- Legările lui `e25-integrator`: neschimbate de la tura 10 (25 dec 06:57); integratorul e oprit. Nimic nou.
- Nicio notă nouă a centrului în `SARCINA.md` după 13:38. Notele nopții 2 au rulat 17:14–18:54 (`centru/PREDARE.md`); modelul pe stick e încă nepus — lista de la trecerea 37 (`ceas 20` · `antrenare model-pe-stick 117064`) rămâne valabilă, codul ei nu s-a schimbat (sigur: `main` neschimbat).
- Următoarea citire cu miez: R-8 pe forma mărită (`--mareste-16`) pentru I16, când intră în `main`.

## Trecerea 39 (2026-12-26 23:12–23:25) — nota centrului 20:33 (I16, `2e57096`) și OS `main` `01d203a..0c7b63f`
Răspunsul întreg: `I16-2e57096.md` (predicția înainte: `PREDICTIE-37.md`). Doar citire de cod, nimic rulat pe placă sau în QEMU.
- **(1)** Rândul I16 nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` și nu citește punctul 117.064. Fără `--punct-513`, `ckpt_on` e fals. Forma mărită pornește din `start_f32.kgr` al pachetului și nu se scrie nicăieri. **Sigur.**
- **(2)** Rândul de la 20:33 (cu `--ferestre-pachet`) e REFUZAT pe S230: `antrenare_mini.rs` r. 1462, înaintea măririi. Sigur. Unealta `proba` l-ar fi prins pe textul de la 20:33. Rândul îndreptat de sesiunea OS e PRIMIT. Poarta: probabil INCAPE (~1,2–1,4 GiB liber după arenă, socoteală grosieră). Pe placă sunt noi doar 16 straturi împăturite, R-3 peste modelul mărit și paza pe două locuri la 16 straturi.
- **(3)** Lista: `PROBA-2e57096-I16.txt`, 275 B, sha256 `f1c09294…`. Varianta cu modelul pe stick: 307 B, sha256 `d29cffac…`.
- **R39-1 (sigur, blocaj pentru candidați):** `tools/verifica-rand.py` nu se compilează de la P6-633: lipsește `GUARD_GROW_RANGE`. De aici vine „CANDIDAT PICAT: 71eb14a — verifica-rand” al laboratorului. Reparația de un rând e în `reparatii-5/R39-1/`, cu ieșirea: azi codul 2, reparat merge.
- **R39-2 (mărunt):** în raportul unui rând mărit, `DP-4` e judecat față de 356 ms (proba DP), nu față de I16-7. Un `DP-4 NU` acolo nu e un eșec I16.
- P6-633 fără `--garda-creste`: nimic schimbat pentru rândurile de azi (sigur).

### Primele 10, acum
1. **R39-1** (oprește orice candidat nou) · 2. **R31-1** (legat ca P6-623, neprobat pe placă) · 3. **R36-2** (legat ca P6-630, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R6-3, R39-2.

## Trecerea 40 (2026-12-27 02:12–02:21) — raportul I16 și OS `main` `0c7b63f..18126e1` (P6-634 `--din-deoparte`, P6-635 = R39-1)
Predicția înainte: `PREDICTIE-38.md`. Doar citire de cod și modele pe procesor; nimic pe placă, nimic în QEMU, nimic în depozitul OS.
- **I16 față de trecerea 39:** (1)–(3) au ținut: `punct.ck` 117.064 același sha la capete, modelul mărit nescris, rândul îndreptat primit, INCAPE, liber după arenă 1.280 MiB (socoteala mea: ~1,2–1,4 GiB).
- **P6-635 = R39-1 intrat** (plus `FROM_ASIDE_RANGE`, cu aceeași formă), și cu rânduri noi în CI. `tools/verifica-rand.py` pe `18126e15`: rândul I16 + `--garda-creste 250` și rândul `fab92af` PRIMIT, codul 0 — sigur, rulat.
- **P6-634 (`--din-deoparte N`), întrebarea „scrie ceva?”:** nu. Fără copie / alt pas / fără `--nefinit-unde`: refuz înainte de primul pas. Copia doar citită (`file_sha` în bucăți de 4 MiB, apoi `ckpt_513_find`, care doar citește). Scrierile rămân închise de `--nefinit-unde` — sigur.
- **R40-1 (sigur, blocaj):** proba `fab92af` va fi **REFUZATĂ** pe placă. `row_phase_513` citește faza din `punct.ck` (117.064, oprit la buget → „bucăți”), nu din copie (faza a doua). Semnătura nu se mai potrivește cu copia → „REFUZAT inainte de primul pas”, nimic scris. QEMU n-a prins: scenariul n-are `--faza-bucati`. Nicio ocolire fără cod. Reparația (6 rânduri) + modelul + ieșirile: `reparatii-5/R40-1/`.
- **R40-2 (unealta `proba`):** refuza greșit rândul pe R10-1 (`--garda-creste N`, `--din-deoparte N` luate drept semnătură). Reparat; verifică acum și R40-1. Lista `PROBA-fab92af.txt` (304 B, `4325c7b4…`). 38 / 38.
- **R40-3 (mărunt):** cu `ore-max 1`, rândul `--nefinit-unde` merge până îl taie ceasul (pe 25 dec: 88.000 → 97.927), deci ultimul `antrenare punct-513` din listă nu rulează (R29-1). „La capăt același `punct.ck`” din cerere se citește din Windows (sha) sau dintr-o listă următoare.
Predicțiile: 1 DA, 2 DA, 3 DA, 4 DA (nimic scris), 5 DA, 6 nu era nicio pierdere de date (DA), dar a ieșit un blocaj neprevăzut (R40-1).

### Primele 10, acum
1. **R40-1** (fără ea proba `fab92af` nu pornește) · 2. **R31-1** (legat ca P6-623, neprobat pe placă) · 3. **R36-2** (legat ca P6-630, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R40-3, R39-2.

## Trecerea 41 (2026-12-27 05:12–05:17) — OS `main` tot `18126e15`; laboratorul: `main` roșu pe `0c7b63f`
Predicția înainte: `PREDICTIE-39.md` (4 din 4 DA). Doar citire de cod și un model pe procesor; nimic pe placă, nimic în QEMU, nimic în depozitul OS.
- `main` nu s-a mișcat de la trecerea 40. R40-1 nu e legată încă: proba `fab92af` rămâne de nepornit. `reparatii-5/R40-1/reparatie.diff` se aplică încă pe `18126e15`. Nicio notă nouă a centrului, legările lui `e25-integrator` sunt neschimbate.
- Laboratorul: `515b191` picat doar la `verifica-rand`. Asta e R39-1, reparată în P6-635 = `18126e15`, care încă nu e trecut prin laborator. `0c7b63f` picat la `raport-lung`.
- **R41-1 (mărunt, probabil):** `raport-lung` pică uneori la încărcarea gazdei, nu din cod: „consola nu ajunge la celelalte fire”, a treia oară (17, 23, 26 dec). Codul nou nu atinge consola (sigur). Lacătul consolei n-are rând, iar testul ia o singură rundă de 10. Reparația: testul reia măsurarea de cel mult 3 ori. Diferența, modelul și proba QEMU sunt în `reparatii-5/R41-1/`.

### Primele 10, acum
1. **R40-1** (fără ea proba `fab92af` nu pornește) · 2. **R31-1** (legat ca P6-623, neprobat pe placă) · 3. **R36-2** (legat ca P6-630, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R40-3, R41-1.

## Trecerea 42 (2026-12-27 08:11–08:20) — OS `main` `18126e15..84701eef` (P6-636, cheia G a pazei în punct; biblioteca `b6f38fa` → `367721c`)
Predicția înainte: `PREDICTIE-40.md` (6 din 6 DA). Doar citire de cod și modele pe procesor; nimic pe placă, nimic în QEMU, nimic în depozitul OS.
- **R40-1 tot nelegată (sigur, blocaj).** Cererea nouă `84701ee` (proba scurtă `--garda-creste 250`, în locul lui `fab92af`) va fi **REFUZATĂ** pe placă înainte de primul pas, nimic scris: `row_phase_513` (r. 23554) citește faza tot din `punct.ck`. `reparatii-5/R40-1/reparatie.diff` se aplică pe `84701ee` (deplasare 21). Unealta `proba` pe `84701ee#2` o refuză cu R40-1; lista e aceeași (304 B, `4325c7b4…`). `verifica-rand.py`: PRIMIT. Sesiunea OS lucrează acum la R40-1 (hub, 07:36).
- **P6-636 nu scrie nimic nou (sigur, citit de două ori).** Refuzul pentru alt G (r. 18640) iese din ramura care doar citește punctul; mesajul „punctul neatins” e adevărat. Fără `--garda-scara`: neschimbat.
- **Ce va spune placa (sigur, `reparatii-5/T42/model_t42.py` (A), 9 / 9):** copia 88.000 (fără chei) cu G 250: `garda_creste: punct lipsa, rand 250: DA` (după R40-1). `punct.ck` 117.064 (`scara 16384` = plafonul) cu G 250: primit. Noaptea cu G 250 scrie `garda_creste 250` și se reia doar cu G 250.
- **R42-1 (sigur, de știut, nu e greșeală):** de la `84701ee`, orice rând cu `--garda-scara` **fără** `--garda-creste` scrie în punct `garda_creste 2000`. Dacă noaptea pornește așa, nu mai poate fi continuată cu `--garda-creste 250` (REFUZAT, punctul neatins). Deci G 250 trebuie pus **de la prima pornire**, și la fel la a doua pornire după `ore-max`.
- **R42-2 (mărunt, sigur):** când punctul e refuzat din alt motiv (de exemplu `garda_buni` ≥ G sub plafon), în același mesaj apare `garda_creste … : DA`. Poate încurca cititorul. Motivul adevărat e scris în paranteză, înainte. Reparația: rândul G se pune doar când eroarea e chiar cea a cheii G.
- **`cb9f0e6` (`finish_folded`, căutarea binară):** aceleași refuzuri ca înainte, și cu scutirea de la 0x708 — sigur, `model_t42.py` (B), 20.000 de încercări, 0 deosebiri.

### Primele 10, acum
1. **R40-1** (fără ea proba `84701ee` nu pornește) · 2. **R31-1** (legat ca P6-623, neprobat pe placă) · 3. **R36-2** (legat ca P6-630, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R42-1, R40-3.

## Trecerea 43 (2026-12-27 11:12–11:20) — OS `main` `84701eef..ecb937d6` (P6-637 = R40-1, P6-638 = R41-1, P6-640 = R42-2)
Predicția înainte: `PREDICTIE-41.md` (5 din 5 DA; al 6-lea punct nu se numără). Doar citire de cod și un model pe procesor; nimic pe placă, nimic în QEMU, nimic în depozitul OS.
- **R40-1 a intrat cum am scris-o (sigur).** P6-637 `a9819f24` = `reparatii-5/R40-1/reparatie.diff`, literă cu literă. Doar citește. Blocajul probei scurte e ridicat.
- **R41-1 a intrat cum am scris-o (sigur).** P6-638 `ad38aec3`: aceleași indexuri de fișier ca diff-ul meu. E doar în testul QEMU.
- **R42-2 a intrat bine (sigur).** P6-640 `ecb937d6`: rândul G apare doar când se termină în `NU`. `reparatii-5/T43/model_t43.py`: 0 greșeli din 94 (înainte 14). Doar textul.
- **Proba scurtă `a9819f2`, cererea nouă:** nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — sigur. Cele trei commit-uri noi nu adaugă scrieri. Scrierile rândului rămân închise de `--nefinit-unde`, ca la trecerile 40 și 42. Unealta `proba` pe `a9819f2`: PRIMIT de `ciclu.rs`, R10-1 trece, pachetul se potrivește, lista e aceeași (304 B, `4325c7b4…`), GATA. Rândul de pornire așteptat: `garda_creste: punct lipsa, rand 250: DA`. `ecb937d6` (`main`) e la fel de bun pentru probă: în plus are doar testul și textul.
- **ERATĂ la trecerea 42 (sigur, drumul urmărit independent, de acord cu `e25-revizie-motor/CHEIA-G-84701ee.md` §2):** am scris „`punct.ck` 117.064 cu G 250: primit” și „noaptea cu G 250 din 117.064”. E adevărat doar pentru cheia G luată singură. Dar la **o noapte din 117.064 nu se ajunge** acolo. Punctul are `oprit: buget`, deci `reluare::row_phase` (`reluare.rs` r. 103–104) alege faza pe BUCĂȚI. Semnătura nu se potrivește, iar `ckpt_513_row_done` îl vede ca faza a doua gata. Rezultatul e `REFUZAT inainte de primul pas: ambele lui faze sunt gata` (`gpu_i14.rs` r. 18582–18590). Nimic scris. **R42-1 rămâne valabil, dar pentru următoarea noapte cu paza** (pachet nou + `antrenare punct-nou`): `--garda-creste 250` de la prima pornire și la orice a doua pornire.

### Primele 10, acum
1. **R31-1** (legat ca P6-623, neprobat pe placă) · 2. **R36-2** (legat ca P6-630, neprobat pe placă) · 3. **R40-1** (legat ca P6-637, se vede la proba scurtă `a9819f2`) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R42-1 (îndreptat mai sus), R40-3.

## Trecerea 44 (2026-12-27 14:12–14:40) — `wip/P6-639` (ZERO-ACC, `7ebab605` + `01fdd308`) și raportul probei GC (`a9819f2`)
Predicția înainte: `PREDICTIE-42.md` (5 puncte numărate; 2 nu se numără, le știam). Doar citire de cod (OS `7ebab605`, `main` `2dd4f152`; Cyber-GPU `367721c`) și un model pe procesor; nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o.
- **Proba GC a ținut ce am predat la trecerea 43 (sigur, din raportul centrului 12:55):** rândul primit (R40-1 a mers și pe placă), nimic scris în `/disk/antrenare/` (`puncte de control scrise in aceasta rulare: 0`), ultimul `antrenare punct-513` nerulat din cauza `ore-max 1` (R40-3, cum am anunțat). R40-1 iese din „Primele 10”: e probat pe placă.
- **P6-639 e corect: `acc` e 0 la pasul 1 fără a doua scriere (sigur, drumul urmărit de două ori).** (1) Urcarea arenei (`gpu_i14.rs` r. 18719–18737) scrie fiecare octet din `[arena, arena + arena_bytes)`: fiecare bucată e golită (`buf.fill(0)`), apoi primește doar greutățile și urcările mici (`fill_arena_piece`, r. 15123–15145), apoi pleacă întreagă prin `copy`. `arena_bytes` (r. 16271–16279) se termină după `acc` (și după zonele `--adunare-loturi`). Deci zerourile ajung fizic pe placă, oricât de murdar e VRAM-ul (alt rând din aceeași pornire, Windows). (2) Între urcare și pasul 1 nimic nu scrie în `acc`: m / v la reluare merg în plan (r. 18749–18772), 1/(S·n) la `res + 16` (r. 18777–18789), locul 1 de lot în plan (r. 18819–18830); zonele lansărilor sunt deja verificate disjuncte de `acc` (r. 18237). Înainte de urcare nicio scriere prin fereastră nu cade în arenă. (3) Verificarea nouă nu poate refuza un rând bun: proba și planul mapat au aceeași aliniere (`VA_BASE` și `alloc_mapped(…, PAGE)` aliniate la pagină; `Accum::new` aliniază la 256). Model: `reparatii-5/T44/model_t44.py` (`IESIRE.txt`): 4.800 de cazuri cu VRAM murdar (reluare da / nu, `--adunare-loturi` da / nu, 3 mărimi de bucată): `acc` murdar 0 cu codul vechi, 0 cu P6-639, 0 refuzate; contra-proba (urcarea tăiată înaintea lui `acc`) iese MURDAR, deci modelul vede greșeala când există.
- **Discul: P6-639 nu adaugă nicio scriere și nu schimbă semnătura punctelor (sigur).** Diff-ul are doar verificarea și două rânduri de raport (unul doar în SIMULARE).
- **T44-1 (mărunt, probabil) — ce dovedește QEMU-ul:** ZQ-1 „la bit în SIMULARE” spune puțin aici. În simulare memoria plăcii pornește probabil goală, deci și un cod care n-ar urca zerourile ar trece. Dovada bună din QEMU e alt rând, care există deja: `bucatile fata de urcarile planului: N / N identice octet cu octet` (compară și bucățile lui `acc` cu imaginea plină de zerouri). Pe placă, dovada e proba ZQ.
- **Proba ZQ — lista recomandată (sigur că e primită):** chiar lista probei GC, octet cu octet, pe stick-ul cu `7ebab60`: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul probei scurte · `antrenare punct-513`, **304 B, `4325c7b4…299c`** (unealta `proba`, `a9819f2` cu `--pe 7ebab605 --ore-max 1`: PRIMIT, R10-1 trece, pachetul se potrivește, GATA; `gata/economie/PROBA-7ebab60.txt`). Nu scrie nimic în `/disk/antrenare/` (`--nefinit-unde`, ca la GC). Martorul e chiar rularea GC de la 11:44 (`cand-857g`, același rând, aceeași pază cu G 250): **ZQ-1 se poate citi pe toți pașii până la capătul mai scurt** (nu doar pe 200), cu `compara_pas_lung`. Între `a9819f2` și `7ebab60` mai e doar P6-638 (testul QEMU). Lipsește P6-640 (doar textul unui refuz): nu contează la probă.
- **`wip/P6-639` se unește curat peste `main` `2dd4f152` (sigur, `git merge-tree`).** Ramura pleacă din `35c1b1e9`, fără P6-640; la unire nu se ciocnesc.

### Primele 10, acum
1. **R31-1** (legat ca P6-623, neprobat pe placă) · 2. **R36-2** (legat ca P6-630, neprobat pe placă) · 3. **R6-1** · 4. **R5-3** · 5. **R5-2** · apoi SC-2, R6-2, R42-1, R40-3, T44-1.

## Trecerea 45 (2026-12-27 17:12–17:40) — nota centrului 17:10 (A3, cererea `2ea6c31` = P6-641, `cand-857h`)
Răspunsul întreg: `A3-2ea6c31.md` (predicția înainte: `PREDICTIE-43.md`, 6 din 7 DA). Doar citire de cod și un model pe procesor; nimic pe placă, nimic în QEMU, nimic în depozitul OS.
- **(1)** A3 scrie în `/disk/antrenare/` doar `punct-proba.ck` (al lui P626 se rescrie: `al altui rand`, de la pasul 1). `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul rămân neatinse — **sigur**. Punctele noi au ~1.446 MiB.
- **(2)** `punct-proba.ck` al lui P626 nu-l mai vrea nimeni. Rularea lui e terminată, deci nu se poate relua (sigur). Nicio cerere nu-l citește (probabil).
- **(3)** Poarta pe bucăți spune **LA LIMITĂ (~360 MiB)**, iar proba pornește. **R45-1 (sigur, blocaj):** aceeași poartă oprește orice noapte pe bucăți la 16 straturi. Reparația e în `reparatii-5/R45-1/` (diff + model: LA LIMITĂ → ÎNCAPE, marja 3.632). L-2: nicio probă nu prinde trecerea spre simboluri fără cod nou (faza ține 7.296 s; `--rata-pe-pas` e oprit cu puncte).
- **(4)** Lista: 344 B, `c575006d…66e5` (`gata/economie/PROBA-2ea6c31.txt`, cu `--permite --punct-513`). Ultimul `antrenare punct-513` rulează (~15–20 min, sub `ore-max 1`). A3 înaintea lui ZQ: da. `ceas 30` (cererea) față de `ceas 60` (planul): de lămurit un singur număr, nu oprește proba.

### Primele 10, acum
1. **R45-1** (fără ea nu pornește nicio noapte la 16 straturi pe bucăți) · 2. **R31-1** (legat ca P6-623, neprobat pe placă) · 3. **R36-2** (legat ca P6-630, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R42-1, R40-3.

## Trecerea 46 (2026-12-27 20:12–20:45) — A3 față de predicție; ce a intrat în `main` după `2ea6c312`; pregătirea A4
- **A3 a trecut** (`rezultate/2026-12-27-workstation-a3/REZULTAT.md`): `PREDICTIE-43` ținută (poarta LA LIMITĂ, marja 360; doar `punct-proba.ck`; `punct.ck` 117.064 neatins).
- **`main` `b0a0915f`:** P6-642 (testul QEMU al notelor la 16 straturi) și P6-643 (navigatorul). Nucleul e neschimbat pe drumul antrenării. R45-1 nu e încă în `main`.
- **A4 citit dinainte:** `A4-2ea6c31.md`. Lista: `gata/economie/PROBA-A4-2ea6c31.txt` (345 B, `9e808dd8…8235`, `--pasi-513 26000`, `ore-max 1`, de două ori). Predicția pentru placă: `PREDICTIE-44.md`.
- **T46-2 (sigur pe cod):** `--pasi-513 26001` nu mai e probă. După R45-1 ar rescrie `punct.ck` 117.064 fără acord, pentru că modelul lui e scos (`ckpt_513_guard`). Azi îl oprește poarta LA LIMITĂ.
- **T46-1 (mărunt):** unealta `proba` socotește tăierea după formă și fază (testele 37 și 37b; 37 / 38, vezi `gata/economie/teste/IESIRE.txt`).

## Trecerea 47 (2026-12-27 23:12–23:40) — ce a intrat în `main` după `b0a0915f`: P6-644 (R45-1), P6-645 (T46-2), P6-646 (navigatorul)
Am făcut doar citire de cod (OS `main` `6ec7e3ed`). Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o.
Raportul ZQ (pornit 22:49 pe `cand-857i`) nu era încă în hub; îl compar data viitoare.
- **R45-1 a intrat literă cu literă (sigur).** Am pus diff-ul meu (`reparatii-5/R45-1/reparatie.diff`) lângă `git show bdca4084`: aceleași rânduri, aceeași condiție (`board && patch_k > 0`), același text în raport.
  Sesiunea OS a mutat doar comentariul „In SIMULARE …” în ramura `else if`, iar așa e corect: în diff-ul meu comentariul stătea între `}` și `else`.
- **T46-2 e reparat bine în P6-645 `fe56b610` (sigur, drumul urmărit de două ori).** Drumul nopții de 16 straturi peste `punct.ck` 117.064:
  - semnătura rândului e făcută din `a` cel mărit (`gpu_i14.rs` r. 15768–15831, apoi r. 18426), deci spune `straturi 16`; punctul spune `straturi 12`;
  - `ckpt_513_find` nu se potrivește, iar ramurile `nf_where`, `after_k` și `row_done` nu se aplică (r. 18583–18607);
  - urmează `ckpt_513_guard` cu semnătura rândului (r. 18612): forma diferă, deci „modelul e scos” nu mai ajunge (r. 23496–23503);
  - fără acord: `REFUZAT inainte de primul pas … (T46-2)`, punctul neatins (r. 23515–23520). Cu acordul `antrenare punct-nou` pentru exact acest punct, rândul pornește, iar acordul se mută și se folosește o singură dată (r. 23505–23513).
  - `ckpt_513_sig_layers` ia primul `straturi N`, adică pe cel din capul semnăturii. Cuvintele adăugate după (`marit 12 -> 16 printre`, amprenta K5) nu conțin `straturi `.
  - Probele (≤ 26.000 de pași) nu trec prin pază (r. 18609), deci A4 nu se schimbă. Rândurile de 12 straturi merg ca înainte.
- **A4 pe `cand-857j` / `fe56b61` (sigur):** se schimbă doar rândurile porții. Rândul nou e `poarta pe faza pe bucati (R45-1) …`, iar poarta dă `INCAPE` cu marja ~3.632, în loc de LA LIMITĂ 360.
  Verdictul porții e folosit doar de `may_start` (r. 16340), iar o probă pornește oricum. Lista rămâne `PROBA-A4-2ea6c31.txt` (345 B, `9e808dd8…8235`), de două ori pe același candidat. Adaosul la predicție, scris înainte de rulare: `PREDICTIE-45.md`.
- **Noaptea de 16 straturi după `fe56b61`, cum ar arăta lista (doar cu „da”-ul lui Adrian pentru pierderea m / v a punctului 117.064):**
  `ceas 30` · `ore-max N` · `antrenare punct-513` · `antrenare punct-deoparte` · `antrenare punct-nou 117064` · rândul · `antrenare punct-513`. **Acordul se scrie cu pasul** (T47-3, mai jos). Am urmărit codul pentru cele două porniri:
  - **Prima pornire (sigur):** `punct-deoparte` copiază 117.064 la `deoparte/punct-513-pas117064.ck` și îl recitește. Numele e altul decât al copiei 88.000, iar discul are 214.704 MiB liberi (raportul A3).
    `punct-nou 117064` scrie acordul: pasul se potrivește, iar punctul e terminat (`oprit` = buget, `run_end` = DA). Rândul folosește acordul și pornește de la pasul 1.
  - **A doua pornire, după o tăiere cu `ore-max` (sigur pe cod):** `punct-nou 117064` e REFUZAT, fiindcă pasul nu mai e al lui `punct.ck` (P6-623); nu se scrie nimic. Asta nu oprește lista: un rând refuzat e sărit (`auto.rs` r. 268–400, `continue`). Rândul își reia propriul punct.
  - **T47-1 (mărunt, sigur):** la fiecare pornire nouă a listei, `punct-deoparte` mai face o copie, a punctului de 16 straturi de atunci (~1,5 GiB, alt nume după pas, ~25 s). Nu strică nimic, doar ocupă loc pe disc. Dacă vrem să scăpăm de ea, a doua listă se scrie fără acel rând (ar fi o altă listă, cu altă sumă).
  - **Dacă tăierea vine înainte de primul punct (pasul 4.000):** `punct.ck` e tot 117.064, deci `punct-nou 117064` scrie din nou acordul și rândul pornește iar de la pasul 1. Se pierde doar timp (sigur).
- **T47-3 (sigur pe cod, PIERDERE DE DATE: munca unei nopți) — `antrenare punct-nou` FĂRĂ pas în lista nopții.** Să zicem că lista e pornită a doua oară. La a doua pornire, acordul fără pas se dă pentru punctul nopții înseși, în două cazuri: (a) punctul e capătul fazei pe bucăți (`run_end` ia orice `oprit` drept capăt); (b) punctul e o tăiere `ore-max` pe simboluri (tăierea scrie și modelul, iar refuzul P6-623 cere model nescos). Rândul `--faza-bucati` vede acordul. `row_phase` spune atunci „rulare nouă”, iar paza îl lasă să pornească de la pasul 1. La pasul 4.000, punctul nopții e scris peste.
  - Pe procesor (`reparatii-5/T47-3/model_t47_acord.py`): azi, 2 din 5 cazuri pierd noaptea; cu reparația, 0.
  - **Până la reparație:** acordul se scrie mereu cu pasul (`antrenare punct-nou 117064`). Unealta face asta cu `--acord-nou 117064` și refuză forma fără pas.
  - **Reparația în OS:** `reparatii-5/T47-3/reparatie.diff` (`run_end`: capătul fazei nu e capăt; acord fără pas refuzat pentru orice punct neterminat). Diff-ul trece `git apply --check` și `cargo check`; în QEMU: `boot` + `antrenare-513-punct-pazit`.
  - Același lucru era valabil și pentru lista „de la capăt” din 26 dec (nota 13:24), care avea `antrenare punct-nou` fără pas. La lista lui `bffcfc2` pasul era trecut (`88000`).
- **T47-2 (mărunt, făcut):** unealta `proba` tot refuză un rând de peste 26.000 de pași fără `--permite punct.ck`, cum e bine. Textul refuzului l-am adus la zi după `fe56b61`. Am adăugat și `--acord-nou <pas>` (testele 38, 38b, 38c; 41 / 42 pe `fe56b610`, `gata/economie/teste/IESIRE.txt`). Lista A4 rămâne PRIMITĂ pe `main` (`verifica-rand.py`; `ciclu.rs` și `auto.rs` nu s-au schimbat de la `2ea6c312`).
- **P6-646 (navigatorul):** nu atinge drumul antrenării, nici discul (doar `js/`). L-am sărit.

### Primele 10, acum
1. **T47-3** (acordul fără pas pierde noaptea la a doua pornire; reparația în `reparatii-5/T47-3/`, până atunci acordul cu pas) · 2. **R31-1** (P6-623, neprobat pe placă) · 3. **R36-2** (P6-630, neprobat pe placă) · 4. **R6-1** · 5. **R5-3** · apoi R5-2, SC-2, R6-2, R42-1, T47-1.

## Trecerea 48 (2026-12-28 02:13–02:25) — OS `main` `6ec7e3ed..75dd9e69` (P6-647 = T47-3, P6-648 = unirea ZERO-ACC) și raportul ZQ
Am făcut doar citire de cod și am rulat testele uneltei pe procesor. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o.
- **ZQ a ținut ce am predat la trecerea 44 (sigur, din `rezultate/2026-12-27-workstation-zq/REZULTAT.md`):** lista GC primită (2 rulate, 0 refuzate), nimic scris în `/disk/antrenare/` (`puncte de control scrise in aceasta rulare: 0`), `punct.ck` 117.064 cu aceeași sumă. ZQ-1 s-a citit pe toți pașii comuni (91 / 91), cum propusesem.
- **T47-3 a intrat literă cu literă (sigur).** Am pus rândurile schimbate din `reparatii-5/T47-3/reparatie.diff` lângă `git diff 6ec7e3ed 1bf21e71`: identice. `run_end` e folosit doar de `antrenare punct-nou` (`antrenare_model513.rs` r. 648), deci schimbarea nu atinge alt drum.
- **Unirea ZERO-ACC (P6-648 `2c84d396`) a adus exact ce era pe `wip/P6-639` (sigur).** Rândurile schimbate în `gpu_i14.rs` și `tests/scenarios.txt` sunt aceleași în `35c1b1e9..7ebab605` și în unire (`f8103335..2c84d396`). Diferă doar un rând din planul P6-639.
- **ZERO-ACC merge și pe faza pe bucăți la 16 straturi (sigur, drumul urmărit de două ori).** Arena urcată (`arena_bytes`, r. 16276–16284) și zona `acc` verificată (r. 16393–16400) vin din același `build`, cu aceeași formă (mărită, pe bucăți), deci `acc` cade în arenă ca la 12 straturi. Fiecare fază e o rulare separată, cu arena ei urcată din nou, deci și faza pe simboluri pornește cu `acc` = 0. Pe placă, la 16 straturi pe bucăți, rândul n-a fost văzut niciodată: primul candidat din `main` care are P6-648 îl arată la A4 (`PREDICTIE-46.md`).
- **Lista nopții de 16 straturi rămâne cea de la trecerea 47 (sigur).** Regulile listei (`ciclu.rs`, `auto.rs`, `reluare.rs`, `verifica-rand.py`) nu s-au schimbat de la `6ec7e3ed`. Unealta dă aceleași rezultate pe `75dd9e69` (41 / 42, cazul 35 nejudecabil ca înainte).
- **T48-1 (sigur că acordul rămâne pe disc; probabil pentru ce face apoi; pierdere de date: m și v ale lui 117.064) — acordul `antrenare punct-nou 117064` pus într-o listă de probă.** `stare/cyber-universe.md` scrie la „Urmează”: „A4 (cererea cu lista, cu `antrenare punct-nou 117064` cu pas)”. A4 e probă (26.000 de pași): scrie `punct-proba.ck` și sare peste paza care folosește acordul (`gpu_i14.rs` r. 18609–18610). Acordul pentru 117.064 rămâne deci pe disc, valabil (`agreed`: același pas, aceeași semnătură, `antrenare_model513.rs` r. 596–599).
  - Starea de plecare: lista A4 are acordul; după A4, `punct.ck` e tot 117.064, iar acordul e nefolosit.
  - Rezultatul greșit: îl ia primul rând care scrie `punct.ck`, din orice listă de mai târziu. Un rând de 12 straturi cu semnătura nopții A2 nu mai e refuzat cu „ambele faze gata” (`ckpt_513_row_done` cere `!agreed`). `row_phase` îl ia drept rulare nouă și pornește de la pasul 1, peste punct. Modelul 117.064 rămâne (e scos), dar m și v se pierd fără ca lista aceea să fi cerut asta.
  - Se vede: ultimul `antrenare punct-513` al listei A4 ar scrie `acordul: … PENTRU ACEST PUNCT`.
  - **Reparația:** acordul stă doar în lista nopții, chiar înaintea rândului care scrie `punct.ck`. Lista A4 rămâne `PROBA-A4-2ea6c31.txt`, fără acord. Unealta `proba` refuză acum `--acord-nou` fără un rând care scrie `punct.ck` după el (cazul 38d, `gata/economie/teste/IESIRE.txt`). Codul OS nu trebuie schimbat.
  - Proba în QEMU (dacă sesiunea OS o vrea): o listă cu `antrenare punct-nou <pas>` + o probă `--pasi-513` mic + `antrenare punct-513` arată acordul tot „PENTRU ACEST PUNCT” la capăt.

### Primele 10, acum
1. **T48-1** (acordul pus într-o listă de probă rămâne pe disc; ocolit de unealtă) · 2. **T47-3** (legat ca P6-647, neprobat pe placă) · 3. **R31-1** (P6-623, neprobat pe placă) · 4. **R36-2** (P6-630, neprobat pe placă) · 5. **R6-1** · apoi R5-3, R5-2, SC-2, R6-2, R42-1.

## Trecerea 49 (2026-12-28 05:10–05:20) — A4 față de predicții; `main` `80eeaa5e`; T49-1

Am citit raportul A4 (`rezultate/2026-12-28-workstation-a4/REZULTAT.md` și rapoartele `os-automat/2026-12-28/ciclu-auto-20261228-0350*` / `-0425*`), ce a intrat în `main` după `75dd9e69` și codul pazei punctelor pe `bdca408` și `f3d94d47`. Doar citire de cod și rulări pe procesor ale uneltei; nimic în QEMU, nimic în depozitul OS.

### A4 față de `PREDICTIE-44` + `-45` (A4 a rulat pe `cand-857j` = `bdca408`, deci se numără 44 cu punctul 2'; `PREDICTIE-46` nu se aplică: `bdca408` n-are P6-647 / P6-648)
| # | Ce am scris înainte | Pe placă | |
|---|---|---|---|
| 1 | de la pasul 1, punctul A3 „al altui rând” | `pornesc de la pasul 1 (… al altui r…)` | DA |
| 2' | rândul R45-1: arena pe bucăți 2.656 ± 5; „pe simboluri 5.928”; INCAPE marja 3.632 ± 40 | 2.657; **5.985**; INCAPE, marja 3.631 | DA la poartă; **NU** la cifra din paranteză |
| 3 | tăierea între 20.500 și 24.000 (socoteala ~22.200) | 22.036 | DA |
| 4 | `OPRITA DE URGENTA … punctul de control scris dupa el`, 1.446 MiB recitit, niciun model | toate | DA (al doilea `antrenare punct-513` al listei 1: nu l-am văzut în rapoartele din hub) |
| 5 | `punct.ck` 117.064 neschimbat | `20a67755…1c8c` | DA |
| 6 | `REIAU … dupa pasul K din 26000`, tot pe bucăți | `REIAU … 22036 din 26000`, `acum: faza pe BUCATI` | DA |
| 7 | paza reia cu S = 16.384, `garda_creste: punct 250, rand 250: DA` | exact așa | DA |
| 8 | 26.000 / 26.000, toate numere, lista 2 în 15–22 min | 26.000, 0 refaceri, 1.069 s = 17,8 min | DA |
| 9 | `punct.ck` la fel la capetele listei 2 | DA | DA |
| 10 | pasul median ±3 % de lista 1 | 114,8 / 114,8 ms | DA |

- **Greșeala de la 2' (sigur, pe cod):** cifra „pe simboluri” din rând e `before = b.arena` (`gpu_i14.rs` r. 16313), adică arena bugetului **înainte** să se scadă R-3. Eu am pus în predicție arena cu R-3 scos (5.928). Diferența, 57 MiB, e chiar R-3 (`R-3 57,0 MiB scos deja` din același rând). Poarta judecă pe arena pe bucăți, deci marja nu e atinsă. Nimic de reparat în OS.

### `main` după `75dd9e69`
- `f3d94d47` (P6-649) + două commit-uri doar de documente: un rând de verificare în CI (rândul A4 PRIMIT), planul și TASKS. **Nimic în nucleu (sigur: `git diff --stat 75dd9e69 80eeaa5e` atinge doar `ci.yml`, `docs/` și `tests/screens/boot.png`).** Lista A4 din cerere = `PROBA-A4-2ea6c31.txt`, fără acord: T48-1 a fost luat cum l-am scris.

### T49-1 (sigur, pe cod, drumul urmărit de două ori; pierdere de date: m și v ale lui 117.064) — stickul are acum `cand-857j` (`bdca408`), care n-are paza T46-2 și nici T47-3
- **Starea de plecare:** pe stick e `cand-857j` (rămas de la A4). Pe disc: `punct.ck` 117.064 (12 straturi) și modelul lui scos (`model_513_pas_117064.kgr`).
- **Rezultatul greșit:** pe `bdca408`, `ckpt_513_guard` (r. 23484) lasă orice rând care scrie `punct.ck` să treacă peste punct dacă modelul e scos (r. 23493: `exported_model` → `Ok`), fără să se uite la numărul de straturi. Un rând de 16 straturi care nu e probă (noaptea A6, sau orice rând de peste 26.000 de pași cu `--mareste-16`) scrie la primul lui punct peste `punct.ck` 117.064 **fără acordul listei și fără „da”-ul lui Adrian**: m și v pierdute. Pe `f3d94d47`, același rând e `REFUZAT … (T46-2)` (r. 23510–23524: `other_shape` trimite la acord). Tot pe `bdca408` lipsește T47-3: un `antrenare punct-nou` fără pas ar da acordul pentru capătul fazei pe bucăți.
- **Cine e atins:** doar o listă care scrie `punct.ck`. A4 și orice probă (≤ 26.000 de pași) nu sunt atinse (scriu `punct-proba.ck`). Cu acordul cu pas în listă (forma din trecerea 47), pierderea e chiar cea cerută; diferența e doar când lista n-are acord sau Adrian spune „nu”.
- **Reparația (fără cod OS):** orice listă care scrie `punct.ck` merge pe un candidat care are P6-645 și P6-647 — azi `cand-857m` (`f3d94d47`, făcut de Laborator la 03:26), care le are pe toate (R45-1, T46-2, T47-3, ZERO-ACC). Unealta `proba` refuză acum o asemenea listă pe un OS fără ele (cazurile 39 / 39b / 39c / 39d, `gata/economie/teste/IESIRE.txt`, 45 / 46 pe `f3d94d47` + `bdca408`); `--permite garda-veche` o lasă, cu notă.
- **Proba în QEMU (dacă sesiunea OS o vrea):** nu e nevoie de una nouă — testul de pornire T46-2 (`ckpt_513_guard_self_test`, cu P6-645) arată deja refuzul; pe `bdca408` același scenariu ar trece peste punct.

### Mărunt (sigur, pe cod) — acordul vechi de pe disc numește pasul 116.964
- A4 a arătat `acord-punct-nou.txt` cu pasul 116.964 (capătul nopții 1 din 24 dec), nefolosit de atunci: e chiar mecanismul T48-1, văzut acum pe placă (un acord nefolosit rămâne pe disc zile întregi).
- Nu face rău azi: `agreed` cere același pas **și** aceeași semnătură (`antrenare_model513.rs` r. 596–599), iar `antrenare punct-nou 117064` din lista nopții de 16 straturi îl golește și îl rescrie (r. 678). Nimic de reparat; de știut doar dacă cineva vede rândul „numește alt punct” în rapoarte.

### Primele 10, acum
1. **T49-1** (stickul `cand-857j` fără T46-2 / T47-3; ocolit de unealtă, de schimbat stickul înaintea primei liste care scrie `punct.ck`) · 2. **T48-1** (ocolit de unealtă) · 3. **T47-3** (legat, neprobat pe placă) · 4. **R31-1** · 5. **R36-2** · apoi R6-1, R5-3, R5-2, SC-2, R6-2.

## Trecerea 50 (2026-12-28 08:12–08:22) — `main` `80eeaa5e..751d34f5` (P6-650, P6-651) și `wip/P6-652` (`854e4dd`, P-A, încă `[~]` la sesiunea OS)

Doar citire de cod și o socoteală pe procesor (`model_pa/`, biblioteca Cyber-GPU `367721c`); nimic în QEMU, nimic în depozitul OS. Predicția înainte: `PREDICTIE-48.md` (5 / 5 DA).

### `main` după `80eeaa5e`
- **P6-650 (T-G4)**: doar un scenariu nou în `tests/lungi.txt` + documente; nucleul neatins (sigur: `git diff --stat`). Scenariul e tare: suma comparată e a fișierului întreg al punctului, iar cheile pazei (`scara 8192` …) intră în fișier înainte de scriere (`gpu_i14.rs` r. 21427 `ck.meta.push`, apoi r. 21432 `save_with`; suma din r. 21438). O reluare care ar uita cheile (S înapoi la 16.384) ar da altă sumă → `NU`, chiar dacă greutățile ar ieși la fel (sigur, urmărit de două ori). Rularea tăiată nu strică martorul: își scrie suma doar la ultimul pas (r. 21437), iar ea se oprește după pasul 2.
- **P6-651**: navigatorul (`js/vm.rs`); nu e în zonele mele. Nimic pentru placă.

### `wip/P6-652` — P-A, poarta fazei pe bucăți judecă și faza pe simboluri de după trecere
- **(1) Nu scrie nimic pe disc** (sigur): diferența atinge doar poarta din `train_513_resident` (planul pe simboluri e construit în memoria procesorului și aruncat, r. 16342–16374); niciun apel de fișiere; refuzul e `return Ok(false)` înainte de orice mapare (r. 16367, 16388). `/disk/antrenare/` neatins pe orice drum nou.
- **(2) Planul de simboluri e cel pe care îl va mapa rularea de după trecere** (sigur, urmărit de două ori): aceleași rescrieri (`rewrite`, r. 16133; toate opțiunile ei sunt cuvinte globale ale rândului, nu țin de fază), R-3 (`dead_on = dead_req`, r. 16031, la fel pe ambele faze), R-8 cerut (`fold_req`; pe bucăți e oprit doar prin `fold_on`, r. 16058, iar rularea pe simboluri are `fold_on = fold_req`), același lot și `acc_n`, T = `ctx` = 512 (= `tl` al rulării pe simboluri pe placă). Ce scade poarta (R-3, R-8) depinde doar de formă, nu de simboluri (`train_step.rs` `with_dead_zones_out` / `with_folded_p`), deci zerourile din P-A dau aceleași cifre.
- **(3) Cifrele refăcute independent** (`model_pa/IESIRE.txt`): simboluri 5.985 − 228 − 504 = 5.253 MiB, total 6.182, **INCAPE marja 1.035**; bucăți 2.656, total 3.586, **INCAPE marja 3.631** (= A4 pe placă). Cea mai rea: simboluri → noaptea pornește. Fără R-8: marja **531** (la 19 MiB de pragul LA LIMITĂ de 512); fără R-3 și R-8: **303 → LA LIMITĂ → noaptea refuzată la pornire** (exact ce vrea P-A).
- **(4) Acoperă și A6** (sigur): poarta rulează pe `grow_on || recipe_shape` (r. 16303), deci și pe un model de 16 straturi din rețeta pachetului (B2), nu doar cu `--mareste-16`. QEMU vede doar ramura `--mareste-16` (în SIMULARE construiește planul de placă și doar raportează).
- **(5) Ce nu acoperă P-A** (probabil, nu e greșeală a ei): verificarea lotului (`batch_fits`, r. 15560–15598) a rulării pe simboluri se face tot la trecere, cu planul întreg (fără R-3 / R-8, fără `acc`): ~5.986 + 256 MiB rezervă față de cea mai lungă bucată liberă; la liberul de 7.474 trece cu ~1,2 GiB. Ar cădea doar dacă faza pe bucăți lasă VRAM fărâmițat — iar atunci rularea trece pe lotul 2, nu se oprește. Trecerea la 16 straturi n-a fost văzută pe placă (A3: „prima dată o vede noaptea însăși”).

### T50-1 (mărunt, sigur pe calcul) — poarta numără arena planului curat, nu a celui rescris
- Planul după rescrierile drumului rapid are 5.986 MiB, bugetul `model_mare::budget` numără 5.985 (`Plan::new_tiles3` fără rescrieri); după R-3 / R-8: real 5.254, poarta 5.253. Marja e mai mare cu ~1 MiB decât cea adevărată. Era și înainte (P6-632); la marja 1.035 nu contează. Nimic de reparat; de știut la PF-1 (marja 1.035 ± 40 o cuprinde).

### Pentru centru
- **Rândul nopții de 16 straturi trebuie să aibă și `--fara-zone-moarte`, și `--p-impaturit`**: doar cu R-3 marja e 531, la 19 MiB de refuz; dacă liberul măsurat în noaptea aceea e mai mic cu 20 MiB decât 7.474, P-A o refuză la pornire (bine că la pornire, dar noaptea nu rulează).
- P6-652 e încă `[~]` (QEMU-ul lung al sesiunii OS rulează); când intră în `main`, citesc unirea.

### Primele 10, acum
1. **T49-1** (stickul pe `cand-857m` înaintea primei liste care scrie `punct.ck`) · 2. **T48-1** · 3. **T47-3** (legat, neprobat pe placă) · 4. **R31-1** · 5. **R36-2** · apoi R6-1, R5-3, R5-2, SC-2, R6-2. (T50-1 e mărunt, nu intră.)

## Trecerea 51 (2026-12-28 11:12–11:20) — `main` `751d34f5..31519f45` (P6-652 unit) și cererile noi

Doar citire de cod și o socoteală pe procesor (`model_lot/`, biblioteca Cyber-GPU `367721c`); nimic în QEMU, nimic în depozitul OS. Predicția înainte: `PREDICTIE-49.md`.

### `main` după `751d34f5`
- **P6-652 a intrat exact cum l-am citit în trecerea 50** (sigur): `854e4dda` e chiar commitul din `wip/P6-652` (același obiect, părinte `751d34f5`); după el doar `docs/` (`STATE.md`, `TASKS.md`, jurnalul). Laboratorul a făcut din el `cand-857n` (11 scenarii, `laborator-tuf/teste-os.md`).
- Legările lui `e25-integrator`: nimic nou de la 25 dec (tura 10). Nota centrului de la 10:38 (plăcile pentru upgrade) e pentru Cyber-GPU și sesiunea OS, nu pentru mine.

### T51-1 (mărunt, sigur: cod + rândurile plăcii) — verificarea lotului socotește 12 straturi și când rândul are `--mareste-16`
- `gpu_i14.rs` r. 15559–15600 (`need(6)`) folosește `a` de dinainte de mărire; forma de 16 straturi apare abia la r. 15766–15779. Pe placă: `lot 6 x 128 … arena 2119 MiB` e același în rulările de 12 straturi și în A3 / A4 (16 straturi). Pe procesor: 2.119 = 12 straturi; 16 straturi = 2.713 (T = 128), 5.986 (T = 512).
- Azi nu strică nimic: lotul 6 încape și cu cifra corectă (6.242 ≤ 7.474, rezervă 1.232 MiB), iar poarta `model_mare` / P-A judecă forma adevărată. Dar rândul spune altceva decât face rularea.
- **Îndrept ce am scris în trecerea 50 (5):** la noaptea cu `--mareste-16`, verificarea lotului de la trecere **nu** numără ~5.986 MiB, ci 4.689 (forma de 12); nu poate cădea pe lotul 2. Cu forma corectă (A6, model din rețetă) numără 5.986 și trece cu ~1,2 GiB. Și dacă vreodată ar cădea pe lotul 2 la trecere, rularea pe simboluri e refuzată înainte de primul pas, punctul neatins (sigur, urmărit de două ori): semnătura are `lot 2 x 512`, `ckpt_513_after_patches` (r. 23645–23657) păstrează lotul punctului (6), deci `ckpt_513_find` dă „al altui rând”, iar ramura `after_k > 0` (r. 18636–18643) refuză.
- Reparația: `reparatii-5/T51-1/` (`reparatie.diff`, 4 rânduri, `git apply --check` pe `31519f45`; `CITESTE.md` cu proba în QEMU).

### Predicția 49
1. 2.119 DA; 4.689 → pe procesor 4.690 (1 MiB peste rândul plăcii, nelămurit; nicio variantă a planului nu dă 4.689) — NU, strict · 2. 5.986 DA · 3. 2.713, cu 594 peste 2.119, DA · 4. DA · 5. DA. → 4 / 5.

### Pentru centru (la prima noapte de 16 straturi)
- Rândul `lot 6 x 512 … arena N MiB` de la trecere: pe un candidat fără T51-1 N = 4.689 (cifra de 12 straturi), **nu e o dovadă de loc** la 16 straturi; dovada e rândul porții P-A (simboluri marja 1.035 ± 40) și `liber după arenă`. Rândul de heap (`… din N MiB mapati`, ~4.100) din `PA-HEAP-854e4dd.md` (revizia motorului) rămâne bun de citit.

### Primele 10, acum
1. **T49-1** · 2. **T48-1** · 3. **T47-3** (legat, neprobat pe placă) · 4. **R31-1** · 5. **R36-2** · apoi R6-1, R5-3, R5-2, SC-2, R6-2. (T50-1 și T51-1 sunt mărunte, nu intră.)

## Trecerea 52 (2026-12-28 14:11–14:25) — `main` `31519f45..d21e348f` (P6-653 Navigator 78, P6-654 Z4-2 partea a doua)

Citire de cod și o probă pe procesor doar pe motorul JS (`reparatii-5/T52-1/`); nimic în QEMU, nimic în depozitul OS, nimic pe placă. Predicția: `PREDICTIE-50.md` — **scrisă după probă** (abatere, spusă acolo).

### P6-654 `d21e348f` [candidat] — primul punct de control nescris oprește rularea
- **Pe o noapte în care punctele se scriu nu se schimbă nimic** (sigur, urmărit de două ori): codul nou rulează doar când `save_with` întoarce eroare (`save_err`, `gpu_i14.rs` r. 21486 / 21509); altfel doar textul rândului de eroare e altul. Comutatorul de test `TRAIN_513_CKPT_FAIL` e 0 pe placă (r. 18460: `if board { 0 }`) și pus la 0 de `ciclu.rs` r. 4261.
- **Oprirea iese prin același loc ca oprirea K2** (sigur): `stopped = Some(...)` + `return Ok(())` din închiderea `run_steps` (r. 20538), cu un rând înaintea verificării K2 (r. 21521–21524); după buclă, aceleași rânduri ca la orice oprire (r. 21735+, seria lungă, jurnalul ferestrelor golit la r. 21796), niciun model scris (modelul se scrie doar la `step == last_step()`, r. 21446).
- **Punctul vechi rămâne** (sigur pentru calea nouă): oprirea vine după ce `save_with` a refuzat; `save_inner` scrie lângă (`write_new`), recitește și abia apoi înlocuiește (`commit_new`) — cum am citit la Z4-1. Nimic nou scris, mutat sau șters în `/disk/antrenare/`.
- **La buget / la capătul fazei pe bucăți nu oprește** (sigur): `last_step()` = `budget_last` când ceasul a spus stop (r. 19208), deci punctul de la buget e „ultimul pas”, ca înainte. Dacă punctul capătului fazei pe bucăți nu se scrie, următoarea pornire a listei reia din punctul vechi al fazei pe bucăți (`oprit` lipsă → nu trece la simboluri, `reluare.rs` r. 95) și reface bucata: nimic pierdut în afară de timp.
- De știut (nu e greșeală, e spusă în plan): o eroare de scriere trecătoare oprește acum noaptea; pierderea e cel mult pașii de la ultimul punct bun. Lista dă și aici „toți pașii au trecut”: rândul care contează e `NU A TERMINAT`.

### P6-653 `3582227c` — motorul JS (nelegat de nucleu)
- Nimic în `kernel/` / `user/`: nu atinge antrenarea, discul sau lista (sigur).
- **T52-1 (mărunt, sigur: probat pe procesor)** — `named_set` (`js/src/vm.rs` r. 8768–8773) nu se uită la `bare` pe prototipurile prin care trece: un obiect cu prototipul o funcție neatinsă al cărei prototip nu mai e `Function.prototype` primește o proprietate proprie la `o.name = …` / `o.length = …` / `o.arguments = …`, deși cea moștenită e nescriibilă (standard 10.1.9.2). Înainte de P6-653 era corect. Reparația (un rând), testul și ieșirea: `reparatii-5/T52-1/`; testele motorului cu reparația 55 / 55.

### Primele 10, acum
1. **T49-1** · 2. **T48-1** · 3. **T47-3** (legat, neprobat pe placă) · 4. **R31-1** · 5. **R36-2** · apoi R6-1, R5-3, R5-2, SC-2, R6-2. (T50-1, T51-1, T52-1 sunt mărunte, nu intră.) Z4-2 iese din listă: partea a doua e în `main` (P6-654), bună la citire.

## Trecerea 53 (2026-12-28 15:44–15:56) — `main` `d21e348f..c8d2cb75` (P6-656) + C-215 (A), fereastra de chat

Citire de cod; o probă pe procesor (logica ferestrei de chat, `reparatii-5/C215/`); nimic în QEMU, nimic în depozitul OS, nimic pe placă. Predicția: `PREDICTIE-51.md`, scrisă înainte.

### P6-656 `7b132298` [candidat] — T51-1 + T55-1 + T55-2
- **T51-1 a intrat cum l-am scris** (sigur): `need()` socotește pe `ag`; în plus rândul spune `socotit pe forma marita, N straturi (T51-1)`.
- **T55-2** (sigur, urmărit de două ori): `grows` = `GROW16 && !(board && a.layers != M513.layers)` — exact condiția cu care mărirea refuză mai jos o rețetă deja de 16 straturi (r. 15791–15793 față de r. 15572), pe același `a` (nereatribuit între ele).
- **T55-1** (sigur): forma mărită care nu încape = `return Ok(false)` înainte de orice mapare, ca celelalte `NU A RULAT`. De știut, mărunt (T53-1, fără reparație): cu `--mareste-16` și alt motiv de refuz al măririi (fără `--zone-comune`, fără `--start-pachet`), un lot care nu încape spune „NU INCAPE la forma marita” în locul motivului adevărat; tot nimic trimis.
- Nimic nou pentru `/disk/antrenare/` (sigur): doar o socoteală pe procesor și textul unui rând.

### C-215 (A) — fereastra de chat cu Kronos
Totul în `CHAT-KRONOS.md` (12 constatări, primele 10). Pe scurt: **C215-1 pierdere de date, sigur, probat** — istoricul e șters și rescris întreg la fiecare răspuns; un disc plin sau o tăiere de curent atunci îl pierde tot. Reparația (adăugare la capăt) + C215-2 (fereastră goală la un răspuns lung), C215-3 (prompt pătratic în istoric), C215-4 (literă tăiată) în `reparatii-5/C215/reparatie.diff`.

### Predicția 51
1 DA · 2 DA · 3 DA · 4 DA (cazul de 10 rânduri n-a atins pragul de 15 din predicție; cel de 24 de rânduri: nicio bulă) · 5 DA (288 de codări, 5,0 MB; reparat 14, același prompt) · 6 DA · 7 DA → 7 / 7.

### Primele 10, acum (antrenarea)
Neschimbate: 1. **T49-1** · 2. **T48-1** · 3. **T47-3** · 4. **R31-1** · 5. **R36-2** · apoi R6-1, R5-3, R5-2, SC-2, R6-2. Ale ferestrei de chat: lista lor în `CHAT-KRONOS.md` (C215-1 e prima).

## Trecerea 54 (2026-12-28 17:12–17:21) — `main` `c8d2cb75..d1adf89a` (P6-657 PF-4 + R56-1/2, P6-658 `docs/CHAT_KRONOS.md`, P6-659 `docs/LISTA-NOPTII.md`)

Citire de cod; o probă pe procesor (`reparatii-5/T54/t54.rs`); `cargo check` al nucleului cu reparația; nimic în QEMU, nimic în depozitul OS, nimic pe placă. Predicția: `PREDICTIE-52.md`, scrisă înainte.

### P6-657 `73e5bd80` [candidat] — PF-4, `--trecere-proba S`
- **Ce scrie în `/disk/antrenare/` (sigur, urmărit de două ori):** doar `punct-proba.ck`. Paza din `train_513_resident` (r. 15636–15640) cere `long && steps_ask <= TRAIN_513_PROBE_MAX`, aceeași expresie cu care se alege locul punctelor (r. 18519 → `ckpt_513_place(.., probe)`). Forma (`ciclu.rs` r. 1285) mai cere N ≤ 26.000, fără `--nefinit-unde` (deci și fără `--din-deoparte`) și fără `--rata-pe-pas`. `--faza-bucati` cere deja `--rata-kronos` și `--punct-513` (r. 1190), deci paza din motor rulează mereu. `punct.ck`, acordul, modelele, copia 88.000 și pachetul: neatinse.
- Se mută doar capătul fazei pe bucăți (`end_s(true)` → `patch_end_s`); bugetul și curba ratei rămân ale rețetei; ambele faze poartă `; trecere proba S`, iar `ckpt_513_after_patches` îl păstrează (testul de pornire o arată). De știut, nu e greșeală: cu S mic, faza pe simboluri a probei pornește cu rata aproape de vârf, nu cu cea de la ~7.296 s ca în noapte.
- **T54-2 · blocaj · sigur, probat pe procesor:** după o probă PF-4 oprită la trecere (sau tăiată pe simboluri), orice probă `--faza-bucati` cu alt S sau fără S e REFUZATĂ, și nicio listă nu curăță `punct-proba.ck`. Reparația e în `reparatii-5/T54/`.
- R56-1 / R56-2 (`1819610e`): schimbă doar textul rândurilor de eroare (bun la citire, probabil: citit o dată).

### P6-659 `docs/LISTA-NOPTII.md` — lista primei nopți de 16 straturi
- Rândurile așteptate din §4 se potrivesc cu codul în punctele pe care le-am urmărit (sigur): acordul folosit la rândul 1; rândul 2 pornește pe simboluri; la a doua pornire, `punct-nou 117064` e REFUZAT pentru pasul greșit; rândul 2 de la a doua pornire, după buget, e refuzat „ambele faze gata” (`ckpt_513_row_done`), fără să scrie nimic.
- **T54-1 · pierdere de date · sigur, probat pe procesor:** în varianta A, un `antrenare punct-deoparte` care spune `NU` nu oprește nimic. `punct-nou 117064` scrie acordul, iar rândul scrie peste 117.064 fără copie, adică A devine B fără niciun cuvânt. Drumul cel mai probabil: o listă tăiată în timpul copiei și apoi pornită din nou (rămâne `.nou`). Reparația e în `reparatii-5/T54/`.
- De știut (fără reparație): la a doua pornire a listei A, `punct-deoparte` copiază și punctul nou de 16 straturi (~1,4 GiB, ~20 s; e loc: ~214 GB liberi în ultimele rapoarte). Nu strică nimic.

### P6-658 `docs/CHAT_KRONOS.md`
Scris la 15:40, înaintea predării mele C215 (15:57), deci nu are C215-1 (istoricul pierdut la o scriere căzută) în lista „de reparat”. Pentru sesiunea OS: C215-1 trebuie trecut acolo (pierdere de date, gata de aplicat în `reparatii-5/C215/`). Restul inventarului nu contrazice ce am citit eu.

### Predicția 52
1 DA · 2 DA · 3 DA (3a, 3b, 3c: toate REFUZATE) · 4 DA · 5 DA → 5 / 5. (O greșeală de numărătoare în test, nu în cod, a fost îndreptată înainte de rularea păstrată în `IESIRE.txt`.)

### Primele 10, acum (antrenarea)
1. **T54-1** (pierdere, sigur; varianta A a nopții de 16 straturi) · 2. **T49-1** · 3. **T48-1** · 4. **T47-3** · 5. **R31-1** · 6. **R36-2** · 7. **T54-2** (blocaj al probelor, sigur) · apoi R6-1, R5-3, R5-2.

## Trecerea 55 (2026-12-28 19:14–19:25) — `main` `d1adf89a..e34476c6` (P6-661), `wip/P6-660` (`f995796c`), diff-urile `e25-drum24/diff/` 01–03
Doar citire de cod; diff-urile e25-drum24 aplicate pe o copie a lui `e34476c6` (`git apply` 01 → 02 → 03 trece); nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-53.md`, scrisă înainte (4 / 4; la 3 lucrul mărunt a ieșit în chat, nu la ecran îngust).

### P6-661 `b5bc6f0c` [candidat] — T54-1 + T54-2
- **Intrat exact (sigur):** liniile schimbate în `kernel/` sunt ale lui `reparatii-5/T54/reparatie.diff`, la literă (comparat linie cu linie), plus două teste de pornire noi. Testele nu scriu nimic pe disc: `punct_deoparte_at` pe un fișier care lipsește se oprește la „NU: niciun punct de copiat”, înainte să facă dosarul.
- **RO55-1 · pierdere de date · probabil, fereastră foarte mică:** semnul `ASIDE_REFUSED` stă doar în memorie. Dacă se oprește curentul chiar în rândul `antrenare punct-nou` (după ce `punct-deoparte` a spus NU), lista se reia de la acel rând (`auto.rs` r. 223–229) cu semnul șters. Atunci `punct-nou` scrie acordul, iar rândul nopții scrie peste 117.064 fără copie. Reparația, în cuvinte: `punct-nou` să nu se uite la semn, ci pe disc. Într-o listă care are `antrenare punct-deoparte`, acordul se scrie doar dacă `aside_path(punct.ck, pasul)` există și are suma punctului. Proba în QEMU: lista A cu `<copie>.nou` lăsat pe disc și cu oprirea mașinii în rândul `punct-nou`.

### `e25-drum24/diff/` 01–03 (față de `e34476c6`) — „refuzurile pe rândurile care nu sunt probă rămân întregi?”
- **01 · da, sigur (urmărit de două ori):** `probe_row = long && steps_ask <= TRAIN_513_PROBE_MAX` este aceeași expresie, cu aceleași legări din `train_513_resident` (r. 15453–15454; nicio redefinire până la r. 18562), cu care se aleg `punct-proba.ck` (`ckpt_513_place`) și „niciun model la capăt” (`model = if probe { 0 }`). Pe placă `TRAIN_513_PROBE_MAX` e o constantă (26.000). Doar compilarea de test o poate schimba (`gpu proba513-sim`). Fără `probe`, textul refuzului lui 20 / 24 este cel vechi, la literă (testul nou îl compară). Forma de 20 / 24 nu ajunge nici la `punct.ck`, nici la un model.
- **02 · da pentru 12 / 16, sigur:** pe un rând care nu e probă, forma nu poate fi 20 / 24, pentru că 01 o refuză înainte. Ramura nouă stă după T55-1, iar coborârea la lotul vechi rămâne neschimbată. Mărunt, probabil: verificarea lotului rulează doar când `--lot-513` e dat și diferă de lotul vechi. O probă de 24 de straturi fără `--lot-513 3` nu trece prin ea și se bazează pe poarta de memorie de mai jos.
- **03 · da pentru rândurile fără `--mareste-24`, sigur:** gramatica e aceeași. `--mareste-24` doar s-a adăugat la cuvintele de dinainte, iar pe placă e primit doar cu N ≤ 26.000 (ciclu) și cu `probe_row` (nucleu). Singurul text schimbat pentru toți e `FORM` („forma corecta: …”), unde s-au adăugat două bucăți. Nimic din `tools/` sau din hub nu îl compară întreg: `after-auto-placa.sh` caută doar „REFUZAT: forma corecta”. Mărunt, fără efect.
- **RO55-2 · blocaj · probabil (devine mai ușor de atins cu 03):** reparația T54-2 compară doar S. Să zicem că o probă de altă formă cu același S a lăsat în `punct-proba.ck` faza pe simboluri (de exemplu o probă de 24 de straturi `--trecere-proba 600`, iar apoi una de 16 straturi `--trecere-proba 600`). Atunci `row_phase` spune „simboluri” și rândul e REFUZAT (ramura `after_k > 0`, r. ~18729), iar nicio listă nu curăță `punct-proba.ck`. Planul P6-661 notează golul („proba obișnuită de altă formă”). Reparația, în cuvinte: în `row_phase_513`, pe o probă, faza pe simboluri se ia doar dacă semnătura punctului este `ckpt_513_after_patches` a semnăturii fazei pe bucăți a rândului de acum. Altfel proba pornește pe bucăți de la pasul 1. Proba în QEMU: `gpu proba513-sim` + `gpu mareste24-sim 1` cu două probe de forme diferite și același S.

### `wip/P6-660` (`f7ce762e`, `f995796c`) — înfățișarea nouă
- Doar desen și teste QEMU (culorile noi în `test_terminal` / `test_desktop`, locul clicului „Sterge conversatia”). Nu atinge discul, punctele sau lista (sigur: diff-ul schimbă doar `user/src/bin/{kronos,desktop}.rs`, `user/src/tema.rs`, `kernel/src/ui/server.rs`, testele din `main.rs`). Scăderile din desen sunt pe constante (960 × 600, bula de cel mult 42 × 12 + 20 px), deci fără depășiri.
- **RO55-3 · arată greșit · sigur (urmărit de două ori):** în `kronos.rs` (wip, r. ~1615), bulele se desenează de jos în sus, iar la prima bulă care nu încape bucla se oprește (`break`). Un răspuns de peste ~18 rânduri (cam 750 de caractere la 42 pe rând; spațiul e de la `top + 18` până la `INPUT_Y - 34`) nu încape niciodată. Atunci fereastra arată conversația **goală**: nici răspunsul, nici întrebarea, nici îndemnul (`turns` nu e gol). La fel, o întrebare foarte lungă cât Kronos scrie. Reparația, în cuvinte: bula cea mai nouă care nu încape se desenează tăiată, cu rândurile de la capăt care încap, și abia apoi bucla se oprește. Proba în QEMU: `kronos-fereastra` cu un răspuns pus de test de 1.000 de caractere; captura trebuie să arate sfârșitul lui.

### Primele, pe gravitate (trecerea 55)
1. RO55-1 (pierdere de date, probabil, fereastră foarte mică) · 2. RO55-2 (blocaj, probabil) · 3. RO55-3 (arată greșit, sigur) · 4. 02: proba de 24 fără `--lot-513` (mărunt, probabil) · 5. `FORM` mai lung (mărunt).

## Trecerea 56 (2026-12-28 20:13–20:25) — `wip/P6-662` (`a33966c4`, `b1594976`) și lanțul `e25-chat-os/diff/` 01–07
`main` nu s-a mișcat de la `e34476c6`. Am citit cod și am aplicat diff-urile pe o copie a lui `e34476c6`: `git apply` 01 → 07 trece, iar `cargo build --release --bin kronos` merge fără avertismente. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-54.md`, scrisă înainte (6 / 6).

### `wip/P6-662` — diff-urile e25-drum24 01–03
- **Intrate neschimbate (sigur):** `e34476c6` + 01 + 02 + 03 dă exact codul din `kernel/` al lui `a33966c4` (`git diff` gol pe `kernel/`). Restul sunt planul, `tests/scenarios.txt`, `tests/lungi.txt` (scenariile noi) și captura `boot.png`. `b1594976` e doar documentație (rândul „fără `acc`” e trecut în TASKS, încă nelegat). Răspunsul meu din trecerea 55 („refuzurile pe rândurile care nu sunt probă rămân întregi — sigur”) ține pentru `wip/P6-662`.

### Lanțul `e25-chat-os` 01–07 — „sigur” / „nu”, pe fiecare
- **Nimic din lanț nu scrie, nu mută și nu șterge în `/disk/antrenare/` (sigur, urmărit de două ori).** Toate scrierile din `kronos.rs` cu lanțul sunt: `append(hist)`, `write_new(<istoric>-scoasa-N.txt)`, `rename` la „Sterge conversatia” (vechi) și `save` la `--rezuma` (vechi). `hist` stă în `dir`, adică `--dosar`, altfel `/disk/kronos` sau `/usb/kronos`. Asta e adevărat și pentru un model ales din `/disk/antrenare/*/`: istoria lui e `dir/conversatie-<model>.txt`. Doar un `--istoric` sau un `--dosar` scris de mână ar putea duce acolo. 03 doar citește (`list`, apoi modelul cu `read_all`). Programul nu-și îngustează drepturile, deci citirea e primită.
- **06 · da, sigur — și repară o pierdere de date care e azi pe `main`, RO56-1 (mai jos).** Ce scrie e doar schimbul nou, la capăt. Un capăt de fișier fără `\n` primește întâi o linie goală. Proprietatea din reparația mea C215-1 e păstrată: înlocuiește `reparatii-5/C215/reparatie.diff`, nu se aplică amândouă.
- **01 · da, cu RO56-2 reparat (sigur).** `write_new` scrie toată discuția într-un singur `write`.
- **02 · da, cu RO56-3 și RO56-4; nu fără 04.** Un răspuns de 128 de simboluri pe 8 rânduri face mai ușor de atins C215-2 (bula mai înaltă decât fereastra, adică fereastra goală). `answer_text` și `answer_ended` se potrivesc între ele: am urmărit marginile (linia goală, eticheta pe ultimul rând neîncheiat, `lines` = 1 la fel ca înainte). Esc și închiderea ferestrei opresc răspunsul, iar ce s-a scris se păstrează.
- **03 · da (probabil, pentru fereastra nouă).** `--fereastra=<model>` deschide fereastra înaintea modelului (r. 2715, `o.window`), iar istoria e pe model. Procesul vechi iese imediat după `spawn_with`. Nucleul nu oprește copiii la ieșirea părintelui (`proc/mod.rs`: doar `kill` după cerere). Nerulat aici: tastele, lista desenată, fereastra nouă.
- **04 · da, sigur** (aceeași regulă ca reparația mea C215-2; socoteala în pixeli: 14 × 22 + 12 = 320 ≤ 336). **05 · da, sigur** (același prompt: lungimea codată crește cu fiecare schimb adăugat în față). **07 · da, sigur** (se taie doar U+FFFD de la capăt, și la Esc).
- **De știut pentru ordinea aplicării:** pe `wip/P6-660` (înfățișarea nouă) se aplică singur doar 05. 01, 02, 03, 04, 06 și 07 dau toate conflicte, pentru că P6-660 a rescris aceleași funcții ale ferestrei. Dacă P6-660 intră întâi, lanțul trebuie refăcut peste el, iar 04 trebuie mutat în desenul nou: acolo e același defect, RO55-3. Dacă intră întâi lanțul, P6-660 se reface peste lanț.

### Constatările noi
- **RO56-1 · pierdere de date · sigur (urmărit de două ori), pe `main` de azi:** `save` (`kronos.rs` `e34476c6` r. 108–120) întâi șterge istoria, apoi o scrie întreagă într-un singur `write`. Nucleul refuză întreg orice `write` de peste 64 KiB (`kernel/src/syscall/mod.rs` r. 563: `len > 64 * 1024` → `E_INVALID`). Așadar, de îndată ce istoria trece de 64 KiB (cam 120–500 de schimburi, după lungimea răspunsurilor), următorul răspuns din fereastră, din `--conversatie` sau din `--intreaba` lasă istoria **goală**. Pe ecran apare doar „istoricul NU s-a salvat: … scriere incompleta”, iar tot ce a corectat Adrian până atunci se pierde. Reparația e diff-ul 06, gata. Proba pe procesor: `reparatii-5/T56/` (92.580 → 0 octeți pe `main`; 801 schimburi cu 06). În QEMU: o istorie de 70 KiB, apoi o întrebare în `kronos-fereastra`.
- **RO56-2 · blocaj (scoaterea discuției) · sigur:** `write_new`, din 01 (și după 06), scrie tot textul scos într-un singur `write`. Peste 64 KiB pică și lasă un `-scoasa-N.txt` gol, iar următorul Ctrl+S face `-scoasa-N+1.txt`, tot gol. Reparația: `append` scrie în bucăți de 64 KiB (`reparatii-5/T56/reparatie.diff`; proba: 94.179 de octeți, 800 de perechi citite de `compara_chat`).
- **RO56-3 · lent · sigur pe mecanism, probabil pe mărime:** în 02, după fiecare simbol, `tick` cheamă `wait_event_for(1)`. Nucleul pune termenul la bătaia următoare a ceasului (`ui/mod.rs` r. 140: `(1 · 100).div_ceil(1000).max(1)` = 1 bătaie; `HZ` = 100). Deci fiecare simbol mai așteaptă 0–10 ms, în medie ~5 ms. La ~13,7 ms pe simbol (socoteala hub-ului, ~73 de simboluri/s), răspunsul ar fi cu ~35 % mai lent (socoteală, nemăsurat). Reparația: tastele citite cel mult o dată la 100 ms (`reparatie.diff`, `LOOK_MS`); costul scade la cel mult ~10 %, în medie ~5 %.
- **RO56-4 · mărunt (numărătorile lui Adrian) · sigur pe cod, probabil că se întâmplă (depinde de model):** 02 oprește răspunsul doar la `Intrebare:` / `Raspuns:` scrise exact. `compara_chat` citește ca etichetă și `Răspuns:`, `intrebare :`, `RASPUNS:`. Dacă modelul scrie un astfel de rând, OS-ul îl ține în răspuns, iar în fișierul scos el devine o pereche nouă sau un „răspuns fără întrebare”. Bucata se pierde din perechea ei, iar numărătorile ies greșit. Reparația: `is_label`, cu aceeași regulă ca `compara_chat` (`reparatie.diff`; proba: 3 / 3 ieșiri citite altfel fără reparație, 1 pereche fiecare cu ea).

### Predicția 54
1 DA · 2 DA · 3 DA (se aplică doar 05) · 4 DA · 5 DA (RO56-3, RO56-4 în 02) · 6 DA (06 repară în plus RO56-1) → 6 / 6.

### Primele 10, acum (chatul)
1. **RO56-1** (pierdere de date, sigur, pe `main`: aplicat 06) · 2. **RO56-2** (blocaj, sigur) · 3. RO55-3 / C215-2 (fereastra goală la răspuns lung: 04 sau reparația în desenul nou) · 4. RO56-3 (lent) · 5. RO56-4 (mărunt) · 6. ordinea lanț / P6-660 (conflicte) · 7. testul QEMU `kronos-fereastra --n 12` de reînregistrat după 02. Antrenarea: neschimbat față de trecerea 54 (T54-1 … R5-2) + RO55-1, RO55-2.

## Trecerea 57 (2026-12-28 23:12–23:30) — unirea P6-662 în `main` (`76e92796`) și cererea de probă 24 × 768 (drumul M)
Am citit cod, am construit nucleul cu `cargo check` și am rulat o probă pe procesor (SIMULARE). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-55.md`, scrisă înainte (6 / 6).

### Răspunsul la cererea `76e9279` (nota centrului 21:51: „sigur” pe commitul unit)
- **(U) Unirea `76e92796` = `wip/P6-662`, sigur.** Arborele lui `76e92796` e identic cu `f31ceae5`; `git diff a33966c4 76e92796 -- kernel/ tools/` e gol (`f31ceae5` și `b1594976` sunt doar documente). Deci în `kernel/` sunt exact diff-urile e25-drum24 01–03, ca în trecerea 56.
- **(1) Rândul probei scrie doar `punct-proba.ck`, sigur (urmărit de două ori).** `--pasi-513 4000` ≤ limita probei → `ckpt_513_place(true, true)` = `punct-proba.ck` (`gpu_i14.rs` r. 23674–23685); pe probă nu se cere acordul (r. 18747: „proba: punctele ei stau separat, punct.ck neatins”); `--mareste-24` e primit doar pe probă și nu scrie model (trecerile 55–56). Scrierea folosește doar `punct-proba.ck.nou` / `.vechi` lângă el. Cele două `antrenare punct-513` doar citesc. Loc pe disc: 214.372 MiB liberi (PF-4, raportul 19:09, r. 247), un punct cere 2.095 MiB.
- **(2) Punctul PF-4 rămas pe disc nu e reluat, sigur.** Rândul 1: `row_phase` vede pasul 8.000 ≥ 4.000 → „punctul de pe disc e al unei rulari terminate” → faza pe BUCĂȚI de la pasul 1 (`reluare.rs` r. 103–105); `ckpt_513_find` dă eroare (alt rând) → „pornesc de la pasul 1”, iar `punct-proba.ck` se rescrie. Rândul 2: punctul de la capătul bucăților al rândului 1 are `trecere proba 300` = rândul → faza pe SIMBOLURI (T54-2, r. 23826 nu se aplică). Rândul așteptat la rândul 1: `acum: faza pe BUCATI (punctul de pe disc e al unei rulari terminate)`.
- **(3) Lista** `gata/LISTA-PROBA-24-marire.txt`: 670 de octeți, doar LF, LF la capăt, sha256 `5d1531d69ddd4982a3c777855c64a7f0a711af5e1755a5fe1d6ca10000707f96`. Bună.
- **(4) Heap-ul (R60-1 al reviziei motorului): de acord, sigur pe cod.** La fiecare punct „într-un fișier” sunt vii deodată 3 copii ale punctului (modelul meu: 3,00 ×). Dacă rândul 2 trece de plafon: PANIC, repornire, `INTRERUPT`; `punct.ck` rămâne neatins (sigur); pe disc poate rămâne un `punct-proba.ck.nou` de 2.095 MiB (probabil nu încurcă: următoarea scriere îl rescrie). **Reparația RO57-1 de mai jos scoate o copie (−2.095 MiB la 24 × 768).** Cu ea, proba are loc și cu ambele rânduri într-o pornire; fără ea, citirea lui N din PF-4 cerută de centru rămâne poarta.

### Constatarea nouă
- **RO57-1 · blocaj (oprirea probei de 24 × 768 sau a unei nopți mari) · sigur (urmărit de două ori), probat pe procesor:** `punct_control.rs` `save_inner`, ramura „un fișier” (r. 340–395 pe `76e92796`): (a) citește tot punctul vechi doar ca să afle generația (R60-2); (b) recitește punctul nou întreg în heap și îl decodează, deci punctul, fișierul și copia decodată sunt vii deodată. Calea pe bucăți face deja recitirea pe sume, bucată cu bucată. **Reparația** (`reparatii-5/T57/reparatie.diff`, +30 / −10, un singur fișier): recitirea pe SHA-256, câte 4 MiB (`file_sha`), și generația din primii 96 de octeți (`read_index`). Vârful scade de la 3 la 2 copii; Z4-1 rămâne întreg (octetul stricat e refuzat cu „recitit”, punctul vechi întreg). Proba: `reparatii-5/T57/` (azi 3,00 ×, reparat 2,02 ×; TOATE TREC). În QEMU: `antrenare-punct-bucati`, `-513-punct`, `-513-trecere-proba`, `--lungi -513-mareste-24-proba`.

### Necitit încă
`wip/P6-663` („fără `acc`” legat, `2842f3d6`, 22:01): nu e în `main` și nu are cerere de probă. Îl citesc la trecerea următoare (reparația T57 se aplică și peste el).

### Predicția 55
1 DA · 2 DA · 3 DA · 4 DA (3,00 ×) · 5 DA (2,02 ×) · 6 DA → 6 / 6.

### Primele, acum (proba 24 × 768)
1. **RO57-1** (blocaj, sigur, reparație gata) · 2. RO56-1 (pierdere de date în chat, sigur, pe `main`: diff 06) · 3. RO56-2 · 4. RO55-1 (probabil) · 5. RO55-2 (probabil) · restul ca în trecerea 56.

## Trecerea 58 (2026-12-29 02:13–02:17) — `main` `76e92796..e0e85ea4` (P6-664, P6-665) și `wip/P6-663-b` (`0f48d037`, „fără `acc`”)
Am citit cod, am rulat `cargo check` al nucleului și o verificare pe textul codului (pe procesor). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-56.md`, scrisă înainte (5 / 5 decise, una cere QEMU). Partea de siguranță: neatinsă de acest cod.

### Ce a intrat în `main`
- **P6-665 (`01e3b0b8`) = `reparatii-5/T57/reparatie.diff`, neschimbat, sigur.** Aplicat pe `76e92796`, `punct_control.rs` e identic octet cu octet cu cel din `01e3b0b8`. Restul commitului: doar `docs/plans/P6-665.md`.
- **P6-664 (`ae64348f`) = lanțul `e25-chat-os/diff/` 01–07 + `reparatii-5/T56/reparatie.diff`, neschimbate, sigur.** Aplicate în ordine pe `76e92796`, `user/src/bin/kronos.rs` e identic cu cel din `ae64348f`. `ab222d4d` schimbă doar captura `tests/screens/kronos-fereastra.png`; `0ea7d9a4`, `e0e85ea4`: doar documente.
- Cererea de probă `01e3b0b` (24 × 768, drumul M) = `76e9279` + T57: răspunsul din trecerea 57 („sigur”, scrie doar `punct-proba.ck`) rămâne, iar cu T57 heap-ul are 2 copii ale punctului, nu 3.

### Constatarea nouă (`wip/P6-663-b`, nu e în `main`)
- **RO58-1 · blocaj (rândul „fără `acc`” nu face pasul 1) · sigur pe cod (urmărit de două ori), probabil cauza opririi din SIMULARE, probat pe textul codului:** în `train_513_resident` (`gpu_i14.rs`), programul nou `colsum_tab_add` (`tab_add_map`, r. 17377) și pagina tabelului lui (`nog_zone`, r. 18405) **nu sunt puse în lista `maps`** (r. 18524–18630) pe care o primește fiecare trimitere (`run_records`, r. 18645, 21033, 21503). Vecinul `colsum_tab` e pus (r. 18537–18538). E aceeași greșeală ca la P6-231 și P6-275, cu același mesaj („SIM: program necunoscut la adresa din QMD”; pe placă: eroare de pagină), iar diagnosticul OS-ului arată exact un program în plus pe listele 1 … 3. **Reparația** (`reparatii-5/T58/reparatie.diff`, +4, un fișier): `maps.extend(tab_add_map); maps.extend(nog_zone);` după `cst_zone`. Fără `--adunare-fara-acc` nu schimbă nimic (ambele `None`). Proba: `reparatii-5/T58/t58.py` (azi 2 lipsă, reparat 0; `main` 0), `cargo check` trece. În QEMU: `--lungi -513-fara-acc`, `boot`.
- Restul legării (refuzurile C-1, semnătura `; fara acc`, ultimul micro-lot fără `g = acc + g`, paza `check_no_g` înaintea trimiterii, rândul C-4): citit, nimic de pierdere de date; nicio scriere nouă pe disc. Masca lui `weights_once` scurtată la micro-lotul 0 („o lansare mai puțin”): n-am urmărit-o până la capăt, o văd la proba din QEMU.

### Predicția 56
1 DA · 2 DA · 3 DA (exact `tab_add_map` și `nog_zone`) · 4 nedecisă aici (cere QEMU) · 5 DA · 6 DA → 5 / 5 decise, 1 nedecisă.

### Primele, acum
1. **RO58-1** (blocaj pentru proba „fără `acc`”, reparație gata) · 2. RO56-2 / RO56-3 / RO56-4: intrate (P6-664) · 3. RO57-1: intrat (P6-665) · 4. RO55-1 (probabil) · 5. RO55-2 (probabil) · restul ca în trecerea 56.

## Trecerea 59 (2026-12-29 05:12–05:23) — `main` `e0e85ea4..62a6ed68` (unirea P6-663 „fără `acc`” + T58) și cererea de probă `0a6c36f`
Am citit cod, am rulat `cargo check` al nucleului (cu și fără `test-gpu-sim`: trec), `t58.py`, `tools/verifica-rand.py` și unealta `proba` (pe procesor). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-57.md`, scrisă înainte. Partea de siguranță: neatinsă de acest cod.

### Ce a intrat în `main`
- **`dbf2e416` = `reparatii-5/T58/reparatie.diff`, neschimbat, sigur** (diff-ul commitului e același octet cu octet). `t58.py` pe `main` `0a6c36fb`: 36 de zone / programe, 0 lipsă din `maps`.
- **Unirea `0a6c36fb` = unirea automată `e0e85ea4` + `dbf2e416`, sigur.** Refăcută aici: singurul conflict e în `docs/TASKS.md`; codul (`kernel/`, `tests/`) e identic cu `0a6c36fb`. T57 (`punct_control.rs`), lanțul de chat (`kronos.rs`), scrierea modelului și `fs/` nu se schimbă la unire.
- **Cuvântul `--adunare-fara-acc` nu trece de la un rând la altul (sigur):** `TRAIN_513_NO_ACC` se pune la fiecare rând (`ciclu.rs` r. 4379) și se șterge după (r. 5212). Martorul din aceeași listă nu-l moștenește.
- **Masca lui `weights_once` scurtată la micro-lotul 0 (lăsată deschisă la trecerea 58): fără efect pe numere, sigur.** În bibliotecă (`grad_accum.rs` r. 460, la `367721c`, cea legată în `kernel/Cargo.toml`), pentru `i == 0` lista iese neschimbată (0 scoase). Masca se uită doar la lungime și la forma blocului. Tăierea ei la lungimea listei nu poate strica forma. Pentru micro-loturile 1 … 3, o mască nepotrivită dă „NU A RULAT, nimic trimis”, nu numere greșite. Scenariul QEMU `-513-fara-acc` are „greutățile o dată = DA” (după OS: 10 / 10).

### Cererea `0a6c36f` (M16, apoi V16 = același rând + `--adunare-fara-acc`; 200 de pași, fără `--punct-513`)
- **(1) Ce atinge în `/disk/antrenare/`: nimic, nici `punct-proba.ck`. Sigur, drumul urmărit de două ori pe `0a6c36fb`.** Fără `--punct-513`, `ckpt_every = 0` → `ckpt_on` fals (`gpu_i14.rs` r. 18666–18679). Sub `if ckpt_on` stau `create_dirs` și `recover` (r. 18788–18796), căutarea punctului și paza acordului (r. 18953 …). Scrierea punctului și a modelului (`write_model`, r. 21790) cer `ckpt_at`, iar `ckpt_at` cere `ckpt_on` (r. 19219). `row_phase_513` (al doilea `recover`) se cheamă doar cu `--faza-bucati` (r. 15437). Deci `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul nu sunt nici citite, nici scrise. Ca la I16 (`I16-2e57096.md`).
- **De știut la citirea rezultatului:** FA-4 din predicția Cyber-GPU spune „doar `punct-proba.ck` rescris”, iar C-2 se teme că V16 ar relua punctul martorului. Pe lista aceasta **nu se scrie și nu se citește niciun punct**: `punct-proba.ck` rămâne cum e (aceeași sumă), iar V16 pornește sigur de la pasul 1. Semnătura cu `; fara acc` (r. 18696) e bună, dar contează abia pe un rând cu `--punct-513`.
- **(2) Pornirea: ambele rânduri PRIMITE, sigur.** `verifica-rand.py` de la `0a6c36fb`: 2 / 2. Pe placă, C-1 nu-l refuză pe V16 (r. 16198–16222): are adunarea pe 4, zonele comune, `-cst` din `--baza`, fără `--faza-bucati`, fără `-pf` / F7 / `--nefinit-unde`. În raport se citesc: `adunare fara acc: tab … MiB (in loc de acc … MiB), … de semne aplicate` (r. 14966), `liber dupa arena` la ambele rânduri (FA-2), `poarta fara acc … tab … in locul lui acc` (C-5, r. 16472), cele 200 de pierderi la ambele (FA-1).
- **(3) Lista, octet cu octet:** `ceas 30` · `ore-max 1` · `antrenare punct-513` · M16 · M16 + ` --adunare-fara-acc` · `antrenare punct-513`, LF, **549 de octeți, sha256 `1c373397181a36720d0457257f7ad1056d42407a765532cde1454b8b5f528bf0`** (`gata/economie/PROBA-0a6c36f.txt`; aceeași cu blocul Cyber-GPU §2, `cmp`). Durata: I16, același rând o dată, a ținut 8 minute (00:19–00:27). Două rânduri încap ușor în `ore-max 1`, deci și ultimul `antrenare punct-513` rulează (probabil). Estimarea de 45–50 de minute e largă.

### Constatarea nouă (în unealta mea, nu în OS)
- **RO59-1 · blocaj pentru o pornire · sigur, probat:** `proba.py` de ieri pierdea pe tăcute al doilea rând al cererii `0a6c36f` („același rând + …” fără etichete). Lista ar fi ieșit doar cu martorul (294 de octeți, `GATA`), iar FA-1 / FA-2 n-ar fi avut cu ce compara. **Reparat** în `gata/economie/proba.py`, cu testul 40 (pică pe unealta de ieri, trece acum; 46 / 47, cazul 35 nejudecabil ca înainte). Cine a scos deja o listă cu unealta pentru `0a6c36f`: trebuie să aibă 549 de octeți, nu 294.

### Predicția 57
1 DA · 2 DA · 3 DA, mai mult decât am prezis (nici `punct-proba.ck` nu e scris) · 4 DA, dar nu din motivul prezis (pe lista asta nu se caută niciun punct) · 5 DA · 6 DA · 7 DA (0 constatări în OS; una în unealta mea) → 7 / 7.

### Primele, acum
1. **RO59-1** (reparat; lista bună: 549 B, `1c373397…`) · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · restul ca în trecerea 58. RO58-1, RO57-1, RO56-2 … 4: intrate.

## Trecerea 60 (2026-12-29 08:13–08:23) — `main` `62a6ed68..9bad9c83` (P6-666 zona de comenzi 1 MiB; P6-667) și cererea de probă `fc01039` (proba-24 reluată)
Am citit cod (OS `9bad9c83`, biblioteca Cyber-GPU `367721c` legată în nucleu), am rulat `cargo check` al nucleului (cu și fără `test-gpu-sim`), `tools/verifica-rand.py` și o probă pe procesor (`reparatii-5/T60/t60.py`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-58.md`, scrisă înainte. Partea de siguranță: neatinsă de acest cod.

### Ce a intrat în `main`
- **P6-667 (`5488f126`): doar `js/` și `pagina/`, sigur.** Nu atinge nucleul, antrenarea sau stickul.
- **P6-666 (`fc010394`), sigur, urmărit de două ori:**
  - Zona de comenzi e de 1 MiB **doar când `TRAIN_513_GROW24` e pus**. Se pune la fiecare rând (`ciclu.rs` r. 4391) numai cu `--mareste-24` + adunare + zone comune + `--start-pachet`, și se șterge după rând (r. 5219), deci nu trece la rândul următor. Se citește în `push_bytes()` la pasul I10 (`gpu_i10.rs` r. 106 / 289). I10 rulează în același lanț, înaintea antrenării, iar `Launched.push` e chiar zona folosită de `train_513_resident` (`l.push.size`). Toate celelalte rânduri au tot 128 KiB (ZR-4: rândul 16 × 768 6 × 4 rămâne 124.080 o. în 128 KiB).
  - Zona vine din VRAM (`GpuMemory::alloc_mapped` → `alloc_phys`, biblioteca `mmu.rs` r. 518). E luată la I10, înaintea porții formei. **Probabil** poarta o vede deja ca VRAM ocupat; oricum ~1 MiB față de marja de 833 MiB nu schimbă nimic. Coada de lucru se ține după `push.size` (`work_queue.rs` r. 387), nu după vechea constantă. O intrare GPFIFO duce până la 2²¹ cuvinte (`push.rs` r. 157), iar o parte a pasului are ~12 KB: ajunge.
  - Rândul ZR-1 se scrie exact cu `din zona de comenzi de 1024 KiB` (r. 21104). Cu 2 × 367.376 = 734.752 ≤ 1.048.576 nu apare `(bucata pasului urmator asteapta locul)`. Verificarea `mai multe parti decat zone de inregistrari` (r. 21099) a trecut deja pe placă la proba-24, înaintea opririi.
  - `NU A RULAT` în rezumat pentru drumul `oprita:`: `train_verdicts` ia acum și `: oprita: `, iar `coada_lista::verdict` dă ESUAT. Am verificat pe toate rapoartele din hub: fiecare `antrenare mini pe placa: oprita: …` e o oprire adevărată (timeout, memorie, bufferul de comenzi, P6-307, profil). Niciun rând bun nu devine ESUAT. **De știut:** de acum, o asemenea oprire se numără la „2 eșecuri la rând” ale cozii (`coada.rs` r. 18 / 261), ceea ce e corect.
  - Simularea: rândul `push_bound_line` e doar raportat (`!board`), nu oprește nimic.

### Cererea `fc01039` (aceeași listă `LISTA-PROBA-24-marire.txt`)
- **(1) Ce atinge în `/disk/antrenare/`: doar `punct-proba.ck`. Sigur.** `git diff 01e3b0b fc010394` nu atinge `punct_control.rs`, `reluare.rs` sau `fs/`. Singura schimbare la semnătura punctului (`; fara acc`) vine doar cu `--adunare-fara-acc`, care nu e în listă. Deci rămâne răspunsul din trecerea 57: `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul neatinse. Rândul 1 nu reia punctul PF-4 (pasul 8.000, „rulare terminată”), pornește pe bucăți de la pasul 1 și rescrie `punct-proba.ck`. Rândul 2 reia faza pe simboluri din punctul rândului 1.
- **(2) Pornirea:** ambele rânduri PRIMITE (`verifica-rand.py` de la `9bad9c83`: 2 / 2). Lista: 670 de octeți, sha256 `5d1531d69ddd4982a3c777855c64a7f0a711af5e1755a5fe1d6ca10000707f96` (recitită acum). Unealta `proba` refuză cererea („niciun rând `test-placa`”: cererea spune doar „aceeași listă”). E un refuz cinstit, nu o listă greșită. Folosiți fișierul de mai sus.
- **(3) După zona de comenzi, ce poate opri încă rândul la 24 × 8 (probabil):** heap-ul la scrierea punctului (RO57-1, reparat în `main` din P6-665, deci acum 2 copii, nu 3) și timpul: 4.000 de pași pe rând cu `ore-max 2`. Nimic nou pe disc pe vreunul din aceste drumuri.

### Celelalte puncte din nota de la 04:11
- **`ks: starea de performanta necitita: eroare hardware 0xffffffff`: cauza nu o știu; probabil e urmarea opririi.** Rândul vine din citirea stării de la capătul lanțului (`gpu_tur.rs` r. 2161–2176, `pstate_step` → un apel GSP-RM). `HardwareFault 0xffffffff` iese când o citire de pe placă întoarce numai biți de 1. Un exemplu este pointerul de citire al cozii GSP (biblioteca `msgq.rs` r. 233). Doar citire, după tot restul. Nimic pe disc. P6-666 nu o atinge. La proba reluată: dacă antrenarea rulează și rândul arată iar `P0` ca la PF-4, a fost urmarea opririi; dacă `0xffffffff` rămâne, e altceva și trebuie citit separat.
- **Cele 12 scrieri blocate și procesul 9 (cod −9) din raportul agentului:** 11 la `i8e-golden` apar în fiecare raport de agent din 24 dec până azi, deci sunt obișnuite. Procesul 9 cu cod −9 apare și pe 25 dec. **Nou e doar 1 la `i14-simbol`.** Rândul brut nu e în hub (raportul agentului are 1.463 o., ciclul din hub nu are rândul), deci nu pot spune ce scriere a fost. **Probabil** ține de drumul de eroare al antrenării. Cer centrului rândul din raportul brut `D:\auto\raport-20261229-0308.txt` dacă se repetă la proba reluată.
- **„0 pași fără `NU A RULAT`”:** reparat de P6-666 pentru oprire (`oprita:`), **dar nu pentru refuzuri**: vezi RO60-1.

### Constatarea nouă
- **RO60-1 · blocaj (o noapte din coadă refuzată apare GATA) · sigur, urmărit de două ori, probat pe procesor:** 12 drumuri de refuz ale lui `train_513_resident` dinaintea primului pas (faza pe bucăți, trecerea la simboluri, `--din-deoparte`, R10-1, P6-519 p. 5, C-201 p.1 = T46-2, GG-4, Z4-2 disc plin, poarta P-A) întorc `Ok(false)` fără rând de verdict. Apelantul (`gpu_i14.rs` r. 13851) aruncă valoarea, `train_verdicts` nu le vede, iar lista se încheie GATA cu 0 pași. Nu se pierd date. **Reparația** (`reparatii-5/T60/reparatie.diff`, +8 / −1): la apelant, pentru `false` fără verdict propriu, se adaugă rândul `NU A RULAT: refuzat inainte de primul pas`. Proba: `reparatii-5/T60/` (azi 13 PICĂ, reparat TOATE TREC); `cargo check` trece. În QEMU: `ghpush` + un scenariu de refuz.

### Predicția 58
1 DA · 2 DA · 3 DA · 4 încape DA; „nu e socotită în poartă” — probabil greșit (zona e luată înaintea porții) · 5 DA · 6 DA · 7 DA · 8 NU (1 constatare, RO60-1) → 6 / 8, una pe jumătate.

### Primele, acum
1. **RO60-1** (blocaj, sigur, reparație gata) · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · restul ca în trecerea 59.

## Trecerea 61 (2026-12-29 11:11–11:13) — `main` `9bad9c83..579ea678` (P6-668, P6-669, P6-670), lista „fără `acc`” cu `--rata-pe-pas` și proba-24 reluată
Am citit cod (OS `951105de`, `05258bdc`, `579ea678`; biblioteca Cyber-GPU `367721c..e9c4ba4`), am rulat `cargo check` al nucleului la `579ea678` (cu și fără `test-gpu-sim`: trec) și `tools/verifica-rand.py` pe cele 4 rânduri ale celor două liste la `0a6c36fb`, `9bad9c83`, `951105de`, `05258bdc`, `579ea678` (toate PRIMITE, ieșirea la fel la fiecare commit). Am căutat în toate jurnalele plăcii din hub (`rezultate/os-automat/`) valorile citite înaintea scrierilor în registrele ferestrei. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-59.md`, scrisă înainte. Partea de siguranță: neatinsă de acest cod.

### Ce a intrat în `main`
- **P6-669 (`05258bdc`) = `reparatii-5/T60/reparatie.diff` litera cu literă în `gpu_i14.rs`, sigur** (comparat rând cu rând); în plus doar două teste de pornire (`ciclu.rs`, `coada_lista.rs`).
- **P6-668 (`951105de`), sigur, urmărit de două ori:**
  - Biblioteca `367721c → e9c4ba4`: în `crates/*/src` **nu e niciun rând șters**, doar adăugiri. Singura schimbare de purtare: `vram_window.rs` nu mai scrie în registrul ferestrei (și în cele trei de golire a tabelei) când citirea dinainte e `0xffffffff` sau un cuvânt de eroare PRIV; întoarce aceeași eroare `HardwareFault` ca înainte (înainte scria, recitea `0xffffffff` și cădea tot acolo). Pe toate jurnalele plăcii din hub: registrele de golire (`0xb830a0 / a4 / b0`, ~146.000 de scrieri fiecare) n-au avut niciodată `0xffffffff` sau PRIV înainte; fereastra (`0x001700`) le-a avut doar de 16 ori, toate după o oprire. Deci pe o rulare bună nu se schimbă nimic.
  - Rândul `StepCut` se scrie o singură dată pe rând (la `k == start`), din aceleași numere ca rândul OS (`qmds.len()`, `cut`, `split`); `guard` / `one_piece` întorc eroare în loc să cadă, iar eroarea devine doar un rând de text. Nu oprește și nu schimbă comenzile.
- **P6-670 (`579ea678`), sigur pentru rândurile fără cuvintele noi:** `--act-comun` / `--ln-comun` se scot din rând doar dacă sunt chiar ultimele cuvinte (înaintea lui `--adunare-fara-acc`); altfel nimic nu se schimbă în textul I9. Steagurile se pun doar pe un rând #513 lung și se șterg după rând (`ciclu.rs` r. 5270–5271). În `train_513_resident`, `plan0.act_shared()` / `ln_shared()` sunt `None` dacă planul n-a trecut prin `with_act_recompute` / `with_ln_recompute` (biblioteca: câmpurile pornesc `None`), deci semnătura punctului, poarta și rapoartele rămân la fel. Refuzul R-4 întoarce `Ok(false)`; după P6-669 rândul `NU A RULAT: refuzat inainte de primul pas` se adaugă și acolo (rândul R-4 scrie `; NU A RULAT,`, nu `: NU A RULAT`), deci lista iese ESUAT. E corect, doar cu două rânduri în loc de unul (mărunt, fără reparație).

### Lista „fără `acc`” cu `--rata-pe-pas` (`LISTA-PROPUSA-rata-pe-pas.txt`, 577 o., sha256 `dde4ea2cb93ebfc330961243b361e10cf90039e3cef081c3cf24e844175dab06`, 6 rânduri, LF, fără CR), pe `0a6c36f` (`cand-886c`)
- **(1) Ce atinge în `/disk/antrenare/`: nimic. Sigur.** Rândurile n-au `--punct-513`, deci `ckpt_every = 0` → `ckpt_off_why = Some("")` → `ckpt_on = false` (`gpu_i14.rs` r. 18666–18679): niciun punct scris, niciun punct citit, nici `punct-proba.ck`. `--rata-pe-pas` nu schimbă asta (r. 18770–18786: doar refuză dacă ar fi puncte). Ca la proba de azi dimineață (FA-4 DA).
- **(2) Ratele la bit: da, sigur.** Textul I9 pune `--rata-pe-pas` înaintea lui `--adunare-fara-acc` (`ciclu.rs` r. 1295, apoi r. 1313), iar `board_test` le scoate în ordine inversă (r. 3389, apoi r. 3402). Deci V16 primește și „fără `acc`”, și rata pe pas. Pasul k ia rata de la (k − 1) × 0,275 s pe ambele rânduri; o refacere a pazei păstrează k.
- **(3) De citit în plus în raport (nu schimbă regula Cyber-GPU):** cu `--rata-pe-pas`, fiecare rând scrie la capăt `rata pe pas (RP-1): 200 pasi, pierderile si normele SHA-256 …; cu greutatile de la capat SHA-256 …` (r. 22311). Aceste două sume la M16 și la V16 sunt dovada la bit (cifrele cu 6 zecimale din rândurile pașilor nu arată o diferență de câțiva biți). FA′-1 pe cifre poate trece și când sumele diferă; dacă sumele sunt egale, FA′-1 e sigur DA.

### Proba-24 reluată (`LISTA-PROBA-24-marire.txt`, 670 o., `5d1531d6…7f96`), pe `951105d`, `05258bd` sau `579ea67`
- **(1) În `/disk/antrenare/` scrie doar `punct-proba.ck`. Sigur, pe oricare din cele trei.** `git diff fc010394 579ea678 -- kernel/` nu atinge `punct_control.rs`, `reluare.rs` sau `fs/`; singurele adăugiri la semnătura punctului (`; act comun`, `; ln comun`) vin doar cu cuvintele noi, care nu sunt în listă. Restul ca în trecerea 60: `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul neatinse.
- **(2)** Ambele rânduri PRIMITE pe toate cele trei. ZR-1 are acum și rândul bibliotecii `… -> INCAPE (rezerva … octeti) (biblioteca StepCut, Cyber-GPU 545)`, fără `NEPOTRIVIRE`. Cu `05258bd` sau mai nou, o oprire înaintea pasului 1 apare `NU A RULAT` și lista ESUAT (RO60-1).

### Constatări noi
Niciuna de blocaj sau de pierdere de date.

### Predicția 59
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 pe jumătate (ratele la fel DA; dar nu scrie nici `punct-proba.ck`, nu „doar `punct-proba.ck`”) · 7 DA ca rezultat, cu alt motiv (nu se reia nimic, pentru că rândurile n-au puncte) · 8 DA (0) → 6 / 8, două pe jumătate.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59. RO60-1 e închis (P6-669).

## Trecerea 62 (2026-12-29 14:12–14:30) — `main` `579ea678..d4c3953d` (P6-670 STATE, P6-671), cererea `579ea67` (R-4 la 16 × 768) și cele două rezultate de azi
Am citit cod (OS `579ea678`, `d4c3953d`; biblioteca Cyber-GPU `e9c4ba4`, `gsp/work_queue.rs`), am rulat `tools/verifica-rand.py` pe rândurile R-4 la `579ea678` și `d4c3953d` și un model pe procesor al zonei de comenzi (`model_zona_comenzi.py`, ieșirea în `rezultat_model_zona_comenzi.txt`). Am căutat în rapoartele plăcii din hub. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-60.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-671 (`d4c3953d`): nimic în `kernel/` sau `tools/`, sigur** (`git diff --stat` gol pe ele); doar `js/`, `pagina/`, `docs/`. `318e92b0`: doar documente.

### Cererea `579ea67` — R-4 la 16 × 768 (martorul I16 + V-R4 `--act-comun` + V-LN `--ln-comun`)
- **(1) În `/disk/antrenare/` nu scrie, nu mută și nu șterge nimic, nici `punct-proba.ck`. Sigur.** Rândurile n-au `--punct-513`, deci punctele de control sunt oprite (ca în trecerea 61, `gpu_i14.rs` r. 18666–18679); diff-ul P6-670 (`05258bdc..579ea678`) nu adaugă nicio scriere pe disc. `punct.ck` 117.064, copia 88.000, modelul, pachetul, acordul: neatinse.
- **(2) Toate patru rândurile PRIMITE** (martorul, V-R4, V-LN și forma comună `--act-comun --ln-comun`), la `579ea678` și la `d4c3953d`.
- **(3) Zona de 128 KiB:** verificarea `need > l.push.size` (r. 21200) e la pasul 1, **înaintea oricărei trimiteri** (r. 21209): dacă CALCUL-ul de 96,7 % / 98,9 % ar greși în sus, rândul iese `NU A RULAT … nimic trimis`, nu oprit la jumătate (sigur). Cum `2 × need > 128 KiB` și la martor, toate trei rândurile au același regim („bucata pasului urmator asteapta locul”), deci „pasul ≤ +2 %” se compară cinstit.
- **Lista** (cuvânt cu cuvânt din cerere, LF, fără CR): `LISTA-R4-579ea67.txt`, 789 o., sha256 `55cf6253cce43e103f5a607f5aa1bf305b5b06379bdf3d407b385552dfd208b0`.

### „Fără `acc`” reluată (`REZULTAT-reluare.md`) față de trecerea 61
- Sumele RP-1 egale (`b1e75b68…` / `e212f0c1…`) = la bit, cum am scris. Disc neatins, cum am scris (sigur, confirmat).

### Proba-24 reluată: oprirea la partea 12 a pasului 11 — ce NU e (cauza n-o știu)
- **Nu e zona de comenzi. Sigur** (drumul urmărit de două ori + modelul). Pe paza cu două locuri, la fiecare pas toate cele 30 de părți ale primei bucăți sunt așteptate înainte să se trimită a doua bucată; atunci zona e goală și `WorkQueue::place` pune a doua bucată la 0, iar prima bucată a pasului următor imediat după ea. Deci de la pasul 2 la pasul 11 **fiecare parte stă în același loc** (partea 12: octeții 136.608–148.880 din 1 MiB); zona folosește doar ~380 KiB și nu se întoarce niciodată. Ordinea așteptărilor e cea a trimiterilor, deci `retire` eliberează mereu (altfel s-ar fi oprit cu „nu are loc”, nu cu timeout).
- **Nu sunt valorile înregistrărilor.** `0x2c1ff` = `0x10000 + 0x100 × 449 + 255` (449 de trimiteri, ultima de 255 de lansări); fără depășire. `0x0` = ultima înregistrare a părții 12 nescrisă: placa n-a terminat cele 255 de lansări (nu știm la care s-a oprit: se citește doar ultima, `gpu_i11.rs` r. 380–384).
- **Probabil e pe placă, nu pe procesor:** după oprire, antrenarea mini pe același canal dă și ea timeout, deci canalul a rămas blocat (o lansare care nu se termină sau o greșeală a plăcii în partea 12), iar oprirea e identică la două rânduri.
- **Ce e nou aici pentru placă:** în hub, **niciun rând cu 8 micro-loturi (`--lot-513 3 --adunare-loturi-8`) n-a trecut vreodată de pasul 10** (24 dec: refuzate înainte de primul pas; 29 dec: 0 și 10 pași). Toate nopțile bune au fost 6 × 4. Deci oprirea poate veni de la 3 × 8 pe drumul paza + două locuri după pasul 10, nu neapărat de la cele 24 de straturi. La 12 sau 16 straturi un rând 3 × 8 nu încape în 128 KiB, așa că azi nu se pot despărți cele două pe placă fără cod nou.
- **De ce simularea n-a prins-o:** probabil pentru că e o oprire a plăcii, nu o greșeală de logică; un scenariu QEMU cu 12 pași ar arăta doar dacă drumul procesorului se schimbă după pasul 10 (eu n-am găsit nimic: rândurile ascunse după pasul 10 citesc la fel tabloul, `long_513_shown` schimbă doar unde ajunge textul).

### Constatări noi
- **RO62-1 · mărunt · probabil:** pe drumul pazei cu două locuri, rândul pasului scrie `(7 trimiteri)` și rândul de la capăt `(7 parti pe pas)`, din `n_parts = n_launch.div_ceil(split)` (r. 16786), deși pasul trimite 31 de părți (rândul `StepCut`: 30 + 1). Nu schimbă nimic; doar numărul din text e greșit. Reparația: pe drumul pazei, numărul din `p1.len() + p2.len()`.
- Niciuna de blocaj sau de pierdere de date.

### Predicția 60
1 DA · 2 DA · 3 DA · 4 NU (nu e zona de comenzi) · 5 pe jumătate (simularea nu putea prinde, dar din alt motiv) · 6 nu s-a putut verifica fără placă (CALCUL-ul OS-ului nu l-am refăcut; oprirea ar fi oricum sigură) · 7 DA (0 de blocaj; 1 măruntă) → 4 / 7, una pe jumătate, una nedecisă.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59; RO62-1 mărunt.

## Trecerea 63 (2026-12-29 16:50–16:58) — `main` `d4c3953d..5f44a82c` (P6-672, P6-673, P6-674) și cererea `032deed` (proba-24 lămuritoare)
Am citit cod (OS `032deedc` / `5f44a82c`; biblioteca Cyber-GPU `76a804e`: `gsp/nocat.rs`, `gsp/golden.rs` `journal_skipped`, `gpu-core/diag.rs`, `mmu.rs`), am rulat `cargo check` al nucleului (cu `test-gpu-sim` și cu `gpu-scrie`: ambele trec), `tools/verifica-rand.py` pe lista cererii și am căutat în jurnalul plăcii din hub (`rezultate/os-automat/2026-12-29/gpu-jurnal-672.txt`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-61.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-673 (RO62-1 + §3a): corect, sigur.** `parts_per_step = p1.len() + p2.len()` (r. 21511) doar pe drumul pazei cu două locuri; rândul pasului și rândul de la capăt îl folosesc; drumul fără pază rămâne la `n_parts`. §3a (r. 13852–13861): eroarea lui #513 primește eticheta lui și `return Ok(())`. **Nu schimbă drumul** (sigur): apelantul (r. 3590) prindea deja eroarea ca rând și era ultimul pas, deci lanțul merge la fel mai departe; `train_verdicts` ia rândul (`: oprita: `), lista iese ESUAT (testele din `ciclu.rs` / `coada_lista.rs`).
- **P6-672 (rândul „unde s-a oprit placa”, rândul zonei pe toți pașii): corect, sigur.** După oprire se citesc înapoi cele `n + 1` înregistrări ale părții prin fereastra VRAM, exact ca la așteptare (`wait_records` → `wait_window`, aceeași fereastră mutată și pusă la loc); nimic trimis. Pasul de 16 o. = `launch_cost::RECORD`, ultima citită = cea așteptată de `wait_records` (sigur). O citire refuzată devine rând („nu se stie”), nu oprire. Socoteala zonei e doar pe procesor. Oprirea plantată (`gpu oprire513-sim`) are două garduri: `!board` și comanda care pe stickul plăcii doar spune „exista doar in build-ul de test”.
- **P6-674 (harta zonelor, rândurile `RC_TRIGGERED`): corect, sigur.** Harta e scrisă o dată la pasul 1 din adresele pe care OS-ul le-a ales deja; căutarea în tabelele de pagini se face în evidența bibliotecii (`mmu.rs` r. 422 / 486, hărți în memorie, numai pagini de 4 KiB), fără nicio citire de pe placă. Scăderile din `zone_of_va_513` sunt păzite de filtre (nu pot da sub zero); `n_slots` ≥ 1 (r. 16718); `Event::Text` are cel mult 32 de octeți (`diag.rs` r. 77). Etichetele din OS sunt aceleași cu ale bibliotecii (`RC_FAULT_VA_HI` / `LO`, `RC_TRIGGERED: …`, `mesaj GSP-RM sarit (numele)`).

### Cererea `032deed` — proba-24 lămuritoare (aceeași listă)
- **(1) În `/disk/antrenare/` scrie doar `punct-proba.ck`, ca în trecerile 60 și 61. Sigur.** Diff-ul `d4c3953d..5f44a82c` nu are nicio scriere, mutare sau ștergere de fișier (căutat pe tot `kernel/` și `tools/`). `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul: neatinse.
- **(2) Nimic nou trimis plăcii. Sigur.** Ce e nou pe placă: doar citirea înregistrărilor după oprire (ca la așteptare) și rânduri de text; codul de simulare nu rulează pe placă.
- **(3) Lista:** `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt`, 670 o., sha256 `5d1531d69ddd4982a3c777855c64a7f0a711af5e1755a5fe1d6ca10000707f96` (recitită acum). Ambele rânduri `test-placa` și cele două `antrenare punct-513` PRIMITE la `032deedc` și la `5f44a82c` (`ceas` / `ore-max` sunt antetul listei, nu rânduri de comandă: unealta le arată ca nefiind pe lista albă, ca întotdeauna).
- **(4) Rândurile `RC_TRIGGERED` vor ajunge în raport? Da, dacă RM le trimite (sigur pe cod, confirmat pe jurnalul din 29 dec).** Pe 29 dec `MMU_FAULT_QUEUED` și `RC_TRIGGERED` au venit la apelul RM al ștergerii cererii de viteză (`ks`), după oprire. Același apel e și acum înaintea lui `rc_after_stop_lines` (`gpu_tur.rs` r. 2183 / 2240 față de r. 2261), iar semnul din jurnal se pune la oprire, înaintea lui. Jurnalul din memorie le păstrează: inelul de 4.096 nu le pierde (pe 29 dec, de la `RC_TRIGGERED` la capătul rândului: ~170 de evenimente). Dacă RM nu pune adresa în mesaj (VA și tipul 0), rândul cu adresa lipsește, iar restul rândurilor rămân (= RC-3 NU, cinstit). Ce nu pot verifica de aici: așezarea câmpurilor `rpc_rc_triggered_v17_02` (e a Cyber-GPU, cu testul lor).
- **De știut (probabil, nu e greșeală):** harta e a pasului 1 al rulării; o rulare are un singur plan (trecerea la simboluri se face în rândul al doilea, care își scrie harta lui), deci pentru o oprire la pasul 11 e harta bună.

### Constatări noi
- Niciuna de blocaj sau de pierdere de date. Nimic mărunt care să schimbe ce citește centrul.

### Predicția 61
1 DA · 2 DA · 3 DA · 4 DA, cu o precizare (fereastra VRAM se mută și se pune la loc, ca la orice așteptare: nu e un registru nou) · 5 DA · 6 DA · 7 DA (0) → 7 / 7.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59.

### Adaos la trecerea 63 (2026-12-29 16:58–16:59) — pornirea centrului 16:20
- **(1) Lista R-4 cu rata pe pas** (`echipa-25/e25-revizie-motor/LISTA-R4-579ea67-rata-pe-pas.txt`, 831 o., sha256 `b91eac4f…1f2ee2`) pe `579ea67` / `cand-886f`: **nimic în `/disk/antrenare/` — sigur** (fără `--punct-513`; `--rata-pe-pas` refuză oricum un rând cu puncte, `ciclu.rs` r. 1305, `gpu_i14.rs` r. 18889). **Același ceas pe pași la toate trei — sigur:** cuvintele R-4 se scot din rând înaintea lui `--rata-pe-pas` (`ciclu.rs` r. 324–343); pasul k+1 ia rata de la k × 0,275 s (`gpu_i14.rs` r. 19569); un pas refăcut de pază își păstrează rata (r. 21319 / 21610); oprirea la buget e tot pe pași (r. 19527). Fără `--rata-pe-pas`, lista = `LISTA-R4-579ea67.txt` la octet. Rândurile PRIMITE la `579ea678`.
- **(2) Cererea `0d3c0ef` (P6-672):** scrie cel mult `punct-proba.ck` — sigur; nou pentru placă doar citirea înapoi a înregistrărilor părții după o oprire, prin aceeași fereastră ca la așteptare — sigur. Rândurile PRIMITE la `0d3c0ef5`; `cargo check` trece cu `gpu-scrie` și `test-gpu-sim`. `032deed` îl cuprinde.

## Trecerea 64 (2026-12-29 17:12–17:14) — `main` `5f44a82c..fecef1ac` (P6-675) și candidatul `cand-908c`
Am citit diff-ul întreg (`js/src/{vm,object,builtins,collections,regexp_builtins}.rs`, `js/tests/eval.rs`, `pagina/`, `docs/`), am căutat în toate `Cargo.toml` cine folosește `cyber_js` și am rulat `cargo test --test eval` în `js/` (46 / 46). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-62.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-675 (Navigator 83, motorul JS): nu atinge nucleul, `tools/` sau listele — sigur.** Fișierele schimbate sunt doar în `js/`, `pagina/`, `docs/`. `cyber_js` e dependența doar a lui `pagina` (`pagina/Cargo.toml` r. 9), iar `pagina` nu e dependența nimănui; nucleul (`kernel/Cargo.toml`) nu le are. Deci nimic din drumul antrenării, al listei sau al stickului nu se schimbă.
- Codul nou (scurtături pentru iteratorul de tablouri, `Map` / `Set` umplute fără apel, două locuri pentru expresiile regulate ținute minte, indicii de loc la căutarea proprietăților): fiecare scurtătură se întoarce la drumul general când ceva nu se potrivește; indicii se verifică înainte de folosire (`entries.get(i)`, fără indexare oarbă). Nu văd o cale de cădere (probabil — e pagina, nu placa).

### Candidatul `cand-908c`
- Laboratorul: `cand-908c` = `032deed` (11 scenarii, candidat bun). `5f44a82c` și `fecef1ac` au același cod de nucleu ca `032deed` (doar `docs/`, `js/`, `pagina/`). **Verdictul trecerii 63 pe cererea `032deed` (proba-24 lămuritoare, `LISTA-PROBA-24-marire.txt`, 670 o., sha256 `5d1531d6…7f96`) rămâne întreg pe `cand-908c`: scrie doar `punct-proba.ck`, nimic nou trimis plăcii — sigur.**

### Rezultate de pe placă
- Încă nu sunt în hub rezultatele probei R-4 (`579ea67`, pornită 16:47) și ale proba-24 a treia. Le citesc la trecerea următoare.

### Constatări noi
- Niciuna.

### Predicția 62
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 DA (0) → 6 / 6.

## Trecerea 65 (2026-12-29 20:12–20:18) — `main` `fecef1ac..e8a798c9` (P6-676, P6-677, unirea P6-660), cererea `10e4396` (proba a doua R-4) și rezultatele R-4 / proba-24 a treia
Am citit cod (OS `10e43967` / `e8a798c9`; biblioteca Cyber-GPU `76a804e`: `gpu-core/diag.rs` `pushed` / `events_since`), am rulat `tools/verifica-rand.py` la `10e43967` pe rândurile listei și am recitit lista la octet. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-63.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-676 (evenimentele pierdute din inelul jurnalului): corect, sigur.** `lost = pushed() − mark − seen` (`gpu_i14.rs` r. 15595): `events_since(mark)` dă exact evenimentele de după semn încă ținute (`diag.rs` r. 389–395), iar `seen` le numără pe toate, nu doar pe cele RC; deci `lost` = cele aruncate de inel. Scăderile sunt cu `saturating_sub`. Doar text în raport, după oprire: nimic trimis plăcii, nimic scris pe disc.
- **P6-677 (zona de comenzi de 1 MiB pe rândul cu ambele cuvinte R-4): corect, sigur.** `push_bytes()` (`gpu_i10.rs` r. 112–120) ia 1 MiB doar când `TRAIN_513_ACT_SHARED` și `TRAIN_513_LN_SHARED` sunt amândouă puse (sau `--mareste-24`, ca înainte). Semnele se pun la începutul rândului (`ciclu.rs` r. 4435–4436), înainte de lanț, și se șterg la capătul lui (r. 5270–5271), deci rândurile I16 și V-R4 din aceeași listă rămân la 128 KiB, octet cu octet. Zona se alege într-un singur loc (`add64_step`, r. 297), aceeași pe care o folosesc #513 și verificarea P6-307 (rândul nou arată `l.push.size`, mărimea adevărată).
- **Unirea P6-660 (înfățișarea nouă): nu atinge drumul antrenării, al listei sau al punctelor — sigur.** `git diff 10e43967..e8a798c9 -- kernel/src/drivers kernel/src/shell tools` e gol; în nucleu doar culorile ferestrelor (`ui/server.rs`) și culorile / coordonatele a trei teste QEMU (`main.rs`). Restul: `user/src/bin/{kronos,desktop}.rs`, `user/src/tema.rs`.

### C-215 (A): fereastra de chat și desktopul nou — ce poate cădea sau arăta greșit
- **Nicio cădere găsită (probabil).** Bulele: `bubble_skip` primește rândurile + 2 (eticheta și marginea), iar fiecare bulă ocupă cel mult (rânduri + 2) × 22 px, deci `y` nu coboară sub bara de sus (socotit: `fit` = 19 la 960 × 600, fix). Scăderile din `room`, `iw`, `sw − 84` sunt pe constante pozitive. Clepsidra și grila nu ies din pânzele lor.
- **RO65-1 (mărunt, sigur):** cât Kronos răspunde, întrebarea apare de două ori: ca bulă „TU” (nou, `kronos.rs` diff r. 243–246) și tot în rândul de scris (se golește abia după răspuns). Reparația în cuvinte: în `draw`, cu `busy`, rândul de scris se arată gol (sau bula nu se mai adaugă).
- **RO65-2 (mărunt, probabil rar):** în lista modelelor (Ctrl+L) eticheta „(in folosinta)” nu mai încape pentru o cale mai lungă de ~93 de caractere: textul pornește de la x = 290 și are cel mult 112 × 6 = 672 px, peste marginea panoului (948) și a ferestrei (960). Înainte încăpea (22 + 672 < 720). Reparația: `tail` la (right − left − 10) / 6 − 16 caractere.
- **RO65-3 (mărunt, probabil):** fereastra are acum 960 px lățime; `create_window` (`ui/mod.rs` r. 42) o mută cu 30 px la fiecare fereastră deschisă (până la 210). Pe un ecran sub ~1.150 px lățime, cu două-trei ferestre deschise, „Trimite” iese parțial din ecran (Enter merge mai departe). Nu știu rezoluția ecranului de pe workstation; proba: QEMU cu `-g 1024x768` și trei ferestre deschise înainte.
- **De știut (mărunt):** „Pastrate: N” numără doar copiile `-vechi-1, -2, …` fără goluri (`kept`), pe când `aside_name` umple primul gol; cu o copie ștearsă de mână numărul iese mai mic. Coloana scrie mereu „Azi”, oricât de vechi ar fi istoricul.

### Cererea `10e4396` — proba a doua R-4 (lista Cyber-GPU neschimbată)
- **(1) Nimic scris, mutat sau șters în `/disk/antrenare/` — sigur.** Niciun rând nu are `--punct-513`, iar `--rata-pe-pas` refuză oricum un rând cu puncte (trecerea 63); diff-ul `579ea67..10e4396` nu adaugă nicio scriere de fișier în nucleu (căutat în `kernel/`). `punct.ck` 117.064, copia 88.000, `punct-proba.ck`, modelul, pachetul și acordul: neatinse.
- **(2) Nou pentru placă: doar mărimea zonei de comenzi pe rândul V-R4LN (1 MiB, aceeași cale ca la proba-24c, care a rulat pe placă) — sigur.** I16 și V-R4: la octet ca la proba R-4 de azi.
- **(3) Lista:** `integrare/cyber-gpu/C-216/LISTA-PROPUSA-R4-impreuna.txt`, 843 o., sha256 `b32bd62a26e2ad205439f8413e340168be409a37a0b124d6a24898516614c3ae` (recitită acum), LF, `ceas 30` · `ore-max 1` · `antrenare punct-513` · I16 · V-R4 · V-R4LN · `antrenare punct-513`. La `10e43967`: **5 / 5 rânduri PRIMITE** (`ceas` / `ore-max` sunt antetul, nu rânduri de comandă).
- **De știut pentru RL-2 (probabil):** zona de comenzi stă în memoria plăcii din I10, înaintea arenei, iar „liber după arenă” e memoria rămasă; pe V-R4LN zona mai mare ia 896 KiB în plus, deci „liber după arenă” poate ieși cu ~1 MiB sub martor + 557 + 270 (încă în banda ± 3). Nu e o greșeală.

### Rezultatele de pe placă (față de verdictele mele)
- **Proba R-4 (`cand-886f`):** la bit la toate trei rândurile, 200 / 200, `punct.ck` neatins la ambele capete — cum am spus (nimic în `/disk/antrenare/`, același ceas pe pași). Cei +17 MiB ai V-R4 nu țin de ce am citit eu (Cyber-GPU: zona `-pmax`).
- **Proba-24 a treia (`cand-908c`):** a oprit iar la partea 12 a pasului 11, cu `MMU_FAULT_QUEUED` / `RC_TRIGGERED`, Xid 0x1f, adresa nenulă în afara oricărei zone a hărții — rândurile P6-674 au ajuns în raport, cum am spus („dacă RM le trimite”). `punct.ck` neatins; `punct-proba.ck` neschimbat (cu 10 pași nu s-a ajuns la pasul 2.000: „scrie cel mult `punct-proba.ck`” a ținut).

### Constatări noi
- Niciuna de blocaj sau de pierdere de date. Trei mărunte de afișare (RO65-1 … RO65-3).

### Predicția 63
1 DA · 2 DA · 3 DA · 4 DA (5 / 5) · 5 DA · 6 DA (mărunte, nicio cădere) · 7 DA · 8 DA · 9 DA (0) → 9 / 9.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59; RO65-1 … RO65-3 sunt mărunte, sub ele.

## Trecerea 66 (2026-12-29 23:13–23:25) — `main` `e8a798c9..e4c44138` (P6-678, P6-679, P6-680), cererea `e4c4413` (proba-24 a patra) și rezultatul probei a doua R-4
Am citit cod (OS `e4c44138`; biblioteca Cyber-GPU `29fecfc`: `batch_ram.rs` `staging_len_max` / `staged`, `train_step.rs` `batch_uploads`, `gpu-compute/layer.rs` `EmbSegments`), am rulat `tools/verifica-rand.py` la `e4c44138` pe rândurile listei și am recitit lista la octet. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-64.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-680 (B), spațiul micro-loturilor în RAM-ul de tranzit: corect, sigur.** `a_stage` = cel mai mare tranzit al formei (`staging_len_max`, rotunjit la 4 KiB), nu al primului lot (`gpu_i14.rs` r. 19556–19563). Tranzitul unui lot pe simboluri = intrări + ținte + `rows` (lungimi fixe) + `off` / `dst` (un rând pe simbol distinct): crește doar cu numărul de distincte, deci cel mai lung e cu toate distincte, până la vocabular — exact lotul pe care îl face `staging_len_max` (la fel pe bucăți: doar bucățile de intrare intră în liste). Zona pierderilor e în tranzit (`staged`, copiile înapoi la coadă), deci verificarea `staging.len() > a_stage` (r. 19951 ultimul micro-lot, r. 19982 ceilalți) acoperă și pierderile. Verificarea pică înaintea oricărei trimiteri a pasului (scrie doar în RAM-ul de tranzit al procesorului) — „nimic trimis pentru pas”, sigur; cu `staging_len_max` corect nu poate pica (e o plasă).
- **P6-680 (A), socoteala pe procesor: nimic trimis, nimic scris pe disc — sigur.** Citește loturile pașilor 1–12 (`data.micro` / `data.get` sunt citiri după indice, fără stare care să schimbe loturile antrenării) și face tranzitul lor pe procesor. **De știut (mărunt, sigur pe cod):** citirile se adună la numărătoarea citirilor de loturi (`citiri()`, `antrenare_mini.rs` r. 321), cu 12 × 8 = 96 în plus la proba-24.
- **RO66-1 (mărunt, sigur pe cod): numărul „distincte” din rândul (A) nu e cel al Cyber-GPU.** Pe bucăți, OS-ul numără distinctele pe toată fereastra (`xj` = ferestrele, cu ultima bucată, a țintelor), iar regula Cyber-GPU (PRE-2: „705…767”, pragul 769, testul `calc_c216_proba24_lansarea.rs` r. 360) numără doar bucățile de intrare. Numărul din raport poate ieși ceva mai mare (cel mult cu numărul simbolurilor din ultimele bucăți: lot 3 × mărimea bucății). **Ce citește centrul:** PRE-1 se hotărăște pe octeți (`capatul pierderilor` față de 20.480), nu pe număr, deci rămâne bun; PRE-2 să se judece pe tranzitul pasului 1 (20.480 B), nu pe „distincte”. Reparația în cuvinte: numărul să fie lungimea listei `dst` (sau distinctele fără ultima bucată a fiecărui text).
- **P6-678 (categoria Kronos în meniu) și P6-679 (RO65-1 … RO65-3): corecte, nu ating drumul antrenării — sigur.** `git diff e8a798c9..e4c44138 -- kernel/src/drivers kernel/src/shell tools` = doar `gpu_i14.rs` (P6-680); în `main.rs` doar teste QEMU. RO65-1: rândul de scris gol cu `busy`; RO65-2: `tail` la `(right − left − 10) / 6 − 16` caractere (scăderea nu coboară sub zero la fereastra fixă de 960 px); RO65-3: `ui::place` ține fereastra întreagă pe ecran (cea mai mare decât ecranul pornește de la 0). „Modele Kronos” = `kronos --fereastra-modele`, cu test în `kronos-fereastra`.

### Cererea `e4c4413` — proba-24 a patra (aceeași listă)
- **(1) În `/disk/antrenare/` scrie cel mult `punct-proba.ck`, ca la `032deed` — sigur.** Diff-ul `e8a798c9..e4c44138` nu are nicio scriere, mutare sau ștergere de fișier (căutat pe `kernel/` și `tools/`); biblioteca `76a804e..29fecfc` doar adaugă. `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul: neatinse.
- **De știut pentru RP-4 (probabil):** regula Cyber-GPU scrie „`punct.ck` / `punct-proba.ck` neatinse (95 %)”. Asta ține doar dacă placa se oprește iar devreme. Dacă pasul 11 trece (RP-1 DA), rândul ajunge la capătul fazei pe bucăți (`--trecere-proba 300`) și la pasul 2.000 (`--punct-513 2000`) și **rescrie `punct-proba.ck`** (acum pasul 8.000, `b384a116…`) — e scrierea pe care lista o cere, nu o greșeală. RP-4 să se citească „`punct.ck` neatins”; dacă cineva mai are nevoie de `punct-proba.ck` de acum, se pune deoparte întâi.
- **(2) Nou pentru placă: doar locul micro-loturilor 1 … 6 în RAM-ul de tranzit — sigur.** Încape: 8 micro-loturi × 28.672 B = 229.376 B față de 32.768 KiB pe loc (rândul `fiecare loc cu jumatatea lui din bucata RAM pentru tranzit (32768 KiB)`, raportul `ciclu-auto-20261229-1813.txt`); ar pica abia peste 4 MiB pe micro-lot. Aceleași programe, aceleași copii.
- **(3) Lista:** `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt`, 670 o., sha256 `5d1531d69ddd4982a3c777855c64a7f0a711af5e1755a5fe1d6ca10000707f96` (recitită acum), neschimbată. La `e4c44138`: **4 / 4 rânduri PRIMITE** (`ceas` / `ore-max` sunt antetul).

### Proba a doua R-4 (`cand-908d`), față de ce am spus
- „Nimic în `/disk/antrenare/`” a ținut (`punct.ck` și `punct-proba.ck` neschimbate la ambele capete); V-R4LN pe zona de 1 MiB a mers 200 / 200, la bit.
- **Avertismentul meu de la RL-2 („poate ieși ~1 MiB mai jos”) nu s-a văzut:** a ieșit fix +827. Probabil „liber după arenă” (`vram_free().0`, r. 19439) e bucata liberă cea mai mare, pe care zona de comenzi, pusă înaintea arenei, n-o micșorează. Nu am verificat a doua oară: probabil.

### Constatări noi
- Niciuna de blocaj sau de pierdere de date. Una măruntă de citire a raportului (RO66-1) și o precizare la RP-4.

### Predicția 64
1 DA · 2 DA · 3 DA · 4 DA (cu precizarea citirilor în plus) · 5 DA · 6 DA (4 / 4) · 7 DA · 8 DA · 9 DA (0) → 9 / 9.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59; RO66-1 mărunt, sub ele.

## Trecerea 67 (2026-12-30 02:13–02:20) — `main` `e4c44138..c9d5c064` (P6-681, P6-682) și rezultatul probei-24 a patra
Am citit cod (OS `c9d5c064`; biblioteca Cyber-GPU `29fecfc`: `train_step.rs` `batch_uploads_patches` / `batch_uploads`, `batch_ram.rs` `via_ram*`, `gpu-compute/layer.rs` `EmbSegments::patch_tokens`), rezultatul `rezultate/2026-12-29-workstation-proba-24/REZULTAT-a-patra.md` și rândurile (A) din `rezultate/os-automat/2026-12-30/ciclu-auto-20261230-0050-randuri-513.txt`. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-65.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-681 (RO66-1): corect, sigur.** În bucla (A) (`gpu_i14.rs` r. 19584–19603) „distincte” = lungimea urcării de la `seg_tok.dst` / 4. Pe bucăți, `batch_uploads_patches` pune `(seg_tok.dst, dst în octeți u32)`, iar `dst` vine din `patch_tokens`, care numără doar bucățile de intrare (`n = bucăți − 1`), fără bucata țintelor; pe simboluri, `batch_uploads` pune același rând. Niciun drum nou de oprire: `via_ram` / `via_ram_patches` cheamă deja aceeași `batch_uploads*` (urmărit de două ori). Doar textul unui rând pe procesor, înaintea pasului 1; verificarea (B) pe pas neatinsă.
- **P6-682 (`js/`, `pagina/`): nu atinge nucleul — sigur.** `cyber_js` e cerut doar de `pagina/Cargo.toml`; `kernel/` are doar `cyber_json`. Am citit diff-ul: cache-ul de texte scurte (`piece`) și al numelor (`static_atom`) compară textul / adresa înainte să dea înapoi ceva, iar `hash_of` e aceeași socoteală ca `JsStr::hash` (sigur). **RO67-1 (mărunt, doar în cod):** în `js/src/value.rs` comentariul „A string with a copy of these units.” a rămas lipit de `hash_of`, iar `from_slice` a rămas fără el.

### Proba-24 a patra (`cand-908e`), față de ce am spus
- „Scrie cel mult `punct-proba.ck`” a ținut: `punct.ck` 117.064 la ambele capete, `punct-proba.ck` rescris (pasul 4.000, 24 × 768), nimic altceva. Precizarea mea la RP-4 (rescris dacă pasul 11 trece) s-a văzut; Cyber-GPU a despărțit-o în RP-4a / RP-4b.
- „Încape” a ținut: 8 × 28.672 B pe bucăți și 8 × 40.960 B pe simboluri, față de 32.768 KiB pe loc.
- **RO66-1 n-a schimbat nimic la proba asta (probabil).** Din cele 96 de micro-loturi ale pașilor 1–12, tranzitul crește cu 512 B la fiecare 64 de distincte, cu margini curate la 516 + 64·k (17.920: 425–447 · 18.432: 483–502 · 18.944: 516–575 · 19.456: 581–639 · 19.968: 649–707 · 20.480: 709–767 · 20.992: 781–820) — MĂSURAT din raport. Unde numărul stă lângă o margine (516, 581, 709), bucata țintelor a adus cel mult un simbol nou. Deci PRE-1 / PRE-2 ies la fel pe octeți și pe numărul din raport. PRE-2 (lotul planului la pasul 1): 721 distincte, 20.480 B — în banda 705…767: DA (probabil; Cyber-GPU judecă).
- **Întrebarea centrului (pasul 1, micro-lotul 6 la 20.992 B, în afara șirului 0…5): nu putea strica nimic — sigur pe cod.** Micro-lotul j (0 … n−2) stă la `(j + 1) · a_stage` în jumătatea locului (r. 19979; la fel înainte, cu spațiul vechi). Cu n = 8, micro-lotul 6 stă ultimul, la 7 · 20.480; ce trece peste el cade la 8 · 20.480, unde nu stă niciun micro-lot (cel de la capăt, al planului, e la 0), tot în jumătatea locului (verificarea `at + tranzit ≤ stage_cap`). Doar 0…5 pot călca peste lotul următor; de aceea regula Cyber-GPU are 0…5. Se potrivește cu proba a treia: pașii 1–10 au trecut, deși micro-lotul 6 a trecut de 20.480 B la pașii 1 și 4.
- **RO67-2 (mărunt, afișare, sigur pe cod):** rândul de capăt al lui (A) caută „primul micro-lot 0-{n−2}” (r. 19598, `j + 1 < acc_n`), deci a scris „pasul 1, micro-lotul 6”, nu pasul 11, micro-lotul 2 (cel care a oprit placa). Reparația: șirul 0 … n−3 (cele care pot călca peste lotul următor), sau micro-lotul n−2 numit separat „fără vecin”.

### Constatări noi
- Niciuna de blocaj sau de pierdere de date. Două mărunte: RO67-1 (comentariu mutat în `js/`), RO67-2 (rândul de capăt al lui A).

### Predicția 65
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 DA (RP-4b) · 7 NU (numărul din raport n-a ieșit peste regulă din cauza bucății țintelor) · 8 DA (0) → 7 / 8.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59; RO66-1 închis (P6-681); RO67-2 și RO67-1 mărunte, sub ele.

## Trecerea 68 (2026-12-30 05:11–05:20) — `main` `c9d5c064..1aa9648c` (P6-683, P6-684) și cererea `b976dc1` (P6-680 pe forma nopții de 16 × 768)
Am citit cod (OS `b976dc1` și `1aa9648c`), lista din hub `integrare/cyber-universe/C-216/LISTA-NOAPTE-P6-680.txt`, lista Cyber-GPU `integrare/cyber-gpu/C-216/LISTA-PROPUSA-R4-impreuna.txt` și rapoartele R-4 din `rezultate/os-automat/2026-12-29/`. Am rulat `tools/verifica-rand.py` la `b976dc1` (pe procesor). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-66.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **P6-683 (RO67-2): corect, sigur.** În bucla (A) (`gpu_i14.rs` r. 19573–19625): micro-loturile cu `j + 2 < n` merg la „primul micro-lot 0-(n−3) (cu vecin dupa el)” = PRE-1; micro-lotul n−2 (`j + 1 < n`) merge separat la „fara vecin dupa el”; ultimul (n−1, coada sub micro-lotul 0) ca înainte. Doar textul unui rând pe procesor, înaintea pasului 1; nimic trimis, verificarea (B) pe pas neatinsă. `acc_n` e cel puțin 2 (r. 16099), deci nu există caz fără micro-lot n−2. Față de `c9d5c064`, nucleul diferă doar prin aceste 17 rânduri (`git diff --stat`): nimic nou pentru placă. Scenariul `-513-q8-adunare-4` așteaptă la 4 micro-loturi „0-1 (cu vecin dupa el)” + „fara vecin dupa el, RO67-2)”: se potrivește cu codul.
- **P6-684 (`js/`, `pagina/`): nu atinge nucleul, sigur.** `cyber_js` e cerut doar de `pagina/Cargo.toml` (r. 9). RO67-1 e încă acolo (`js/src/value.rs` r. 181–183: comentariul lui `from_slice` deasupra lui `hash_of`), cum spune și starea OS (intră cu predarea Navigatorului).

### Cererea `b976dc1` (centrul o va rula după „sigur” × 2)
- **(1) Ce scrie în `/disk/antrenare/`: nimic — sigur.** Rândul n-are `--punct-513`: `ckpt_every = 0` → `ckpt_off_why = Some("")` → `ckpt_on = false` (r. 19069–19082), deci niciun punct, nici `punct-proba.ck`; cu `--rata-pe-pas` orice punct ar fi oricum refuzat înainte de primul pas (r. 19183–19188). Drumurile de scriere sunt cele de la `e4c4413` (trecerea 66: le-am urmărit), plus doar P6-681 / P6-683 (text). `punct.ck` 117.064, copia 88.000, modelul, pachetul și acordul: neatinse; cele două `antrenare punct-513` doar citesc.
- **(2) Pornirea e primită — sigur pe cod, MĂSURAT pe procesor.** `verifica-rand.py` la `b976dc1`: `PRIMIT`, 1 / 0. Rândul e literă cu literă primul rând (martorul I16) al listei R-4 a Cyber-GPU, care a rulat pe placă pe 29 dec (sumele RP-1 `b1e75b686157278d` / `e212f0c14e9f9797` sunt în `ciclu-auto-20261229-1154*` și `-2144*`…`-2154*`). Refuzul nou al lui P6-680 la pornire ((n−1)·spațiu + cel mai mare tranzit > bucata locului) nu se poate atinge: 3 × 77.824 + 74.240 = 307.712 B față de 32 MiB. 77.824 = 74.240 rotunjit în sus la 4 KiB (19 × 4.096): se potrivește cu N-3.
- **(3) Lista: bună.** 308 octeți, LF, fără CR, sha256 `f806fce2900269087fec13e5c64ca6d91747697622daac9cce970c6e9c4dc4b4` (am socotit-o), `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513`. Fără `punct-nou`, fără `copiaza-pachet`.
- **Ce se citește (de știut):** N-1 pe două rânduri după RO67-2: „primul micro-lot 0-1 (cu vecin dupa el)” și „micro-lotul 2 (fara vecin dupa el, RO67-2)”; „ultimul micro-lot peste el” e separat și nu intră în N-1. N-2: sumele RP-1 nu depind de locul micro-loturilor în RAM-ul de tranzit (aceleași date, același drum spre arenă) — probabil, judecă Cyber-GPU. `liber dupa arena` nu se mișcă din cauza lui P6-680: tranzitul stă în RAM, nu în VRAM (probabil).

### Constatări noi
- Niciuna.

### Predicția 66
1 DA · 2 DA · 3 DA (niciun punct deloc) · 4 DA · 5 DA · 6 DA (paranteza greșită: aici sunt 4 micro-loturi, nu 8) · 7 DA · 8 DA · 9 DA (0) → 9 / 9.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · restul ca în trecerea 59; RO67-2 închis (P6-683); RO67-1 mărunt, la Navigator.

## Trecerea 69 (2026-12-30 08:13–08:45) — `main` `1aa9648c..47bc1dd6` (P6-685, P6-686, P6-687: C-215 (A) p. 2, 3, 6) și rezultatul probei `b976dc1`
Am citit cod (OS `47bc1dd6`) și rezultatul probei (`rezultate/2026-12-30-workstation-n680/REZULTAT.md`). Am rulat pe procesor tăierea la propoziție, luată direct din `kronos.rs` (`reparatii-5/T69/proba.sh`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-67.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Proba `b976dc1`
Cum am spus în trecerea 68: nimic scris (`punct.ck` 117.064 `20a67755…` la ambele capete, `punct-proba.ck` neatins); rândul PRIMIT; N-2 la bit, N-3 77.824 B.

### Ce a intrat în `main`
- **Nimic pentru placă și pentru antrenare — sigur.** Cele trei commituri schimbă `user/src/bin/kronos.rs` (fereastra și `--conversatie`) și, în nucleu, doar `test_kronos_window` (`kernel/src/main.rs` r. 9669…), care rulează numai cu `feature = "test-kronos-fereastra"` (r. 486–487).
- **P6-685 (tăierea la ultima propoziție întreagă):** UTF-8 corect (indicii merg pe `char_indices` și `len_utf8`), nu dă niciodată răspuns gol (un sfârșit cere o literă sau o cifră înainte) — sigur. Două greșeli, mai jos (RO69-1, RO69-2).
- **P6-686 (derularea):** `scrolled` nu trece de capete (saturare, `count − 1`), istoria goală nu derulează; `older = bubbles.len() − skipped − shown` nu poate da sub zero; în lista de modele Sus / Jos rămân ale listei (ramura `picking` e înainte) — sigur. Rândul de ajutor (93 de caractere × 6 px = 558 px) încape în cei 664 px ai stării. O măruntă (RO69-4).
- **P6-687 (răspunsul pe parcurs):** desenul la primul simbol și apoi cel mult o dată la 100 ms; la capăt `partial` se golește și fereastra se redesenează din istoric — sigur. O încetinire posibilă (RO69-3) și o măruntă (RO69-5).

### Constatări noi
- **RO69-1 — `kronos.rs` r. 1443–1478 (`cut_at_sentence`), arată greșit, SIGUR (probat pe procesor).** Un răspuns tăiat la buget care începe cu o listă numerotată („1. Deschizi fereastra și…”) rămâne doar „1.”, iar așa se scrie și în istoric: „1.” e luat drept sfârșit de propoziție. La fel „…\n2.” la capăt. Reparația: un număr urmat de `.` la început de rând, după `:` sau după sfârșitul unei propoziții nu e sfârșit („în 2026. Apoi” rămâne). Diff + proba: `reparatii-5/T69/` (pe `main`: 3 / 16 greșite; reparat: 0 / 16). În QEMU: cazurile 13–16 în `--test-taiere`.
- **RO69-2 — `kronos.rs` r. 1662 și 1681, mărunt, sigur pe cod.** Dacă răspunsul se încheie singur (rândul gol, `ANSWER_LINES`) exact pe ultimul simbol al bugetului, condiția `out.len() == budget` îl taie totuși înapoi: se poate pierde ultimul rând întreg, fără punct. Reparația: ține minte `answer_ended` din buclă și nu tăia atunci (în același diff). Nu se poate proba fără model.
- **RO69-3 — `kronos.rs` r. 2009 (`draw`) chemat din `tick` la fiecare 100 ms, lent, probabil.** Fiecare desen recitește tot istoricul de pe disc și rupe în rânduri toate schimburile, și cele nevăzute; acum asta se face și în timpul generării, în aceeași buclă. Cu un istoric mic nu se simte; cu unul de sute de KiB pe stick ar încetini scrisul simbolurilor. Reparația: istoricul citit o dată la începutul întrebării, ținut în `Chat` cât `busy`. În QEMU: un istoric de ~1 MiB și simbolurile pe secundă cu și fără desen.
- **RO69-4 — `kronos.rs` r. 1832–1840 (`scrolled`, Home), mărunt, sigur pe cod.** Home duce `scroll` la `count − 1`: pe ecran rămâne o singură bulă (prima întrebare), jos, iar fereastra e goală deasupra; la fel ultimele apăsări pe Sus. Reparația: plafonul lui `scroll` = cel mai mic număr la care „^ N mai vechi” ajunge la 0 (fereastra rămâne plină).
- **RO69-5 — `kronos.rs` r. 2320–2324, mărunt, sigur pe cod.** Când istoricul nu se poate salva, răspunsul văzut crescând dispare de pe ecran la capăt (fereastra se redesenează din istoric); rămâne doar „istoricul NU s-a salvat”. Înainte de P6-687 nu se vedea deloc, acum apare și dispare. Reparația: la `save_error`, ultima pereche rămâne în `Chat` și se desenează sub istoric.

### Predicția 67
1 DA · 2 DA · 3 DA · 4 DA (UTF-8 și răspuns gol; lista numerotată e altă greșeală) · 5 DA · 6 nedecisă (capătul DA; încetinirea depinde de mărimea istoricului, RO69-3) · 7 DA (0 de pierdere / blocaj, 5 mărunte / lente) → 6 / 6 decise (7 cu una nedecisă).

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · 3. RO69-1 (sigur, arată greșit; reparat în `T69`) · 4. RO69-3 (lent, probabil) · restul ca în trecerea 59; RO67-1 la Navigator.

## Trecerea 70 (2026-12-30 11:12–11:17) — `main` `47bc1dd6..18f9a796` (P6-688 … P6-693)
Am citit cod (OS `18f9a796`) și am rulat pe procesor proba T69 pe `main`. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-68.md`, scrisă înainte. Partea de siguranță: neatinsă (la P6-693 am citit doar partea de test).

### Ce a intrat în `main`
- **Nimic pentru placă și pentru antrenare — sigur.** Niciun fișier din drumul GPU, al listei, al punctelor sau al discului (`git diff --name-only 47bc1dd6 18f9a796`).
- **P6-689 (predarea T69):** `cut_at_sentence` identică cu `RO69-1-2.diff` (aceeași sumă a corpului funcției); `proba.sh` pe `main`: 0 / 16 greșite. RO69-2 (`answer_ended` ținut minte) intrat. RO69-3 (`Held`, istoricul citit o dată la întrebare), RO69-4 (`scroll_top` + `shown_of`, același calcul ca desenul), RO69-5 (`unsaved`, inserate la locul lor; golite la „Sterge”) — cum le-am propus, sigur pe cod.
- **P6-690 (B-007, cadrul 0):** sigur. Cadrul 0 se pune liber doar pe două drumuri (`free_frame`, `reclaim_bootloader`; singurele `set(f, false)` în afară de `init`) și amândouă îl opresc acum; `init` îl ținea deja. `alloc_huge` / `alloc_contiguous_*` nu-l pot lua (e ocupat). Se pierd 4 KiB, altceva nu.
- **P6-688 (fereastra se mărește / se trage de colț):** fără scriere în afara memoriei — sigur: Kronos ia pixeli pentru tot ecranul la deschidere și taie înălțimea la cât încape; serverul taie desenul unei ferestre micșorate între timp (`present`). Trei mărunte, mai jos.
- **P6-691 („Rezumă un document”):** doar citește (`list`, apoi pornește `kronos --rezuma=<cale>`, un singur argument, deci și numele cu spații merg); fișierul e plafonat la 16 MiB în `doc_text` — sigur. O măruntă (RO70-4).
- **P6-692** (`js/`) și **P6-693** (Telecomanda: așteptarea din scenariul de test + rândul „primul cadru”): nu ating pornirea obișnuită în afară de acel rând de jurnal. Partea de rețea sărită.

### Constatări noi (fără pierderi de date, fără blocaje)
- **RO70-1 — `kronos.rs` r. 2111 + `tick` (r. ~2448), lent, sigur pe cod.** O mărire / micșorare cât Kronos scrie schimbă `chars()`; `held` nu mai trece filtrul și fiecare desen la 100 ms recitește tot istoricul până la capăt. Reparația: `chat.hold()` după `resized` (`reparatii-5/T70/`).
- **RO70-2 — `ui/server.rs` `size_to` / `set_client_size`, lent, probabil.** Cât se trage de colț, fiecare mișcare a mouse-ului face în nucleu o pânză nouă cât fereastra (până la ~8 MiB la 1920 × 1080), copiază vechea și trimite un `Resize`, la care Kronos redesenează tot. Tragerea poate fi greoaie, iar memoria nucleului crește cu blocuri de mărimi diferite. Reparația: mărimea nouă doar la eliberarea butonului (până atunci un contur), sau cel mult o dată la 50 ms / la 8 px. QEMU: 200 de mișcări de 1 px pe colț, timpul și heap-ul înainte / după.
- **RO70-3 — `ui/server.rs` r. 554, mărunt, sigur pe cod.** O fereastră mărită se poate trage de bară (nicio oprire pentru `maximized()`): iese pe jumătate din ecran, cu butonul tot „înapoi”. Reparația în `reparatii-5/T70/`.
- **RO70-4 — `kronos-rezuma.rs` r. 54, mărunt, sigur pe cod.** Lista unui dosar se ia într-un tampon de 32 KiB; nucleul taie la ultimul nume întreg (r. 1179), deci la un dosar mare (sute de rapoarte) restul documentelor lipsesc fără niciun semn. Reparația: dacă tamponul s-a umplut aproape, încă o dată cu dublu, sau un rând „lista e tăiată”.

### Pentru întrebarea sesiunii OS (P6-690 în candidatul de 5 ian)
De cântărit de centru: reparația e mică și închisă (sigur); B-007 poate atinge orice program pornit (și rândurile de după noapte care pornesc `kronos`), rar și fără legătură cu placa. Nu schimbă nimic din ce a probat `b976dc1` pe placă.

### Predicția 68
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 DA · 7 DA (0 pierderi / blocaje; 4 mărunte / lente) → 7 / 7.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · 3. RO70-2 (lent, probabil) · 4. RO70-1 (lent, sigur; reparat în `T70`) · restul ca în trecerea 59; RO69-1 … 5 intrate (P6-689).

## Trecerea 71 (2026-12-30 14:12–14:20) — `main` `18f9a796..7cfb89da` (P6-694, P6-695)
Am citit cod (OS `7cfb89da`), am construit pe procesor programul reparat și am rulat un model al terminalelor. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-69.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **Nimic pentru placă și pentru antrenare — sigur.** Nimic în `drivers/`, în drumul listei, al punctelor sau al discului (`git diff --stat 18f9a796 7cfb89da`: doar `kronos.rs`, `ui/server.rs`, `kronos-antrenare.rs` nou, teste, documente).
- **P6-694 (predarea T70):** cele 2 rânduri ale `RO70-1-3.diff` (`chat.hold()` după `Resize`; `&& !top.maximized()` la bară) intrate neschimbate — sigur (am comparat rând cu rând). În plus doar numărătoarea pentru test (`BUSY_READS`), pusă exact pe ramura care recitește istoricul.
- **P6-695 („Antrenare Kronos”):** fereastra doar citește — sigur. Cere shell-ului `antrenare punct-513` (`shell/mod.rs` r. 335 → `punct_513`, r. 838–909): numai `head`, `file_sha` (bucăți de 4 MiB, fără tot fișierul în memorie), `kept_aside` (doar citiri) și `agree_state`; nicio scriere, mutare, ștergere, niciun acord. Testul QEMU care șterge și pune un punct de probă e sub `#[cfg(feature = "test-kronos-fereastra")]`, pe discul lui de test — nu intră într-un candidat.
- Suprapunerea cu o noapte: probabil imposibilă din meniu (lista automată rulează înainte de desktop, `shell/auto.rs` r. 3); și dacă s-ar suprapune, fereastra doar citește, iar scrierea punctului merge prin `.nou` + redenumire.

### Constatări noi (fără pierderi de date, fără blocaje)
- **RO71-1 — `kronos-antrenare.rs` r. 45–86, lent / mărunt, sigur pe cod.** Fiecare citire (`r`) pornește un shell nou (`term::open`), care rămâne până se închide fereastra; după o așteptare tăiată la 180 s, `r` pornește a doua citire SHA-256 de 1,1 GB lângă prima. Reparația + proba: `reparatii-5/T71/`.
- **RO71-2 — `kronos-antrenare.rs` r. 168, mărunt, sigur pe cod.** Cât citește (~15–30 s pe punctul mare, până la 180 s), fereastra nu ia nicio tastă: Esc și închiderea merg abia după. Reparația: un rând „Esc merge după citire” sau citirea pe un fir separat.
- **RO71-3 — `antrenare_model513.rs` r. 841 / 859, mărunt, probabil.** Antetul și SHA-256 se citesc la momente diferite; dacă punctul ar fi înlocuit între ele, fereastra ar arăta pasul unui fișier și suma altuia. Doar afișare; contează numai dacă o rulare scrie în același timp (vezi mai sus).

### Predicția 69
1 DA · 2 DA · 3 DA · 4 DA (probabil, nu se suprapun) · 5 DA (rândul lipsă / stricat dă text, nu cădere) · 6 DA (0 pierderi / blocaje; 3 mărunte) → 6 / 6.

### Primele, acum
1. RO55-1 (probabil) · 2. RO55-2 (probabil) · 3. RO70-2 (lent, probabil) · 4. RO71-1 (lent, sigur; reparat în `T71`) · restul ca în trecerea 59; RO70-1 / RO70-3 intrate (P6-694).

## Trecerea 72 (2026-12-30 17:12–17:20) — `main` `7cfb89da..1f26fb0c` (P6-696 … P6-700), cererea `7cfb89d` și lista nopții 1 repetată în QEMU (P6-699)
Am citit cod (OS `1f26fb0c`) și am pus `RO71-1.diff` peste `7cfb89da` ca să-l compar cu ce a intrat. Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-70.md`, scrisă înainte. Partea de siguranță: neatinsă (dreptul apelului 59 pentru aplicațiile instalate nu l-am citit).

### Ce a intrat în `main`
- **Nimic pentru placă — sigur.** `git diff --stat 7cfb89da 1f26fb0c -- kernel/src/drivers kernel/src/fs kernel/src/shell`: doar 5 rânduri în `shell/antrenare_model513.rs` (RO71-3: un al doilea `pc::head` după sumă și un rând `ATENTIE`; doar citire). Între `b976dc1` și `7cfb89da` nimic în `drivers/`, `shell/`, `fs/` (același `git diff`, gol).
- **P6-697 (T71):** `RO71-1.diff` intrat neschimbat — sigur (aplicat de mine peste `7cfb89da` și comparat rând cu rând cu `0d5bc0ed`). În plus RO71-2 (`win.wait_event_for(20)` în loc de `sleep_ms(20)`; Esc = ieșire) și RO71-3 (de mai sus). Testul QEMU numără shell-urile (`term::opened_total`, doar număr).
- **P6-696 (etichetele pe bară, apelul 59):** lista și „în față” doar citesc / mută ferestre; titlul cu tab sau rând nou e curățat (`ui/mod.rs` `task_list`); lista tăiată la 4 KiB pierde doar ultimul rând (`desktop.rs` `task_text`). Nimic pe disc.
- **P6-698 (căutarea „kronos”):** doar ordinea în lansator și deschiderea uneltelor de text într-un terminal. **P6-700:** doar `js/` și `pagina/` (nu intră în nucleu). **P6-699:** doar teste QEMU, `tools/test.sh` (`disk-mb=N`) și documente.

### Cererea `7cfb89d` (lista `LISTA-NOAPTE-P6-680.txt`, 308 o., `f806fce2…c4b4`, recitită acum)
Nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — **sigur** (rândul și drumul sunt cele de la `b976dc1`, trecerea 68: 200 de pași fără `--punct-513` = niciun punct, nici `punct-proba.ck`; `antrenare punct-513` la capete doar citește). Nou pentru placă față de `b976dc1`: nimic (B-007 e în `mem/frame.rs`, nu în drumul plăcii).

### Lista nopții 1 repetată în QEMU (P6-699) — ce dovedește și ce nu
- **Dovedește, sigur:** cuvintele de listă pe calea adevărată `/disk/antrenare/punct-513/`: `punct-deoparte` (copie `.nou` → recitire → redenumire, `antrenare_model513.rs` r. 978–1060), `punct-nou 117064` (acordul cu semnătura punctului), refuzul T54-1 când copia spune `NU` (disc fără loc), ordinea și `REZULTAT: 7 rulate`.
- **NU dovedește (de știut la citirea raportului nopții), sigur pe cod:** rândurile `test-placa-sim` lucrează în `/tmp/punct-513/` (`gpu_i14.rs` r. 24414) și cel mult 4 pași (`SIM_STEPS_513_MAX`, r. 24117): **acordul nu e folosit în repetiție** (la rândul [6/7] scenariul cere `acord-punct-nou.txt PENTRU ACEST PUNCT`). În noaptea adevărată rândul 1 folosește acordul (`ckpt_513_guard`, r. 24574: mutat în `acord-punct-nou-folosit.txt`) și scrie peste `punct.ck`; la `antrenare punct-513` de la capăt se așteaptă deci punctul NOU (16 straturi), copia 117.064 întreagă și acordul folosit — nu rândurile scenariului. Nici `model-pe-stick` nu e văzut cu un model (REFUZAT în test), nici trecerea rândului 2 din punctul rândului 1.
- **RO72-1 — `gpu_i14.rs` r. 24559–24566 + r. 16201–16218, o noapte pe forma greșită (fără pierdere de date), sigur pe cod / probabil în fapt (depinde de pachet).** „16 din prima” = rândul fără `--mareste-16`. Dacă pachetul de pe disc e tot de 12 straturi (azi S230), rândul NU e refuzat: forma vine din rețetă (12), paza lasă scrierea peste `punct.ck` fără acord (aceeași formă, modelul 117.064 e scos) și noaptea antrenează 12 straturi; acordul rămâne nefolosit pe disc. Invers (pachet de 16 cu `--mareste-16`): REFUZAT înainte de primul pas, nimic pierdut. **Reparația, în cuvinte:** fără cod — înaintea listei, `antrenare verifica-pachet --forma 16x768` (din terminal; în listă nu e primit) și, în primul minut al nopții, rândul `forma din reteta pachetului (L2, P6-605): 16 straturi` din raport; cu cod — un cuvânt de rând care cere numărul de straturi (refuz înainte de primul pas dacă rețeta are altul). **Proba în QEMU:** nu se poate (ramura e doar pe placă, `board && a_from.layers != M513.layers`).
- **Nevăzut pe placă:** în rapoartele din hub (`rezultate/os-automat/`) toate rândurile `forma din reteta pachetului (L2, P6-605)` spun 12 straturi. Pornirea plăcii dintr-un start de 16 straturi din pachet (fără mărire) n-a rulat niciodată; proba `7cfb89d` (cu `--mareste-16` pe S230) n-o acoperă. Propun: aceeași probă de 200 de pași, fără `--mareste-16`, pe pachetul liniei noi, înaintea nopții (~12 min).
- Locul pe disc nu e o problemă (Kingston 223,5 GiB; copia 117.064 ≈ 1.122 MiB ca a lui 88.000, punctul de 16 straturi ≈ 1,4 GiB prin `.nou`). Mărunt: `LISTA-NOPTII.md` §8 scrie „copia cere ~1,4 GB” — copia e a punctului de 12 straturi, ~1,1 GiB.

### Constatări noi mărunte
- **RO72-2 — `kronos-antrenare.rs` r. 56–118 (bucla din `run`), mărunt, probabil.** `waited += 20` la fiecare întoarcere a lui `wait_event_for(20)`, care se întoarce mai devreme la orice eveniment: cu mișcări / clicuri în fereastră, așteptarea de 180 s se termină mai repede („comanda inca citeste…”); fără a doua citire (RO71-1 ține `pending`). Tot acolo, un `Resize` venit cât citește e aruncat: fereastra rămâne la desenul vechi până la răspuns. Reparația: timpul din ceas (`uptime`), nu din numărătoare; `Resize` păstrat pentru după.
- **RO72-3 — `desktop.rs` r. 521 (`draw_labels`), mărunt, probabil.** Când locul e sub 64 px (anunț lung + ecran îngust), `shown = 0` și caseta „+n” se desenează oricum, peste `right` (spre ceas). Reparația: „+n” doar dacă încape.

### Predicția 70
1 DA · 2 DA · 3 DA · 4 DA · 5 DA (acordul nefolosit în repetiție, punctul de 368 o., `model-pe-stick` fără model) · 6 sărit în partea de drepturi (siguranță), DA la lista tăiată · 7 DA (0 pierderi / blocaje; RO72-1 = o noapte pe forma greșită, plus 2 mărunte) → 6 / 6 decise.

### Primele, acum
1. **RO72-1 (o noapte pe forma greșită, dacă pachetul nu e de 16)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO70-2 (lent, probabil) · restul ca în trecerea 59; RO71-1/2/3 intrate (P6-697).

## Trecerea 73 (2026-12-30 20:13–20:25) — `main` `1f26fb0c..0a79777b` (P6-701, P6-702, P6-703) și cererea `c00fdea`
Am citit cod (OS `0a79777b`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-71.md`, scrisă înainte. Partea de siguranță: neatinsă (pornirea `agent veghe` n-am citit-o).

### Ce a intrat în `main`
- **Nimic pentru placă — sigur.** `git diff --stat 1f26fb0c 0a79777b -- kernel/src/drivers kernel/src/fs kernel/src/mem`: gol. În `kernel/` doar `shell/reluare.rs`, `shell/auto.rs`, `shell/antrenare_verifica_pachet.rs`, `shell/antrenare_model513.rs` (+4: un refuz în plus la `punct-nou`).
- **P6-701 (R74-1, `reluare.rs` r. 51–62, 136–142) — corect, sigur.** `cut_row` ia numărul din ultimul antet `== [k/N]` scris înaintea ultimului `in lucru (inceput):`; dacă rândul de la acel număr nu e chiar rândul tăiat (raport vechi, altă listă), cade pe calea veche (primul cu același text). Urmărit de două ori. Cu P6-703: rândurile nopții refuzate pentru pachet scriu și ele `in lucru (inceput)` (vezi RO73-2), dar fără semnătura punctelor, deci o pană mai târziu (de ex. în `model-pe-stick`) NU le reia: `decide` le respinge „înainte de primul pas” (sigur, r. 136 + testul `early`).
- **P6-702 = RO72-2 și RO72-3 cum le-am scris — sigur.** Așteptarea de 180 s se măsoară pe ceas (`mem_info().uptime_ms`); `Resize` cât citește redesenează imaginea (fereastra are pânza fixă, deci `present_all` e de ajuns); „+n” doar dacă încape. `LISTA-NOPTII.md` §8 îndreptat (~1,1 GiB).
- **P6-703 (RO72-1) — corect, sigur.** `antrenare verifica-pachet …` e pe lista albă (`auto.rs` r. 723); semnul `LIST_REFUSED` se șterge la începutul fiecărei liste (r. 271) și se pune când ieșirea rândului **nu** conține `: BUN: pachetul se poate folosi pentru noapte` (r. 420) — deci și la o eroare de citire sau la un rând tăiat: refuzul e partea sigură. Rândurile `test-placa…` cu `--start-pachet` / `--ferestre-pachet` sunt oprite înainte de orice trimitere spre placă (r. 326–336), `punct-nou` nu scrie acordul (`antrenare_model513.rs` r. 638), iar lista se încheie ESUAT („NU TRECE” / „NU A RULAT” în `coada_lista::verdict`). `verifica-pachet` doar citește (sumele pe bucăți de 1 MiB); `punct-513`, `punct-deoparte`, `model-pe-stick` merg mai departe (doar citesc / copiază, nimic peste nimic). **Pentru lista nopții 1 (`LISTA-NOPTII.md` §8), RO72-1 e închis.**
- **Candidatul:** lista cu rândul acesta cere un candidat cu P6-703 (`c00fdea`). Pe `7cfb89d` (`cand-908g`) rândul e REFUZAT de lista albă, lista merge mai departe și rândurile nopții rulează pe orice pachet — RO72-1 înapoi (sigur, `allowed` pe `7cfb89d`).

### Constatări noi
- **RO73-1 — o noapte pierdută dacă verdictul e greșit (fără pierdere de date), probabil.** Rândul exact al nopții, `antrenare verifica-pachet --forma 16x768` (vocabular 16.384 implicit), **n-a spus niciodată BUN pe un pachet adevărat**: QEMU folosește `--forma 2x16 --vocabular 64` pe un pachet de 33 KB (`tests/disk/auto-lista-noaptea-1/auto/teste.txt`), iar în `rezultate/` din hub nu e niciun raport cu `verifica-pachet`. Dacă o regulă din `pachet_kronos::noapte` nu se potrivește cu pachetul real de 16 straturi al lui Kronos, noaptea nu rulează (ESUAT, nimic stricat). **Reparația, fără cod:** lista probei de 200 de pași de pe pachetul nou (nota 17:35 (3)) începe cu același rând — așa rândul se vede o dată pe pachetul real înaintea nopții; altfel, din terminal, înaintea listei. Timpul: ~500 MB citiți și sumați pe procesor; încape lejer în `ceas 30` (ceasul de veghe tace abia după 30 min).
- **RO73-2 — `auto.rs` r. 305–308 față de r. 326, mărunt, sigur pe cod.** Un rând refuzat pentru pachet primește întâi ecranul „PLACA VIDEO LUCREAZĂ … nu reporniți calculatorul” și rândul `in lucru (inceput): test-placa …` în raport, apoi `NU A RULAT`. Cine citește doar începutul crede că a pornit. (La fel e de dinainte refuzul `ore-max`.) Reparația: verificarea pachetului mutată înaintea ecranului și a rândului „in lucru (inceput)”.
- **RO73-3 — ordinea din listă, mărunt, sigur pe cod.** Dacă `antrenare punct-nou` stă **înaintea** lui `verifica-pachet`, acordul se scrie înainte de verdict și rămâne pe disc după un pachet REFUZAT, pentru prima listă de mai târziu care scrie `punct.ck` (ca T48-1). Lista din §8 are ordinea bună; unealta o păzește acum (mai jos).

### Unealta `proba` (în `gata/economie/`)
`--verifica-pachet LxE` pune `antrenare verifica-pachet --forma LxE` primul rând; **refuză** lista pe un OS fără P6-703 (T73-1) și orice `punct-nou` pus înaintea rândului (T73-2); spune în notă ce se citește în primul minut. Testele: `T73_NOU=c00fdea9 T73_VECHI=7cfb89da python3 -I teste/test_proba.py <OS> c00fdea9 ×6` → 47 DA, cazurile noi 43 / 43b / 43c / 43d DA; cazul 35 nu se poate judeca (ca la trecerile 46–72). Ieșirea: `gata/economie/teste/IESIRE.txt`.

### Predicția 71
1 DA · 2 DA · 3 DA · 4 DA · 5 NU (n-am găsit drumul: o reluare sare peste `verifica-pachet`, dar se reia doar un rând care a pornit, deci după BUN) · 6 DA · 7 DA (0 pierderi; RO73-1 o noapte pierdută probabil, 2 mărunte) → 6 / 7.

### Primele, acum
1. **RO73-1 (rândul nopții nevăzut pe un pachet real)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO70-2 (lent, probabil) · 5. RO73-2 · 6. RO73-3 · restul ca în trecerea 59; RO72-1/2/3 intrate (P6-702, P6-703).

## Trecerea 74 (2026-12-30 23:12–23:22) — `main` `0a79777b..bdafc195` (P6-704 … P6-708), cererea `08988c7` și lista probei de 200 de pași pe pachetul nou
Am citit cod (OS `bdafc195`; lista pe `c00fdea`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-72.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **Nimic pentru placa video și nimic în `/disk/antrenare/` — sigur.** În `kernel/src/drivers/` doar `mouse.rs` și `usb/hid.rs` (intrarea, P6-706); nimic în `gpu*`, `fs`, `mem`. P6-707 (Navigator) e doar în `js/` și `pagina/`.
- **P6-705 = RO73-2 și RO73-3 cum le-am scris — sigur.** Ecranul „PLACA VIDEO LUCREAZĂ” și `in lucru (inceput)` vin acum după refuzurile `ore-max` și pachet (`auto.rs` r. 341–350); `antrenare punct-nou` cu un `verifica-pachet` mai jos în listă e REFUZAT înainte să scrie ceva (r. 329–340) și lista iese ESUAT (`refused` > 0 în `coada_lista::verdict`). Refuzurile din interiorul rândului plăcii (T46-2, Z4-2, `--din-deoparte` …) vin tot după ecran, apoi `NU A RULAT: refuzat inainte de primul pas` (RO60-1) — ca înainte, nu e nou.
- **P6-704: RO70-4 corect, sigur; RO70-2 corect pe drumul obișnuit, dar cu o scăpare (RO74-1, mai jos).** Lista dosarului se cere iar cu tampon dublat cât timp rămân sub 257 de octeți liberi, până la 1 MiB, apoi „lista e taiata”.
- **P6-706 (rotița) — corect pe cod, sigur; nu poate opri pornirea.** „Ciocănitul” 200 / 100 / 80 + ID se face doar după ce mouse-ul a răspuns la `F6`; fiecare așteptare are limita veche (100.000 de citiri de stare), un răspuns lipsă = mouse fără rotiță. Semnele se potrivesc: PS/2 dă + spre utilizator (inversat), USB + dinspre utilizator; la USB octetul 4 se ia doar dacă raportul a avut ≥ 4 octeți (restul din evenimentul de transfer). Rotița merge la fereastra de sub cursor, nu pe ecranul blocat, nu pe ramă; în fereastra lui Kronos o treaptă = o bulă, între 0 și capăt (cât Kronos scrie, rotița e ignorată).
- **P6-708 (paleta) — corect pe cod.** Toate culorile ferestrei trec prin `pal()`, nu a rămas nicio culoare fixă; tema se citește o dată, la deschidere (cum scrie planul). Pe tema luminoasă: RO74-3.

### Cererea `08988c7` și lista probei de 200 de pași (`integrare/cyber-universe/C-216/LISTA-PROBA-200-PACHET-NOU.txt`, `40351365…893b`, aceeași sumă)
- `08988c7`: nimic nou pentru placă — sigur.
- **Lista nu scrie, nu mută și nu șterge nimic în `/disk/antrenare/` — sigur.** Pe `c00fdea`, `tools/verifica-rand.py` (rulat de mine): rândul plăcii și `antrenare verifica-pachet --forma 16x768` PRIMITE. `verifica-pachet` și `punct-513` doar citesc; rândul plăcii are 200 de pași, deci e rând-probă (`probe_row`, ≤ `TRAIN_513_PROBE_MAX`), fără `--punct-513` nu scrie niciun punct, iar la capăt nu lasă model. Față de lista P6-680 (`f806fce2`, trecerea 72: sigur) lipsește doar `--mareste-16`. **RO73-1 e acoperit de listă** (rândul nopții se vede o dată pe pachetul adevărat).
- **RO74-2 — nevăzut pe placă, probabil merge.** Fără `--mareste-16`, forma vine din rețeta pachetului (L2, `package_arch_513`, `gpu_i14.rs` r. 15895–15912): 16 straturi sunt primite (cu `--zone-comune`, care e în rând). Dar **toate cele 96 de rânduri L2 din `rezultate/` spun 12 straturi**: startul de 16 straturi citit direct din pachet n-a rulat niciodată pe placă (I16 și nopțile au crescut din 12). `start_f32.kgr` se citește întreg în memorie și apoi se face lista greutăților, deci vârful e cam de două ori fișierul (socoteala mea: ~126 M de numere × 4 o ≈ 0,5 GB, deci ~1 GB; nemăsurat). Ce se citește în raport: `forma din reteta pachetului (L2, P6-605): 16 straturi x E 768, 12 capete, context 512 (modelul marit de Kronos in Windows)` și `startul din pachetul Kronos … 16 straturi`. Dacă rețeta are alt număr de capete, alt E sau alt context: `NU A RULAT … nimic trimis`.

### Constatări noi
- **RO74-1 — `kernel/src/ui/server.rs` `size_to` față de `set_client_size`, lent, sigur (urmărit de două ori).** Pragul de 8 px compară mărimea cerută de cursor cu cea de acum, dar `set_client_size` o taie la locul de pe ecran și la minim. Cu o latură la margine (sau sub minim), diferența pe ea rămâne ≥ 8 și pragul nu mai oprește nimic: fiecare pixel pe cealaltă latură face iar o pânză nouă (până la ~8 MiB) și un desen întreg — exact ce reparase RO70-2. **Reparat:** `reparatii-5/T74/RO74-1.diff` (`fit_client`, aceeași tăiere înaintea pragului; `cargo check` trece), model `t74.py`: azi 185 / 225 de pânze, reparat 25 / 50 (TOATE TREC). Proba QEMU în `CITESTE.md`.
- **RO74-3 — tema luminoasă a ferestrei lui Kronos, mărunt, sigur (socotit).** Contrastul textului mic (scara 1) e sub 4,5 : 1: gri pe fond 3,07 (pe tema întunecată 5,71), albastrul „^ N mai vechi” 3,66; bula ta (`pick` C4D8EC) pe fond D4DCE4 1,05 : 1, fără contur — marginea bulei aproape nu se vede. „Auriul” devine albastru (1060A0), aproape cât celălalt albastru (2070C0): clepsidra are două jumătăți la fel. Reparația: gri `0x525E6A` (4,78), albastrul textului mic `0x185CA8` (4,83), bula ta `0xA8C4E8` (1,29, cât pe tema întunecată 1,32) sau un contur.
- **RO74-4 — rotița pe mouse-uri ciudate, mărunt, probabil.** PS/2 cu 4 octeți: un octet pierdut se resincronizează doar după bitul 3 al primului octet, iar octetul rotiței îl poate avea → cursorul poate sări până se prinde iar. USB: un mouse care pune altceva în octetul 4 în protocolul de bază dă rotiri fantomă. De urmărit pe placă: rândul `mouse: PS/2 cu rotita (id N)` din jurnal.
- **RO74-5 — mărunt, probabil.** Rotița ajunge și la o fereastră care nu are focusul; coada ei de evenimente nu are margine (ca la clicuri și taste), deci un program care nu citește evenimente adună câte unul la fiecare trecere a serverului cu rotița mișcată.

### Predicția 72
1 DA · 2 DA · 3 DA (cu scăparea RO74-1) · 4 DA · 5 DA · 6 DA (RO74-3) · 7 DA (0 pierderi) → 7 / 7.

### Primele, acum
1. **RO74-2 (startul de 16 straturi din pachet, nevăzut pe placă)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO74-1 (lent, sigur, reparat) · 5. RO74-3 · 6. RO74-4 · 7. RO74-5 · restul ca în trecerea 59; RO73-1/2/3 și RO70-2/4 intrate (lista probei, P6-705, P6-704).

## Trecerea 75 (2026-12-31 02:12–02:25) — `main` `bdafc195..e1f448ea` (P6-709 … P6-712)
Am citit cod (OS `e1f448ea`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Nicio CERERE DE PROBĂ nouă în `stare/cyber-universe.md` (01:58; ultima e tot `08988c7`). Predicția: `PREDICTIE-73.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **Nimic pentru placa video și nimic în `/disk/antrenare/` — sigur.** Atinse doar `kernel/src/ui/server.rs` (P6-709), `user/src/bin/kronos.rs` (fereastra lui Kronos) și testul `kernel/src/main.rs`; nimic în `drivers/`, `shell/auto.rs`, `fs`, `mem`. Testul P6-711 scrie în `/disk/antrenare/lista-proba/`, dar e sub `#[cfg(feature = "test-kronos-fereastra")]` (`main.rs` r. 486, r. 9710): doar în nucleul de test, niciodată pe stick.
- **P6-709 = `reparatii-5/T74/RO74-1.diff` la literă — sigur** (rândurile schimbate comparate unul cu altul: identice).
- **P6-710 = culorile propuse la RO74-3 — sigur.** Gri `0x525E6A`, albastrul rândurilor mici `link` `0x185CA8`, bula ta `0xA8C4E8`; pe tema întunecată `link` = `0x22D3EE`, adică vechiul `cyan`, deci întunecata rămâne la bit. „Auriul” luminos: neschimbat (fără culoare propusă).
- **P6-711 (lista de modele cu mouse-ul) — corect pe cod, sigur, cu o scăpare măruntă (RO75-1).** Clicul și desenul folosesc aceleași socoteli (`pick_first`, `PICK_Y`, `left = SIDE + 16`, `right = w() − 16`), deci rândul de sub clic e cel desenat, și la o listă derulată. Un clic vine doar la apăsare (`server.rs` `press_in`), nu și la tragere: o apăsare = un clic. Clic în afara rândurilor = nimic (lista rămâne). Două clicuri pe un rând neales îl deschid (al doilea cade pe cel ales) — cum scrie planul. Rotița: + = dinspre utilizator = un rând mai sus, ca la istoric; capetele listei ținute.
- **P6-712 (`--test-pauza-simbol`) — sigur: implicit 0, nimic schimbat în afara testului.** Pauza se face doar dacă valoarea > 0; doar testul QEMU o dă (150 ms); fereastra pornită din lista de modele nu o moștenește (doar `--fereastra=…`).

### Constatări noi
- **RO75-1 — `user/src/bin/kronos.rs` r. 2305–2310 (lista de modele), mărunt, sigur (socotit de două ori).** Calea se scurtează cu `n + 2` caractere pentru mărime, dar e socotită până la `right`, iar mărimea stă la `right − 10 − 6n`: când calea se taie (fereastră sub ~900 px, căi lungi din `/disk/antrenare/…`), sfârșitul ei ajunge la 2–7 px de mărime în loc de 12 — „…pas_117064.kgr821 KiB”. **Reparat:** `reparatii-5/T75/RO75-1.diff` (calea până la `size_x − 12`; `cargo check --release --bin kronos` trece), model `t75.py`: azi cel mai mic loc 2 px, reparat 12 px (TOATE TREC). Proba QEMU în `CITESTE.md`.
- **RO75-2 — aceeași listă, lent, probabil (nemăsurat).** `cyber_user::stat(path)` se cere pentru fiecare rând văzut (până la 18) la **fiecare** desen al listei (fiecare treaptă de rotiță, fiecare tastă), plus o dată pentru fiecare model la deschidere (și un rând în jurnal pentru fiecare). Pentru modelele de pe stick (`/usb/kronos`, FAT) fiecare `stat` caută prin dosar. Reparația, în cuvinte: mărimile citite o dată în `open_list` și ținute lângă căi (`picking: Some((models, sizes, at))`).
- **RO75-3 — mărunt, sigur.** `--test-pauza-simbol` nu are margine de sus și, cât doarme, fereastra nu vede Esc: o valoare greșită (de ex. 150000) face fiecare simbol să aștepte minute întregi fără oprire. Doar o opțiune de test, scrisă de mână; reparația: plafon (de ex. 2000 ms) la citirea opțiunii.

### Predicția 73
1 DA · 2 DA · 3 DA · 4 DA · 5 DA (RO75-1) · 6 DA · 7 DA (0 pierderi) → 7 / 7.

### Primele, acum
1. **RO74-2 (startul de 16 straturi din pachet, nevăzut pe placă)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO75-2 (lent, probabil) · 5. RO74-4 · 6. RO74-5 · 7. RO75-1 (mărunt, reparat) · 8. RO75-3 · restul ca în trecerea 59; RO74-1 și RO74-3 intrate (P6-709, P6-710).

## Trecerea 76 (2026-12-31 05:12–05:15) — `main` `e1f448ea..989e2f72` (P6-713, P6-714, P6-715)
Am citit cod (OS `989e2f72`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Nicio CERERE DE PROBĂ nouă în `stare/cyber-universe.md` (04:58; ultima e tot `08988c7`). Predicția: `PREDICTIE-74.md`, scrisă înainte. Partea de siguranță: neatinsă.

### Ce a intrat în `main`
- **Nimic pentru placa video și nimic în `/disk/antrenare/` — sigur.** Atinse: `drivers/mouse.rs`, `drivers/usb/hid.rs`, `ui/server.rs`, `kronos.rs` (lista de modele), testele din `main.rs`, `js/`, `pagina/`; nimic în `shell/auto.rs`, `fs`, `mem`, drumul plăcii. Testul nou RO75-1 scrie în `/disk/antrenare/lista-proba/`, dar e sub `#[cfg(feature = "test-kronos-fereastra")]` (`main.rs` r. 9710): doar în nucleul de test.
- **P6-713 = T75 — sigur.** RO75-1: aceleași rânduri ca `reparatii-5/T75/RO75-1.diff` (calea până la `size_x − 12`). RO75-2: mărimile citite o dată în `open_list` (`sizes`, aceeași lungime ca `models`), ținute în `picking`; nicio `stat` la desen (toate cele 6 locuri cu `picking` schimbate). RO75-3: `.min(2000)` la citirea opțiunii (o valoare mare devine 2000, nu eroare).
- **P6-714 (rotița) — corect pe cod, sigur, cu o scăpare măruntă (RO76-1).** PS/2: după o pauză de peste 10 tăieri de ceas (`HZ` = 100 → ~100 ms) următorul octet începe un pachet nou; al 4-lea octet verificat (ID 3: −8 … 7; ID 4: biții 6 / 7 zero), altfel pachetul întreg aruncat. Un mouse fără rotiță (3 octeți) merge ca înainte: `wheel = Some(0)` → `push_wheel(0)` nu face nimic (`input/mod.rs` r. 44). Coada ferestrei: treptele se adună în ultimul eveniment `Wheel` din coadă (sumă 0 = scos); Kronos folosește mărimea treptei (`pick_wheel`, `wheeled`), deci nu se pierde derulare.
- **P6-715 (Navigator: `js/`, `pagina/`)** — nu ține de placă sau de disc (sigur, după lista fișierelor); necitit în adâncime.

### Constatări noi
- **RO76-1 — `kernel/src/drivers/usb/hid.rs` `WheelFilter::take` (r. 44–58), mărunt, probabil (codul sigur, urmărit de două ori; „probabil” pentru că ține de mouse).** O rotiță adevărată, învârtită cu mouse-ul nemișcat, trimite un raport pe treaptă cu aceeași valoare (+1, +1, …) și de obicei niciun 0 între ele; filtrul le numără ca pe o fantomă și **oprește rotița după 64 de trepte la rând** (o derulare lungă prin istoric), până la următoarea mișcare a mouse-ului. **Reparat:** `reparatii-5/T76/RO76-1.diff` — numără doar rapoartele cu mișcare (fantoma stă la fel și când mouse-ul se mișcă, deci tot se oprește); `cargo check` în `kernel/` trece (cu și fără `test-mouse`); model `t76.py`: azi 63 din 200 de trepte, reparat 200 (TOATE TREC). Proba QEMU în `CITESTE.md`.
- **RO76-2 — `kernel/src/drivers/mouse.rs` r. 63–64, mărunt, probabil.** La PS/2, un al 4-lea octet în afara marginilor aruncă pachetul întreg, cu mișcarea și butoanele lui. Pentru un pachet ieșit din pas e bine; un mouse care ar trimite mai mult de 7 trepte într-un pachet (ID 3) ar pierde și mișcarea. Starea butoanelor vine din nou în pachetul următor, deci doar o întârziere. De lăsat așa; doar de știut dacă apare „mouse-ul sare” la o rotire foarte rapidă.

### Predicția 74
1 DA · 2 DA · 3 DA · 4 DA · 5 DA (RO76-1; altă greșeală decât exemplele) · 6 DA · 7 DA (0 pierderi) → 7 / 7.

### Primele, acum
1. **RO74-2 (startul de 16 straturi din pachet, nevăzut pe placă)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO76-1 (mărunt, reparat în T76) · 5. RO76-2 · restul ca în trecerea 59; RO74-4, RO74-5, RO75-1/2/3 intrate (P6-713, P6-714).

## Trecerea 77 (2026-12-31 08:12–08:35) — `main` `989e2f72..7c210775` (P6-716, P6-717) și lista finală a probei de 200 de pași pe pachetul nou (nota centrului 07:17 (3))
Am citit cod (OS `7c210775`; lista pe `cc24ac5`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-75.md`, scrisă înainte. Partea de siguranță: neatinsă.

- **P6-716 = RO76-1 la literă — sigur.** `drivers/usb/hid.rs` și `main.rs` au aceleași sume de fișier (`82ed8bdc`) ca diff-ul din `reparatii-5/T76/`. De știut (mărunt, probabil, fără reparație): un al 4-lea octet fix care nu e rotiță, la un mouse care doar face clic fără să se miște, trece drept treaptă și nu se mai oprește (înainte: oprit după 64); de îndată ce mouse-ul se mișcă, se oprește ca înainte.
- **P6-717 (`copiaza-pachet` primește bucățile din `SHA256SUMS`) — corect, sigur.** O bucată listată: suma din `SHA256SUMS` = cea din `index.json` (r. 198–201), mărimea = simboluri × lățime (r. 202–206), apoi se copiază cu celelalte fișiere, verificată de `SHA256SUMS` (r. 254–269) și recitită de `pk::check` (care hashează tot ce listează `SHA256SUMS`, `antrenare_pachet.rs` r. 77–85). Locul o socotește (`sizes`). Refuzul rămâne pentru numele fișierelor pachetului, `SHA256SUMS` și `*.tmp` (r. 192). Numele sunt simple pe ambele drumuri (`pk::sums` r. 55–58, `date_bucati::read_index` r. 85–87), deci copia scrie doar în `/disk/antrenare/pachet`.

### Lista finală `LISTA-PROBA-200-PACHET-NOU.txt` (`54262ede…fb54`, 397 o., LF, fără CR)
- **Nu scrie, nu mută și nu șterge `punct-513/punct.ck` (117.064), copia 88.000 din `deoparte/`, modelul 117.064 sau acordul — sigur.** Față de lista de la trecerea 74 (`40351365`, sigur) s-au schimbat doar două rânduri: `copiaza-pachet linia_noua_16x768` (scrie doar sub `/disk/antrenare/pachet`, urmărit de două ori: `copy_file` → `DEST/<nume simplu>`, `retire()` → `DEST/SHA256SUMS`) și `verifica-pachet linia_noua_16x768` (doar citește `/usb/antrenare/pachete/linia_noua_16x768`). Rândul plăcii e același (200 de pași, fără `--punct-513`: niciun punct, niciun model). `tools/verifica-rand.py` pe `cc24ac5` (rulat de mine): cele 5 rânduri PRIMITE.
- **Ce se schimbă pe disc (de știut, nu pierdere):** `/disk/antrenare/pachet` devine pachetul nou; fișierele cu același nume ale lui S230 sunt înlocuite, `bucata_00027.bin` de la S218 rămâne. După probă, S230 nu mai e pe disc ca pachet (dacă mai trebuie, doar de pe stick). Copia vine **înaintea** verificării: un pachet refuzat de `verifica-pachet` ar fi deja pe disc (rândurile plăcii nu rulează, poarta P6-703).
- **Drumul e echivalent cu verificarea pe disc — sigur:** rândul plăcii ia fiecare bucată întâi din `/disk/antrenare/pachet` (`read_index_in`, `date_bucati.rs` r. 97–107); toate sunt copiate acolo cu sumele aceluiași `SHA256SUMS`, deci resturile vechi nu sunt citite.
- **Timpul (probabil):** copia citește ~1,41 GiB de pe stick la ~5 MB/s (măsurat la copiile de până acum) ≈ 5 min, `verifica-pachet` pe stick îi recitește ≈ 5 min, `pk::check` + verificarea bucăților la antrenare de pe disc ≈ 1 min, 200 de pași × 348 ms ≈ 70 s: ~13–15 min cu pornirea; `ceas 30` ajunge.

### Constatări
- **RO77-1 (lent / mărunt, probabil — reparat în `reparatii-5/T77/`):** o copie `REFUZAT` nu închide poarta listei. Dacă și scoaterea `SHA256SUMS` vechi pică (`ATENTIE: pachetul vechi a ramas pe disc`), stickul iese BUN și rândul plăcii rulează pe pachetul vechi de 12 straturi; în lista nopții 1 `punct-nou` ar scrie acordul pentru el (noapte pierdută; `punct.ck` e pus deoparte de `punct-deoparte` înainte). Reparația: un `copiaza-pachet` fără `GATA` / `DEJA PE DISC` închide poarta ca `verifica-pachet` (16 rânduri, `cargo check` trece, modelul `t77.py` TOATE TREC, azi DA greșeala). Nu oprește proba de azi: fără dubla cădere, drumul e cel bun.
- **RO77-2 (lent, probabil, fără reparație):** bucățile se citesc de pe stick de două ori (copia, apoi `verifica-pachet` pe stick): ~5 min în plus pe listă. Se poate scoate când `/disk/antrenare/pachet` nu mai are resturi vechi (ștergerea cere „da”-ul lui Adrian); azi nu.

### Predicția 75
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 DA (RO77-1 e în poarta listei, scoasă la iveală de forma P6-717; RO77-2 lent) · 7 DA (0 pierderi) → 7 / 7.

### Primele, acum
1. **RO74-2 (startul de 16 straturi din pachet, nevăzut pe placă — proba de azi îl vede)** · 2. RO77-1 (reparat în T77) · 3. RO55-1 (probabil) · 4. RO55-2 (probabil) · 5. RO77-2 · 6. RO76-2 · restul ca în trecerea 59; RO76-1 intrat (P6-716).

## Trecerea 78 (2026-12-31 11:12–11:20) — `main` `7c210775..e87269aa` (P6-718, P6-719, P6-720) și repetarea probei pe pachetul nou (nota centrului 09:54 (3))
Am citit cod (OS `e87269aa`; copia pe `cc24ac5`). Am rulat pe procesor doar biblioteca `pachet_kronos` (proba RO78-1). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-76.md`, scrisă înainte. Partea de siguranță: neatinsă.

- **P6-718 = RO77-1 la literă — sigur.** Bucățile din `auto.rs` și `antrenare_copiaza_pachet.rs` sunt cele din `reparatii-5/T77/RO77-1.diff`, rând cu rând. În plus, corect: un rând `copiaza-pachet` refuzat de lista albă (`allowed`, r. 401–413) închide și el poarta — n-a rulat, deci pachetul de pe disc nu e al listei. Am urmărit toate ieșirile buclei înainte de copie (urgența, `ore-max`, RO73-3, placa, `live`, `lucrare`, `with_last_model`): niciuna nu sare peste un rând de copie fără să-l ruleze sau să-l refuze. Schimbarea din `antrenare_model513.rs` e doar textul refuzului. Pe drumul bun (`GATA` / `DEJA PE DISC`) nimic nu se schimbă.
- **P6-719 (toate câmpurile lipsă deodată) — corect, cu o greșeală măruntă (RO78-1).** Lista `RECIPE_FIELDS` (37 + 3 ale ferestrelor) se potrivește cu ce cere biblioteca: cheile `argumente` citite cu `?` sau prin `setari_model(a)`, cele 15 chei ale `setari_model` comparate (fără `cale_tokenizer` / `dispozitiv`), `faze` (cu `bucati_secunde` doar la rețeta 1), `ferestre` doar lângă `ferestre.bin`. Copia (`antrenare pachet`) și rândul plăcii citesc doar `comanda_windows`, deja în listă. Pachetul bun de test rămâne BUN (rulat: 0 refuzuri). `CAMPURI-RETETA.md` §1–§2 (hub) = codul; cifrele pentru `linia_noua_16x768` le-am refăcut (37.500, 15.000, 1.875, 9.375, 516 / 513, 196.607 × 4 × 6 = 4.718.568).
- **P6-720 (Navigator, `pagina/`) nu atinge nucleul, placa sau discul — sigur:** `cyber_pagina` nu e în `kernel/Cargo.toml` și nici în alt `Cargo.toml` al nucleului.

### Repetarea probei (aceeași listă `54262ede…`, același candidat `cc24ac5`)
- **Nu scrie, nu mută și nu șterge `punct.ck` 117.064, copia 88.000, modelul sau acordul — sigur**, ca la trecerea 77: lista și codul sunt aceleași, se schimbă doar `reteta.json` + `SHA256SUMS` pe stick.
- **Ce face copia acum (sigur):** pe `/disk/antrenare/pachet` stau cele 43 de fișiere de la 09:35, fără `SHA256SUMS`. Copia nouă ține fiecare fișier cu aceeași mărime și același SHA-256 („deja pe disc, acelasi SHA-256”, r. 257–262) și scrie doar `reteta.json` și `SHA256SUMS`; locul se socotește cu fișierele ținute (`kept`, r. 232–243), deci nu refuză din lipsă de loc.
- **Timpul (probabil):** copia recitește de pe disc cele ~1,5 GB pentru sume (mai repede decât stickul), `verifica-pachet` pe stick ~268 s ca azi, 200 de pași ~70 s: ~8–12 min; `ceas 30` ajunge.

### Constatări
- **RO78-1 (mărunt, sigur — probat pe procesor, reparat în `reparatii-5/T78/`):** un câmp lipsă din `argumente` (de ex. `straturi`) apare de două ori în raport — o dată cu textul bibliotecii (`lipsește straturi`), o dată cu al lui P6-719 (`lipsește argumente.straturi`) — și „N motive” are unul în plus; înlocuirea caută doar forma cu cale. Reparația: caută și forma scurtă (3 rânduri, `cargo check` trece; proba: 4 → 3 refuzuri, pachetul bun tot 0). Verdictul nu se schimbă.
- **RO78-2 (mărunt, probabil, fără reparație):** P6-720, `bridge.rs` „own sound”: când se schimbă rata cu care e dat sunetul unui element (de ex. intră un ascultător nou), ce n-a luat încă un înregistrator (`cap_taps`) se aruncă (`*r != rate` → golit); o bucată scurtă lipsă din înregistrare.
- **RO78-3 (mărunt, probabil, fără reparație):** P6-719 cere `argumente.samanta` / `rata` / `incalzire_minute` / `racire_minute` și acolo unde biblioteca, în cazul (nefiresc) „lipsește din `argumente` și e `null` în `setari_model`”, ar spune BUN. Nu atinge niciun pachet al lui Kronos (toate le au); de știut doar că P6-719 e cu un pas mai strict decât biblioteca.

### Predicția 76
1 DA (în plus doar rândul refuzat de listă; `antrenare_model513.rs` = text) · 2 DA · 3 DA (cu RO78-3, nefiresc) · 4 NU (nicio nepotrivire între listă și ce se citește) · 5 DA · 6 DA · 7 DA (0 pierderi) → 6 / 7.

### Primele, acum
1. **RO74-2 (startul de 16 straturi din pachet, nevăzut pe placă — repetarea probei îl vede)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO78-1 (reparat în T78) · 6. RO76-2 · restul ca în trecerea 59; RO77-1 intrat (P6-718).

## Trecerea 79 (2026-12-31 14:12–14:16) — `main` `e87269aa..bd33e06d` (P6-721 … P6-726) și lista nopții 1 pe pachetul nou (nota centrului 13:44 (3))
Am citit cod (OS `bd33e06d`; listele pe `cc24ac5`) și raportul nopții 2 (timpii punctelor). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-77.md`, scrisă înainte. Partea de siguranță: neatinsă.

- **P6-721 = RO78-1 la literă — sigur** (aceleași sume de fișier `b3800979..124295a9` ca `reparatii-5/T78/RO78-1.diff`).
- **P6-722 (`ui::wait_event`) — corect, probabil:** când lacătul ferestrelor e luat, iese din așteptare, așteaptă lacătul și se uită din nou; cu termenul trecut se uită o singură dată și întoarce „nimic”. Nu atinge placa sau discul.
- **P6-723 (rotița de la distanță), P6-724 (meniul Start) — nu ating placa, discul sau lista automată, sigur.** Rotița: `dy` vine ca `i16` (`telecomanda/intrari`), restul se ține sub 120, deci adunările nu pot depăși `i32`.
- **P6-725:** în `urgenta.rs` doar comentariu (sigur); `LISTA-NOPTII.md` §8 = lista de mai jos. **P6-726:** doar `docs/`.

### Lista nopții 1 `LISTA-NOAPTEA-1-PACHET-NOU.txt` (`5a8c6d76…d201`, 795 o., LF, fără CR) pe `cc24ac5`
- **Copia 117.064 — sigur, urmărit de două ori** (`antrenare_model513.rs` r. 982–1065): `punct.ck` doar citit; copia în `deoparte/punct-513-pas117064.ck.nou`, golită, recitită, redenumită doar la aceeași sumă; nu scrie peste un fișier existent, nu șterge nimic; locul verificat (1.122 + 64 MiB). Singurele ștergeri din `deoparte/` din tot nucleul sunt în testele de pornire (`gpu_i14.rs` r. 24980–24992, `qemu-test`). Rândul din raport care dovedește copia: `GATA … sha256 20a67755…1c8c la amandoua`.
- **Ordinea și porțile — sigur:** `punct-nou` e refuzat după un `NU` al copiei (T54-1, r. 634) și după un pachet ne-BUN (RO72-1, r. 638); fără acord rândul de 16 straturi e refuzat peste punctul de 12 (T46-2, `gpu_i14.rs` r. 24575–24585). Cu acordul: rândul 1 îl folosește și îl mută în `acord-punct-nou-folosit.txt` (r. 24568–24574), pornește de la pasul 1 pe bucăți. Rândul 2 nu mai vede acord (`agreed` citește doar `acord-punct-nou.txt`), găsește capătul fazei pe bucăți al aceluiași rând (`from_patches`, r. 24851) și trece la simboluri. **Primul punct al nopții (pasul 4.000) e primul lucru care scrie peste `punct.ck`, după copie — sigur.**
- **De știut (nu contează azi, probabil):** `cc24ac5` nu are P6-718 (RO77-1). O copie refuzată nu închide poarta, dar pe disc e deja pachetul nou întreg de la 13:22, deci rândul ar rula tot pe el.
- **Reluarea după pană (`reia 2`) — sigur pe cod** (`reluare.rs` r. 130–163): o pană după primul punct al rândului 1 sau oriunde în rândul 2 se reia din ultimul punct (rândul 2 și înainte de primul lui punct, prin capătul fazei pe bucăți). **O pană în rândul 1 înaintea primului lui punct NU se reia** (vezi RO79-2).
- **Ce n-a văzut niciodată placa în acest rând (de citit în raport):** (1) ferestrele adevărate ale pachetului nou (`ferestre.bin`, 4.718.568 de ferestre, pe grupe) pe faza pe bucăți la 16 × 768: proba de 200 de pași a mers fără `--ferestre-pachet` și fără `--faza-bucati`; de citit pierderea primilor pași (la pasul 1 ~9,86, ca la probă: pornire de la zero) și că scade pe primii 4.000; (2) acordul folosit de un rând de altă formă (T46-2) — până acum doar în QEMU; (3) trecerea bucăți → simboluri pe datele adevărate la 16 × 768 (PF-4 a văzut-o pe ferestrele S230, cu `--mareste-16` și `--trecere-proba`): rândul `trecerea la simboluri … prima lui fereastra = inceput[…]`; (4) ~49 de puncte de câte ~1.446 MiB într-o noapte (până acum cel mult 8 de 1.122 MiB).

### Constatări
- **RO79-1 (lent, probabil — fără cod, doar o cifră): `ore-max 12` lasă o marjă de doar ~20 de minute.** Socoteala, din raportul nopții 2 (`ciclu-auto-20261226-1704.txt` r. 774–782): un punct de 1.122 MiB = 46–58 s → la 1.446 MiB ~60–75 s; ~49 de puncte ≈ 50–60 min. Pornirea unui rând ≈ 6–7 min (lista nopții 2: 8.820 s, din care ceasul pașilor 7.908 s). Deci: ~15 min (copia, verificarea, `punct-*`, pornirea rândului 1) + 625 min (rețeta) + 50–60 min (puncte) + ~7 min (pornirea rândului 2) + ~3 min (`punct-513`, `model-pe-stick`) ≈ **700–710 min, din 720**. O tăiere în ultimele minute nu pierde nimic (punctul rămâne, lista (c)), dar mută capătul în noaptea următoare. **Propun `ore-max 13`** (cifra pe care o oferă și sesiunea OS): rândul se oprește singur la buget, iar `ore-max` e doar limita de urgență.
- **RO79-2 (blocaj, sigur pe cod — fără cod, doar regula din §4):** o pană în rândul 1 înaintea primului lui punct (primii 4.000 de pași, ~10–25 min) nu se reia: `decide` vede că punctul de pe disc e tot 117.064, al altui rând (`reluare.rs` r. 155–158), deci INTRERUPT, lista se încheie. Nimic pierdut: `punct.ck` 117.064 și copia neatinse, acordul doar mutat în `-folosit`. **Dar lista (c) din §4 ar fi aici greșită:** fără acord, ambele rânduri sunt refuzate (T46-2) și nu se lucrează nimic. Regula bună, de adăugat la §4: dacă primul `antrenare punct-513` al listei următoare arată tot pasul 117.064 cu 12 straturi → **se pune din nou lista nopții 1, neschimbată** (copia spune „e deja deoparte … aceeasi suma; nimic scris”, deci nu e `NU`, iar `punct-nou 117064` scrie din nou acordul); altfel → lista (c).
- **RO79-3 (mărunt, sigur):** `antrenare model-pe-stick` fără pas copiază **toate** modelele din `punct-513/` (și pe cel de 117.064, 374 MiB, dacă nu e deja pe stick); doar timp, cel mult câteva minute în plus, în `ore-max`.

### Predicția 77
1 DA · 2 DA · 3 DA · 4 DA (sigur) · 5 DA pentru `verifica-pachet`; pentru `copiaza-pachet` poarta lipsește pe `cc24ac5` (P6-718 nu e în el), fără urmări azi · 6 DA (patru lucruri nevăzute) · 7 DA · 8 DA (0 pierderi) → 8 / 8 (5 cu mențiune).

### Primele, acum
1. **RO79-2 (regula listei după o pană timpurie)** · 2. **RO79-1 (`ore-max 13`)** · 3. RO55-1 (probabil) · 4. RO55-2 (probabil) · 5. RO77-2 · 6. RO79-3 · restul ca în trecerea 59; RO78-1 intrat (P6-721).

## Trecerea 80 (2026-12-31 17:12–17:16) — `main` `bd33e06d..0a294a80` (P6-727 … P6-729)
Am citit cod (OS `0a294a80`; lista nopții 1 pe `cc24ac5`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-78.md`, scrisă înainte. Partea de siguranță: neatinsă. Noaptea 1 rulează (starea de la 17:06: rândul 6 din 9, primul rând al nopții); raportul ei nu e încă în hub.

- **P6-727 = RO79-2 și RO79-3 cum le-am predat — sigur** (doar `docs/` și `.md`-ul din hub; suma listei `.txt` neschimbată, `5a8c6d76…d201`). Am urmărit încă o dată, pe `cc24ac5`, ce face lista nopții 1 pusă din nou după o pană în rândul 1 înaintea primului punct: (1) lista tăiată e redenumită și nu mai rulează niciodată (`auto.rs` `interrupted_why`, r. 1075–1084), deci lista pusă din nou e o listă nouă, de la primul rând; (2) `punct-deoparte` găsește copia cu aceeași sumă și spune `… e deja deoparte … aceeasi suma; nimic scris` (`antrenare_model513.rs` r. 1003–1007) — fără `: NU:`, deci poarta T54-1 rămâne deschisă (r. 633–635, testul r. 748–757); (3) `punct-nou 117064` scrie din nou acordul (pasul numit = pasul punctului, punctul 117.064 e terminat; r. 662–700). Tabelul din §4 (b) e corect.
- **P6-728 (telecomanda: fereastra trasă trimisă ca mutare) — nu atinge placa, discul sau lista automată, sigur; ecranul de la distanță rămâne corect, sigur.** Indiciul de mutare se aplică întâi pe copia pe care codorul o ține despre ecranul paginii (`telecomanda/codec/src/encode.rs` r. 89–90), apoi tot ce diferă de ecranul adevărat se trimite ca bucăți (r. 92). Deci un indiciu greșit (altă fereastră deasupra, o fereastră închisă și id-ul refolosit, un cadru tăiat de buget, ecranul blocat) costă octeți, nu poza. Tăierea la marginea din dreapta și de jos e bună (`telecomanda_cadre.rs` r. 51–65: lățimea = cea mai mică dintre cele două locuri). Lacătele: `SHOWN` se ia doar sub lacătul ecranului, în aceeași ordine la desen și la captură (`ui/server.rs` r. 85–90, 871–876) — nu se pot încurca.
- **P6-729 (motorul JS: tabelele claselor rezervate dinainte) — nu atinge placa sau discul, sigur; corect pe cod, probabil.** Rezervarea e cel mult 255 + 2 locuri (`compiler.rs` r. 5169–5198), deci nu poate cere memorie multă dintr-o pagină. Căile scurte (`push_literal`, `put_field`, `put_method`, `vm.rs` r. 7098–7182) iau doar obiecte obișnuite, extensibile, fără tabel fix, și dau înapoi orice alt caz căii lungi; descriptorii ies ca în standard (getter peste setter păstrează setter-ul; o valoare peste un accesor configurabil devine valoare, cu `enumerable` pus). Un tabel poate avea acum index și sub 8 chei (după o rezervare mare); singurul care se sprijină pe index este semnul `stamp` (`builtins.rs` r. 1054), care se schimbă tot la fiecare cheie nouă (`object.rs` r. 252–255), deci rămâne bun. Am căutat orice altă scriere în tabel: doar `insert_new` (r. 256) și compactarea (r. 299).

### Constatări
- **RO80-1 (lent, mărunt, sigur pe cod):** când un cadru are o fereastră mutată, codorul nu mai caută textul derulat în același cadru (`encode.rs` r. 93: căutarea derulării rulează doar dacă lista de mutări e goală). O fereastră trasă peste un terminal care derulează în același timp trimite toate bucățile derulate ca bucăți noi, nu ca derulare. Doar octeți, cât timp se trage fereastra; poza rămâne corectă. **Reparația propusă, în cuvinte:** căutarea derulării să ruleze și după mutările date, pe bucățile rămase schimbate, cu cel mult `MAX_MOVES` în total. **Proba:** `proba_t1h.py`, o fereastră trasă peste o fereastră care derulează: numărul de octeți pe cadru, cu și fără reparație; `HSH` egal în ambele cazuri. Nu e grabnic.

Nicio constatare de pierdere de date sau de oprire a unei nopți.

### Predicția 78
1 DA · 2 DA · 3 NU (niciun caz în care poza să iasă greșită; doar RO80-1, octeți) · 4 NU (rezervarea e mărginită la 255) · 5 DA (0 pierderi) · 6 DA (raportul nu e în hub) → 4 / 6.

### Primele, acum
1. **RO79-1 (`ore-max 13`; centrul a pus 13)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO80-1 · 6. RO79-3 · restul ca în trecerea 59; RO79-2 intrat (P6-727).

## Trecerea 81 (2026-12-31 20:12–20:14) — `main` `0a294a80..1ab367a1` (P6-730, P6-731, os-960)
Am citit cod (OS `1ab367a1`). Nimic în QEMU, nimic pe placă, nimic în depozitul OS. Predicția: `PREDICTIE-79.md`, scrisă înainte. Partea de siguranță: neatinsă. Noaptea 1 rulează (centrul, 20:07: rândul 7 din 9); raportul ei nu e încă în hub (doar `rezultate/2026-12-31-noaptea-1/LISTA-PUSA-ore-max-13.txt`).

- **P6-730 = RO80-1, cum l-am propus, plus o pază bună în plus — sigur.** Căutarea derulării rulează acum și când cadrul are mutări date, pe bucățile schimbate care nu ating nici locul vechi, nici cel nou al vreunei mutări (`telecomanda/codec/src/encode.rs` r. 109–124), cu cel mult `MAX_MOVES` = 16 în total (r. 109, `take(MAX_MOVES - given)` r. 117; decodorul refuză peste 16, `decode.rs` r. 53). Am urmărit de două ori de ce poza rămâne aceeași la cele două capete: decodorul aplică toată lista deodată, citind întâi toate sursele din poza veche și scriind apoi în ordinea listei (`lib.rs` r. 80–97); codorul aplică întâi mutările date, apoi derulările peste poza deja mutată. Cele două dau la fel doar dacă sursa unei derulări nu cade în locul **nou** al unei mutări date — exact ce scoate filtrul (`!meets(s.from(), m.to())`, r. 117). O sursă care cade în locul **vechi** al mutării e bună (acolo copia codorului are tot poza veche, ca la decodor). Scrierile se fac în aceeași ordine la amândouă. Oricum, după mutări codorul socotește din nou bucățile schimbate (r. 121) și trimite tot ce diferă, iar `HSH` prinde orice nepotrivire. Fără mutări date, drumul e cel vechi la octet (`left` = toate bucățile, filtrul nu scoate nimic). Nu atinge placa, discul sau lista automată (sigur).
- **P6-731 (testul `kronos-fereastra`) — doar test, sigur.** Schimbarea e în `test_kronos_window` (`kernel/src/main.rs` r. 10015–10020), sub `#[cfg(feature = "test-kronos-fereastra")]` (r. 9716): nu intră în nucleul de pe stick. Testul așteaptă bara aurie a rândului ales (`user/src/bin/kronos.rs` r. 2304–2306: `left` = 264 + 16 = 280, rândurile la `PICK_Y` = 86 + 16·k, bara 16 px înaltă) — eșantioanele din 16 în 16 px o prind oricare ar fi rândul ales. Nu poate trece prea devreme: ecranul de încărcare (r. 2423–2428) n-are auriu acolo, iar lista e deschisă înainte de primul desen al discuției (r. 2482–2485) și acoperă bulele (cu eticheta aurie „KRONOS” tot la x = 280).
- **os-960:** un rând în `docs/RELEASES_PASTRATE.md`, nimic de cod.

### Constatări
- **RO81-1 (mărunt, sigur pe cod, doar test):** culoarea așteptată `0xF5B942` e cea a temei închise; în tema deschisă auriul e `0x1060A0` (`user/src/tema.rs` r. 51, `kronos.rs` r. 1892). Dacă testul ar rula vreodată cu tema deschisă, ar aștepta 60 s și ar pica (nu ar trece greșit). La fel și verificarea veche de la r. 9756 / 9782. **Reparația în cuvinte:** culoarea luată din paleta în vigoare, sau testul să pornească tema închisă. Nu e grabnic.

Nicio constatare de pierdere de date sau de oprire a unei nopți. Nimic din trecerea asta nu atinge noaptea 1 sau `punct.ck` / copia 117.064.

### Predicția 79
1 DA · 2 DA (niciun caz de poză greșită) · 3 DA · 4 DA · 5 DA (0 pierderi) · 6 DA (raportul nu e în hub) → 6 / 6.

### Primele, acum
1. **RO79-1 (`ore-max 13`; centrul a pus 13)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO79-3 · 6. RO81-1 · restul ca în trecerea 59; RO80-1 intrat (P6-730).

## Trecerea 82 (2026-12-31 23:11–23:14) — `main` `1ab367a1..40ed9a93` (P6-732, P6-733)

Doar citire de cod; nimic pe placă, nimic în QEMU. Partea de siguranță: neatinsă. Raportul nopții 1 nu e încă în hub (în `rezultate/2026-12-31-noaptea-1/` e doar lista pusă).

- **P6-732 `0f2a4ac` = RO81-1 la literă (sigur, urmărit de două ori).** În `test_kronos_window` (sub `cfg(feature = "test-kronos-fereastra")`, `kernel/src/main.rs` r. 9716) perechea (auriu, text) se alege o dată, după `ui::server::light()`: deschisă `0x1060A0` / `0x203040`, închisă `0xF5B942` / `0xE6F1FF` — exact `highlight` / `text` din `user/src/tema.rs` LIGHT / DARK (r. 31–52), iar fereastra Kronos le ia tot de acolo (`kronos.rs` r. 1892–1893). Toate cele 7 locuri folosesc perechea; în funcție nu mai e nicio culoare scrisă de mână. Steagul nucleului vine din același fișier de setări ca tema ferestrei (`main.rs` r. 318–321 la pornire, `ui::set_theme` la schimbare). Singura schimbare de cod din interval; nimic pentru placă, disc, listă sau punct.
- **P6-733 `40ed9a9` doar documente (sigur).** Răspunsul V80-1 se potrivește cu codul: `--faza-bucati` e primit doar ca ultim cuvânt imediat după `--ferestre-pachet` (`ciclu.rs` r. 435–443) și doar cu `--ferestre-pachet --start-pachet --rata-kronos --punct-513` (r. 1214–1216), altfel FORMA → REFUZAT. Deci faza pe bucăți cu loturi sintetice cere cod nou, cum spune sesiunea OS.

Nicio constatare nouă. Nimic din trecerea asta nu atinge noaptea 1 sau `punct.ck` / copia 117.064.

### Predicția 80
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 DA → 6 / 6.

### Primele, acum
1. **RO79-1 (`ore-max 13`; centrul a pus 13)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO79-3 · restul ca în trecerea 59; RO81-1 intrat (P6-732).

## Trecerea 83 (2027-01-01 02:11–02:13) — `main` `40ed9a93..cefad75a` (P6-734)

Doar citire de cod + o probă pe procesor a filtrului din `tools/build.sh`; nimic pe placă, nimic în QEMU. Partea de siguranță: neatinsă. Raportul nopții 1 nu e încă în hub (în `rezultate/2026-12-31-noaptea-1/` e doar lista pusă). C-220 nu numește revizia; am citit doar ce ține de cod, mai jos.

- **P6-734 `bc8ede0` doar test (sigur, urmărit de două ori).** (a) `kernel/src/main.rs` r. 10019: lista pornită direct din `test_kronos_window` primește `--model /disk/kronos/mic_q8_0.kgr`, ca celelalte două porniri ale listei (r. 10054, 10103). (b) `tools/build.sh` r. 177–181: pentru `test-kronos-fereastra` se păstrează în `/disk/kronos` doar `mic_q8_0.kgr`, ca la `kronos-rezumat` (P6-387). Ștergerea e în `$BUILD/disk-$MODE` (r. 125–127: refăcut la fiecare construire din `boot/disk` + `tests/kronos`), nu în `tests/kronos/`: nimic din depozit nu se pierde. Scenariul are discul lui (`tests/scenarios.txt` r. 448: `disk=kronos-fereastra.img`, doar trăsătura aceasta), deci niciun alt test Kronos nu-și pierde modelele. Nimic pentru placă, disc, listă sau punct.
- **Proba filtrului (`proba-83/proba_filtru.sh`, ieșirea în `proba-83/rezultat.txt`):** cu `test-kronos-fereastra` (singur sau după `qemu-test,`) rămân `mic_q8_0.kgr` + fișierele care nu sunt `.kgr`; `X.KGR` e șters; `kronos-513/477/459` întregi; cu `test-kronos-note` nu se șterge nimic.
- **RO83-1 — mărunt, sigur (acoperirea testului, nu o greșeală).** Lista din partea P6-711 (r. 10043–10082) avea 5 rânduri (cele 4 modele din `/disk/kronos` + `zz_q8_0.kgr`); acum are 2. „Clicul pe alt rând” (`click_row(last - 1)`) cade acum pe rândul modelului în folosință, iar rotița face un singur pas între rânduri. Testul trece la fel și verifică tot ce spune, doar că pe mai puține rânduri. Reparația, în cuvinte, dacă o vrea sesiunea OS: încă o copie (de ex. `yy_q8_0.kgr`) în `/disk/antrenare/lista-proba/`, ștearsă la capăt ca `zz`, ca `last - 1` să nu fie modelul în folosință. Proba: QEMU `kronos-fereastra` trece la fel.
- **„Probabil și roșul TUF din 31 dec e tot de aici” (starea OS):** probabil, nu am urmărit pe TUF. Pe cod se potrivește: fără `--model`, `default_model` (`user/src/bin/kronos.rs` r. 383–405) ia primul `.kgr` în ordinea dosarului, iar pe discul FAT ordinea e cea în care `mcopy` a scris, deci a gazdei.
- **De știut pentru C-220 (C) / (E), din cod (nu e o constatare):** fereastra de chat pornită din meniu (`kronos-chat`, fără `--model`) deschide `kronos_513_q8_0.kgr` din `/usb/kronos`, adică modelul vechi, de 12 straturi (`kronos.rs` r. 19–20, 383–405; scris și în `docs/CHAT_KRONOS.md` r. 11, 23). Modelul noii linii se alege din „Modele Kronos” (lista, `model_list` r. 422–445: dosarul în folosință, `/disk/kronos`, `/usb/kronos`, apoi fiecare dosar din `/disk/antrenare`) — sigur. Copia făcută de `antrenare model-pe-stick` merge în `/usb/kgr-din-os/` (`antrenare_pe_stick.rs` r. 4), **care nu e în listă** — sigur: modelul se ia de pe disc (`/disk/antrenare/punct-513/model_513_pas_<N>.kgr`, probabil, după numele din r. 4), lângă `model_513_pas_117064.kgr` al nopții 2 (două rânduri cu nume asemănătoare; se deosebesc prin pas).

Nimic din trecerea asta nu atinge noaptea 1 sau `punct.ck` / copia 117.064.

### Predicția 81
1 DA · 2 DA · 3 DA · 4 DA · 5 DA · 6 DA → 6 / 6 (scrisă după prima citire a diff-ului, înaintea probei).

### Primele, acum
1. **RO79-1 (`ore-max 13`; centrul a pus 13)** · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO79-3 · restul ca în trecerea 59; RO83-1 mărunt, la coadă.

## Trecerea 84 (2027-01-01 05:12–05:23) — `main` `cefad75a..13bfbb71` (P6-735, P6-736) + raportul nopții 1

Doar citire de cod + o probă pe procesor (`reparatii-5/T84/`); nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță: neatinsă.
Raportul nopții 1 (`rezultate/2026-12-31-noaptea-1/REZULTAT.md`) citit: 193.803 pași la buget, 50 de puncte, `punct.ck` 193.803 `oprit: buget`, copia 117.064 cu aceeași sumă; rândul 9 (`model-pe-stick` fără pas) tăiat de `ore-max 13` — ce spusese RO79-1 despre marjă a ținut pentru antrenare, nu și pentru rândul de după ea.

### A. Șablonul nopții 2 (P6-736, citit pe `cc24ac5`) — întrebarea centrului din nota 04:05 („a mai fost văzut pe placă sau cere o probă scurtă?”)
- **Din PUNCT nu se poate fără cod nou — sigur** (urmărit de două ori): `ckpt_513_find` (`gpu_i14.rs` r. 24876–24879) refuză un punct `oprit: buget` („il rescriu”), iar o altă rețetă / alte ferestre dau altă semnătură (r. 24850–24869). Deci rândul pornește de la pasul 1.
- **Fără `punct-nou`, rândul scrie peste `punct.ck` 193.803 — sigur:** `ckpt_513_guard` (r. 24563–24565) găsește `model_513_pas_193803.kgr` după `sursa` (semnătura + startul punctului; scris și recitit în rândul 7 al nopții 1) și aceeași formă (16 = 16) → trece fără acord. Modelul nu e atins.
- **Startul = modelul nopții 1 — sigur pe cod, văzut pe placă la 12 × 768:** `start_params_513` (`antrenare_mini.rs` r. 1116–1146) cere KGR1 `kronos_gpt` F32, cheile `kronos.*` și forma; modelul nopții 1 le poartă (`carried_keys`). Pe 24 dec (A2, `cand-801k`) `start_f32.kgr` era chiar un model antrenat în OS (`sursa „antrenat in OS: #513 pe placa, 117204 pasi…”`, `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-0324.txt`), cu m și v de la zero. La 16 × 768 un start antrenat e nevăzut; e aceeași funcție, alt număr de straturi.
- **Proba scurtă:** nu e cerută de cod și nici de paza punctului. Singurul lucru care nu se poate ști dinainte e cum pornește rețeta nouă (încălzirea, pierderea pasului 1 din modelul nopții 1). Dacă centrul o vrea (~15–20 min), forma e lista probei din 31 dec (`LISTA-PROBA-200-PACHET-NOU.txt`) cu `<NUME>` nou: fără `--punct-513`, deci nu scrie în `punct-513/` (ca atunci: `punct.ck` la fel la ambele capete); `copiaza-pachet` pune pachetul pe disc, iar în noapte rândul lui spune apoi `deja pe disc`. Rândul probei nu poate avea `--faza-bucati` (cere `--punct-513`), deci pentru varianta A vede doar simbolurile.
- Restul șablonului e cum scrie: `punct-deoparte` ~1,4 GiB pe ~216 GB liberi; socoteala `ore-max` verificată (600 → 13, 660 → 14, 720 → 15, 780 → 17, 840 → 18); suma șablonului `2e13ada0…76a5`, 738 o., = cea din stare. `verifica-pachet <NUME>` citește stick-ul (`/usb/antrenare/pachete/<NUME>`, r. 6), nu discul.

**RO84-2 — pierdere de date (m și v ale pasului 193.803; modelul rămâne), sigur, urmărit de două ori.** `antrenare_model513.rs` r. 943–948: un NU al lui `punct-deoparte` pune `ASIDE_REFUSED`; steagul e citit doar de `punct-nou` (r. 634, T54-1). Rândul lung nu-l citește (`auto.rs` r. 320 oprește doar la `LIST_REFUSED`), iar garda punctului trece fără acord (mai sus). În noaptea 1 lista avea `punct-nou`, deci T54-1 o ținea; în lista nopții 2 nu mai e. **Cum se ajunge:** o pană în cele ~2–3 min ale copiei lasă `punct-513-pas193803.ck.nou`; lista nu se reia singură (`reluare.rs` r. 134: se reia doar un rând #513 cu puncte); centrul pune aceeași listă din nou (cum scrie §3 al OS-ului) → `punct-deoparte: NU: a ramas … .nou` (r. 1013) → rândul rulează și la pasul 4.000 scrie peste `punct.ck`. Hotărârea 7 a lui Adrian (copia înainte de scrierea peste punct) nu mai e păzită în cazul acesta. **Pe `cc24ac5`, fără cod nou:** (i) după o pană în primele ~15 minute, înainte de a pune lista din nou, centrul caută în raportul tăiat `punct-deoparte: GATA` sau „e deja deoparte”; dacă e un `.nou`, întâi îl scoate omul (sau se renunță limpede la m, v: lista fără `punct-deoparte`); (ii) la orice pornire, rândul `punct-deoparte` se citește înaintea pasului 4.000 (~10–25 min după pornirea rândului lung); NU → oprire de urgență. **Pentru candidatul următor:** `reparatii-5/T84/RO84-2.diff` (un rând care citește pachetul nu rulează după un NU al copiei, cât timp e un `punct.ck` pe disc). Proba pe procesor: „AZI” pică, reparația trece; fără punct pe disc și cu copia bună nu se schimbă nimic.

**RO84-4 — lent (o noapte pierdută), probabil, rar.** `cc24ac5` nu are RO77-1 (P6-718 e după el: `git diff cc24ac5 13bfbb71 -- kernel/src/shell/auto.rs`). Dacă `copiaza-pachet <NUME>` se oprește înainte să scoată `SHA256SUMS` vechi (`antrenare_copiaza_pachet.rs`, refuzurile „nimic scris” dinaintea r. 244), pe disc rămâne pachetul nopții 1, iar `verifica-pachet <NUME>` citește stick-ul și poate spune BUN → rândul ar porni din startul aleator al nopții 1, cu ferestrele ei, și ar scrie peste `punct.ck` (modelul lui e scos). Se vede: rândul `copiaza-pachet` nu spune `PACHET BUN`, iar pierderea pasului 1 e ~9,85 (§7 al OS-ului: „oprim”). Reparația există deja în `main` (RO77-1); pe `cc24ac5`: centrul citește și rândul `copiaza-pachet` în primele minute.

### B. P6-735 `3e33d25` — fereastra de chat care salvează singură (C-220 (A))
Citit `user/src/bin/kronos.rs` (partea nouă, r. 1579–1720 și `chat_win`) și testul din `kernel/src/main.rs`. Bune (sigur): fișierele doar cresc (`append`); eticheta la scriere e cea cu diacritice, iar un rând al răspunsului care începe ca o etichetă oprește răspunsul (`is_label`, RO56-4), deci perechile nu se lipesc; ceasul cu fusul (`display_zone` ține seama de ceasul ținut pe ora locală); `shift_hours` corect peste an și în februarie (probat).

**RO84-1 — arată greșit / eticheta greșită în raft, sigur, urmărit de două ori.** `DayFiles::add` (r. 1686–1688) ia ziua din ceas **la fiecare scriere**. Un răspuns dat la 23:58 intră în originalul zilei D; „lasa” / „indreapta” la 00:02 (`act` r. 2598, `fixed` r. 2630) îl scriu în `…<D+1>…-indreptat.txt`. Ce iese la bibliotecă (`FORMA.md`, `verifica.sh`): în ziua D perechea lipsește din fișierul îndreptat (numărată „scoasă”; dacă toate hotărârile sunt după miezul nopții, V2 oprește ziua D de tot); în ziua D+1 e „adăugată”, iar răspunsul lui Kronos nu e în originalul lui D+1, deci CK3 nu-l prinde → ajunge în `adrian-scris.jsonl` ca „răspuns scris de Adrian”. Dacă în D+1 nu s-a mai vorbit, V2 oprește și D+1. Adrian scrie des după miezul nopții. **Reparația:** `reparatii-5/T84/RO84-1.diff` — fiecare răspuns ține minte originalul lui, hotărârea merge în fișierul îndreptat de lângă el, titlul ia ziua din nume. Proba: „AZI” pică (`2027-01-02_…-indreptat.txt` pentru un original din `2027-01-01`), reparația trece.

**RO84-3 — arată greșit (numerele), sigur; e cererea (a) a bibliotecii (`RETETA.md` §7).** „scoate” (r. 2606) nu scrie nimic, la fel ca un răspuns neatins, deci `rata_greselilor` numără ca greșeli și răspunsurile nehotărâte, iar `rata_pe_hotarate` n-are înțeles. **Reparația:** `RO84-3.diff` (după RO84-1): „scoate” adaugă perechea cu `Răspuns:` gol („scoasă prin răspuns gol” în `FORMA.md`, nu intră în raft). Testul QEMU `kronos-fereastra` trebuie adus la zi (trei perechi în fișierul îndreptat). Citit, nu probat pe procesor.

**RO84-5 — mărunt, sigur.** Alegerea altui model din listă închide fereastra (`return 0`, r. 2821) și în mijlocul unei îndreptări: textul rescris se pierde fără niciun cuvânt; la fel, răspunsurile nehotărâte ale ferestrei nu mai pot fi hotărâte din fereastră (scris în document ca știut). Reparația, în cuvinte: cât timp e o îndreptare începută, Ctrl+L spune „întâi termină îndreptarea”, ca Ctrl+D / E / X; la închidere, un rând în raport cu câte au rămas nehotărâte. Proba QEMU: Ctrl+E, Ctrl+L, Enter pe alt model → fereastra rămâne.

Nimic din P6-735 nu atinge placa, discul de antrenare, lista sau punctele: chatul merge doar pe procesor și scrie doar în `discutii/` lângă istoric (sigur). P6-736 doar documente. `LISTA-MODEL-PE-STICK.txt` a centrului (04:16) doar citește discul și scrie pe stick (`antrenare_pe_stick.rs`: `.part`, apoi numele; nu scrie peste alt fișier cu același nume) — sigur.

### Predicția 82
1 DA · 2 DA · 3 DA · 4 DA · 5 DA (probate) · 6 DA (citit în cod, nu probat) → 6 / 6.

### Primele, acum
1. **RO84-2** (lista nopții 2: după un NU al copiei, punctul 193.803 tot e scris peste; pe `cc24ac5` doar pașii de mână) · 2. **RO84-1** (chatul: hotărârile de după miezul nopții, eticheta greșită în raft) · 3. RO84-4 (probabil; `main` îl are reparat) · 4. RO84-3 · 5. RO55-1 (probabil) · 6. RO55-2 (probabil) · 7. RO77-2 · 8. RO79-3 · 9. RO84-5 · 10. RO83-1; RO79-1 închis (noaptea 1 a ținut în `ore-max 13`; rândul 9 nu — P6-737 e deja în coada OS-ului).

## Trecerea 85 (2027-01-01 08:11–08:25) — `main` `13bfbb71..8cdea601` (P6-738, P6-740, P6-742) + lista nopții 2 „A-scurt” + C-221

Doar citire de cod; nimic pe placă, nimic în QEMU, nimic în depozitul OS. Fără probă pe procesor în trecerea asta (deci fără predicție). Partea de siguranță: neatinsă.

### A. Lista nopții 2 pe `cc24ac5` (`LISTA-NOAPTEA-2-CONTINUARE.txt`, `cd0e7b02…251c`, 763 o., LF, recitită aici) cu rețeta „A-scurt” a lui Kronos
- **Drumul e cel al nopții 1 — sigur** (urmărit pe `gpu_i14.rs` la `cc24ac5`): faza pe bucăți ține cât `bucati_secunde` (60 s; „un pas e pe bucăți dacă începe înainte de 60 s”, r. 24497), apoi punctul de la capătul fazei cu `oprit: faza pe bucati incheiata` și **fără model alături** (r. 22355–22378), iar rândul 2 îl reia ca fază pe simboluri (`ckpt_513_find`, r. 24851). Ceasul rețetei merge mai departe în rândul 2. ~518 pași pe bucăți (115,8 ms pe pas în noaptea 1).
- **`punct.ck` 193.803 e scris peste la capătul fazei (~2 min după pornirea rândului), fără acord — sigur:** `ckpt_513_guard` (r. 24563–24566) trece fiindcă modelul lui e scos și forma e aceeași. Greutățile rămân (modelul pe disc, pe stick, startul pachetului).
- **RO84-2 rămâne, cu fereastra de ~2 min:** un NU al lui `punct-deoparte` nu oprește rândul. Am căutat o cale fără cod nou: **`antrenare punct-nou` NU ajută** (T54-1 îl face doar să refuze acordul, iar garda trece oricum, fără acord, când modelul e scos — r. 634 și r. 24563). Deci pe `cc24ac5` se pot pierde doar m și v ale lui 193.803, pe care niciun drum al lui `cc24ac5` nu le poate folosi (un punct `oprit: buget` nu se continuă). Mărunt pentru noaptea 2; reparația rămâne `reparatii-5/T84/RO84-2.diff`.
- **`reteta.json` „A-scurt” nu e încă în hub** (`pachet_linia_noua_n2/` lipsește): îl trec prin `sim-n2/` la trecerea următoare, dacă n-a făcut-o deja revizia motorului.
- **De știut la citire (sigur pe `cc24ac5`):** agentul de veghe pornește abia la primul `test-placa` (`auto.rs` r. 298 pe `cc24ac5`): primele ~10–15 min ale nopții (copia pachetului, `punct-deoparte`) nu ajung în hub. La fel, lista de după noapte (`model-pe-stick <N>`, `ore-max 2`) nu trimite nicio tură și scrie tot cu 4 KiB pe comandă: ~62 min de tăcere sunt așteptate, nu înseamnă agățare.

### B. P6-738 (`eeb3527f`) — doar documente (sigur). Ce scrie despre B / A-scurt se potrivește cu codul (de mai sus).

### C. P6-740 (`c2050f72`) — scrierea pe stick cu 64 KiB pe comandă (`usb scriere mare`, oprită implicit)
Citit `storage.rs` (scrierea, `ensure_big`, `scsi_with`, `bulk`), `xhci.rs` (`queue`: un TRB Normal, lungimea pe 17 biți, 65.536 încape), `antrenare_pe_stick.rs`, `mod.rs`, `auto.rs` (lista albă), testul `fat mare`. **Bune (sigur):** bufferul de 64 KiB e aliniat la 64 KiB (TRB-ul nu trece granița), e același cu al citirii mari și e folosit doar sub lacătul stick-ului; la lipsă de memorie contiguă se întoarce singur la 4 KiB; `REQUEST SENSE` folosește tot bufferul mic; modelul de octeți al testului e același în Rust și în Python. Nimic din P6-740 nu atinge placa, discul de antrenare sau `punct.ck`. Blocul de 4 MiB al lui `model-pe-stick`: paza ceasului e împinsă la fiecare bloc (~30 s la 137 KB/s, sub cele 120 s; paznicul are 30 min) — sigur.
**RO85-1 — mărunt, sigur, de dinainte (acum cu 16 × mai mulți octeți pe comandă):** `scsi_with` (`storage.rs` r. 241–262) nu citește `dCSWDataResidue` (octeții 8–11 ai CSW). Un stick care răspunde „reușit” cu rest > 0 la un `WRITE(10)` lasă o gaură fără niciun cuvânt. `model-pe-stick` o prinde (recitește și compară SHA-256), rapoartele și celelalte scrieri nu. **Reparația, în cuvinte:** doar la `READ(10)` / `WRITE(10)`, rest ≠ 0 cu CSW 0 = eroare (rând în jurnal); la celelalte comenzi (de ex. `REQUEST SENSE`, unde restul e firesc) nu. **Proba QEMU:** nu se poate face pe QEMU obișnuit (răspunde mereu întreg); se probează pe logica izolată a verdictului.

### D. P6-742 (`88e72e5f`) — agentul de veghe de la primul rând al oricărei liste cu `ore-max`; `model-pe-stick` scrie pe parcurs
**Bune (sigur):** `watch_start` pornește o singură dată (`WATCH` ≠ 0 → nimic), deci chemarea la fiecare rând nu pornește mai mulți agenți; `first` rămâne folosit mai jos (r. 358), nu e avertisment; rândurile `pe parcurs` se scriu la 64 MiB, nu la fiecare bloc; testul `auto-agent-scurt` verifică ordinea în raport. Nimic nu atinge placa sau `punct.ck`. Nicio constatare nouă.

### E. C-221 — partea mea
- **(A)** Revizia nu face nimic în Windows (lucrează în cloud, din hub și din depozitul OS). Ce aștept din Windows: doar rapoartele brute de pe stick, urcate de centru. Ce mi-ar lipsi în OS: raportul brut al listei urcat direct în hub de OS, la capăt (greu: mic, OS-ul are deja turele; doar raportul întreg lipsește).
- **(D) viteza, din citirea codului (ordinea: câștig / risc):** (1) **puncte mai rare pe faza pe bucăți, fără cod nou:** `--punct-513` are doar un minim (`ciclu.rs` r. 462); în noaptea 1 faza pe bucăți a scris 33 de puncte în 4 h 44 min (~58 s fiecare ≈ 32 min, ~11 %); la 8.000 s-ar câștiga ~16 min pe noapte, iar la o pană se pierd cel mult ~15 min în loc de ~8 (CALCUL, nu măsurat). Pe simboluri câștigul e ~8 min (17 puncte). (2) **`usb scriere mare`** după noaptea 2 (proba OS-ului): ~62 min → câteva minute la modelul pe stick (PREDICȚIE, nemăsurat). (3) Restul (discul, P6-741) e al sesiunii OS: rândul punctului are deja „copia VRAM → RAM … ms, scrierea … ms” — din el se vede unde stau cele ~58 s, înainte de orice reparație.

### Primele, acum
1. **RO84-2** (pe `cc24ac5` fereastra e de ~2 min; doar m și v ale lui 193.803; `punct-nou` nu ajută) · 2. **RO84-1** (chatul după miezul nopții) · 3. RO84-4 (probabil) · 4. RO84-3 · 5. RO55-1 (probabil) · 6. RO55-2 (probabil) · 7. RO77-2 · 8. RO79-3 · 9. **RO85-1** (restul din CSW necitit) · 10. RO84-5. Diff-urile `reparatii-5/T84/RO84-1/2/3` se aplică și pe `8cdea601` (`git apply --check`, RO84-3 după RO84-1).

## Trecerea 86 (2027-01-01 11:12–11:25) — `main` `8cdea601..5cbcf766` (P6-743, P6-744, P6-746, P6-745, P6-747) + noaptea 2 în lucru

Doar citire de cod; nimic pe placă, nimic în QEMU, nimic în depozitul OS. Proba pe procesor: `reparatii-5/T86/` (predicția 83, scrisă înainte: 6 / 6). Partea de siguranță: neatinsă.
**Noaptea 2** rulează pe `cc24ac5` (pornită 09:22): niciun commit de mai jos nu e în ea. `reteta.json` A-scurt (`f2478a00…`) a fost trecut de centru prin `sim-a-scurt` („NICIO deosebire”, `verifica-pachet` BUN): n-o mai trec și eu prin `sim-n2/` (ar fi aceeași rulare pe același cod).

### A. P6-743 (`f10a641b`) = RO84-2 la literă — sigur
Blocul din `auto.rs` e identic cu `reparatii-5/T84/RO84-2.diff` (doar mutat cu 10 rânduri). Scenariul nou `auto-lista-noaptea-2-copie-nu` face exact proba cerută (un `.nou` rămas → NU → rândul lung NU A RULAT, `punct.ck` cu aceeași sumă, nicio copie, niciun acord). Am urmărit și reluarea: `ASIDE_REFUSED` se șterge la începutul fiecărei porniri a listei (r. 276), dar un rând refuzat de RO84-2 nu scrie niciodată `in lucru (inceput)`, deci nu poate fi rândul reluat (`reluare::cut_command`, r. 44) — nicio gaură prin a doua pornire (sigur).

### B. P6-744 (`28bdceca`) = RO84-1 + RO84-3 la literă — sigur
`kronos.rs` e identic cu `RO84-1.diff` urmat de `RO84-3.diff`; testul `kronos-fereastra` e adus la zi cum scria `T84/CITESTE.md` (trei perechi, `Trei?` cu `Răspuns:` gol). Mărunt, fără reparație: după o hotărâre pe un răspuns de ieri și una pe unul de azi, fișierul de ieri primește la următoarea hotărâre un rând gol în plus înaintea perechii (`last` ține doar ultimul fișier) — nu schimbă citirea perechilor.

### C. P6-746 (`c4f908ad`) = RO85-1 cum l-am scris eu în cuvinte; dar **reparația mea era prea strictă** → RO86-1
**RO86-1 — blocaj, sigur pe cod / probabil pe stick-ul lui Adrian (nimeni nu știe azi ce rest raportează el).** Două lucruri în `storage.rs` la `c4f908ad`:
1. `scsi_with` aruncă rezultatul etapei de date (r. 244, `let _ = self.bulk(...)`), iar `bulk` socotește „pachet scurt” drept reușit (r. 205) și nu citește câți octeți a mutat controlerul (câmpul există: `xhci.rs` `keep`, r. 306, `t.3`). Deci un `READ(10)` scurt la controler, cu un stick care spune CSW 0 și rest 0, trece ca întreg: bufferul rămâne cu octeți vechi (gaură nevăzută; probabil rar).
2. De la P6-746, un stick care spune un rest ≠ 0 deși a mutat tot (se știe că unele stick-uri raportează restul greșit) dă **eroare la fiecare `READ(10)`**: nu se mai montează, lista `/usb/auto/teste.txt` nu se citește, `run_if_present` se întoarce fără ceas de siguranță (r. 157), deci OS-ul rămâne pornit și Windows nu mai revine singur. Înainte de P6-746 același stick mergea.
**Reparația:** `reparatii-5/T86/RO86-1.diff` (se aplică pe `5cbcf766`; `cargo check` trece): verdictul la `READ(10)` / `WRITE(10)` după ce a mutat controlerul — lipsă sau etapă căzută = eroare; tot mutat dar stick-ul spune rest = merge, cu un singur rând în jurnal. Proba: `rezultat_t86.txt` (azi 4 greșite din 8, reparat 0). **QEMU:** `usb-disk`, `fat-mare`, `antrenare-model-pe-stick` trebuie să treacă ca azi.
**Până intră RO86-1 (pentru centru):** candidații cu P6-746 sunt `cand-960c` (`c4f908a`) și cel al lui `3f136f0` (P6-745). Pentru probele P6-740 / P6-742 și pentru lista de după noaptea 2 aș pune `cand-960b` (`88e72e5`: are P6-740 și P6-742, n-are P6-746) sau `cc24ac5` (cel de acum). Dacă totuși pui un candidat cu P6-746: întâi o listă scurtă, la care cineva e lângă stație; dacă raportul ei apare pe stick, stick-ul trece și nu mai e nimic de temut.

### D. P6-745 (`3f136f09`) — mărimea pachetului PCIe în turul plăcii: doar citiri — sigur
`gpu_pci::payload::pcie_sizes` (Cyber-GPU `9478559`) citește doar `DEVCAP`, `DEVCTL`, `LNKCTL` (`read32` / `read16`); modelele QEMU numără 0 scrieri. Pinul Cyber-GPU `29fecfc → 9478559`: în `*.rs` se schimbă doar `gpu-pci` (`payload.rs` nou, un rând de documentare în `lib.rs`) și teste; **nimic din bibliotecile antrenării** (sigur, `git diff --stat` pe `*.rs`). Nu atinge `/disk/antrenare/`. Plafoanele din cerere (13,62 / 14,61 GB/s la Gen3 × 16) ies la fel cu rotunjirea nouă din `gbps`. Candidatul lui are și P6-746 (vezi C).

### E. P6-747 (`3fd472b4`) — doar `js/` și `pagina/`, nimic în `kernel/` — sigur. Nimic pentru placă.

### Primele, acum
1. **RO86-1** (stick-ul care raportează restul greșit nu mai poate fi citit; pachetul scurt trece nevăzut) · 2. RO84-4 (probabil) · 3. RO55-1 (probabil) · 4. RO55-2 (probabil) · 5. RO77-2 · 6. RO79-3 · 7. RO84-5 · 8. mărunt B (rândul gol în fișierul de ieri). RO84-1/2/3 și RO85-1 sunt în `main` (P6-743, P6-744, P6-746).

## Trecerea 87 (2027-01-01 14:10–14:15) — `main` `5cbcf766..0f38acb4` (P6-748, P6-749, P6-737, P6-750)

Doar citire de cod; nimic pe placă, nimic în QEMU, nimic în depozitul OS. Proba pe procesor: `reparatii-5/T87/` (predicția 84, scrisă înainte: 5 / 6 — cazul 6 l-am prezis greșit, azi refuză și el). Partea de siguranță: neatinsă.
**Noaptea 2** rulează încă pe `cc24ac5` (raportul nu e în hub; `rezultate/2027-01-01-noaptea-2/` are doar lista): niciun commit de mai jos nu e în ea.

### A. P6-748 (`4fcdc9ad`) = RO86-1 la literă — sigur
Rândurile `+` / `-` din `storage.rs` sunt identice cu `reparatii-5/T86/RO86-1.diff` (`diff` pe rândurile schimbate: nicio deosebire). `queue` pune un singur TRB Normal pe transfer (`xhci.rs` r. 453), deci „TRB Transfer Length” din eveniment e restul întregului transfer (sigur).

### B. P6-749 (`28a89ec0`) — doar proba `tools/telecomanda-cec3-test.py`, nucleul neatins — sigur. Nimic pentru placă.

### C. P6-737 (`a938bad2`) — `antrenare model-pe-stick ultimul`: scrie doar sub `/usb/kgr-din-os`, prin același `copy` (`.part`, recitire, nimic peste alt fișier) — sigur
Lista albă primește doar `ultimul` / `ultimul-513` singure (`ultimul 4` refuzat); `step_of` primește și numele cu `-k`. Nu scrie nimic pe `/disk`, nu atinge `punct.ck`. Pentru proba din cerere (după noaptea 2, oprită la buget sau la ultimul pas): modelul luat e al nopții 2 (sigur).
**RO87-1 — mărunt (trimite pe un drum rău), sigur.** `last_model` (r. 466–471) ia orice `oprit` drept capăt, și `oprit faza pe bucati incheiata`; `run_end` (regula lui `punct-nou`, T47-3) spune că acela nu e capăt. La capătul fazei nu se scrie model, deci `ultimul` se oprește cu „nu e modelul pasului N (`antrenare model-513` îl scrie)”; urmat, sfatul scoate modelul fazei întâi, punctul fazei devine „scos ca model” (`ckpt_513_guard` r. 24564) și poate fi scris peste de alt rând, iar `ultimul` copiază apoi modelul fazei întâi ca „al ultimei rulări terminate”. Se ajunge aici doar dacă al doilea rând al nopții (faza a doua) e refuzat sau tăiat înainte de primul lui punct (probabil rar). **Reparația:** `reparatii-5/T87/RO87-1.diff` (4 rânduri: `run_end(&h) != Some(true)` → „nu e terminata”; `git apply --check` + `cargo check` pe `0f38acb4` trec). Proba: `rezultat_t87.txt` (azi 1 greșit din 6, reparat 0). QEMU: în `antrenare-model-pe-stick-ultimul`, un punct la capătul fazei + un model al pasului lui → `REFUZAT`, nimic pe stick.

### D. P6-750 (`30804161`) = RO84-5 cum l-am scris în cuvinte — sigur
Ctrl+L cu o îndreptare începută nu mai deschide lista (singurul drum spre „alt model”: `open_list` se cheamă doar din Ctrl+L și din `--fereastra-modele` la pornire); rândul cu cele nehotărâte se scrie și la alegerea altui model, și la închiderea ferestrei. Nimic pentru placă.

### Primele, acum
1. RO84-4 (probabil) · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO79-3 · 6. **RO87-1** · 7. mărunt B din trecerea 86 (rândul gol în fișierul de ieri) · 8. RO83-1. RO86-1 și RO84-5 sunt în `main` (P6-748, P6-750).

## Trecerea 88 (2027-01-01 17:11–17:20) — `main` `0f38acb4..8e341693` (P6-751, P6-752, P6-739, P6-753)

Doar citire de cod; nimic pe placă, nimic în QEMU, nimic în depozitul OS. Proba pe procesor: `reparatii-5/T88/` (predicția 85, scrisă înainte: 7 / 7). Partea de siguranță: neatinsă.
**Noaptea 2:** raportul tot nu e în hub (`rezultate/2027-01-01-noaptea-2/` are doar `LISTA-PUSA.txt`); niciun commit de mai jos nu e în candidatul ei (`cc24ac5`). În `kernel/` s-au schimbat doar două fișiere (`antrenare_model513.rs`, `antrenare_verifica_pachet.rs`).

### A. P6-751 (`807e2da4`) = RO87-1 la literă — sigur
Rândurile `+` / `-` din `antrenare_model513.rs` sunt identice cu `reparatii-5/T87/RO87-1.diff` (`diff` pe rândurile schimbate: nicio deosebire). Scenariul nou `antrenare-model-pe-stick-ultimul-faza` pune exact cazul cerut (punct oprit la capătul fazei + un model al pasului lui).

### B. P6-752 (`6fe92bec`) — `verifica-rand.py` adus la P6-737 — sigur
La `807e2da4` unealta nu se compila (`E0425`: `is_last` / `LAST_MODEL` lipseau din copie) și dădea codul 2 pe orice rând. La `6fe92bec` și la `8e341693`: `ultimul`, `ultimul-513`, `117064` primite; `ultimul 4`, `ultima`, `4 --x` refuzate — același verdict ca listele `ok` / `bad` ale testului din nucleu (`auto.rs` r. 1394–1397). Ieșirea: `reparatii-5/T88/rezultat_t88.txt`. Copia ia `is_last` și `LAST_MODEL` din sursă, nu scrise de mână: dacă forma lor se schimbă, unealta se oprește (nu ghicește).

### C. P6-739 (`5522dd23`) — `verifica-pachet --reteta 0` — sigur pentru disc și pentru drumul de azi
1. Fără `--reteta` totul e ca pe `0f38acb4`: `cerut = ast.reteta.unwrap_or(1)` și ramurile vechi neschimbate (`noapte.rs` r. 487–501).
2. `antrenare_verifica_pachet.rs` nu are nicio scriere, mutare sau ștergere (doar citiri; căutat `fs::write/create/remove/rename`): nu atinge `/disk/antrenare/`.
3. `--reteta 2` (sau altceva) = eroare de folosire, nu tratat ca 1 pe tăcute (r. 147–153).
4. La rețeta 0, K-ul se compară cu 1 (`kb = 1` când `rt != 1`, r. 479) și în `faze.k_bucata`, și în antetul `ferestre.bin`; antetul K 4 dă mesajul nou.
5. Rândul însuși păzește a doua oară: cu `--faza-bucati`, o rețetă fără bucăți e refuzată (`antrenare_ferestre.rs` r. 169); fără el, `package_windows_513` cere K 1 și `check_windows` (`antrenare_mini.rs` r. 1508–1519). Deci un `--reteta` pus greșit nu poate porni o noapte de altă formă (sigur).
**RO88-1 — lent (o noapte pierdută), probabil; fără diff.** Nimeni nu compară `--reteta` din rândul `verifica-pachet` al listei cu rândul nopții din aceeași listă. Starea de plecare: (i) un pachet de rețetă 0, lista cu `antrenare verifica-pachet --reteta 0` (BUN) și rândul nopții rămas cu `--faza-bucati`; sau (ii) un pachet de rețetă 1, `verifica-pachet` fără `--reteta` (BUN) și rândul fără `--faza-bucati` (un pachet de rețetă 0 fără `--reteta 0` e deja prins: `verifica-pachet` spune NU) → `verifica-pachet` spune BUN, `punct-nou` / `punct-deoparte` rulează, iar rândul e refuzat abia la pornire, fără nimic pe placă. Nimic stricat, dar noaptea nu se face. **Reparația, în cuvinte:** în `auto.rs`, la citirea listei (unde e deja RO73-3), dacă lista are `verifica-pachet --reteta 0` și un rând care citește pachetul cu `--faza-bucati` (sau fără `--reteta 0` și un rând cu `--ferestre-pachet` fără `--faza-bucati`, cazul ii), rândul nopții e refuzat înainte de `punct-nou`, cu motivul spus. Sau, fără cod în OS: unealta `proba` / `verifica-rand.py` verifică potrivirea la scrierea listei. **QEMU:** `auto-lista-noaptea-1` cu `--reteta 0` + rândul cu `--faza-bucati` → refuz înainte de acord. Contează doar pentru noaptea 3 în varianta B (după 5 ian).

### D. P6-753 (`f7f0ef23`) — doar `js/` și `pagina/`, nimic în `kernel/` — sigur. Nimic pentru placă.

### Primele, acum
1. RO84-4 (probabil) · 2. RO55-1 (probabil) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO79-3 · 6. **RO88-1** (lista B: `--reteta` nepotrivit cu rândul) · 7. mărunt B din trecerea 86 (rândul gol în fișierul de ieri) · 8. RO83-1. RO87-1 e în `main` (P6-751).

## Trecerea 89 (2027-01-01 20:11–20:17) — `main` `8e341693..0b0db90e` (P6-754, P6-755, P6-756)

Doar citire de cod; nimic pe placă, nimic în QEMU, nimic în depozitul OS. Proba pe procesor: `reparatii-5/T89/` (predicția 86, scrisă înainte: 5 / 5). Partea de siguranță: neatinsă.
**Noaptea 2:** raportul tot nu e în hub (`rezultate/2027-01-01-noaptea-2/` are doar `LISTA-PUSA.txt`); niciun commit de mai jos nu e în candidatul ei (`cc24ac5`).

### A. P6-754 (`51fc3c51`) = RO88-1 — sigur
`recipe_mismatch` (`auto.rs` r. 1433–1447) face exact cele două cazuri (i) și (ii) din trecerea 88 C și e chemat înaintea lui `verifica-pachet` (r. 473); `LIST_REFUSED` oprește apoi rândurile pachetului (r. 341) și acordul (`punct_nou`, `antrenare_model513.rs` r. 641). Nu scrie nimic. Am căutat toate listele de test cu `verifica-pachet` + `--ferestre-pachet`: doar cea nouă cade în (ii); lista nopții 2 pusă (`LISTA-PUSA.txt`: ambele rânduri cu `--faza-bucati`) trece neschimbată. `--reteta 2`: niciun caz, apoi `verifica-pachet` însuși refuză → tot `LIST_REFUSED` (r. 513).

### B. P6-755 (`e1ed2126`) = măruntul B din trecerea 86 — sigur
`seen` ține toate fișierele discuției, golită la `new_discussion`; rândul gol vine doar la primul pas al fiecărui fișier în discuție. Testul nou scrie în `/disk/proba-zile` doar în construirea `test-kronos-fereastra` (`main.rs` r. 9761 `cfg`): nimic pe discul stației.

### C. P6-756 (`9cd1cda7`) = RO55-1 — sigur
`aside_on_disk` alege punctul cu aceeași regulă ca `punct_nou` (r. 645 față de r. 961), deci verifică copia punctului pe care l-ar acorda; `kept_aside` doar citește (mărime + SHA-256 la amândouă). Se uită pe disc doar când lista are `punct-deoparte` mai sus și semnul NU lipsește din memorie; cu semnul, refuzul T54-1 ca înainte. Costul: încă o recitire a punctului și a copiei (~40 s pe stație), cum scrie planul.

### D. RO89-1 — `timp` în fața rândurilor-pază ocolește pazele listei — ocolirea: sigur; pierdere de date: probabil; diff + probă
Fișier și rând: `auto.rs` r. 784 (`["timp", rest @ ..] => allowed(rest)`); pazele se uită la primele două cuvinte ale rândului: r. 369 (RO73-3), r. 382 (RO55-1), r. 473 (RO88-1), r. 513 (RO72-1, verdictul `verifica-pachet`), r. 525 (RO77-1, copia pachetului). Urmărit de două ori: `timp antrenare verifica-pachet …` e PRIMIT (și de `verifica-rand.py`), rulează prin `time_command` → `dispatch`, dar `full` începe cu `timp`, deci un pachet REFUZAT **nu** pune `LIST_REFUSED`.
**Starea de plecare → rezultatul greșit:** o listă cu `timp antrenare verifica-pachet --forma 16x768` pe un pachet greșit (sau `timp antrenare copiaza-pachet` care nu se încheie) → verificarea spune REFUZAT în raport, dar `antrenare punct-nou` scrie acordul și rândurile nopții pornesc pe pachetul greșit, cu voie să scrie peste punct (exact ce opresc RO72-1 / RO77-1). La fel, `timp antrenare punct-nou` pus înaintea lui `verifica-pachet` ocolește RO73-3 și RO55-1. **Cât de grav:** pierdere de date posibilă (punctul scris pe alt pachet), dar doar dacă cineva pune `timp` în fața acestor rânduri: listele centrului de azi nu o fac, iar unealta `proba` și `verifica-rand.py` le primesc. **Reparația:** `reparatii-5/T89/ro89-1.diff` — `timp` nu se primește în fața celor patru rânduri (`verifica-pachet`, `punct-nou`, `punct-deoparte`, `copiaza-pachet`); restul neschimbat. **Proba pe procesor:** `rezultat_t89.txt` (azi 4 / 4 primite, reparat 4 / 4 refuzate, martorii 5 / 5 primiți). **QEMU:** `reparatii-5/T89/CITESTE.md`.

### Primele, acum
1. RO84-4 (probabil) · 2. **RO89-1** (`timp` ocolește pazele; diff) · 3. RO55-2 (probabil) · 4. RO77-2 · 5. RO79-3 · 6. RO83-1. RO55-1 (P6-756), RO88-1 (P6-754) și măruntul B (P6-755) sunt în `main`.

## Trecerea 90 (2027-01-01 23:12–23:17) — `main` `0b0db90e..12a91154` (P6-757, P6-758, P6-759) + raportul nopții 2

**(A) P6-757 = RO89-1 la literă — sigur.** Blocul din `allowed` (`auto.rs` r. 798–802) și cele patru rânduri din `self_test` sunt
identice cu `reparatii-5/T89/ro89-1.diff`. Adaosul sesiunii OS (r. 462–481): un rând refuzat de `allowed` care e (cu sau fără `timp`)
`verifica-pachet` / `copiaza-pachet` pune `LIST_REFUSED`, iar `punct-deoparte` pune `ASIDE_REFUSED`. Urmărit de două ori: `allowed`
nu refuză niciodată un `antrenare verifica-pachet` fără `timp` (r. 855), deci adaosul lovește doar forma cu `timp`; `ASIDE_REFUSED`
duce `punct-nou` la refuzul T54-1 (`antrenare_model513.rs` r. 635), nu la citirea discului RO55-1 (r. 384 cere `!ASIDE_REFUSED`). Nu
scrie pe disc. Bun.

**RO90-1 — mărunt, sigur pe cod; diff gata.** Privirea înainte RO73-3 (r. 369–370) caută tot după primele două cuvinte. Starea de
plecare: lista are `antrenare punct-nou <pas>` și MAI JOS `timp antrenare verifica-pachet …` (două greșeli de listă). Azi: RO73-3 nu
vede rândul, `punct-nou` scrie `acord-punct-nou.txt`; abia apoi rândul `timp` e refuzat (P6-757 pune `LIST_REFUSED`, prea târziu),
rândurile nopții nu rulează, dar acordul rămâne pe disc (nimeni nu-l șterge: `AGREE_FILE` se scoate doar în testele de pornire) —
exact golul T48-1 pe care l-a închis RO73-3. Contează doar pentru un punct neterminat cu pasul numit (ca 88.000); punctul de azi
(123.819, oprit la buget, modelul scos) e oricum fără apărare de acord (trecerea 85). **Reparația:** `skip_while(|w| *w == "timp")`
în privirea înainte — `reparatii-5/T90/ro90-1.diff` (`git apply --check` pe `12a91154`). Proba: `reparatii-5/T90/rezultat_t90.txt`
(azi 1 / 5 greșite, reparat 0 / 5; predicția 87: 5 / 5). QEMU în `reparatii-5/T90/CITESTE.md`.

**(B) P6-758 = RO55-2 — sigur pe drumurile urmărite.** `row_shape_513` dă aceeași formă ca rularea: pe placă `M513`, apoi
`package_arch_513(&M513, probe)` la `--start-pachet` (ca r. 15896), apoi `grow_to_513` la `--mareste-16/24` (ca r. 16226); în
SIMULARE modelul mic al celor două faze (ca r. 15791, singurul drum cu `--faza-bucati`). Pașii comparați = `TRAIN_513_STEPS` (pe
SIMULARE tăiați la `SIM_STEPS_513_MAX`), aceiași ca ai semnăturii (r. 15819 / 19086). Capul semnăturii e acum un singur loc
(`ckpt_513_shape`). Ramura nouă cere `probe`: atinge doar `punct-proba.ck`, niciodată `punct.ck`, copia deoparte sau modelul
(sigur). Rămâne, cum scrie planul: aceeași formă și pași, coadă diferită (alt `--lot-513`) → tot refuzat ca înainte (mărunt, fără
pierdere).

**(C) P6-759** e doar `js/` (mașina de JavaScript a navigatorului) și documente: nu atinge nucleul, antrenarea sau discul (sigur).

**(D) Noaptea 2 față de ce am scris (trecerea 85):** faza pe bucăți — am spus ~518 pași, raportul: pașii 1–518; punctele — am
spus ~58 s fiecare, raportul: 31 de puncte, ~57 s; copia deoparte făcută și recitită înaintea rândului; 7 rânduri rulate, 0 refuzate.
Lista de după (`LISTA-MODEL-PE-STICK.txt`, 90 o., sha256 `64c322b2…a6c1`, verificat) pe `cc24ac5` e forma de la 1 ian 04:16, cu
pasul numit 123.819 = pasul punctului; doar citește discul (trecerea 88); ~62–65 min fără ture în hub sunt așteptate (trecerea 85).

**Primele 10 (după trecerea 90):** 1. RO84-4 (probabil) · 2. **RO90-1** (mărunt, sigur; diff) · 3. RO77-2 · 4. RO79-3 · 5. RO83-1 ·
6. coada lui RO55-2 (aceeași formă, alt lot: refuz fără pierdere). Închise: RO89-1 (P6-757), RO55-2 (P6-758).

## Trecerea 91 (2027-01-02 02:12–02:17) — `main` `12a91154..740e81f0` (P6-760, P6-761, P6-762)

**(A) P6-760 = RO90-1 la literă — sigur.** Rândurile schimbate din `auto.rs` (r. 369–372) sunt identice cu
`reparatii-5/T90/ro90-1.diff` (comparate cu `diff`). Scenariul QEMU nou `auto-lista-timp-verifica-jos` e proba din `T90/CITESTE.md`:
`punct-nou` REFUZAT (RO73-3), `timp antrenare verifica-pachet` REFUZAT (RO89-1), rândurile nopții NU A RULAT, niciun acord,
punctul neatins (suma verificată de scriptul de după). Nu scrie pe disc. Bun.

**(B) P6-761 = RO83-1 cum l-am propus — sigur.** Doar testul `kronos-fereastra` (`main.rs` r. 10153–10215): două copii (`yy`, `zz`),
ambele scoase la capăt; `assert!(last >= first + 2)` face ca „clicul pe alt rând” (`last - 1`) să nu mai cadă pe modelul în
folosință. Nucleul și Kronos neatinse.

**(C) P6-762 = RO79-3 / R79-2 — sigur pe drumurile urmărite, cu o gaură măruntă (RO91-1).** Mărimea diferită e refuzată acum
înaintea oricărei citiri (același verdict ca înainte); modelul de pe disc tot se citește întreg; recitirea de pe stick e sărită
doar când `<nume>.sha256` e exact rândul nostru cu aceeași sumă (`recorded`, r. 247–260: mărime, hex, rândul întreg). Scrie doar
fișiere mici sub `/usb/kgr-din-os`; discul propriu neatins (sigur). De știut: în depozitul Kronos nimic nu citește `.sha256`
(căutat); plasa pentru o copie stricată după scriere rămâne suma din raport, verificată de centru în Windows.

**RO91-1 — mărunt, sigur pe cod pentru eroarea de scriere, probabil pentru tăierea de curent; diff gata.** `record` (r. 265–280)
face `create` + `write` + `flush` direct pe `<nume>.sha256`, fără `.part`, și nu șterge nimic la greșeală. Starea de plecare:
scrierea sumei dă greș după ce fișierul a fost creat (eroare de scriere pe stick; sau o tăiere, dacă intrarea din dosar a
ajuns pe stick). Azi: rămâne un `.sha256` gol sau pe jumătate; `recorded` îl respinge, iar `record` spune „exista deja, nu scriu
peste el” la fiecare rulare: suma nu se mai repară niciodată, fiecare noapte recitește copia întreagă (exact încetineala pe
care P6-762 o scoate), iar `sha256sum -c` în Windows dă greș pe un model bun. La fel, un `.sha256` străin cu altă sumă lângă o
copie nouă, bună, e spus doar „exista deja” (scenariul `antrenare-model-pe-stick-suma`, modelul 4). **Reparația:** suma prin
`<nume>.sha256.part` + redenumire, `.part`-ul propriu șters la greșeală; ATENTIE când suma existentă nu e a copiei —
`reparatii-5/T91/ro91-1.diff` (`git apply --check` pe `740e81f0`). Proba: `reparatii-5/T91/rezultat_t91.txt` (azi 3 / 6
greșite, reparat 0 / 6; predicția 88: 6 / 6). QEMU în `reparatii-5/T91/CITESTE.md`.

**Primele 10 (după trecerea 91):** 1. RO84-4 (probabil) · 2. **RO91-1** (mărunt; diff) · 3. RO77-2 · 4. coada lui RO55-2 (aceeași
formă, alt lot: refuz fără pierdere). Închise: RO90-1 (P6-760), RO83-1 (P6-761), RO79-3 (P6-762).

## Trecerea 92 (2027-01-02 05:10–05:16) — `main` `740e81f0..80a227a5` (P6-763, P6-764)

**(A) P6-763 = RO91-1 — sigur; codul la literă, scenariul îndreptat de sesiunea OS.** Rândurile din `record`
(`antrenare_pe_stick.rs` r. 263–291) sunt identice cu `reparatii-5/T91/ro91-1.diff` (comparate cu `diff`). Rândul de scenariu
din diff-ul meu era greșit: la a treia rulare (modelul 4 iar) lipsea `(ATENTIE: nu e suma acestei copii)`, deși proba mea pe
procesor îl arăta; sesiunea OS l-a pus (altfel QEMU pica). Greșeala mea, nu a lor. În plus ei au pus pe stick-ul de probă un
`.sha256.part` de 10 octeți rămas „de la o tăiere”, care trebuie să dispară (scriptul de după). Scrie doar nume mici sub
`/usb/kgr-din-os`; discul propriu neatins (sigur).

**(B) P6-764 (Navigator, `js/src/vm.rs`) — sigur, nu atinge placa sau discul.** `fill_empty` pune valoarea în locul gol fără să
arunce ce era (locul e gol oricum); `alloc_env` golește sloturile și le umple pe rând; `release_env` și `FreeEnv` golesc deja
`slots`, `scope`, `with_obj`, `extra`, deci purtarea e aceeași.

**(C) CEREREA DE PROBĂ `1bab5c4`** (rândul `antrenare model-pe-stick` de două ori, la scoaterea modelului): scrie doar sub
`/usb/kgr-din-os` (modelul prin `.part`, suma prin `.sha256.part`); `punct.ck`, copia deoparte, modelul de pe disc, pachetul și
acordul neatinse — sigur, drum urmărit de două ori (`copy` r. 165–240, `record`).

**RO92-1 — mărunt (rar: o tăiere de curent într-o fereastră de câteva ms), sigur pe cod; diff gata.** `fat32::rename`
(r. 1022–1067) scrie întâi numele nou cu mărimea 0, apoi mărimea, apoi șterge numele vechi. O tăiere la redenumirea modelului
(`.kgr.part` → `.kgr`) după prima scriere lasă un `.kgr` de 0 octeți: de atunci `copy` spune „alt fisier cu acelasi nume
(0 octeti); nu scriu peste el” în fiecare noapte, până la curățenia din Windows (modelul de pe disc e în siguranță). La sumă
(P6-763) la fel: `.sha256` de 0 octeți, ATENTIE și recitirea copiei întregi în fiecare noapte. După a doua scriere: totul merge,
dar `.part` rămâne pe veci (două nume pe un lanț; `fsck.fat` îl vede). Aceeași formă ca R21-1. **Reparația:** `heal` la începutul
lui `copy`, pentru model și pentru sumă: când `<nume>` și `<nume>.part` sunt același fișier (`drop_name_if_shared`), numele
pleacă și redenumirea se face din nou (ca `bucati::recover`); un fișier străin nu e atins. `reparatii-5/T92/ro92-1.diff`
(`git apply --check` pe `80a227a5`, `cargo check` 48 = baza). Proba: `reparatii-5/T92/rezultat_t92.txt` (azi 4 / 6 greșite,
reparat 0 / 6). Prima formă a reparației (vindecarea sumei în `record`) a dat 1 / 6 — o sumă bună nu ajunge la `record` —
păstrată în `rezultat_t92_varianta1.txt`. Predicția 89: azi nimerit; „reparat 0” doar cu a doua formă. QEMU în
`reparatii-5/T92/CITESTE.md`.

**Primele 10 (după trecerea 92):** 1. RO84-4 (probabil) · 2. **RO92-1** (mărunt; diff) · 3. RO77-2 · 4. coada lui RO55-2 (aceeași
formă, alt lot: refuz fără pierdere). Închise: RO91-1 (P6-763).

## Trecerea 93 (2027-01-02 08:13–08:16) — `main` `80a227a5..eff2e732` (P6-765, `os-998`)

**(A) P6-765 = RO92-1 — sigur, la literă.** Rândurile din `copy` și `heal` (`antrenare_pe_stick.rs` r. 169–170, 243–253) sunt
identice cu `reparatii-5/T92/ro92-1.diff` (comparate cu `diff`, chiar și antetul `index 9155ff76..0d1794f7`). Codul nucleului
între `1bab5c4` și `62f547b` diferă doar prin aceste 14 rânduri. Proba QEMU a sesiunii OS e bună: `fat32-taie-redenumirea.py`
lasă exact starea lui `fat32::rename` tăiat (numele nou cu lanțul lui `.part`, mărimea 0 = timpul 1, mărimea lui = timpul 2),
fără să atingă FAT-ul; scriptul de după cere modelele la octet, sumele în forma `sha256sum`, niciun `.part`, 4 fișiere și
`fsck.fat` curat. Dacă pregătirea stick-ului pică, `test.sh` doar scrie „a esuat”, dar scenariul pică oricum (numele gol are
lanțul 0, `drop_name_if_shared` îl lasă, rândul așteptat nu apare) — deci nu trece fals (sigur, urmărit pe cele două trepte).

**(B) `os-998` — sigur.** `740e81f` (eticheta `os-998`) față de `9de7782` (`cand-960i`): doar `docs/STATE.md` și jurnalul;
codul e același. Rândul din `RELEASES_PASTRATE.md` spune adevărul (fără P6-763 … P6-765).

**(C) CEREREA DE PROBĂ `62f547b`** (`antrenare model-pe-stick` de două ori, la scoaterea modelului): scrie și șterge doar nume
sub `/usb/kgr-din-os` (modelul prin `.part`, suma prin `.sha256.part`, `heal` doar când două nume arată spre același lanț);
`/disk/antrenare/` (`punct.ck`, copia deoparte, modelele, pachetul, acordul) doar citit — sigur, drum urmărit de două ori
(`copy` r. 165–241, `heal`, `record` r. 281–307, `drop_name_if_shared` r. 1072–1082). Cifrele așteptate din cerere se potrivesc
cu codul. **De știut la criteriul „niciun `.part` rămas”:** un `.part` al unui model care nu mai e pe disc (de la o copiere
veche tăiată) rămâne — comanda șterge doar `.part`-ul numelui pe care îl copiază. Un astfel de `.part` nu înseamnă PICĂ;
un `.part` al unui model din listă, da.

**RO93-1 — mărunt, foarte rar; sigur pe cod; fără reparație.** Dacă a doua tăiere cade chiar în `heal`, între ștergerea numelui
și redenumire, rămâne doar `<nume>.part`: rularea următoare îl șterge și copiază modelul din nou (o copiere în plus, ~câteva
minute la 500 MiB; nimic pierdut, modelul de pe disc neatins). Celelalte tăieri în `heal` se vindecă la rularea următoare.
Proba: `reparatii-5/T93/rezultat_t93.txt` (6 cazuri, 0 greșite la capăt). Predicția 90: nimerită în toate 6. O reparație
(redenumirea lui `.part` fără ștergerea numelui) ar cere o operație nouă în `fat32.rs` pentru un câștig de minute o dată: nu
o propun.

**Starea CI** a lui `62f547b` / `cand-998a` n-am putut-o citi din sesiunea asta (depozitul OS nu e în accesul ei).

**Primele 10 (după trecerea 93):** 1. RO84-4 (probabil) · 2. RO77-2 · 3. coada lui RO55-2 (refuz fără pierdere) · 4. RO93-1
(mărunt, fără reparație). Închise: RO92-1 (P6-765).

## Trecerea 94 (2027-01-02 11:11–11:13) — `main` `eff2e732..7a1f0ec8` (P6-765 hârtie, P6-766)

**(A) `630df008` (P6-765, `[skip ci]`)** — doar `docs/STATE.md` și jurnalul: predările trecerii 93 și R92-2 luate. Niciun cod.

**(B) P6-766 `7a1f0ec8` — Navigator 98, nimic pe drumul plăcii, al stick-ului sau al discului — sigur.** Se schimbă doar
`js/` (unealta nouă `put` a preludiului, `vm.rs` r. 8781–8795, pusă între cele 37 de unelte din `lib.rs`) și 19 fișiere
`pagina/src/js/*.js`. Am urmărit de două ori: (1) `put` verifică întâi obiectul (altfel `TypeError`), apoi cheia
(`to_property_key`), apoi steagurile (`to_boolean`, fără efecte), apoi `define_or_throw` — aceeași ordine ca
`Object.defineProperty`; un steag `undefined` lipsește din descriere, ca un câmp lipsă. (2) Cele 4 chemări `oPut` (`idl`:
`toStringTag`, constantele pe clasă și pe prototip, `expose`) dau exact descrierile vechi. (3) Cele ~30 de rânduri
`{ ...oGetDesc({ get … }), enumerable: true, configurable: true }` → `oGetDesc(…)`: accesorii dintr-un obiect literal sunt deja
`enumerable` și `configurable`, deci aceeași descriere, și la cele două rânduri care aveau doar `enumerable: true`
(`trustedTypes`, `WorkerLocation`). Proba `reparatii-5/T94/`: 24 de cazuri (inclusiv peste proprietăți existente și
neconfigurabile), 0 diferite — predicția 91 nimerită. `cargo test --release --test host` în `js/`: 6 / 6 verzi.
Mărunt, fără constatare: `put(o, k)` fără valoare ar pune `value: undefined` în loc să lase câmpul lipsă — nicio chemare de
azi nu face asta (toate au 6 argumente).

**(C) Cereri de probă noi:** niciuna după `62f547b` (răspunsă la trecerea 93). Partea de siguranță: neatinsă.

**Primele 10 (după trecerea 94), neschimbate:** 1. RO84-4 (probabil) · 2. RO77-2 · 3. coada lui RO55-2 (refuz fără pierdere) ·
4. RO93-1 (mărunt, fără reparație). Nicio constatare nouă.

## Trecerea 95 (2027-01-02 14:10–14:15) — `main` `7a1f0ec8..cb059b70` (P6-766 hârtie, P6-767)

**(A) `4d215d39` (P6-766, `[skip ci]`) și `cb059b70` (P6-767, `[skip ci]`)** — doar `docs/STATE.md` și jurnalul. Niciun cod.

**(B) P6-767 `a9c351a5` — doar CI, nimic pe drumul plăcii, al stick-ului sau al discului — sigur.** Trei fișiere:
`.github/workflows/ci.yml` (un număr + comentariul, r. 170–173: `timeout-minutes` al jobului `build-and-test` 150 → 250),
`docs/TASKS.md`, `docs/plans/P6-767.md`. Nucleul, scenariile, `durate-ci.txt` și `shard.py` neatinse (urmărit de două ori:
`git show --stat` și diff-ul întreg). Cazul văzut (scenariul de ~120 min tăiat la 147 min pe o mașină lentă) e acoperit.

**RO95-1 (mărunt, probabil) — la 250 min mesajul scenariului tot poate să nu apară.** `ci.yml` r. 173 față de `tools/test.sh`
(`BUILD_FIRST=1`: nucleul se construiește înainte) și pașii de dinainte (unelte, Rust, cache, accesul la cyber-gpu): ceasul
scenariului (`timeout=14400`, 240 min) pornește abia după ~17 min (cifra planului P6-767: partea întreagă 137 min la ~120 min
de scenariu), mai mult pe o mașină lentă. Stare de plecare: `-513-adunare-8` (`teste-1`) sau `-513-mareste` (`teste-2`, tot
singur în parte, tot 240 min) se apropie de limita lui → jobul e tăiat la 250 min, înaintea lui (240 + 17 = 257) → „cancelled”,
fără mesajul testului — exact ce voia să evite P6-767. Nimic pierdut, doar verdictul. **Reparația:** 250 → 290 (240 + 50 min
pentru pregătire, sub plafonul de 360) — `reparatii-5/T95/RO95-1.diff`, `git apply --check` pe `a9c351a5`. Proba
`reparatii-5/T95/`: azi 6 / 6 „jobul taie întâi”, reparat 0 / 6 (predicția 92 nimerită). Proba adevărată e în CI, nu în QEMU
(`CITESTE.md`). Celelalte 38 de părți au câte 13–17 scenarii scurte: suma limitelor lor trece de 250 min, dar acolo o tăiere
cere ca mai multe să-și atingă limita deodată — nu o socotesc constatare. `tests/lungi.txt` (până la 28 800 s) nu rulează în CI.

**(C) Cereri de probă noi:** niciuna după `62f547b`. Partea de siguranță: neatinsă.

**Primele 10 (după trecerea 95):** 1. RO84-4 (probabil) · 2. RO77-2 · 3. coada lui RO55-2 (refuz fără pierdere) ·
4. RO93-1 (mărunt, fără reparație) · 5. RO95-1 (mărunt, probabil, reparația gata).

## Trecerea 96 — `main` `cb059b70..c4d2db3a` (P6-768, P6-769), 2027-01-02 17:10–17:16

**(A) `caac482c` și `c4d2db3a` (`[skip ci]`)** — doar `docs/STATE.md` și jurnalul. Niciun cod.

**(B) P6-768 `8c78e28a` = RO95-1 la literă — sigur.** `ci.yml` r. 170–174: `timeout-minutes` 250 → 290 și comentariul;
`RO95-1.diff` aplicat pe `cb059b70` dă același fișier la octet (sha256 `4c28b588…`). Proba T95 pe `main` de acum: 0 / 6.
Nimic pentru placă, stick sau disc.

**(C) P6-769 `8b7f0c5a` (predarea Navigator 99) — doar `js/` și `pagina/`, nimic pe drumul plăcii, al stick-ului sau al
discului — sigur** (53 de fișiere, 0 în afara `js/`, `pagina/`, `docs/`; urmărit de două ori: `--stat` și `--name-only`).
Am citit colectorul nou (`js/src/vm.rs` `gc`, `take_groups`; `pagina/src/unused.rs` `closed_groups`): grupurile cu un
obiect atins sunt puse la loc în listă, cele neatinse rămân scoase și se eliberează în același pas (urmărit pe `mark`:
grupul se golește în `vals` când un obiect al lui e marcat, și după faza WeakMap). Lista (`X.wrappers`) e una singură,
comună tuturor lumilor (`X ??= …`, `00-baza.js` r. 21), ținută de lumea paginii, deci `group_list` nu rămâne spre un obiect
eliberat — probabil (nu e rădăcină în `mark`, dar lumea 0 nu se eliberează niciodată, `release_realm` r. 8147). Costul:
`closed_groups` parcurge documentele închise la fiecare trecere a colectorului, dar trecerile vin la ≥ 200.000 de alocări
(`GC_MIN`) — nu o socotesc constatare. `js` 86 verzi și testul nou `closed_frames_go_at_once_unless_held` trec și aici
(`reparatii-5/T96/`, predicția 93: 4 / 4).

**(D) Cereri de probă noi:** niciuna după `62f547b`. Partea de siguranță: neatinsă. **Constatări noi: niciuna.**

**Primele 10 (după trecerea 96):** 1. RO84-4 (probabil) · 2. RO77-2 · 3. coada lui RO55-2 (refuz fără pierdere) ·
4. RO93-1 (mărunt, fără reparație). (RO95-1 închis de P6-768.)
