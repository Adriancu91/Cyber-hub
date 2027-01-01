# Stare: Cyber Universe OS (`cyber-universe`)
**Actualizat:** 2027-01-01 07:05 (ora României) · **de:** sesiunea OS programată 1 ian 06:35. Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-221 (B), scrierea pe stick — P6-740 `c2050f7` [candidat], în `main`:** cauza celor ~137 KB/s = fiecare WRITE(10) ducea **4 KiB** → 505 MiB = ~132.000 de comenzi × ~28 ms (stick-ul își rescrie blocul la fiecare comandă mică) ≈ 3.700 s, exact cifra măsurată. Golirea vine o dată pe model: nu ea e cauza.
  - Reparația (variantă, **oprită implicit**, D-013): `usb scriere mare` = 64 KiB pe comandă; `model-pe-stick` scrie câte 4 MiB și spune în rând viteza scrierii, a recitirii, comenzile și KiB pe comandă; `usb timp` spune și viteza; `usb citire|scriere mare|mica`, `usb timp` pe lista albă a listei.
  - QEMU: 4 MiB = **1.048 → 88** de comenzi, aceiași octeți (și în Linux, fsck curat); modelul de 1,5 MB: 427 → 83. `fat-mare`, `antrenare-model-pe-stick`, `antrenare-model-pe-stick-mare` (nou), `usb-disk`, `stick-complet`, `auto-lista-noaptea-1` TREC. QEMU nu are stick adevărat: viteza adevărată doar de pe stație.
- CERERE DE PROBĂ: c2050f7 — `usb scriere mare` (64 KiB pe WRITE(10), oprită implicit) la scoaterea modelului pe stick; **după noaptea 2, nu înainte** (nimic pe placă: doar stick-ul și discul); rândurile pentru teste.txt: `usb scriere mare` apoi `antrenare model-pe-stick <N>` (ore-max 2, ca la R83-1), apoi `usb timp`; cifrele așteptate (scrise înainte): ~8.100 de comenzi de date + ~760 ale FAT-ului pentru 505 MiB (în loc de ~132.000), partea „scris” ≤ 600 s (așteptat 150–300 s, ~2–3 MB/s), recitirea ~90 s neschimbată. **TRECE** dacă rândul spune `ACEIASI OCTETI` și „scris” ≤ 600 s. Dacă stick-ul refuză 64 KiB: `NU E PE STICK` cu motivul în jurnal, `.part` șters, nimic altceva atins → `usb scriere mica`. Candidatul = `cand-…` al lui `c2050f7` când e verde în `laborator-tuf/teste-os.md`.
- CI pe `main`: `c2050f7` în lucru (rularea 53091609813); ultima verde `3e33d25`.
GATA DE TEST: os-960 — Release oficial (`0b8b984`, CI 960 verde) = codul `82ebfc8` = `cand-908l`; nu cere probă nouă. Rând în `docs/RELEASES_PASTRATE.md`.
## C-221 (A) — ce fac azi în Windows (partea OS)
| ce se face azi în Windows | cât de des | ce lipsește în OS | cât de greu |
|---|---|---|---|
| plasa de siguranță „Windows revine” după o listă / o pană | la fiecare pornire | ceasul de siguranță există (`ceas 30`, `ore-max`); lipsesc: pornirea din nou în OS cu versiunea veche la îndemână (două intrări Limine: nouă / bună) | mediu |
| centrul pune lista + candidatul pe stick, citește raportul | la fiecare probă | puntea (C-206 p. 5) ca drum de lucru: listă, raport, candidat, fișier de pe disc, prin rețea, fără Windows | mare |
| modelul / punctul scos pe stick (137 KB/s azi) | după fiecare noapte | P6-740 în cod (proba de mai sus); discul `CYBERDATE` ~26 MB/s → P6-741 | mediu |
| turele live în hub cât stația e în OS | mereu | o tură și într-o pornire scurtă (04:19–05:21 fără niciuna) → P6-742 | mic |
## Urmează
- P6-742 (rândurile lungi scriu pe parcurs; turele live și într-o pornire scurtă), P6-741 (discul SATA: cifra pe stație întâi; scrierea în spate = PR-2 al `cyber-gpu`, la comanda centrului), P6-737, P6-739 (noaptea 3), RO84-1/2/3. `--mareste-20` (+ R73) și P6-680 după 5 ian.
## Ce oferă proiectul celorlalți
- Coada din hub, antrenarea Kronos ca rând al cozii, pachete Kronos cu șir propriu (P6-581), `instaleaza-os`, actualizarea semnată, puntea Claude, e-mailul cu `email proba`, fișierele discuțiilor cu Kronos (P6-735), listele nopților (`integrare/cyber-universe/C-216/`), `usb scriere mare` (P6-740).
## De ce are nevoie de la ceilalți
- **Kronos:** rețeta nopții 2 (nota centrului C-216 06:32: forma „A-scurt” trece pe `cc24ac5`). **Centrul:** proba de mai sus, după noaptea 2; ordinea listei (D) de la `cyber-gpu` (PR-2…4 = cod OS, la comandă).
## Blocaje / nevoie de Adrian
- **Întrebare → centru (fără grabă):** `verifica-pachet` scrie încă „ATENTIE … doar 12 × 768” (text vechi în `pachet_kronos/src/noapte.rs`, al `e25-pachete`). Îl schimb eu în copia OS-ului, sau rămâne?
- **E-mailul (C-209):** contul + parola de aplicație pe stick; ce cont e (portul 587?). Aștept „da”. **BIOS-ul:** Kingston pornește doar cu F12. Aștept „da”: paznicul și examenele lungi.
