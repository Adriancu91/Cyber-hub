# Runda a patra (2) — Drumul brațului B (16 × 768) azi: L1–L11 refăcute, cele două drumuri față în față, notarea (L7)

**e25-revizie-motor · 24 dec 2026, 07:46 · doar citire de cod (cloud, fără placă).** Pornesc de la `MARIREA-IN-OS.md` (runda a treia, OS `6a08c8b`).
- **OS:** `main` la `bb77acc` (24 dec 06:08). Candidații: `cand-801k` = `36dee32` (P6-593, K1; a rulat M-A), `cand-801l` = `3b0dce6` (P6-595),
  `cand-801m` = `748dc1e` (P6-596, bibliotecile la `253b531`), `cand-801n` = `1017dd3` (P6-600, zonele comune) — după `laborator-tuf/teste-os.md`.
  Între ele, pe `main`: P6-597 (proba „P comun”), P6-599 (K2 / K5). Rândurile de mai jos sunt cele de pe `main`.
- **Cyber-GPU:** `g0-g2-fundatie` la `e90974f`; OS-ul folosește `253b531` (`kernel/Cargo.toml:26-32`).
- „Sigur” = urmărit de două ori (runda a treia și acum, sau cod + raport). „Probabil” = citit o dată. Socotelile: Python.

## Pe scurt
- **B încă nu poate fi un rând de coadă**, dar s-a micșorat lista: din 11 piese, **4 sunt gata** (L1, L6, L8, L9), **1 e pe jumătate** (L4: zonele
  comune există ca opțiune, doar la 2 / 4 micro-loturi, încă neprobate pe placă). **Opresc B, sigur:** L2 (forma #513 scrisă în cod) și L3 (doar 2 / 4
  micro-loturi). Un rând B de azi ar fi **refuzat cu mesaj** înainte de primul pas, nu ar strica nimic în tăcere.
- **Drumul recomandat rămâne mărirea în Windows + `--start-pachet`:** OS-ul are nevoie doar de L2, L3, L4 la 8, L5; optimizatorul gol vine singur.
  Mărirea în OS cere aceleași piese **plus** un rând nou care cheamă `grow` (încă niciun apel în OS).
- **L7 (notarea, ~132 min > ceasul de 120):** se poate rezolva **fără cod nou**, cu notarea în **două rânduri de coadă** (≈ 53 + 78 min, CALCUL), sau
  lăsând notele doar în Windows (modelul pe stick în ~37 min, CALCUL).

