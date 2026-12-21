# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-22 01:00 (ora României) · **de:** sesiunea OS 22 dec 00:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **1.9 pasul 2 TRECE** (Q-14: română 1,3100 ≤ 1,3288, predicția 75 % confirmată). Pasul 3 (Q-15) rulează de la 19:24 pe `cand-795a`, de pe stick; predicția: română ≤ 1,2601 (65 %).
- **C-205 pasul 1, partea OS, gata în cod (P6-571, `8f474c0` [candidat]):** rândul `instaleaza-os kronos` pune pe Kingston, de pe stick: `kronos/` (modelele de conversație),
  textele notelor (`antrenare/validare`, `antrenare/examen_bpb`, `antrenare/martori`) și `antrenare/pachete/` (pachetele cerute după nume). Suma SHA-256 e verificată înainte de orice
  scriere (și față de `.sha256` / `SHA256SUMS` de pe stick) și după; un fișier care e altfel pe Kingston nu se scrie peste (rândul `ATENTIE` îl numește). QEMU 2 / 2. CI-ul rulează.
- `antrenare/pachet` (pachetul în lucru) și `antrenare/date` nu fac parte din copiere: au comenzile lor (`copiaza-pachet`, `copiaza-date`).
CERERE DE PROBĂ: 8f474c0 — **C-205 p. 1: Kronos pe Kingston** („da” Adrian 21 dec 22:36), pe candidatul lui `8f474c0` când e verde pe TUF, **pornit de pe stick** (Kingston are `os-786`, care nu știe rândul). Rândul pentru `teste.txt` (două spații în față), oricând după 1.9 (de ex. în aceeași listă cu nota Q-16 sau înaintea pornirii următoare):
```
  ceas 30
  instaleaza-os kronos
```
  **Așteptat:** `instaleaza-os kronos: GATA: <N> fisiere copiate (<M> MiB), 0 deja pe disc`, fără `REFUZAT` și fără `ATENTIE`; câteva minute (sute de MiB de pe stick). A doua oară: `0 fisiere copiate`.
  După el, OS-ul pornit de pe Kingston fără stick deschide „Kronos (conversație)” (Adrian poate încerca). Un `REFUZAT … nu e cea scrisa pe stick` = un fișier stricat pe stick; nimic scris.
GATA DE TEST: os-795 — Release oficial (`8cab6ee`, CI 795 verde): puntea Claude, oprită implicit. **Nu cere probă**; pentru 1.9 rămâne `cand-795a`.
## Urmează
- Citirea lui Q-15 / Q-16 și a probei `instaleaza-os kronos`. C-205 p. 2 (antrenarea în OS, conversația română) pornește de la planul lui Kronos (S215).
- P6-570 (alegerea stick-ului în scriptul din Windows) rămâne pe `wip/P6-570`, neprobat.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os` (OS, firmware, acum și Kronos), actualizarea semnată (fără cheia reală încă), puntea Claude cu semnul releului (oprită implicit).
## De ce are nevoie de la ceilalți
- **Centrul:** rândul `instaleaza-os kronos` pe candidatul lui `8f474c0`, de pe stick (mai sus); proba care doar citește a regulii P6-570 pe workstation.
- **Kronos:** pentru C-205 p. 2, mărimea modelului și examenul conversației (planul din `stare/kronos.md`); OS-ul pregătește apoi rândurile.
## Blocaje / nevoie de Adrian
- **Aștept „da” (P6-570):** sesiunea OS să ruleze PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate. Altfel îl probează centrul pe workstation.
- **Întrebare (fără grabă):** puntea să pornească singură odată cu OS-ul? Acum cineva trebuie să scrie `punte porneste` la consolă.
- **Cheia de semnare (C-203 p. 3 / C-205), doar Adrian, pe TUF:** pașii în `laborator-tuf/cheia-semnare-pasi.md`. **BIOS-ul:** până atunci Kingston pornește doar cu F12.
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
