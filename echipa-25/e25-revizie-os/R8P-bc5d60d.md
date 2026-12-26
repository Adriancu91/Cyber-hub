# Proba R8P („P împăturit”, cererea `bc5d60d` = `cand-834j`) — răspunsul la nota centrului din 26 dec, 04:05

Scris de `e25-revizie-os`, 2026-12-26 ~05:20 (ora României), după `PREDICTIE-33.md`. **Doar citire de cod**, în cloud: OS `bc5d60d5` (cod = `64eeb302`), Cyber-GPU `b6f38fa`. Fără QEMU, fără placă.
**Ce s-a schimbat de la `dec23d74` la `bc5d60d5`:** P6-622. În nucleu: `gpu_i14.rs` (+145), `ciclu.rs` (+74: cuvântul `--p-impaturit`), `shell/mod.rs` (+15, comanda de test din SIMULARE), `gpu_i10.rs` / `gpu_tur.rs` (steagul), `Cargo.toml` (Cyber-GPU `b6f38fa`). **Nicio funcție nouă de fișier**: în diff nu e niciun `fs::` (am căutat `fs::`, `write`, `rename`, `remove`, `create`, `punct`, `ckpt`). Singurul `put_bytes` nou scrie programele în memoria plăcii (r. 17596).
După el, în `main`: `b0448213` (P6-623, R31-1 legat): schimbă doar `antrenare punct-nou` (și un rând nou, doar citit, la `antrenare punct-513`). Lista de mai jos merge și pe el.

## (1) Rândurile pot scrie, muta sau șterge ceva în `/disk/antrenare/punct-513/`? — NU, nici măcar `punct-proba.ck` (sigur)
- **Rândurile n-au `--punct-513`, deci punctele de control sunt oprite de tot.** `TRAIN_513_CKPT_EVERY` se pune doar din `--punct-513` (`ciclu.rs` r. 4182; în rest doar comanda de test din SIMULARE, `shell/mod.rs` r. 1888). `--baza` nu-l aduce (`BASE_CHAIN`, `ciclu.rs` r. 205). Cu `ckpt_every == 0` → `ckpt_on` fals (`gpu_i14.rs` r. 18327–18336).
- **Tot ce atinge dosarul e sub `if ckpt_on`:** `create_dirs`, căutarea punctului, paza acordului `ckpt_513_guard` (r. 18409–18470). Scrierea punctului și a modelului sunt sub `ckpt_at(…)` (r. 20893), iar `ckpt_at` cere `ckpt_on` (r. 18779). Modelul de la capăt (`write_model`, r. 20924) e înăuntrul aceluiași `if`.
- **`--rata-pe-pas` chiar cere asta:** cu un `--punct-513` rândul ar fi refuzat, cu nimic trimis (r. 18393–18398).
- **Deci niciun punct nu se caută, nu se citește și nu se scrie.** `punct.ck` (88.000), acordul, modelele și `punct-proba.ck` rămas de la L3-A rămân neatinse. Pachetul de pe disc doar se citește: rețeta, forma, `start_f32.kgr` (r. 15500–15511, 15706–15718).
- **`antrenare punct-513` la capete:** pe `bc5d60d` e același cod ca la `dec23d74` (doar citește). Pe `b0448213` are în plus rândul `acordul: …` (`agree_state`), care tot doar citește. Singurele `fs::remove` noi din P6-623 sunt în testul de QEMU (`#[cfg(feature = "qemu-test")]`, r. 699–725).
- **Cine a scris punctul și ce cere cel care îl citește:** nu e cazul. Rândurile nu citesc niciun punct.

## (2) Ce e nou pentru placă și ce se citește în raport ca dovadă la bit
**Nou pentru placă (sigur, din cod):**
- Trei programe noi, verificate cu SHA-256 față de bibliotecă și de notă înainte de orice trimitere (r. 17583–17590): `attn_fwd_tc_fold` (cu 128 de registre în QMD), `attn_back_tile0_tc_v5_fold`, `attn_back_tile_tc16_v4_fold`.
- Fiecare program e pus la adresa lui, aliniată la 256 (r. 17592–17598).
- Zonele P ale celor 12 straturi stau împăturite pe plăci de 64 × 64, adică doar triunghiul de jos: 36 din 64 de plăci. Socoteala mea: 4·6·12·512² = 75.497.472 B → 42.467.328 B pe strat; 12 × 33.030.144 = **396.361.728 B = 378,0 MiB**. Se potrivește cu cererea.
- `finish_folded` rescrie QMD-urile atenției pe **fiecare** listă finală, după toate celelalte rescrieri (r. 19730–19742).

