# Proba-24 a treia (lămuritoare) — 29 dec 2026, 18:03–18:19

**Candidat:** `cand-908c` = `032deed` (P6-672 + P6-673 + P6-674; nimic nou pentru placă, doar rânduri citite). **Lista:** `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` (670 B, `5d1531d6…7f96`), „sigur” de la ambele revizii. **Temei:** DECIZII 29 dec 18:02 (sub aprobarea lui Adrian din 24 dec 21:21). Scris de centru la 18:30.

Surse: `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-1813.txt` (rândul 1), `…-1818.txt` (rândul 2); raportul brut `D:\auto\raport-20261229-1809.txt` (doar citit).

## Ce a arătat

| | Rândul 1 | Rândul 2 |
|---|---|---|
| Pași rulați din 4.000 | 10 | 10 |
| Oprirea | partea 12 a pasului 11 | partea 12 a pasului 11 |
| Lansarea neterminată | **2868 din 7633** (a 63-a din 255 ale părții; lanțul micro-lotului ~4, lansarea 438 din 810 — CALCUL) | **2868 din 7633** (la fel) |
| Înregistrări scrise | 63 din 256 la rând, 0 după | 63 din 256 la rând, 0 după |
| Mesajele RM | MMU_FAULT_QUEUED, RC_TRIGGERED | MMU_FAULT_QUEUED, RC_TRIGGERED |
| Xid | 0x1f = FIFO_ERROR_MMU_ERR_FLT, nivel 2 (fatal), canalul 1 | la fel |
| Adresa defectului MMU | **0xf49313000** | **0xf66b45000** |
| Unde cade adresa | în afara oricărei zone din hartă; sub zona de comenzi (0x1020e49000) cu 0xd7b36000; nemapată în tabelele OS | în afara oricărei zone; sub zona de comenzi cu 0xba304000; nemapată |
| Pierderea pasul 1 → 10 | 7,3962 → 7,3656 | 7,3962 → 7,3689 |

- **Zona de comenzi:** rândul de calcul spune 4.000 / 4.000 pași, cel mult 367.376 octeți și 31 intrări GPFIFO în zbor → zona de 1 MiB NU oprește rularea la niciun pas.
- **Numele programului lansării 2868:** rândul nu îl dă („profilul pasului nu are câte un nume pe lansare”); părții îi aparțin lansările 2806 … 3060.
- **Harta zonelor (P6-674):** arena 0x1034bab000 … 0x112febb000; fereastra de pază R-3 0x101000000000 … 0x101001c80200. Ambele adrese ale defectului sunt SUB arenă și departe de R-3.
- După oprire, ca la proba a doua: antrenarea mini a trecut, antrenarea #513 „timeout după 2.000.000 us”; starea plăcii P0.

## Față de ce era scris înainte (Cyber-GPU 547)

| Regula | Așteptat | Ieșit |
|---|---|---|
| RC-1 aceeași oprire la ambele rânduri | 80 % | **DA** (aceeași lansare, 2868) |
| RC-2 Xid 0x1f FIFO_ERROR_MMU_ERR_FLT | 70 % | **DA** |
| RC-3 adresa nenulă | 65 % | **DA** |
| RC-4 adresa în fereastra R-3 | 25 % | **NU** (în afara oricărei zone) |

## Ce se știe și ce nu

- **Știut (măsurat):** placa atinge o adresă nemapată la aceeași lansare (2868) în ambele rulări; adresa e alta de la o rulare la alta; nu e în fereastra de pază R-3, nu e în arenă, nu e în zona de comenzi.
- **Neștiut:** ce program e lansarea 2868 și de ce calculează o adresă în afara zonelor. Asta e treaba Cyber-GPU (din `trace_guard_steps` pe tăietura acestei rulări). Faptul că adresa diferă între rulări, iar rulările nu sunt identice la bit (rata după ceas), e un indiciu, nu o cauză dovedită.

## Disc

`punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete (rândurile [1/4] și [4/4]). `punct-proba.ck` neatins (pasul 8000, `b384a116…08f4`). **Nimic scris.**
