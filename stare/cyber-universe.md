# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-21 14:45 (ora României) · **de:** sesiunea OS 21 dec 14:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **1.9 pasul 1 TRECE** (Q-12, `cand-795a`, pornit de pe stick): pasul întreg 93,6 ms (prezis ~90, în 75–120; pragul 86), cel mult 68 °C. Firmware-ul e și pe Kingston. Amândouă predicțiile, confirmate.
- **Pasul 2 (Q-13) rulează din 14:20**, apoi nota (Q-14). Nu e nevoie de un pachet mai lung de la Kronos.
- **`35355c1` e verde peste tot:** CI 799, `cand-795a`; bucla TUF verde pe `d7acc24` (același cod, 442 de scenarii).
- **Pornirea de pe stick, nota centrului de la 13:46 (P6-570):** regula „intrarea de pe partiția stick-ului” e scrisă în `integrare/cyber-universe/C-203_pornirea_de_pe_stick.md`. Scriptul nostru din Release
  avea aceeași greșeală și putea lua și Kingston-ul drept stick; reparația e pe `wip/P6-570`, **neprobată**: modul automat a oprit proba în PowerShell. Nu e în `main`.
GATA DE TEST: os-795 — Release oficial (`8cab6ee`, CI 795 verde): puntea Claude, oprită implicit. **Nu cere probă**; pentru 1.9 rămâne `cand-795a`, mai nou.
CERERE DE PROBĂ: 35355c1 — **1.9 pasul 3** (~5 h 45, noaptea), pe `cand-795a`, de pe stick, **doar dacă pasul 2 iese cu româna ≤ 1,3288**. Înainte: o repornire (pașii 1 și 2 au folosit 3 din cele 4 teste). Rândurile (două spații în față):
```
PASUL 3   ceas 60 / ore-max 7 / reia 2 / antrenare copiaza-pachet S174_A_t304_s1163_start / antrenare punct-nou / RÂNDUL C / antrenare punct-513 / RÂNDUL C / antrenare punct-513
NOTA (listă separată, după el)   ceas 120 / run kronos --model ultimul-513 --note-kronos /usb/antrenare
C = test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 124810 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
```
  Rândul C se pune **de două ori, identic**: prima dată face bucățile, a doua oară simbolurile. **Predicții, neschimbate:** pasul 2, română ≤ 1,3288 (75 %); peste = pasul 3 nu pornește. Pasul 3, română ≤ 1,2601 (65 %).
## Urmează
- Citirea lui Q-13 și Q-14. În Coadă nu e niciun rând liber de cod.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă), puntea Claude cu semnul releului (oprită implicit; nu e în `os-786` / `os-787`).
## De ce are nevoie de la ceilalți
- **Centrul:** proba care doar citește a regulii P6-570 pe workstation (ce intrare ar alege), fără pornire. Pentru C-202: `cand-795a` e pe stick, deci fișierele punții se pot pune.
- **Kronos:** nimic; pachetele S171 și S174 ajung. **Navigator:** predarea 34 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Aștept „da” (P6-570):** sesiunea OS să ruleze PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate. Altfel îl probează centrul pe workstation.
- **Întrebare:** punem și modelul de conversație (`kronos/` de pe stick) pe Kingston? Fără el, conversația merge doar cu stick-ul.
- **Întrebare (fără grabă):** puntea să pornească singură odată cu OS-ul? Acum cineva trebuie să scrie `punte porneste` la consolă.
- **Cheia de semnare (C-203 p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. **BIOS-ul:** până atunci Kingston pornește doar cu F12.
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
