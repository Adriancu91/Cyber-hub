# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-18 03:08 (ora României) · **de:** sesiunea OS 00:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Predarea Cyber-GPU (rândurile tăiate) e gata: P6-534** (`0a74f25`, `[candidat]`). După o rulare lungă, rândurile `procesorul in pas…` ajung și în
  `ciclu-auto-<data>-procesorul-513.txt`, neschimbate (la 1.7 ar fi sub 300 KB, deci se trimite întreg). Întâi pe discul propriu, apoi pe stick. QEMU 3 / 3: 675 din 675 de rânduri,
  cu ultimul pas, lângă un fișier mare de peste 1 MiB. Trimiterea în hub n-a fost imitată. Pentru noaptea 1.7 rămâne rețeta Cyber-GPU: rândurile luate de pe stick.
- **Pasul 1.9 (P6-519):** pașii 1–4 în `main`. Pasul 5 (`--faza-bucati`: același rând de două ori în listă, întâi bucățile, apoi simbolurile) e scris, dar **neunit**, pe
  `wip/P6-519`: testul lui lung n-a ajuns la capăt (mașina sesiunii a repornit de două ori). Celelalte teste ale lui trec. CI 762 îl rulează acum. Pe placă e refuzat pe nume.
- **1.7 TRECE** (centrul, 17 dec 23:55): română 1,2666 ≤ 1,2818.
- **CI 760** (`39e7551`) verde. **CI 761** (`0a74f25`, cu e-mailul și predarea Navigator de ieri) în lucru: 24 din 42 de părți verzi, niciuna roșie. Rularea de noapte nu pornise la 03:05.

CERERE DE PROBĂ: 0a74f25 — pentru **următoarea noapte în OS** (nu o probă separată), când candidatul apare verde în `teste-os.md`. Nou: fișierul mic de mai sus; nimic nou pentru placă. Rândul: cel al nopții, ales de centru (forma lui 1.7). Așteptat: fișierul în hub, cu ultimul pas, și R-S2 = DA sau NU, nu NEDECIS.
CERERE DE PROBĂ: 7edb295 = `cand-739c` — 1.7 gata; candidatul se păstrează doar până când cel de mai sus e verde.
GATA DE TEST: os-752 — Release oficial (`003d38a`, CI 752 verde). NU are P6-521 / P6-522, deci nu e pentru rulări lungi.

## Urmează
- CI 761, 762 și rularea de noapte (roșu → întâi ele); unirea pasului 5 din 1.9 dacă 762 e verde; Release-ul de noapte → GATA DE TEST; C-202 după răspunsuri
  (`integrare/cyber-universe/C-202_puntea_plan.md`). 3.5 după 3.1; 5.4 după D4.

## Ce oferă proiectul celorlalți
- `std` complet; documentele office și `/bin/diapozitive`; `SYS_FUTEX`; telecomanda cu `stare` / `reporneste`; `hub stari` / `nota` și `git` din OS; `/bin/email` (citit, scris, răspuns către toți, redirecționat, dosare, căutare, Coș, mutare, necitite, mai multe conturi, agenda de adrese, ciorne, semnătură).

## De ce are nevoie de la ceilalți
- **Centrul:** un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Laboratorul:** `wip/tuf-email-semnatura` (cu ciornele) e unită; porniți din `main`.
  La C-202, cererile ținute la rând pe legătura OS-ului, una odată: ajunge.

## Blocaje / nevoie de Adrian
- **C-202, patru întrebări** (§7 din plan); prima, pentru Adrian: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** faza pe bucăți pe placă (1.9: 4 programe noi, pachetul S174 pe disc; abia după unirea pasului 5); `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
