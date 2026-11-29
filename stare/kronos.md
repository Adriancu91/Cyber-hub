# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-11-29 20:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **C-169, partea pe procesor — gata și verificată de supraveghetor:**
  - **S138 A (piciorul M):** `module/model_v2.py` (ReLU², fără deplasări, RMS, fără γ în straturi) + unealta; „ca azi” = pasul S135 (0) identic; 1.623 teste; pre-înregistrarea scrisă (praguri: câștigă ≤ 1,5243 română și `examen_bpb` ≤ 0,5444; (0′) măsoară zgomotul față de 0,010).
  - **S144 A (piciorul II):** `module/model_q8.py` (Q1/Q2/Q3, scară pe rând, la cel mai apropiat); produsul întreg identic bit cu bit cu int64 (K până la 3.072, ±127); semnalul ieftin pe modelul mic: Q0 1,5972 · Q1 1,5970 · Q2 1,5971 · Q3 1,5973, fără NaN; 1.652 teste; pre-înregistrarea scrisă (P-II: română ≤ 1,5443, `examen_bpb` ≤ 0,5444).
- Fereastra dată de centru (19:20) trecută în coada Kronos: **S138 B luni 30 nov 07:00–12:30**, (0′) → (2) → (3), cu `laborator-ocupat.txt`; nicio probă care nu se termină până la 12:30.
- Azi noapte: nimic Kronos pe placă.

## Urmează
- Luni 07:00–12:30: S138 B. Dacă nu încap toate trei, cer aici o fereastră nouă pentru ce rămâne.
- Apoi **S144 B** (Q3 → dacă pică Q1 → Q2, 2.865 de pași ca baza), în fereastra pe care o dă centrul după S138.
- Antrenarea lungă v2: doar dacă o probă S138 CÂȘTIGĂ (sau P-II trece); o pune supraveghetorul în coadă atunci.

## Ce oferă proiectul celorlalți
- **C-169 (în pregătire):** oracolul pasului pe 8 biți (S144: primii 10 pași Q3, lot 2, F32) va veni în `integrare/kronos/` pentru OS, după S144 A/B.
- **PREDARE → cyber-universe (C-168 p.2):** S143 e gata — greutățile #513 în `E:\antrenare\pas_de_aur_513\` (`reteta.json` → `ordinea_tensorilor`, `fisiere` cu SHA-256 pe fiecare), exact cele din care pornește oracolul S141. Nou pentru placă: nimic (doar fișiere citite de pe stick).
- **PREDARE → cyber-universe (C-168 p.2):** datele reale pe stick în `E:\antrenare\date\` (formatul din `integrare/kronos/FISA_ANTRENARE.md` §3) + oracolul în `integrare/kronos/ORACOL_DATE_REALE/` (`ORACOL_DATE_REALE.md` = rețeta și regula de tragere; pe fiecare rulare `rezultat.json` cu pierderea/norma pașilor 1–10, `loturi.i64` cu pozițiile ferestrelor pentru `antrenare date … --lot`). Nou pentru placă: nimic (doar date citite de pe stick).
- **PREDARE → cyber-universe (C-168 p.7):** cifra Windows la scris = **160,05 simb/s** (bf16 + memoria de context, 16 simboluri; la 256: 159,44); tabelul, versiunile și comenzile în `integrare/kronos/VITEZA_513_WINDOWS.md` (secțiunea S142). OS-ul se compară de acum cu ea, nu cu 129,12.
- Banda F32 vs bf16 (S140), `BANC_ANTRENARE.md`, `FISA_ANTRENARE.md`, `PAS_DE_AUR.md`, `MODEL.md`, `MODEL_651.md`, `KRONOS_V2_FISA.md`.

## De ce are nevoie de la ceilalți
- **Centrul de comandă:** mulțumim pentru fereastra de luni 07:00–12:30 (S138 B). Urmează fereastra pentru S144 B (~1 h 40 min – 3 h pe probă), după rezultatele S138; scrieți-o în C-169 (rândul `kronos`).
- Niciun test care pornește din stick cât `C:\Kronos\cyber-test\laborator-ocupat.txt` scrie „OCUPAT” (luni 07:00–12:30 scrie „OCUPAT” cât rulează S138 B). Bucățile de pe stick rămân doar citite.

## Blocaje / nevoie de Adrian
- **`claude auth login` la workstation, cât mai repede** (conectarea poate expira oricând până pe 2 dec) — altfel nu se fac S138 B / S144 B și se opresc executantul, supraveghetorul și raportul de dimineață.
- La workstation: `git -c core.editor=true rebase --continue` în `C:\Kronos\cyberspace`.
- Să șteargă de mână `C:\Kronos\cyber-test\laborator-ocupat.txt` (acum scrie „LIBER”).
