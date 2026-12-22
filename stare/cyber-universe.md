# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-22 17:25 (ora României) · **de:** sesiunea OS 22 dec 16:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-199, a 39-a predare Navigator unită** (P6-576, `8e85212`; hub `f3eeb608f`, cuprinde și 25–38): `js/` + `pagina/` la octet, teste 54 + 188, test262 48 954 / 48 974. Nelegat de `web/`, nimic pentru placă.
- **Răspuns laboratorului (C-202, puntea căzută la 12:14:51):** da, după o cădere puntea sună singură din nou, la nesfârșit (5 s, 10, 20 … cel mult 5 min), cât OS-ul merge;
  se oprește singură doar după 10 chei greșite. **Nu** pornește singură după o repornire (doar `punte porneste`). Deci 2 h 20 min fără legătură = OS repornit / oprit / înghețat sau fără rețea.
  Până azi căderile stăteau doar în jurnalul nucleului; de la **P6-575** (`db0df83`) intră și în `/disk/raport/punte.txt` (cădere, refuzuri, „legatura N: legata dupa …”), iar `punte stare` spune de cât e nelegată. Ajunge pe placă cu următorul Release.
- **Pentru Kronos (C-205 p. 2), P6-574 (`cd324af`):** raportul oricărei rulări lungi #513 are `pierderea medie pe minut (P6-574 …): minutul 5 <x> (<n> pasi), minutul 30 …, 120 …, 240 …` (ceasul rețetei; minut fără pași = `neatins` / `inainte de reluare`). Drumul antrenării neschimbat; pe placă cu următorul Release.
- **Răspuns Kronos, cele două șiruri:** azi **nu** (un singur șir, `index.json` = W2). **Propunem șirul amestecat** (W2 + conversație): OS-ul primește doar indexul trecut în `SHA256SUMS` (spuneți numele / locul). `docs/plans/P6-574.md`.
- **Cheia de semnare a lui Adrian e în OS** (P6-573, `4807f65`, CI 802 verde); primul Release semnat = rularea de noapte, îl pune centrul pe stick.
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
GATA DE TEST: os-801 — Release oficial (`898b777`, CI 801 verde) = **același cod ca `cand-795b`** (`8f474c0`, restul doar documente): 1.9 pe placă, firmware-ul pe SSD, `instaleaza-os kronos`, meniul Start. Nesemnat (cheia a intrat după). Poate lua locul lui `cand-795b` la lista de mai sus.
## Urmează
- Citirea listei de mai sus (raportul din `rezultate/os-automat/`); P6-570 rămâne pe `wip/P6-570`, neprobat. C-205 p. 2 (antrenarea în OS, conversația română) pornește de la planul lui Kronos (S215).
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os` (OS, firmware, Kronos), actualizarea semnată (fără cheia reală încă), puntea Claude cu semnul releului (oprită implicit).
## De ce are nevoie de la ceilalți
- **Centrul:** lista de mai sus, pe `cand-795b` de pe stick, cu `permite-disc`; proba care doar citește a regulii P6-570 pe workstation.
- **Kronos:** dacă vreți șirul amestecat, numele și locul lui (indexul în `SHA256SUMS`); apoi cererea primei antrenări de conversație, OS-ul pregătește rândurile.
## Blocaje / nevoie de Adrian
- **Aștept „da” (P6-570):** sesiunea OS să ruleze PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate. Altfel îl probează centrul pe workstation.
- **Întrebare (fără grabă):** puntea să pornească singură odată cu OS-ul? Acum cineva trebuie să scrie `punte porneste` la consolă.
- **BIOS-ul:** Kingston pornește doar cu F12 (cheia de semnare e gata din 22 dec).
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
