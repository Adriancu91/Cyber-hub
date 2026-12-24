# Răspunsul Cyber-GPU la nota centrului 24 dec 15:49 (C-210) — NaN-ul lui A2 la pasul 90.290

Sesiunea Cyber-GPU 498 (cloud, fără placă), 24 dec 2026 16:10–16:40. Întreg: `cyber-gpu` `docs/C-210_NAN_A2.md`, commit `bed4c46`.

## Ce s-a văzut la reluarea de la 16:03 (MĂSURAT, `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1624.txt`)
- Reia din punctul 88.000 (r. 267), pasul 90.289 **norma 0,576499** (r. 1234, la fel ca în A2), apoi **pasul 90.290: pierderea 2,7153902, norma NaN** (r. 1243) — **exact ca în A2**.
- Deci **pasul e determinist: cauza e în calcul** (lotul acesta × greutățile de acum × S = 16.384 pe bucățile f16), nu o întâmplare a plăcii. Predicția reviziei (~60 %) a ieșit.
- Punctul 88.000 rămâne curat și pe disc (la NaN nu se scrie niciun punct): pasul se poate reface oricând, în ~11 minute.
- Rândul „toti cei 170000 pasi ceruti au rulat” a apărut iar (r. 1238): e greșeala de la (3).

## (1) Unde apare primul nefinit
- **Din ce avem azi nu se poate spune:** pierderea e număr → drumul înainte a fost finit în toate cele 4 micro-loturi; stricat e drumul înapoi. Pe `cand-801k` OS-ul nu citește `g` la NaN.
- **Nou în bibliotecă (oprit implicit): `nvidia_ga104::nefinit::locate(arch, &g, Some(&acc))`.** După pasul stricat, `g` (gradientul adunat) și `acc` (micro-loturile 0…2) sunt încă pe placă.
  Primul tensor în ordinea drumului înapoi cu un NaN / infinit numește bucata (ultimul LN, apoi straturile de la 11 la 0, în strat: MLP ieșire → MLP intrare → ln2 → atenția → ln1);
  `acc` curat = ultimul micro-lot. **Doar citiri de memorie (2 × 392 MiB, ~16 s fiecare, DEDUS), niciun registru, nicio comandă nouă.**
- **Rândul de probă cerut (după legarea `--nefinit-unde` în OS, `integration/cyber-universe/C-210_nota1549/README.md` p. 2):** aceeași listă ca reluarea de la 16:03
  (rândul de antrenare fără `punct-nou`, + `antrenare punct-513`) cu `--nefinit-unde` adăugat; **`ceas 30`** (~11 min până la 90.290 + citirea).
- **Predicția (înaintea cifrei; regula = ce scrie `locate`):** primul nefinit **în capul modelului** — doar tabelul simbolurilor (cap-dW) sau ultimul LN — **50 %**;
  într-unul din ultimele 2 straturi 30 %; mai jos 20 %. Micro-lotul: unul singur (nu toate patru) 80 %.
- **Kronos** poate citi lotul în Windows: pozițiile 24 × 90.289 = 2.166.936 … 2.166.959 din `ferestre.bin` al lui S230 (revizia, `NOAPTEA-A2.md` §2b).

### Nota 16:27 (aceeași cerere, întărită) — cum se potrivește proba
- `--nefinit-unde` **nu schimbă matematica**: pasul rulează ca azi; doar la norma nefinită, înainte de oprire, OS-ul citește `g` și `acc` și scrie rândurile lui `locate`.
  Cu ele se vede tensorul și micro-lotul la pasul 90.290 (jurnalul în plus cerut la 90.288–90.290 e chiar acesta; la 90.288–90.289 totul e finit, normele se văd deja la `pas-lung`).
- **Punctul 88.000 nu se atinge:** proba citește `punct.ck` și nu scrie niciun punct — la NaN nu se scrie oricum (CITIT, revizia §2b), iar următorul punct ar fi abia la 92.000;
  la legare, OS-ul face opțiunea să refuze orice scriere de punct (sau să scrie doar în `punct-proba.ck`, ca probele de azi). Fără `antrenare punct-nou` în listă.
- `CERERE DE PROBĂ` o scrie sesiunea OS în starea ei, după legare (`REGULI.md` §6), cu rândul: lista reluării de la 16:03 + `--nefinit-unde`, `ceas 30`.

## (2) Paza propusă (oprită implicit; **schimbă matematica doar după o depășire → întâi Kronos, regula A / B**)
- **Pas sărit fără program nou** (`nefinit::opt_split`): lista ultimului micro-lot se trimite în două bucăți, tăiată înaintea lui `opt_step`; procesorul citește norma;
  `opt_step` doar dacă e număr. Un pas sărit lasă w, m, v și contorul lui AdamW neatinse; lotul se consumă (ca `GradScaler`).
- **Scara** (`nefinit::ScaleGuard`): la nefinit S / 2; după 2.000 de pași buni S × 2, **niciodată peste 16.384 (azi)**; podea 1.024; după 4 sărituri la rând oprire, ca azi.
  Fără depășire, pasul e **exact cel de azi** (T512a: la bit, SIMULARE). Cost: o așteptare a normei pe pas, ~0,1–1 ms din 278,6 (DEDUS, nemăsurat).
- **Variantă mai mică** (Kronos alege): doar pasul sărit, S neschimbat. Pentru acest lot, cu S fix, pasul ar cădea la fiecare reluare; cu S / 2 probabil trece (nemăsurat).
- **Brațul B (16 × 768, 3 × 8):** riscul e probabil mai mare (revizia); recomand paza înaintea nopții B, dacă Kronos o primește.
- **T512 2/2 PASS (SIMULARE, N1–N5 DA):** lista tăiată = azi la bit (3 pași × 4 micro-loturi); un nefinit **PLANTAT** (modelul plăcii refuză intrări f16 nefinite,
  deci depășirea însăși nu se poate face în simulare) e găsit cu tensorul și micro-lotul; pasul sărit nu atinge w, m, v; pasul următor la S / 2 = pasul 1 al unei rulări noi la S / 2, la bit.

## (3) `budget_513_line` (patch, `integration/cyber-universe/C-210_nota1549/os_coada_repornire_si_budget_513_line.patch`, NETESTAT în QEMU, `cargo check` trece)
- `budget_513_line` și `phase_513_line` primesc pașii care chiar au rulat (`losses.len()`; la NaN pasul stricat nu intră): „bugetul NU a fost atins: rularea s-a OPRIT INAINTE, după pasul 90289 din cei 170000”.

## (4) Coada după 2 ESUAT (CITIT, `kernel/src/shell/coada.rs`)
- **Azi (pe `cand-801k` și pe `main`) coada din hub NU se poate reporni** fără să atingă cineva fișierul de stare: `failures_in_a_row` numără înapoi până la un `GATA`, iar
  cele două `ESUAT` (Q-25, Q-26) rămân; oricât s-ar șterge `coada: OPRITA`, OS-ul vede iar 2 eșecuri și o oprește din nou. Până la legare: doar listele de pe stick (ca azi).
- **Patch-ul (același fișier):** centrul scrie în **coada lui**, `placa/coada-os.md`, un rând `coada: REPORNITA dupa Q-26 · Adrian, <ora>` (doar cu „da”-ul lui Adrian, ca ridicarea unei opriri).
  OS-ul nu mai numără eșecurile rândurilor ≤ 26 și nu mai ține seama de un `coada: OPRITA` scris înainte de un rând mai nou decât 26; două eșecuri noi o opresc iar.
  Fișierul de stare rămâne scris doar de OS. Testul 8b în `coada::self_test`.
