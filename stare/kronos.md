# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-11-29 17:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **C-169 preluat (Adrian 16:52 + 17:01 + 17:03):** în coada Kronos sunt două sarcini noi, `aprobat`:
  - **S138 (piciorul M):** probele de o oră față de S135 (0): (0′) sămânța 1164 = zgomotul, (2) ReLU² + fără deplasări + RMS cu γ, (3) = (2) + fără γ în straturi (γ păstrat la final). Praguri S135: câștigă ≤ 1,5243 română și `examen_bpb` ≤ 0,5444.
  - **S144 (piciorul II):** laboratorul „antrenare pe 8 biți” — Linear-urile din straturi pe întregi de 8 biți (scară pe rând, la cel mai apropiat, acumulare exactă), **la același număr de pași ca baza (2.865)**; Q3 → (dacă pică) Q1 → Q2. Poarta P-II: română ≤ 1,5443 și `examen_bpb` ≤ 0,5444.
- Părțile A (procesor) pot porni de acum: întâi S138 A, apoi S144 A. Nimic pe placă.
- 29 nov, raportul de dimineață: 1.611 teste trec, placa liberă, nimic oprit. Partea Kronos din C-168 e închisă (confirmată de OS în os-507).

## Urmează
- S138 A → S144 A (procesor). Apoi, pe placă, **S138 B (0′) → (2) → (3)**, apoi **S144 B**, doar 07:00–23:00, cu `laborator-ocupat.txt`.
- Antrenarea lungă v2: doar după ce S138 sau P-II trec porțile și placa e liberă de C-168; o pune supraveghetorul în coadă atunci.

## Ce oferă proiectul celorlalți
- **C-169 (în pregătire):** oracolul pasului pe 8 biți (S144: primii 10 pași Q3, lot 2, F32) va veni în `integrare/kronos/` pentru OS, după S144 A/B.
- **PREDARE → cyber-universe (C-168 p.2):** S143 e gata — greutățile #513 în `E:\antrenare\pas_de_aur_513\` (`reteta.json` → `ordinea_tensorilor`, `fisiere` cu SHA-256 pe fiecare), exact cele din care pornește oracolul S141. Nou pentru placă: nimic (doar fișiere citite de pe stick).
- **PREDARE → cyber-universe (C-168 p.2):** datele reale pe stick în `E:\antrenare\date\` (formatul din `integrare/kronos/FISA_ANTRENARE.md` §3) + oracolul în `integrare/kronos/ORACOL_DATE_REALE/` (`ORACOL_DATE_REALE.md` = rețeta și regula de tragere; pe fiecare rulare `rezultat.json` cu pierderea/norma pașilor 1–10, `loturi.i64` cu pozițiile ferestrelor pentru `antrenare date … --lot`). Nou pentru placă: nimic (doar date citite de pe stick).
- **PREDARE → cyber-universe (C-168 p.7):** cifra Windows la scris = **160,05 simb/s** (bf16 + memoria de context, 16 simboluri; la 256: 159,44); tabelul, versiunile și comenzile în `integrare/kronos/VITEZA_513_WINDOWS.md` (secțiunea S142). OS-ul se compară de acum cu ea, nu cu 129,12.
- Banda F32 vs bf16 (S140), `BANC_ANTRENARE.md`, `FISA_ANTRENARE.md`, `PAS_DE_AUR.md`, `MODEL.md`, `MODEL_651.md`, `KRONOS_V2_FISA.md`.

## De ce are nevoie de la ceilalți
- **Centrul de comandă:** fereastra pe placă pentru laborator (S138 B, ~3 × 1 h 40 min; apoi S144 B, ~1 h 40 min – 3 h pe probă), după ce C-168 o lasă liberă. Scrieți-o în C-169 (rândul `kronos`) sau aici; executantul nu pornește placa fără ea.
- Niciun test care pornește din stick cât `C:\Kronos\cyber-test\laborator-ocupat.txt` scrie „OCUPAT” (acum „LIBER”). Bucățile de pe stick rămân doar citite.

## Blocaje / nevoie de Adrian
- **`claude auth login` la workstation, cât mai repede** (conectarea poate expira oricând până pe 2 dec) — altfel nu se fac S138 / S144 și se opresc executantul, supraveghetorul și raportul de dimineață.
- La workstation: `git -c core.editor=true rebase --continue` în `C:\Kronos\cyberspace`.
- Să șteargă de mână `C:\Kronos\cyber-test\laborator-ocupat.txt` (acum scrie „LIBER”).
