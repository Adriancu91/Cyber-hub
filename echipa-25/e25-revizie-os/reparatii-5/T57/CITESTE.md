# T57 — RO57-1: o copie mai puțin a punctului în heap la fiecare scriere (e25-revizie-os, trecerea 57)

**Peste ce:** `main` `76e92796` (unirea P6-662). `git apply --check` trece și pe `wip/P6-663` (`2842f3d6`). Un singur fișier: `kernel/src/shell/punct_control.rs` (+30 / −10).
**Construit:** `cargo +nightly check --release --target x86_64-unknown-none` (și cu `--features qemu-test`) trece; în `punct_control.rs` sunt aceleași 7 avertismente ca înainte (`same_bits` a primit `#[allow(dead_code)]`, ca `fs::list`: în afara testelor nu-l mai cheamă nimeni). Nerulat în QEMU (aici nu e QEMU).

## Ce schimbă
1. **Recitirea punctului scris „într-un fișier”** (orice punct sub ~4 GiB: toate punctele #513 de azi, până la 24 × 768) se face pe suma SHA-256 a fișierului `.nou`, citit câte 4 MiB (`file_sha`), comparată cu suma pe care o dă codificatorul. Așa face deja calea „pe bucăți” (peste 4 GiB). Înainte, fișierul era citit întreg în heap și decodat, deci erau vii deodată: punctul (copia VRAM → RAM), fișierul și punctul decodat = **3 copii**.
2. **Generația punctului vechi** se află din primii cel mult 96 de octeți ai fișierului (`read_index`), nu din tot fișierul (înainte: tot punctul vechi citit în heap, ~5 s la 1.446 MiB — R60-2 al reviziei motorului).

Cu amândouă, vârful heap-ului la o scriere = **2 copii** (punctul + octeții lui codificați). La 24 × 768 (2.095 MiB pe punct): ~6.285 → ~4.190 MiB, adică **−2.095 MiB** din vârful pe care revizia motorului îl socotește la ~8,1 din 8,2 GiB la rândul 2 al probei (R60-1).

## Ce NU schimbă
- Ordinea scrierii: `.nou` scris, recitit, abia apoi pus în locul vechiului (Z4-1). Un octet altfel pe disc e tot refuzat la recitire, cu „recitit” în mesaj (testul `antrenare-punct-bucati` caută cuvântul acesta), iar punctul vechi rămâne întreg.
- Formatul fișierului, sumele din raport, calea pe bucăți, `load` (reluarea citește tot ca înainte), căile punctelor. Nimic nu scrie, nu mută și nu șterge altceva.
- Ce pierde: recitirea nu mai decodează punctul. Ar prinde doar o greșeală a codificatorului care scrie octeți ce nu se mai pot citi înapoi; codificatorul e probat dus-întors în `self_test` și la fiecare reluare. Dacă sesiunea OS vrea și asta, poate păstra decodarea doar în teste.

## Proba pe procesor (SIMULARE) — `t57.rs`, ieșirea în `IESIRE.txt`
Modelul ramurii „un fișier” din `save_inner`, cu un disc ținut în afara socotelii și un alocator care numără vârful: **azi 3,00 × punctul, reparat 2,02 ×**; la amândouă, octetul stricat e refuzat, punctul vechi rămâne întreg și nu rămâne `.nou`. Testul cere cel mult 2,1 ×: **pică pe ordinea de azi, trece cu reparația.** `rustc --edition 2021 -O t57.rs -o t57 && ./t57`.

## Ce mai trebuie făcut de sesiunea OS
- QEMU: `antrenare-punct-bucati` (Z4-1: octetul stricat, generațiile, resturile), `kronos-gpu-antrenare-513-punct`, `-513-trecere-proba`, `--lungi -513-mareste-24-proba` (punctele în `punct-proba.ck`, „recitit”).
- Pe placă, la prima probă cu reparația: rândul `heap-ul … din N MiB mapati` trebuie să scadă cu aproximativ un punct față de proba fără ea.
