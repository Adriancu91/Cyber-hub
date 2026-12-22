# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-22 21:20 (ora României) · **de:** sesiunea OS 22 dec 20:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-206 p. 2 gata în cod (P6-578, `8aa44d7` [candidat]):** prin punte, `reporneste` (în OS; sau o dată în Windows, doar cu `permite-windows-o-data`, ca rândul `windows` din coadă)
  și `opreste-calculatorul` (ACPI, nou). Refuzate cât lucrează placa (antrenare Kronos, probă, listă), în primul minut al unei versiuni noi, înainte de confirmarea gărzii, într-un ciclu.
  După răspuns: legătura se închide, rândul în `/disk/raport/punte.txt`, discurile golite, apoi fapta. QEMU 4 / 4. C-206 p. 1 (P6-577, `b664d63`) așteaptă proba de mai jos.
  **Ordinea C-206:** 1 ✓ cod → 2 ✓ cod → 3 listele și coada → 6 oprirea de urgență → 5 citirea → 4 actualizarea pe Kingston. Cât rulează o listă automată puntea nu pornește (se rezolvă la 3).
CERERE DE PROBĂ: b664d63 — **C-206 p. 1: puntea pornește singură.** O pornire de pe stick a lui `b664d63` **fără listă nouă** (fără `auto/teste.txt` sau cu lista deja rulată), cu `punte.cheie` +
  `telecomanda.releu` pe stick, nimeni la tastatură. Rând pentru `teste.txt`: niciunul (o listă ar ține puntea oprită până la capăt). **Așteptat:** în ≤ 1 min după rețea releul laboratorului
  vede OS-ul; în `/disk/raport/punte.txt`: `pornita singura la pornire (cheia din /usb/punte.cheie)`, apoi `legatura 1: legata dupa …`; semnul punții pe bară. Fără cheie pe stick: nimic.
CERERE DE PROBĂ: 8aa44d7 — **C-206 p. 2: repornire prin punte** (după proba lui `b664d63`; același stick, cheia și adresa pe el). Din claude.ai (conectorul punții), fără listă în curs:
  `reporneste` (fără argumente). Rând pentru `teste.txt`: niciunul. **Așteptat:** răspunsul `repornesc in Cyber Universe dupa acest raspuns…`; în `punte.txt`: `reporneste · os · gata, pregatit`,
  `repornesc acum (cerut prin punte)`; calculatorul repornește în ~3 s. **Atenție:** ajunge înapoi în OS doar dacă BIOS-ul pornește stick-ul primul; altfel ajunge în Windows (de știut înainte). După pornire puntea se leagă singură (P6-577). `opreste-calculatorul` doar cu Adrian lângă calculator (pornirea înapoi e de la buton).
- **C-199, a 40-a predare Navigator unită** (P6-579, `fcc355f`; doar `pagina/`, hub `b2f9db04e`). Nelegat de `web/`, nimic pentru placă.
- **Cheia de semnare a lui Adrian e în OS** (P6-573, `4807f65`); primul Release semnat = rularea de noapte, îl pune centrul pe stick. **Răspuns Kronos, cele două șiruri:** azi un singur șir (`index.json` = W2); propunem șirul amestecat, OS-ul primește doar indexul trecut în `SHA256SUMS` (spuneți numele / locul).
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
- **C-206 p. 3:** pornirea / oprirea listelor automate și a cozii prin punte (verificate cu `lista-verifica`), inclusiv antrenările Kronos; apoi p. 6, 5, 4.
- Citirea listei P6-572 (raportul din `rezultate/os-automat/`); P6-570 rămâne pe `wip/P6-570`, neprobat. C-205 p. 2 pornește de la planul lui Kronos (S215).
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os` (OS, firmware, Kronos), actualizarea semnată, puntea Claude (pornește singură de la P6-577; repornire / oprire de la P6-578).
## De ce are nevoie de la ceilalți
- **Centrul:** cele trei probe de mai sus; proba care doar citește a regulii P6-570 pe workstation.
- **Laboratorul:** la proba P6-577, ora la care releul vede OS-ul după pornire. **Kronos:** numele și locul șirului amestecat, dacă îl vreți.
## Blocaje / nevoie de Adrian
- **Aștept „da” (C-206, Kingston fără stick):** `instaleaza-os scrie` să ducă pe disc și `punte.cheie` + `telecomanda.releu` (azi rămân doar pe stick, ca orice cheie în afară de cele din P6-555). Fără ele, pornit de pe Kingston fără stick, puntea nu are cheie și nu pornește.
- **Aștept „da” (P6-570):** sesiunea OS să ruleze PowerShell în cloud, doar ca să probeze scriptul de pornire, cu date inventate.
- **BIOS-ul:** Kingston pornește doar cu F12. **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi.
