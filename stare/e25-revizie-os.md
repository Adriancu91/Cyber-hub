# e25-revizie-os — starea (2026-12-26 08:55, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 34 gata** (nota centrului 07:06, cererea `8e6c77a` = `e8e88a3`, proba P624, paza pe două locuri; OS `main` = `8e6c77a2`).
Am citit doar cod și am rulat doar unealta `proba` pe procesor: nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/P624-8e6c77a.md`: răspunsurile (1)–(3), cu rândurile de cod. Pe scurt și în `RUNDA-5.md`, trecerea 34.
- `echipa-25/e25-revizie-os/gata/economie/PROBA-8e6c77a.txt`: lista (342 de octeți, sha256 `21bb8df0…`).

PREDARE → centru: **(1) NU atinge nimic în `/disk/antrenare/punct-513/`: nici `punct.ck`, nici `punct-proba.ck`, nici `acord-punct-nou.txt` — sigur.**
- Rândurile n-au `--punct-513`, deci `ckpt_on` e fals (`gpu_i14.rs` r. 18344–18355); tot ce atinge dosarul e sub `ckpt_on` / `ckpt_at` (r. 18428, 18545, 18798). `--rata-pe-pas` ar refuza oricum un punct (r. 18411).
- P6-624 nu adaugă niciun `fs::`; de la `b0448213`, în nucleu s-a schimbat doar `gpu_i14.rs`.

**(2) Pornirea e primită (sigur):** `--baza` aduce două locuri; fără `--nefinit-unde` → `guard_two` (r. 16180), iar GR-8 nu mai refuză (r. 16359).
- **Nou pentru placă:** doar ordinea trimiterilor (bucata 2 a pasului k, apoi bucata 1 a pasului k + 1, abia după verdict) și 4 + 4 octeți. Martorul merge pe drumul de ieri.
- **S nu poate urca peste 16.384:** fără NaN, la capăt se scrie „de 1 ori la locul 1 si de 1 ori la locul 2 … 0 pregatiri aruncate; 0 refaceri”, cu ~7.992 de părți trimise după verdict (probabil).
- **Dovada P624-1:** rândul `rata pe pas (RP-1)`, cu aceleași două sume ca **martorul de azi**. Nu se compară cu sumele R8P: rândurile n-au `--zone-comune --greutati-o-data`.
- **P624-2:** `mediana` din rândul `pasul intreg pe pasii 2..1000`, cel mult 1,05 × martorul. Predicția mea: +1 … +4 % (probabil).

**(3) Lista:** `ceas 40` · `antrenare punct-513` · martorul · rândul `--garda-scara` · `antrenare punct-513`, fără `ore-max` (1.000 ≤ 4.000). Cu `ceas 30` ar rămâne doar ~9 minute de rezervă (~20 de minute în total); o tăiere n-ar scrie nimic. Unealta `proba`: GATA.
- R34-1 (mărunt, sigur): perechea GG-1 se verifică după o schimbare a lui S doar pe locul pasului următor. Nimic cu pierdere de date.

## Ce urmează
Trecerea 35 (~1 oră): raportul probei P624, dacă rulează (comparat cu predicția); `git log 8e6c77a..main`; legări noi. Predicția înaintea primei comenzi.

## Blocaje
Niciunul.
