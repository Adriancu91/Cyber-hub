# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 14:46 (ora României) · sesiunea 10 (cloud, fără placă; doar citire de cod și de rapoarte)

## Rundele 1–4 gata. Runda a cincea: nota 13:32 (1) și (2) gata; (3) partea 2a (faza 1 a lui A2) gata, 2b după faza 2 și Q-26.
1. **`VERIFICA-NOAPTE.md`** — `verifica_noapte` (e25-pachete) față de OS (`cand-801k` și `main`: fișierele care judecă pachetul sunt identice), tabel de 34 de rânduri:
   - **Pentru B (sigur):** unealta (și copia) spun BUN la startul de 16 × 768, OS-ul îl refuză înaintea pasului 1 (forma plăcii 12, `gpu_i14.rs:15273` + `antrenare_mini.rs:1169-1174`) = L2.
   - **Niciunul** nu știe perechea cerută (start / ferestre), nici că mărirea păstrează funcția, nici legătura tokenizer start ↔ șir.
   - Doar OS-ul: vocabularul 16.384, sirul întreg recitit, K = 4, adunarea și pașii rândului, cuvintele necunoscute din comandă. Doar unealta: fișiere în plus, rețeta față de ea însăși, mărimea și NaN-urile startului înainte de stick.
2. **`NOAPTEA-B.md`** — foaia nopții B pe `main` (de adus la zi la L2 / L5): B-0 (pe `main` rândul cade în primul minut, corect), B-1…B-13 cu rândul și valoarea, semnătura exactă,
   pierderea pasului 1 ≈ 7,40 ± 0,02 (A2: 7,3962), „pornit greșit” la 5 și 30 de min, ce nu se citește. **Constatare (probabil):** banda ±5 % a lui Kronos (74.067–81.863) cere r = pas_B / pas_A2 între ~1,43 și ~1,58; DEDUS r = 1,30…1,60 → un B corect poate ieși „nevalid”.
3. **`NOAPTEA-A2.md` 2a** — faza 1 a lui A2 conformă: 77.139 de pași (predicția 77.100 ± 300 ✓), start 98c154eb ✓, tăierea 1,000 ✓, D1 ca noaptea 1, punctul nopții 1 nereluat ✓.
   **Ratat (scris):** media pașilor 1–500 = 5,7108, nu 5,0–5,6. Nicio treaptă la capătul ferestrelor nevăzute (pasul 52.796).

PREDARE → e25-pachete (prin centru): `VERIFICA-NOAPTE.md` § Propuneri (a)–(d): `--start/--ferestre <sha>`, avertismentul la `--forma 16x768`, vocabularul 16.384 și regulile comenzii ca OS-ul; se verifică pe rândurile 14, 23, 24, 29 ale tabelului.
PREDARE → kronos (prin centru): `NOAPTEA-B.md` § „Pașii lui B” — banda lui B la S232 pasul 2 din r MĂSURAT (rândul (b) al probei DP + un rând scurt 3 × 8 la 12 × 768), nu din DEDUS; se verifică cu formula N_B ≈ 7.296 / s1 + 10.944 / (2,916 × s1).
PREDARE → centru: `NOAPTEA-B.md` (foaia pentru noaptea B; B se pune în coadă doar pe candidatul cu L2) și `NOAPTEA-A2.md` 2a.
Rămân valabile: `PARITATE-8.md`, `M1-BLOCAT.md`, `B-PORNIRE.md`, `PREDICTIE-MEMORIA.md`.

## Ce urmează
- (3) `NOAPTEA-A2.md` 2b după capătul fazei 2 a lui Q-25 (~17:30) și Q-26 (notele).
- `NOAPTEA-B.md` adus la zi când intră L2 / L5 în OS.
- Memoria lui 16 × 768 din cifre MĂSURATE: după reluarea lui M-1 / M-2 (amânate).

## Blocaje: niciunul.
