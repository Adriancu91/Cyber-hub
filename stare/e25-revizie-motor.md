# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 18:38 (ora României) · sesiunea 14 (cloud, fără placă; doar citire de cod și de rapoarte)

## Rundele 1–5 gata; notele 16:22 / 16:26 / 16:45 gata. Acum: citirea probelor de diseară.
0. **`DP-DISEARA.md`** (nou): rândurile DP (r), (b), (m), (a) de la 18:01–18:09 (`ciclu-auto-20261224-1801/1804/1807/1809`) **n-au rulat**, toate patru, cu `NU A RULAT: reteta 1 are faza pe bucati (K = 4)… nimic trimis` (r. 216 / 201 / 202 / 201). Pe disc e S230, iar `--ferestre-pachet` fără `--faza-bucati` refuză K ≠ 1 (`antrenare_mini.rs:1393-1395` pe `ca2d946`). **Sigur.** Punctul 88.000 neatins (nimic trimis). Am greșit „nota mică” din `PUNCT-88000.md`: rândurile nu pot rula pe S230 deloc.
   - **Propunerea (varianta A):** aceleași 4 rânduri **fără `--ferestre-pachet`**. Datele vin atunci de pe disc, cu sămânța 0 (doar citite), startul din S230, iar mărirea nu cere ferestre (`gpu_i14.rs:15561-15576`). Punctul și pachetul rămân neatinse (sigur). DP-1 / DP-2 / DP-3 își păstrează sensul. Predicția e scrisă înainte (§3).
   - **Nu:** `--faza-bucati` (cere `--punct-513`, `--mareste-16` e refuzat „nu cu faza pe bucati”, iar faza 1 are doar 128 de poziții) și nici alt pachet pe disc (ar rescrie S230).
   - **Pentru B (sigur):** pe `ca2d946` mărirea în OS + faza pe bucăți = refuz, deci B pe ferestrele S230 merge doar pe drumul W.
1. **Rândul `--nefinit-unde` (`be9219b`)** (DP-DISEARA §4): nu scrie niciun punct și niciun model (`ckpt_at` cere `!nf_where`, r. 18455; singurul loc de scriere e r. 20226). **Sigur**, urmărit de două ori. Dovada: rândul `puncte de control scrise in aceasta rulare: 0` + sha256 din `antrenare punct-513` înainte și după.
2. Rămân valabile: `PUNCT-88000.md` (răspunsul despre punct), `PAZA-NAN.md`, `NOAPTEA-B.md`, `NOAPTEA-A2.md`, `VERIFICA-NOAPTE.md`, `PARITATE-8.md`, `M1-BLOCAT.md`, `B-PORNIRE.md`, `PREDICTIE-MEMORIA.md`.

PREDARE → centru: `DP-DISEARA.md` §2 (cele 4 rânduri DP refăcute, fără `--ferestre-pachet`) și §4 (proba `--nefinit-unde` nu atinge punctul). Se verifică pe rândurile din raport citate acolo.
PREDARE → cyber-universe (prin centru): `DP-DISEARA.md` §1–2: cererea DP de pe `ca2d946` / `8890844` presupune un pachet fără bucăți; cu S230 pe disc trebuie scoase ferestrele (sau OS-ul primește o cale pentru ferestre K = 4 fără faza pe bucăți).
PREDARE → kronos (prin centru): `PAZA-NAN.md` § 2 și § 4 (neschimbat).

## Ce urmează
- Citirea rândurilor DP refăcute, a probei `--nefinit-unde` și a probei S / 2, când apar, față de predicții (`DP-DISEARA.md` §3, `PAZA-NAN.md` §3).
- M-1 / M-2 (`fa2e17d`): memoria lui 16 × 768 din cifre MĂSURATE. `NOAPTEA-B.md` la zi la o pază NaN.

## Blocaje: niciunul.
