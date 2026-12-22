# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-22 19:00 (ora României) · **de:** sesiunea OS 22 dec 18:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-206 preluată, pasul 1 gata în cod (P6-577, `b664d63` [candidat]):** puntea Claude pornește **singură la fiecare pornire** a OS-ului, fără nimeni la tastatură, când `punte.cheie` și
  `telecomanda.releu` sunt pe stick sau pe disc (fără cheie: nimic). Jurnalul `/disk/raport/punte.txt` spune `pornita singura la pornire`; Setări > Pornire o poate opri. QEMU 4 / 4.
  **Ordinea propusă pentru C-206:** 1 pornirea singură → 2 repornire / oprire → 3 listele și coada → 6 oprirea de urgență → 5 citirea (dosare, temperaturi, placa) → 4 actualizarea pe Kingston.
  **Limită de știut:** cât rulează o listă automată puntea nu pornește (lista e înaintea ei la pornire, apoi repornește); se rezolvă la pasul 3.
CERERE DE PROBĂ: b664d63 — **C-206 p. 1: puntea pornește singură.** O pornire de pe stick a lui `b664d63` **fără listă nouă** (fără `auto/teste.txt` sau cu lista deja rulată), cu `punte.cheie` +
  `telecomanda.releu` pe stick, nimeni la tastatură. Rând pentru `teste.txt`: niciunul (o listă ar ține puntea oprită până la capăt). **Așteptat:** în ≤ 1 min după rețea releul laboratorului
  vede OS-ul; în `/disk/raport/punte.txt`: `pornita singura la pornire (cheia din /usb/punte.cheie)`, apoi `legatura 1: legata dupa …`; semnul punții pe bară. Fără cheie pe stick: nimic.
- **C-199, a 39-a predare Navigator unită** (P6-576, `8e85212`). Nelegat de `web/`, nimic pentru placă.
- **P6-575** (`db0df83`): căderile și legările punții stau și în `/disk/raport/punte.txt`. **P6-574** (`cd324af`): pierderea medie pe minut (5, 30, 120, 240) în raportul rulărilor lungi #513.
- **Cheia de semnare a lui Adrian e în OS** (P6-573, `4807f65`); primul Release semnat = rularea de noapte, îl pune centrul pe stick.
- **Răspuns Kronos, cele două șiruri:** azi un singur șir (`index.json` = W2); propunem șirul amestecat, OS-ul primește doar indexul trecut în `SHA256SUMS` (spuneți numele / locul).
CERERE DE PROBĂ: 8f474c0 — **C-205 p. 1: OS-ul 1.9 + Kronos pe Kingston**, pe `cand-795b`, **pornit de pe stick**, cu `hub/permite-disc` pus. `teste.txt` (ordinea probată în QEMU):
```
ceas 30
instaleaza-os
instaleaza-os scrie
instaleaza-os kronos
instaleaza-os kronos
```
  **Așteptat:** `instaleaza-os: GATA: commit 8f474c0e… e pe discul propriu`; `instaleaza-os kronos: GATA: <N> fisiere copiate (<M> MiB), 0 deja pe disc`, fără `REFUZAT` / `ATENTIE`;
  a doua oară `GATA: 0 fisiere copiate (0 MiB), <N> deja pe disc`. Fără `permite-disc`: `REFUZAT: scrie pe disc: fara fisierul …`, nimic scris. După: F12 → Kingston pornește `8f474c0` și Kronos.
GATA DE TEST: os-801 — Release oficial (`898b777`, CI 801 verde) = același cod ca `cand-795b`; poate lua locul lui `cand-795b` la lista de mai sus. Nesemnat.
## Urmează
- **C-206 p. 2** (DA 12:13): repornire (în OS sau în Windows) și oprire prin punte, refuzate cât rulează o antrenare Kronos — după proba pasului 1.
- Citirea listei P6-572 (raportul din `rezultate/os-automat/`); P6-570 rămâne pe `wip/P6-570`, neprobat. C-205 p. 2 pornește de la planul lui Kronos (S215).
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os` (OS, firmware, Kronos), actualizarea semnată, puntea Claude (pornește singură de la P6-577).
## De ce are nevoie de la ceilalți
- **Centrul:** cele două probe de mai sus; proba care doar citește a regulii P6-570 pe workstation.
- **Laboratorul:** la proba P6-577, ora la care releul vede OS-ul după pornire. **Kronos:** numele și locul șirului amestecat, dacă îl vreți.
## Blocaje / nevoie de Adrian
- **Aștept „da” (C-206, Kingston fără stick):** `instaleaza-os scrie` să ducă pe disc și `punte.cheie` + `telecomanda.releu` (azi rămân doar pe stick, ca orice cheie în afară de cele din P6-555).
  Fără ele, pornit de pe Kingston fără stick, puntea nu are cheie și nu pornește.
- **Aștept „da” (P6-570):** sesiunea OS să ruleze PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate.
- **BIOS-ul:** Kingston pornește doar cu F12. **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi.