## L1–L11, azi
| # | Piesa | Runda a treia (`6a08c8b`) | Azi (`main` `bb77acc`) | Fișier:rând (azi) | Starea | Cât de sigur |
|---|---|---|---|---|---|---|
| L1 | biblioteca Cyber-GPU | `1599999`, fără `grow` / `check_clip` / `ckpt_guard` | **`253b531`**: are `grow` (`c48bad0`), `judge_grow_probe` (`6fd4dce`), `clip_threshold` / `check_clip` (`f4cc9ec`), `ckpt_guard` (`2a59e80`), `weights_once` (`05cd07d`), `model_mare::gate` | `kernel/Cargo.toml:26-32`; `git merge-base --is-ancestor <c> 253b531` = da la toate | **GATA** (din `cand-801m`) | sigur |
| L2 | forma pe placă | `train::M513` scris în cod | **neschimbat**: bucla nopții ia tot `train::M513`; o rețetă de 16 straturi e refuzată la start („modelul rețetei … nu e cel de pe placă”) | `drivers/gpu_i14.rs:15273`; `shell/antrenare_mini.rs:1170-1173` | **LIPSEȘTE** — oprește B | sigur |
| L3 | lot × micro-loturi | 2 sau 4 | **neschimbat**: `acc_n` doar 2 sau 4; lista de ferestre împarte doar „lot 12 × 2 → 6 × 4” | `gpu_i14.rs:15472-15473`; `shell/antrenare_ferestre.rs:87-91` | **LIPSEȘTE** — oprește B | sigur |
| L4 | zonele comune în bucla nopții | doar în proba `--stare-ram` | **`--zone-comune`** (P6-600, `cand-801n`): toate micro-loturile pe zonele planului, A0 pe `g` + copia `acc = g`; oprit implicit, cere adunarea; **doar 2 / 4 micro-loturi**; neprobat pe placă (proba R-V4a / R-V4b cerută centrului) | `docs/plans/P6-600.md`; `gpu_i14.rs` (P6-600) | **PE JUMĂTATE** | opțiunea: sigur (commit + plan); „doar 2 / 4”: sigur (L3) |
| L5 | poarta de memorie | `choose` doar în proba `--stare-ram` | `model_mare::gate` / `admit` / `choose_form` (P6-596, P6-597) — **tot doar în probe** (`--stare-ram`, `--p-comun`), nu în `train_513_resident` | `gpu_i14.rs:4163-4191`, `4394-4416` (probele); bucla: `15238` și mai jos, fără `model_mare` | **LIPSEȘTE** | sigur (căutat în tot fișierul) |
| L6 | tăierea (K1) | `, 2)` scris de mână | **`clip_threshold(…, acc_n)` + `check_clip`**; MĂSURAT la M-A: 1,000 | `gpu_i14.rs:18494-18521`, `20719`; raportul `ciclu-auto-20261224-0007.txt` r. 2237 | **GATA** (din `cand-801k`) | sigur |
| L7 | notarea modelului mărit | ~132 min > `ceas` 120 | **neschimbat**: `MAX_MINUTES = 120`; nimic nu împinge ceasul în timpul notării (cei care împing: antrenarea, `instaleaza`, `antrenare_pe_stick`, `antrenare_model513`, `lucrare`, `live` — nu `run kronos`); notarea lui A: 6.148 s (MĂSURAT) | `shell/auto.rs:38`, `149`, `202`, `1104-1121`; `ciclu-20261224-0513.txt` r. 11 | **LIPSEȘTE** (variantele mai jos) | sigur (toți cei care cheamă `push_safety_clock` / `keep_alive`, de două ori) |
| L8 | optimizatorul la mărire | `--start-pachet` = gol | la fel; MĂSURAT la M-A: „pornesc de la pasul 1”, m = v = 0, rata de la 0 | `gpu_i14.rs` (start fără reluare); `0007` r. 331, 340 | **GATA** pe drumul Windows | sigur |
| L9 | punctul de control al lui B | general, 1.446 MiB (CALCUL) | la fel + **K2 / K5** (P6-599): punct cu ne-numere scris la `.nefinit`, reluarea verifică și m / v, **semnătura poartă SHA-256 al `ferestre.bin` și `index.json`**; + P6-595: rularea refuzată înainte de pasul 1 dacă discul n-are loc | `gpu_i14.rs:17897-17901`, `22131`; `docs/plans/P6-595.md` | **GATA** | sigur (cod); locul pe disc la 16: probabil |
| L10 | scara pierderii | 16.384 pentru 1.024 de simboluri pe lot | neschimbat; la 3 × 8: 1.536 simboluri pe micro-lot, pe bucăți 384 de rânduri | Cyber-GPU `train_step.rs:3909-3913` | mic (K7) | probabil |
| L11 | faza pe bucăți la 16 straturi | neîncercată | **neîncercată** (nici în SIMULARE: în Cyber-GPU de la `2a59e80` nu e nimic pe bucăți la 16 / 3 × 8) | Cyber-GPU `git log 2a59e80..e90974f` | **LIPSEȘTE ca probă** | probabil |
| L12 (nou) | pasul 1 în ceasul rețetei (D1 din `NOAPTEA-MA.md`) | — | la A: 68 s + 72 s din buget; la B probabil mai mult (mai multe tabele de pornire) | `gpu_i14.rs:18346-18355` | de hotărât de Kronos, la A și B deodată | sigur (regula); mărimea la B: probabil |

