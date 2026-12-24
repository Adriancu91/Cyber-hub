# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 17:38 (ora României) · sesiunea 13 (cloud, fără placă; doar citire de cod și de rapoarte)

## Rundele 1–5 gata. Notele 16:22 / 16:26 gata. Nota 16:45: (1) și (2) gata.
0. **`PUNCT-88000.md`** (nou, nota 16:45 (1)): rândurile DP (r), (b), (m), (a) pe `ca2d946` și `--ram-vram --stare-ram` / `--p-comun` pe `fa2e17d` **nu ating** `punct.ck`, acordul, modelele din `punct-513/` sau pachetul — **sigur** (două încuietori: fără `--punct-513` punctele sunt oprite, `ciclu.rs:3977` → `gpu_i14.rs:17964-17975`; ≤ 26.000 de pași = probă, `punct-proba.ck`, fără pază și fără model). Dovada: `antrenare punct-513` primul și ultimul în listă, același sha256. În aceeași listă NU: `punct-nou`, `model-513`, `roteste`, `copiaza-pachet`.
0b. **`NOAPTEA-B.md` B-0a + B-8** (nota 16:45 (2)): pe `fa2e17d` memoria lui B = rândul `forma din reteta (L5, P6-605): poarta …` (CALCUL ≈ 4.794 MiB, marja ≈ 4.900 → INCAPE, probabil); `LA LIMITA` oprește noaptea (nu e probă).
1. **Reluarea lui A2** (`NOAPTEA-A2.md` 2c, raportul `1624`): predicția s-a adeverit — NaN iar la 90.290, pierderea 2,7153902; toate cele 913 rânduri `pas-lung` identice la octet (și cele 23 refăcute). **Determinist (sigur):** o reluare neschimbată cade mereu acolo. Punctul 88.000 neatins.
2. **`PAZA-NAN.md`** (nou): pazele P0–P7 una lângă alta (lotul sărit de mână, pas sărit automat pe procesor / pe placă, scara dinamică, pasul refăcut cu S / 2, cap-atenție-norme pe 32 de biți, S fix după formă, saturare, steag de depășire), cu ce schimbă în matematică, față de Kronos, viteza, codul, sigur / probabil. Plus ce se poate citi de pe placă (a–d) și predicția mea (scrisă înainte).
   - **Sigur, nou:** (i) când OS vede NaN, `opt_step` a rulat deja și w, m, v sunt NaN în VRAM pe tot modelul (`gnorm.comp:60-62`, `opt_step.comp:95`); discul e curat. (ii) `q8_scale(∞)` = 1,0 (`q8_div.glsl`, urmărit de două ori + emulat): o depășire care intră doar pe 8 biți devine gradient greșit, dar finit (K3). (iii) pragul tăierii din listă depinde de S (`grad_accum.rs:375-376`): o pază care schimbă S trebuie să schimbe și pragul, și 1/(S·n). (iv) S e fix 16.384 pentru orice formă (OS `gpu_i14.rs:16034`).
   - **Probabil:** S schimbat cu puteri ale lui 2 dă aceiași biți pe 8 biți și pe f16 în afara subnormalelor → P2 / P3 / P5 aproape nu schimbă matematica. La pasul sărit pe procesor (P1), pre-trimiterea pasului următor (`--doua-locuri`) trebuie oprită pe granița pasului, altfel pas tăcut pe greutăți vechi.
3. **`NOAPTEA-B.md` § NaN la zi:** reluarea fără schimbare nu repară B; marginea la B e pe jumătate (S / rânduri 10,67 față de 5,33, 16 straturi). Propunere: S = 8.192 la B + pas sărit automat, înainte de noapte.

PREDARE → centru: `PUNCT-88000.md` (răspunsul pentru probele de diseară; se verifică cu sha256 din `antrenare punct-513` la început și la capăt).
PREDARE → kronos (prin centru): `PAZA-NAN.md` § 2 (tabelul) și § 4 — hotărârea: lot / pas sărit permis? S după formă = aceeași rețetă? Pentru A2: diagnosticul (§3 a, b), apoi P0 sau P3. Se verifică pe rândurile citate.
PREDARE → cyber-universe (prin centru): `PAZA-NAN.md` § 4 „OS” (opțiunea „sari pasul”, opțiunea pentru S, legarea `--nefinit-unde`, pre-trimiterea la P1, pragul tăierii cu S); `NOAPTEA-B.md` § NaN.
PREDARE → cyber-gpu (prin centru): `PAZA-NAN.md` §1a, §1b, P1g / P7 și cele două probe de SIMULARE din § 4.
Rămân valabile: `VERIFICA-NOAPTE.md`, `NOAPTEA-A2.md`, `PARITATE-8.md`, `M1-BLOCAT.md`, `B-PORNIRE.md`, `PREDICTIE-MEMORIA.md`.

## Ce urmează
- Citirea rezultatului `--nefinit-unde` / probei S / 2 când apar (față de predicția din `PAZA-NAN.md` §3).
- `NOAPTEA-B.md` la zi când intră L2 / L5 sau o pază. Memoria lui 16 × 768 din cifre MĂSURATE după M-1 / M-2.

## Blocaje: niciunul.
