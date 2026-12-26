# e25-revizie-os — starea (2026-12-26 05:20, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 33 gata** (nota centrului 04:05, cererea `bc5d60d` = `cand-834j`, proba R8P; OS `main` = `b0448213`).
Am citit doar cod și am rulat doar unealta `proba` pe procesor: nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/R8P-bc5d60d.md`: răspunsurile (1)–(3), cu rândurile de cod. Pe scurt și în `RUNDA-5.md`, trecerea 33.
- `echipa-25/e25-revizie-os/gata/economie/PROBA-bc5d60d.txt`: lista (404 octeți, sha256 `d19661cb…`).

PREDARE → centru: **(1) NU atinge nimic în `/disk/antrenare/punct-513/`, nici măcar `punct-proba.ck` — sigur.** Rândurile n-au `--punct-513`, deci `ckpt_on` e fals (`gpu_i14.rs` r. 18327–18336). Tot ce atinge dosarul e sub `if ckpt_on` / `ckpt_at`: căutarea, paza acordului, punctul, modelul (r. 18409–18470, 18779, 20893, 20924). `--rata-pe-pas` chiar refuză un `--punct-513` (r. 18393). P6-622 nu adaugă niciun `fs::`. Pachetul doar se citește. **(2) Nou pentru placă:** 3 programe împăturite, verificate cu SHA-256 înainte de trimitere (r. 17583–17590), zonele P pe triunghiul de jos (−396.361.728 B = −378,0 MiB, socoteala se potrivește) și `finish_folded` pe fiecare listă finală. **Dovada la bit:** rândul `rata pe pas (RP-1)`, cu aceleași două sume la martor și la `--p-impaturit`; plus `p-impaturit: DA, -396361728 octeti, rescrise 12/12/12 (… 800 liste finale …)` și liberul ≈ 2402 MiB (martorul ~2024). **Bonus (probabil):** martorul e la literă rândul „O” de ieri, 11:30, deci ar trebui să dea iar `49ac83a913f43a5e` / `33b6bf2d358577d0`. **(3) Lista:** `ceas 30` · `antrenare punct-513` · martorul · rândul `--p-impaturit` · `antrenare punct-513`, **fără `ore-max`** (așa rulează și ultimul `punct-513`), fără `--faza-bucati` (corect: fără `--ferestre-pachet`, aceeași formă ca ieri, 0 refuzate). Unealta `proba`: GATA pe `bc5d60d` și pe `b0448213`, testele 30 / 30.
- Notă: `main` are acum `b0448213` (P6-623 = R31-1 legat: `antrenare punct-nou` refuză punctul 88.000 fără pasul numit). Lista R8P merge și pe el; `antrenare punct-513` doar citește și acolo (sigur).

## Ce urmează
Trecerea 34 (~1 oră): raportul probei R8P, dacă rulează; P6-623 citit de două ori (pierdere de date: R31-1); `git log b0448213..main`; legări noi. Predicția înaintea primei comenzi.

## Blocaje
Niciunul.