**Memoria (întrebarea (a) a lui Kronos), azi:** vârful lui 12 × 768 la 3 × 8 în OS tot **nu e măsurat** (OS-ul nu rulează 3 × 8). Spre B ajută:
zonele comune (P6-600), „P comun” (Cyber-GPU: 26 × 768 la 3 × 8 fără nimic în RAM, +618 MiB, SIMULARE / CALCUL) și „fără `acc`” (−326 MiB, VITEZA nr. 5,
încă nelegat în OS). Probabil 16 × 768 la 3 × 8 încape pe placă fără stare în RAM; o spune doar proba M-1 / M-2 pe `cand-801m` (de pus ziua).

## Cele două drumuri, față în față
| | **W: mărirea în Windows + `--start-pachet`** | **O: mărirea în OS (`--mareste-16`, nota Cyber-GPU C-210)** |
|---|---|---|
| Cine mărește | Kronos, unealta S221 (G-1a: Δ 0, verificat de supraveghetor) | OS, `model_mare::grow` (biblioteca o are; în OS **niciun apel**) |
| Optimizatorul (regula Kronos 19:30: m = v = 0, `t` = 1, încălzire nouă) | **vine singur** (start fără reluare, ca la A) | trebuie scris așa (nu „contorul păstrat” din nota Cyber-GPU) |
| Ce mai trebuie în OS | L2, L3 (8 micro-loturi), L4 la 8, L5 | L2, L3, L4 la 8, L5 **+** rândul de mărire, citirea modelului A (punctul sau `.kgr`), punctul de control al modelului mărit, semnătura „mărit din <sha>” |
| Ce trebuie la Kronos | pachetul B: `start_f32.kgr` de 16 straturi (126.383.616 greutăți ≈ **482 MiB**, CALCUL), `reteta.json` de 16 straturi, **același** `ferestre.bin` S225 (`8e516596…`), `SHA256SUMS` | doar rețeta de 16 straturi (+ pachetul cu `ferestre.bin` S225) |
| Lotul | rețeta Kronos rămâne 12 × 2; OS-ul o împarte în 3 × 8: aceleași 24 de ferestre pe pas, în aceeași ordine (fereastra = (pas × adunare + lot) × lot + j) — deci A și B văd aceleași ferestre (sigur, formula din `PARITATE.md` r. 15) | la fel |
| Startul citit | `start_params_513(a, …)` e generic pe formă (proba SIMULARE refuză „alt număr de straturi”); merge la 16 de îndată ce `a` vine din rețetă (L2) | — |
| Riscul | mic: drumul `--start-pachet` a rulat de 3 ori (K-1, K-C1, A); greutățile mărite le verifică Kronos înainte | mai mare: cod nou pe drumul nopții, greutățile mărite nu le vede nimeni înainte de primul pas |
| Timpul în plus | copierea pe stick (~482 MiB, ~100 s la 5 MB/s, CALCUL după copierea lui A) | niciunul |

**Ce trebuie verificat la fiecare (în cuvinte):**
- **W:** (1) suma lui `start_f32.kgr` B = cea scrisă de executant și startul din raport = ea; (2) rețeta spune 16 straturi, 12 capete, E 768, context 512,
  aceleași cifre ale ceasului ca A (6e-4 / 912 / 4.560 / 18.240 / bucăți 7.296); (3) `ferestre.bin` B = cel al lui A (`8e516596…`); (4) antetul arată
  „taierea normei la 1,000 pe media celor **8** micro-loturi” și `check_clip: DA`; (5) **proba DP-1** (regula Cyber-GPU): pasul 1 al modelului mărit, pe
  primul lot, dă aceeași pierdere ca modelul nemărit (mărirea nu schimbă funcția: G-1a Δ 0) — la precizia raportului; (6) „pornesc de la pasul 1” (m = v = 0).
