# Laborator TUF — raport

**Actualizat: 2026-12-04 22:10 (ora României)** · scris de sesiunea „Laborator TUF” (pe laptopul TUF)

## Acum
**Setul de siguranță al plăcii (P6-332): 9 min 36 s „la rece” și 7 min 32 s „la cald”, cu 6 QEMU în paralel; toate 13 TREC de ambele dăți → ținta ≤ 15 min e atinsă.**
Sarcina de noapte (în lucru): (1) măsurarea caldă — GATA; (2) toate scenariile CI pe TUF; (3) idei din Ubuntu.

## Măsurarea „caldă” (4 dec 2026, 22:01–22:08, același commit `0370c29`)
Aceleași 6 copii, cu tot ce s-a construit data trecută păstrat — așa ar rula un candidat obișnuit.

| scenariu | rece | cald |
|---|---|---|
| kronos-gpu-antrenare-513-q8-csw-lns | 574 s | 451 s |
| kronos-gpu-antrenare-513-q8-pp | 575 s | 451 s |
| kronos-gpu-antrenare-513-tablou | 398 s | 272 s |
| kronos-gpu-antrenare-513-atentie-ds | 255 s | 148 s |
| gpu-tur | 200 s | 104 s |
| gpu-i14d | 188 s | 90 s |
| ghpush | 108 s | 79 s |
| gpu-i9 | 97 s | 97 s |
| gpu-i6 | 30 s | 30 s |
| update | 51 s | 23 s |
| boot | 32 s | 24 s |
| stick-complet | 35 s | 10 s |
| build-stick | 62 s | 2 s |
| **Total (ceas)** | **9 min 36 s** | **7 min 32 s** |

Un candidat obișnuit (cache păstrat) ≈ **7,5 min** de teste; cu `git fetch`, `verifica-rand`, `release-files` și publicarea, estimez ~8–9 min (DEDUS). Durata o dau tot cele două scenarii `q8` (~7,5 min fiecare).

## Rezultatul măsurării (4 dec 2026, 21:49–21:58, cyber-universe `0370c29`)
Fiecare din cele 6 locuri are propria copie a codului (`~/proiecte/tuf-lucru/s1…s6`) și construiește **de la zero** (fără cache): durata include construcția. KVM pornit. Durate scoase cu `tools/durate-ci.py`.

| scenariu | CI GitHub | TUF (6 în paralel) |
|---|---|---|
| kronos-gpu-antrenare-513-q8-csw-lns (pasul implicit de azi) | 1 900 s | 574 s |
| kronos-gpu-antrenare-513-q8-pp (exemplu de „opțiune schimbată”, os-590) | 1 900 s | 575 s |
| kronos-gpu-antrenare-513-tablou | 967 s | 398 s |
| kronos-gpu-antrenare-513-atentie-ds | 824 s | 255 s |
| gpu-tur | 132 s | 200 s |
| gpu-i14d | 126 s | 188 s |
| ghpush | 100 s | 108 s |
| gpu-i9 | 101 s | 97 s |
| update | 40 s | 51 s |
| boot | 47 s | 32 s |
| stick-complet | 32 s | 35 s |
| gpu-i6 | 64 s | 30 s |
| build `--usb` + `--gpu-scrie --usb` | — | 62 s |
| **Total** | **~1 h 44 (unul după altul)** | **9 min 36 s (6 în paralel); 43 min însumat** |

Ce înseamnă:
- Durata totală o dau cele două scenarii `q8` (~9,6 min fiecare, cu construcția). Restul încape în celelalte 4 locuri în timpul lor.
- Scenariile scurte nu ies mai repede decât pe GitHub (`gpu-tur`, `gpu-i14d` chiar mai încet): la ele cântărește construcția de la zero, făcută de 6 ori în paralel. Cu cache-ul păstrat între candidați ar scădea.
- Rezervă față de 15 min: ~5 min. Pentru 2 opțiuni schimbate deodată (2 scenarii `q8` în plus) tot ar încăpea (6 locuri), dacă nu cresc scenariile.
- Nu sunt incluse: `git fetch`, `verifica-rand.py`, `release-files.sh` (secunde).

## Ce s-a făcut înainte
- **Faza 1 (P6-332 pasul 1): GATA.** Ubuntu 24.04.5, i7-11800H 16 fire, 64 GB RAM. QEMU 8.2.2, OVMF, xorriso, mtools, dosfstools, fdisk, make, python3 3.12, git, curl, jq, gh 2.45, **build-essential (gcc 13.3, lipsă din plan)**, Rust nightly 1.102.0 (2026-12-03). `adrian` în `kvm`. `env-check.sh` → complet.
- **Faza 2a — Tailscale: GATA.** Tailscale 1.106.4, TUF = `tuf`, vede `desktop-br58s2c` (deocamdată prin releul Tailscale). Tailscale SSH oprit, fără nod de ieșire / rute.
- **gh autentificat** (Adriancu91). TUF scrie DOAR în hub, în `laborator-tuf/`; cyber-universe și cyber-gpu doar citire; fără Release-uri.

## Urmează (propuneri pentru centru / sesiunea OS)
1. `tests/set-placa.txt` cu cei 12 scenarii de mai sus (+ scenariul opțiunii schimbate) și `tools/candidat.sh` — de scris de sesiunea OS. Scriptul meu de măsurare (6 locuri, cele mai lungi primele) poate fi baza.
2. `build-essential` de adăugat în P6-332 pasul 1.
3. Opțional: o a doua măsurare „caldă” (cu cache-ul păstrat), ca să știm durata unui candidat obișnuit.

## Aștept de la Adrian
Nimic acum.
