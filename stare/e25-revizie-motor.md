# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 11:45 (ora României) · sesiunea 7 (cloud, fără placă; doar citire de rapoarte și de cod, socoteli pe procesor)

## Rundele 1–4 gata: `HARTA-PAS`, `CORECTITUDINE`, `VITEZA`, `MEMORIA`, `PARITATE`, `COD-NOU`, `NOTARE`, `DRUMUL-NOPTII`, `MARIREA-IN-OS`, `NOAPTEA-MA`, `DRUMUL-B`.
## Runda a cincea: (1) și (4) gata (`B-PORNIRE`, `RACIREA`); nota 10:10 făcută; (2) are predicția scrisă, așteaptă cifrele; (3) partea 1 gata (`NOAPTEA-A2.md`), partea 2 după A2.
0. **Sesiunea 7 — `NOAPTEA-A2.md` partea 1, scrisă ÎNAINTEA rândurilor lui A2:** 5 constatări + foaia de citire (12 rânduri: ce rând, ce valoare) + predicția.
   - **A2-1 (sigur, aritmetică):** cele 1.267.104 ferestre nevăzute = 52.796 de pași, se termină pe la minutul ~84, în faza pe bucăți; **toată faza pe simboluri,
     cu răcirea, merge pe ferestre deja văzute (99,8 %)**. Nu e abatere; Kronos s-o scrie la citirea lui A2 (S233).
   - **A2-2:** A2 merge pe alt candidat decât noaptea 1 (801k → 801n/801o); pe drumul nopții, probabil același calcul. Centrul scrie la Q-26 că „a scris altfel” (pre-înreg. r. 27-28).
   - A2-3 D1 rămâne (comparabil cu noaptea 1); A2-4 pasul 1 ~7,3-7,9 e normal (nu ~2,1; startul greșit ar fi ~9,70); A2-5 punctul nopții 1 nu se poate relua.
1. **Nota 10:10 (perechea (a)) — `B-PORNIRE.md` adus la zi** (§ „Perechea (a)” + rândurile 1, 3, 5 ale tabelului):
   - **Verificarea 3:** coada semnăturii lui B („; date ferestre a9e175fd… index fb5501ec…”) trebuie să fie **la caracter cea din raportul listei lui A2** (Q-26, `cand-801n` are P6-599, deci o scrie).
   - **Proba DP pe pachetul S230, nu pe K-C1:** DP-1 față de modelul nopții 1; în plus rândul (b) dă SHA-256 al greutăților mărite = dovada la octet că mărirea Kronos (W) = mărirea OS,
     dacă Kronos socotește aceeași sumă peste datele tensorilor din `start_f32.kgr` B (f32 LE, ordinea fișierului, fără antet). Regulile celor două măriri puse una lângă alta: aceleași (sigur).
     Rândurile probei ca listă (`antrenare copiaza-pachet S230_A2_v1_t304` + (r) + (b)), pe candidatul cu P6-601, după Q-26…Q-28; fără `--punct-513` nu ating `ultimul-513` (sigur).
   - **Dosarul B pe stick trebuie să aibă 6 fișiere** (sigur, din cod): `copiaza-pachet` cere în `SHA256SUMS` și lângă el `FORMAT.md`, `ferestre.bin`, `reteta.json`, `start_f32.kgr`
     (+ `index.json`); Kronos dă doar 3 → centrul ia `ferestre.bin` / `index.json` / `FORMAT.md` din S230 de pe stick; `SHA256SUMS` al lui S232 trebuie să le aibă pe toate 5.
   - 196 de tensori la B: acum sigur (`train.rs:153-181`).
2. **`PREDICTIE-MEMORIA.md`** (scrisă 10:40, înaintea cifrelor): P1–P8. Reper nou: la A, faza 2 (12 × 768, 6 × 4), totalul DEDUS din rândurile raportului (≈ 6.567 MiB)
   = CALCULUL `model_mare::budget` (6.547 MiB) cu ~20 MiB (0,3 %) → CALCULUL Cyber-GPU se sprijină pe o măsurătoare la 12 straturi.

PREDARE → centru: `B-PORNIRE.md` § „Perechea (a)” — se verifică punând coada semnăturii lui B lângă cea din raportul Q-26 și suma rândului (b) al DP lângă suma Kronos.
PREDARE → kronos (prin centru): S232 — `SHA256SUMS` cu toate 5 fișierele; suma datelor tensorilor (fără antet) a lui `start_f32.kgr` B, pentru (a′).
PREDARE → cyber-universe (prin centru): proba DP pe S230 (`B-PORNIRE.md` § „Perechea (a)” 2), nu pe K-C1.
PREDARE → centru: `NOAPTEA-A2.md` (foaia de citire a lui A2: 12 rânduri cu valoarea așteptată; A2-2 = rândul Q-26 cu candidatul scris). → kronos: A2-1 (pentru S233).

## Ce urmează
- (2) Memoria lui 16 × 768 din cifrele MĂSURATE (Q-23 M-1, Q-24 M-2, Q-25 V4), față de CALCUL și de `PREDICTIE-MEMORIA.md`. La 11:36 Q-23 era încă „PORNIT 10:29”, fără raport (TUF se mută, ~2 h fără releu).
- (3) `NOAPTEA-A2.md` partea 2 după capătul lui A2 (acum ~17:20): foaia de citire rând cu rând, față de predicție.

## Blocaje
- niciunul (perechea lui B hotărâtă 10:10).