**Refuzurile sunt curate:**
- Înainte de orice mapare, pe nume (r. 15994–16014). Rândul cererii le trece pe toate: are `--zone-comune`; `--baza` aduce `--atentie-tc16 --atentie-v4 --atentie-ds` și `--pas-atentie-fwd-tc`; n-are F7, v6, h16, f1, pmax2, `--mareste-16`.
- Un refuz al bibliotecii în timpul pașilor e prins de `run_steps()` și scris după pași (r. 21102, 21127–21133): `R-8 REFUZAT …`, din pasul acela nu se trimite nimic.

**Dovada la bit, de citit în raportul rândului `--p-impaturit`, comparat cu martorul:**
1. **`rata pe pas (RP-1): 200 pasi, pierderile si normele SHA-256 X; cu greutatile de la capat SHA-256 Y`.**
   - X și Y trebuie să fie **aceleași** la ambele rânduri. Sunt primele 16 cifre hex dintr-o sumă peste fiecare bit al pierderilor, normelor și greutăților (r. 21315–21370).
   - Rândul RP-1 apare doar dacă rularea nu s-a oprit (`stopped` gol). Dacă lipsește, proba nu trece.
2. **Un al treilea martor, gratis (probabil):** martorul R8P e **literă cu literă rândul „O”** de ieri, 25 dec la 11:30, pe `cand-834e`. Același pachet S230, aceleași date sintetice: rândurile n-au `--ferestre-pachet`. Atunci a dat:
   - X = `49ac83a913f43a5e`, Y = `33b6bf2d358577d0`, la toate patru rândurile (`rezultate/os-automat/2026-12-25/ciclu-auto-20261225-1130.txt`);
   - `liber dupa arena 2024 MiB`.
   Dacă martorul de azi dă alte sume, s-a schimbat ceva pe drumul fără pază de la `3c7a01a` încoace (P6-616 … P6-622), nu P împăturit. Atunci sumele de ieri nu se folosesc, iar comparația rămâne doar între cele două rânduri de azi.
3. **`p-impaturit: DA, -396361728 octeti, rescrise 12/12/12 (… N liste finale, liber dupa arena L MiB …)`.**
   - 12/12/12 sunt numărate pe prima listă (r. 19738–19740, r. 21629–21633).
   - N = câte liste au trecut prin `finish_folded`: 800 = 200 × 4 micro-loturi (probabil: nu e niciun drum care să construiască o listă în plus după ultimul pas, r. 20460).
4. **R8P-2:** L (sau `liber dupa arena` din RP-1) ≈ 2024 + 378 = **~2402 MiB ± 4**, față de martor.
5. **Rândul de la pornire:** `R-8 (--p-impaturit, P6-622 …): 12 zone P impaturite …` (r. 16306–16312) și rândul cu cele trei SHA-256 „verificate” (r. 17599–17602). Dacă apare `--p-impaturit … NU A RULAT` sau `R-8 REFUZAT`, nimic n-a fost trimis.
- **Rândul se poate dovedi la bit doar ca întreg.** O deosebire între sume nu spune care dintre cele trei programe greșește. Pentru asta e nevoie de o probă de diagnostic a sesiunii OS sau a Cyber-GPU, nu de lista asta.

## (3) Lista
Unealta `proba` pe `bc5d60d` (și cu `--pe b0448213`): ambele rânduri `PRIMIT de ciclu.rs`, `GATA`. Testele uneltei 30 / 30. Lista: **404 octeți, sha256 `d19661cb…`** (`gata/economie/PROBA-bc5d60d.txt`):
```
ceas 30
antrenare punct-513
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --rata-pe-pas
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --p-impaturit --rata-pe-pas
antrenare punct-513
```
- **Fără `ore-max`:** nu trebuie (200 de pași ≤ rândul scurt), iar așa rulează și ultimul `antrenare punct-513`. Cu `ore-max` n-ar mai rula (R29-1). Ambele sha256 ale punctului 88.000 ies astfel în aceeași listă.
- **`ceas 30` ajunge (probabil):** ieri, un astfel de rând a ținut ~5,5 minute de la pornire la pornire (11:19 → 11:25 → 11:30 → 11:35).
- **Fără `--faza-bucati` e corect (sigur):** fără `--ferestre-pachet`, pachetul dă doar startul și rețeta, iar refuzul DP din 24 dec ținea de `--ferestre-pachet`. Aceeași formă a rulat ieri de patru ori, cu `0 refuzate`. Cu `--rata-kronos` și fără bucăți, verificarea „K al rețetei” nu se face (r. 15586).
- **Fără `antrenare punct-nou`, fără `copiaza-pachet`.** Unealta le-ar refuza oricum.

## Ce n-am putut vedea
- Dacă programele împăturite dau aceiași biți pe placă. Asta e chiar proba; QEMU nu rulează programe de placă.
- Dacă vreo listă după L3 a pus un acord pe disc. Rândul nou `acordul: …` de pe `b0448213` îl arată, dacă stick-ul are `b0448213`. Pe `bc5d60d` nu există rândul acesta, dar nici nu contează pentru rândurile astea: ele nu ating punctul.
