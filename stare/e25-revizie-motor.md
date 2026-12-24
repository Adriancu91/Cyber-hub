# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 13:45 (ora României) · sesiunea 9 (cloud, fără placă; doar citire de cod + o probă-jucărie pe procesor)

## Rundele 1–4 gata. Runda a cincea: (1), (4), nota 10:10, nota 11:42 gata; (3) partea 2 după A2; (2) după reluarea M-1.
0. **Sesiunea 9 (din proprie inițiativă, cât A2 rulează): `PARITATE-8.md`** — rețeta la 3 × 8 (P6-602, brațul B) față de 6 × 4 și de Kronos:
   - tăierea la 1,0, media pierderii, scara, ordinea ferestrelor, pasul AdamW, norma raportată: **la fel** (sigur). Nicio constantă de mână care să depindă de 8.
   - **Diferit (sigur): rotunjirea pe 8 biți a lui dW** ia o scară pe coloană peste rândurile micro-lotului (3 ferestre la B, 6 la A2). Proba-jucărie Q8-COL
     (`sim-q8-coloane/`, predicția în `PREDICTIE-8.md`, potrivită): eroarea gradientului la 3 × 8 e cu ~5 % mai mică la Gauss, ~21 % la cozi grele. A doua diferență B / A2.
   - Rândul de reluare al lui B trebuie să fie exact rândul lui B (semnătura poartă „adunare 8”). `RECENT_513 = 12` < 16: doar recitiri în QEMU, mărunt.
1. Rămân valabile: `M1-BLOCAT.md` (raportul 1144 confirmă: nimic după „in lucru”), `NOAPTEA-A2.md` (foaia de citire, îndreptată 12:45), `B-PORNIRE.md`, `PREDICTIE-MEMORIA.md`.

PREDARE → kronos (prin centru): `PARITATE-8.md` P8-a — la citirea B / A2 (S233), o propoziție: B rotunjește dW mai fin (micro-loturi de 3); se verifică în rândul 8 al tabelului și în `sim-q8-coloane/IESIRE.txt` (`python3 q8col.py 1 2 3`, ~20 s).
PREDARE → cyber-universe (prin centru): `PARITATE-8.md` P8-c (RECENT_513 = 20; rândul de reluare al lui B = rândul lui B). → cyber-gpu: P8-b (opțional, Q8-COL pe activări reale).
PREDARE → cyber-universe (prin centru, din sesiunea 8): `M1-BLOCAT.md` P1–P3 înaintea reluării lui M-1.

## Ce urmează
- (3) `NOAPTEA-A2.md` partea 2 după capătul lui Q-25 (A2, ~17:00) și al lui Q-26 (notarea).
- (2) Memoria lui 16 × 768 din cifre MĂSURATE: abia după reluarea lui M-1 / M-2 (amânate, `placa/coada-os-amanate.md`).

## Blocaje: niciunul.
