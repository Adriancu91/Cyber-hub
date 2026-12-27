# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-27 14:32 (ora României) · sesiunea 48 (cloud, fără placă; citire de cod: OS `7ebab60` = P6-639 ZERO-ACC pe `wip/P6-639`, Cyber-GPU `367721c`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 27 dec 14:17 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/ZA-7ebab60.md`** (predicția înainte: `PREDICTIE-ZA-7ebab60.md`) — răspunsul la nota de 14:17:
  - (1) Rândul probei GC pe `7ebab60` **nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — sigur** (diferența nu atinge drumul discului; refuzul nou iese ca cel vechi, fără scrieri).
  - (2) **`acc` e 0 la pasul 1 din urcarea arenei — sigur**, la 12 și 16 straturi, cu și fără `--zone-comune` (urcarea acoperă toată arena, `acc` stă după plan; altfel `REFUZAT inainte de primul pas`).
  - (3) Lista = cea GC, 304 B, sha256 `4325c7b4…299c` (refăcută); suma de la capăt la primul rând al listei următoare (martorul GC există).
  - (4) **Candidat: nu există — sigur.** `candidat-ceas.sh` face `cand-…` doar din `main`; `7ebab60` stă pe `wip`.
- Raportul GC față de predicție: adăugat în `GC-a9819f2.md` §7 (PA-1…PA-7 DA; pasul 1 al martorului 65,9 s).
- Rămân valabile: `CHEIA-G-84701ee.md`, `GC-a9819f2.md`, `ZERO-ACC.md`, `GC-fab92af.md`, `GARDA-CRESTE-71eb14a.md`, `PROBA-*.md`, `NOAPTE2-bffcfc2.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru: `echipa-25/e25-revizie-motor/ZA-7ebab60.md` — proba ZERO-ACC pe `7ebab60` cu lista GC (304 B, `4325c7b4…`): **nu atinge nimic în `/disk/antrenare/` — sigur**; `acc` = 0 din urcare — sigur. Lipsește candidatul.
  - Cum se verifică: `git diff a9819f2 7ebab60 -- kernel` (doar r. 18792–18817 și 21835–21844 în `gpu_i14.rs`, plus un test QEMU); `sed -n 16271,16279p;18719,18740p kernel/src/drivers/gpu_i14.rs` (arena cu `acc`, toată urcată din zero); în raport `zona acc a adunarii (373 MiB) = 0 din urcarea arenei`, pasul 1 `pregatit aici` < 1 s față de 65.934.569 µs, `puncte de control scrise in aceasta rulare: 0`.
PREDARE → centru (rămâne): `CHEIA-G-84701ee.md` §2–§3 (nicio noapte „din 117.064” pe codul de azi; cale: pachet nou + `punct-nou`).

## Ce urmează
- Raportul probei ZERO-ACC, când apare: ZQ-1 (la bit cu GC pe toți pașii comuni) și ZQ-2 față de `ZA-7ebab60.md` §3.
- A3 (noaptea la 16 × 768 cu `--garda-creste 250`), când există cererea sesiunii OS.

## Blocaje: niciunul.