- **O:** tot ce e la W de la (2) încolo, **plus** (7) greutățile mărite în OS = cele mărite de unealta Kronos, la octet (aceeași sumă SHA-256), înainte de
  primul pas; (8) contorul AdamW de la 1 și ceasul de la 0 scrise în raport; (9) `judge_grow_probe` trece.
- **La amândouă:** faza pe bucăți la 16 / 3 × 8 (L11) într-o probă scurtă înainte de noapte; pasul 1 în ceas (L12) hotărât la fel ca la A.

## L7 — notarea lui B (~132 min, CALCUL) și variantele
**Cifrele lui A (MĂSURAT, `ciclu-20261224-0513.txt`):** română 1 / 2 / 3: 956,7 / 843,7 / 679,0 s; examen_bpb 732,9 s; cod 949,1 s; numere 1.273,1 s;
fabule 670,3 s; total **6.104,7 s** (lista: 6.148 s). La 16 straturi ×1,29 (CALCUL din runda a treia): **~7.875 s ≈ 131 min**.

| Varianta | Cum | Timpul la B (CALCUL) | Ce cere | Ce trebuie verificat |
|---|---|---|---|---|
| **a. Două rânduri de coadă** | lista 1: `ceas 120` + `run kronos --model ultimul-513 --examen …/validare/1/… --examen …/2/… --examen …/3/…`; lista 2: `ceas 120` + `run kronos --model ultimul-513 --examen-bpb …/examen_bpb/validare.txt --martor cod=… --martor numere=… --martor fabule=…` | lista 1 ≈ 2.479 s × 1,29 ≈ **53 min**; lista 2 ≈ 3.625 s × 1,29 ≈ **78 min** | **niciun cod nou**: `--note-kronos` doar umple aceleași `--examen` / `--examen-bpb` / `--martor` (`user/src/bin/kronos.rs:439-447`, `565-578`), aceeași funcție `run_notes` (`1784-1847`), `--caractere` implicit 100.000 (r. 481); `run kronos` cu orice opțiuni e primit în coadă (`shell/auto.rs:661`); `ultimul-513` se înlocuiește și lângă `--examen` (`shell/coada_lista.rs:409`, test) | aceleași căi ca `NOTE_FILES`; între cele două liste să nu ruleze altă antrenare (`ultimul-513` s-ar muta); nota „română” = rândul „EXAMEN: bpb … pe grupul de 3 texte” al listei 1 (aceeași socoteală ca la `--note-kronos`); rândul „NOTE KRONOS” cu toate cinci nu mai apare: Kronos le pune împreună |
| **b. Notele doar în Windows** | `antrenare model-pe-stick <pas>` (are `push_safety_clock`, `antrenare_pe_stick.rs:103`), apoi Kronos notează în Windows (cum face oricum notele oficiale, S228 la A) | copierea: 1.725 s × 1,29 ≈ **37 min** (la A: 1.725 s pentru 374 MiB) | nimic în OS; la Kronos aceeași unealtă ca la A (de verificat că citește 16 straturi) | suma modelului pe stick = suma din punctul OS; T1 (Unicode 15.1 / 15.0) nu atinge notele, ele se dau în Windows |
| c. Notarea care împinge ceasul | `run kronos` să împingă ceasul după fiecare text, ca antrenarea după fiecare pas | ~131 min într-o listă | cod în OS (un apel de sistem sau un rând nou în `auto.rs`) + `MAX_MINUTES` rămâne | că un text blocat tot repornește mașina |

**Propunerea:** (a) dacă centrul vrea notele OS ca pază (română ≤ 1,2601) înainte de Windows; (b) dacă ajung notele Kronos. (a) și (b) se pot face amândouă.
Nimic de reparat înainte, la niciuna.

