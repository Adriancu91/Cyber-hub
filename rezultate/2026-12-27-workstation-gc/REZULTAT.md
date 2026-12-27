# Proba GC — urcarea pazei la 250 de pași buni (`--garda-creste 250`) — TRECE

Scris de centru, 27 dec 12:55. Pe placă: 27 dec 11:44–12:44 (3.632 s), `cand-857g` (`a9819f2`, P6-637), biblioteca Cyber-GPU `367721c`.
Lista (e25-revizie-os, `PROBA-a9819f2.txt`, 304 B, sha256 `4325c7b4…299c`): `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul nopții A2 cu `--garda-scara --garda-creste 250 --nefinit-unde --din-deoparte 88000` · `antrenare punct-513`.
Temei: Adrian 26 dec 20:52; pornirea în DECIZII.md 27 dec 11:39. Predicția și regula, scrise înainte: `integrare/cyber-gpu/C-210/predictie_C-210_garda_creste_proba.md` (trece doar cu GC-1, GC-2, GC-3 DA).
Rapoartele: `rezultate/os-automat/2026-12-27/ciclu-auto-20261227-1244*.txt`; raportul listei `D:\auto\raport-20261227-1144.txt` (citit de centru).

## Ce s-a văzut (MĂSURAT)
- **Lista:** 2 rulate, 0 refuzate; oprită de `ore-max 1` după pasul 97.119 (rândul 3 nu a mai rulat — R40-3, anunțat de revizii).
- **Pornirea:** `din copia pusa deoparte (--din-deoparte 88000) … deoparte/punct-513-pas88000.ck (sha256 e01eb2b4…de9a), doar citit`; `faza pe SIMBOLURI`; `PRIMIT DOAR pentru --nefinit-unde`; `REIAU … dupa pasul 88000` (pierderea 2,319762); `garda_creste: punct lipsa, rand 250: DA`; rândul pazei `S acum 16384 … (creste la 250)`.
- **GC-1 — DA.** `compara_pas_lung` față de proba pazei `cand-834i` (26 dec 03:54), pașii 88.001–90.539: **25 / 25 rânduri identice** (88.100 … 90.500). La 90.290: 16.384 NaN → 8.192 NaN → 4.096 NaN → 2.048 bun (aceleași trei încercări; refaceri 339 / 317 / 322 ms).
- **GC-2 — DA.** S trece la 4.096 după pasul 90.539, la 8.192 după 90.789, la 16.384 după 91.039 — exact 250 de pași buni pe treaptă. Cuvântul 1/(S·n) scris și citit înapoi de 7 ori. **Sub plafon: 750 de pași** (cu G = 2.000 erau 6.000).
- **GC-3 — DA.** 97.119 / 97.119 pași, toate pierderile și normele numere; `puncte de control scrise in aceasta rulare: 0`; `OPRITA DE URGENTA … (--nefinit-unde: niciun punct de control scris)`.
- **GC-4 (informativ) — DA.** Nicio depășire nouă până la 97.119: `pasi sariti 3 (la rand acum 0); 6080 pasi buni de la ultima schimbare`. Pe pașii 91.040–96.289, unde G = 2.000 stătea sub plafon, s-a mers la 16.384 fără nicio refacere.
- **GC-5 (informativ) — DA.** De la 90.600 rândurile nu mai sunt la bit cu `cand-834i` (66 / 66 diferite, cum era prezis: alt S); cea mai mare abatere a pierderii pe un rând 0,0125 (prezis ±0,02).
- **Viteza** (forma probei, un loc de lot): 340,9 ms pe pas (proba pazei: ~338). Pierderea medie pe ferestre de 500: ultima 2,3729.
- **Discul:** primul `antrenare punct-513`: `punct.ck` pasul 117.064, `oprita: buget`, sha256 `20a67755…1c8c` (același ca după noaptea 2); cheile pazei: scara 16.384, garda_buni 20.775, garda_refaceri 3, garda_creste lipsă. Al doilea nu a rulat (R40-3): suma de la capăt se citește la lista următoare. După codul citit de ambele revizii, rularea nu scrie nimic în `/disk/antrenare/`.

## Verdict (regula scrisă înainte)
**TRECE: GC-1, GC-2, GC-3 DA** (+ GC-4, GC-5 DA). Urcarea pazei la 250 nu schimbă nimic până la o depășire (la bit cu rândul fără opțiune), iar după o depășire aduce treapta plină înapoi în 750 de pași în loc de 6.000.

## Ce înseamnă
- La regula lui Kronos (S248: M ≤ N / 10), noaptea 2 ar fi avut M = 750 în loc de 6.000 (N / 10 = 2.906) → „valabilă, cu mențiune” în loc de „informativă”. Pentru linia nouă: G = 250 poate fi fixat în pre-înregistrare (același pe toate brațele), cum a cerut Kronos.
- Ce NU spune proba (Cyber-GPU, scris înainte): costul la calitate al pașilor la S mic; dacă G = 250 aduce mai multe depășiri pe o noapte întreagă.

## Starea plăcii după
Windows; stick `cand-857g`; `D:\auto\teste.txt` consumat; `laborator-ocupat` e al executantului Kronos (S251, doar procesor).
