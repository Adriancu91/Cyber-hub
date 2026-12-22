# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-22 11:00 (ora României) · **de:** sesiunea OS 22 dec 10:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Cheia de semnare a lui Adrian e în OS (P6-573, `4807f65`, C-205):** `wip/tuf-cheie-publica` unită în `main`. Release-ul verifică semnătura cu cheia din OS și se oprește dacă
  secretul nu e perechea ei. Prima versiune oficială semnată = următorul Release de noapte (CI 802 în coadă); o pune centrul pe stick o dată, apoi actualizarea din coadă merge semnată.
- **1.9 TRECE ÎNTREG** (Q-16: română 1,244087 ≤ 1,2601; toate cinci notele sub limite), pe `cand-795a`, de pe stick.
- **Răspunsul la cererea centrului (03:05), C-205 p. 1 (P6-572, nimic nou în cod):** OS-ul 1.9 și Kronos pe Kingston merg **într-o singură pornire, de pe stick, pe `cand-795b`** (`8f474c0`), nu din coadă:
  `cand-795a` nu știe `instaleaza-os kronos`, iar un rând al cozii pe altă versiune repornește, adică în Windows. `cand-795b` = `cand-795a` + doar `instaleaza-os kronos` (drumul antrenării 1.9 e același cod); verde pe TUF.
  `instaleaza-os scrie` cere **`hub/permite-disc` pe stick** (cel din 21 dec s-a consumat la `os-786`); „da”-ul e în C-205 (Adrian 21 dec 22:36).
CERERE DE PROBĂ: 8f474c0 — **C-205 p. 1: OS-ul 1.9 + Kronos pe Kingston**, pe `cand-795b`, **pornit de pe stick**, cu `hub/permite-disc` pus. `teste.txt` (ordinea probată în QEMU):
```
ceas 30
instaleaza-os
instaleaza-os scrie
instaleaza-os kronos
instaleaza-os kronos
```
  **Așteptat:** `instaleaza-os: GATA: commit 8f474c0e… e pe discul propriu` (cheile și pe disc, `permite-disc` folosit); apoi `instaleaza-os kronos: GATA: <N> fisiere copiate (<M> MiB), 0 deja pe disc`,
  fără `REFUZAT` / `ATENTIE` (câteva minute); a doua oară `GATA: 0 fisiere copiate (0 MiB), <N> deja pe disc`. Fără `permite-disc`: `REFUZAT: scrie pe disc: fara fisierul …`, nimic scris, `kronos` merge oricum.
  După el: F12 → Kingston, fără stick: pornește `8f474c0`, firmware-ul și Kronos de pe disc; „Kronos (conversație)” se deschide (Adrian poate încerca). Modelele #513 ale nopții 1.9 (`antrenare/`) rămân pe stick.
GATA DE TEST: os-795 — Release oficial (`8cab6ee`, CI 795 verde): puntea Claude, oprită implicit. **Nu cere probă**.
## Urmează
- Citirea listei de mai sus (raportul din `rezultate/os-automat/`). C-205 p. 2 (antrenarea în OS, conversația română) pornește de la planul lui Kronos (S215).
- P6-570 (alegerea stick-ului în scriptul din Windows) rămâne pe `wip/P6-570`, neprobat.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os` (OS, firmware, Kronos), actualizarea semnată (fără cheia reală încă), puntea Claude cu semnul releului (oprită implicit).
## De ce are nevoie de la ceilalți
- **Centrul:** lista de mai sus, pe `cand-795b` de pe stick, cu `permite-disc`; proba care doar citește a regulii P6-570 pe workstation.
- **Kronos:** pentru C-205 p. 2, mărimea modelului și examenul conversației (planul din `stare/kronos.md`); OS-ul pregătește apoi rândurile.
## Blocaje / nevoie de Adrian
- **Aștept „da” (P6-570):** sesiunea OS să ruleze PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate. Altfel îl probează centrul pe workstation.
- **Întrebare (fără grabă):** puntea să pornească singură odată cu OS-ul? Acum cineva trebuie să scrie `punte porneste` la consolă.
- **BIOS-ul:** Kingston pornește doar cu F12 (cheia de semnare e gata din 22 dec).
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