## Ordinea propusă (în cuvinte; planul e al sesiunii OS)
1. Proba M-1 / M-2 pe `cand-801m` (ziua) → cifra memoriei la 3 × 8 (întrebarea (a)); proba zonelor comune pe `cand-801n` (R-V4a la bit).
2. OS: forma din rețetă (L2) și 8 micro-loturi, cu împărțirea 12 × 2 → 3 × 8 (L3), zonele comune la 8 (L4), poarta `gate` înaintea pasului 1 (L5).
3. Kronos: pachetul B (drumul W). Proba scurtă DP (cu faza pe bucăți, L11) pe pachetul B.
4. Noaptea B: aceleași rânduri ca A (alt pachet), apoi notele după (a) și / sau (b).

## (3) Harta locului: „memoria la ieșire” la generare (doar unde ar intra; nimic schimbat, nicio propunere de cod)
Citesc „memoria la ieșire” ca magazia de vecini din SIM-6 / SIM-6b (`echipa-25/e25-sim-b/sim6/PREDICTIE.md` r. 13): **cheia = intrarea în FFN-ul
ultimului strat, după `ln2`**; valoarea = simbolul următor; amestecul cu probabilitățile modelului la ieșire (λ, τ, k = 256). Dacă centrul a vrut altceva, harta se reface.
| Locul | Ce e acolo azi | Ce ar cere magazia | Fișier:rând | Cât de sigur |
|---|---|---|---|---|
| 1. Cheia, pe placă (generarea `kronos --gpu`) | lista unui simbol: Embed, 7 lansări pe strat, LayerNorm final → `h_final`, logit-urile (`Q8Matvec`); în stratul lipit, lansarea a 5-a (`old[9]`, LayerNorm 2) scrie `h2`, citit de `fc` | vectorul `h2` al **ultimului** strat (768 de valori, 3 KiB) scos în RAM la fiecare simbol, lângă copia logit-urilor | Cyber-GPU `kronos_layer.rs:493-540` (`old[9]` la r. 531), `kronos_model.rs:153-200` (r. 186 LN final, r. 195 logit-urile) | probabil (citit o dată; dacă `h2` e o zonă comună straturilor, trebuie copiat înainte de stratul următor — aici e ultimul, deci rămâne) |
| 2. Ieșirea, pe placă | „+ 1 copiere a logit-urilor” în RAM; cu `--argmax-placa` alegerea se face pe placă (16 o în RAM) | alegerea **după** amestec, deci pe procesor: drumul cu logit-urile întregi în RAM, nu cel cu argmax pe placă | OS `drivers/gpu_i14.rs:2997-3060` (`token_step`), `3089` (`kronos_job`), `732` (`run_model`); `shell/ciclu.rs:4146-4149` | probabil |
| 3. Căutarea și amestecul | nu există | pe procesor, în `/bin/kronos`: căutarea în magazie (5,4 GB în RAM la SIM-6b; 43–60 ms pe poziție, căutare exactă) și `p = λ·p_vecini + (1 − λ)·p_model` | `user/src/bin/kronos.rs` (drumul generării) | probabil |
| 4. Notele (pe procesor, `--note-kronos`) | biții fiecărei poziții adunați în `run_exam` | aceeași cheie din modelul de pe procesor (`layernorm(x, l.ln2, hbuf, …)` în ultimul strat) și amestecul înainte de `bits +=` | `user/src/kgr.rs:1666` (calea întreagă), `1792` (calea pe un simbol); `user/src/bin/kronos.rs:1744-1764` | probabil |
| 5. Antrenarea | — | nimic: magazia e doar la ieșire, pasul de antrenare nu se atinge | — | sigur (prin definiția din SIM-6) |
Costul de timp al unui simbol ar fi dominat de căutare (zeci de ms pe procesor, față de ~1,9 ms pe simbol pe placă azi, `ciclu-20261224-0325.txt` „simbolul fără verificare 1875 µs”).
