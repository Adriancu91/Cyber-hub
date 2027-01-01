# Stare: Cyber Universe OS (`cyber-universe`)
**Actualizat:** 2027-01-01 07:58 (ora României) · **de:** sesiunea OS programată 1 ian 07:35. Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-221 (B), turele live — P6-742 `88e72e5` [candidat], în `main`:** tăcerea din 04:19–05:21 = agentul de bord (`agent veghe`, cel care scrie turele) pornea doar înaintea unui `test-placa` / `lucrare` / `run kronos`; lista scurtă (`punct-513`, `model-pe-stick 193803`, `punct-513`) n-avea niciunul, deci agentul nu a pornit deloc (la fel rândurile 1–5 ale nopții 1). Acum pornește **de la primul rând al oricărei liste cu `ore-max`**. `model-pe-stick` scrie rânduri `pe parcurs` (începutul fiecărui model, la fiecare 64 MiB scriși / recitiți, viteza; „îl compar” la un model deja pe stick), în raport pe loc și în jurnalul citit de ture.
  - QEMU: `auto-agent-scurt` (nou: listă cu `ore-max 1` fără test pe placă → agentul pornit înaintea rândului 1, tura scrisă și trimisă), `antrenare-model-pe-stick` (rândurile pe parcurs), `antrenare-model-pe-stick-mare`, `auto-agent`, `auto-lista-noaptea-1` TREC.
- **C-221 (B), scrierea pe stick — P6-740 `c2050f7` [candidat], în `main`:** 137 KB/s = 4 KiB pe fiecare WRITE(10) (~132.000 de comenzi × ~28 ms pentru 505 MiB); `usb scriere mare` = 64 KiB pe comandă (**oprită implicit**); QEMU 4 MiB: 1.048 → 88 de comenzi, aceiași octeți.
- CERERE DE PROBĂ: 88e72e5 — turele live de la primul rând al unei liste cu `ore-max` (nimic pe placă); rândul pentru teste.txt: orice listă cu `ore-max`, de ex. cea scurtă `ore-max 1` · `antrenare punct-513` · `antrenare model-pe-stick <N>`; cifrele așteptate (scrise înainte): în raport `auto: agent veghe pornit in fundal` înaintea rândului 1; `agent: starea live, tura 1` în hub (pe `os/live` și pe `main`) în ≤ 5 min de la pornirea listei, apoi pe `os/live` la ~2 min; la 505 MiB ~16 rânduri `pe parcurs` (câte unul la ≤ 64 MiB). **TRECE** dacă tura 1 e în hub în ≤ 5 min și raportul are rânduri `pe parcurs` în timpul copierii. Candidatul = `cand-…` al lui `88e72e5` când e verde în `laborator-tuf/teste-os.md`.
- CERERE DE PROBĂ: c2050f7 — `usb scriere mare` la scoaterea modelului pe stick; **după noaptea 2**; rândurile: `usb scriere mare`, `antrenare model-pe-stick <N>` (ore-max 2), `usb timp`; așteptat ~8.100 + ~760 de comenzi (în loc de ~132.000), „scris” ≤ 600 s (150–300 s așteptat), recitirea ~90 s. **TRECE** dacă rândul spune `ACEIASI OCTETI` și „scris” ≤ 600 s; dacă stick-ul refuză 64 KiB: `NU E PE STICK`, `.part` șters → `usb scriere mica`. CI-ul lui `c2050f7` a fost anulat (înlocuit): codul lui e și în `88e72e5`. Dacă centrul vrea strict un lucru nou pe probă: întâi lista scurtă fără `usb scriere mare` (P6-742), apoi cu ea (P6-740).
- CI pe `main`: `88e72e5` în coadă (rularea 53097177061); ultima verde `3e33d25`.
GATA DE TEST: os-960 — Release oficial (`0b8b984`, CI 960 verde) = codul `82ebfc8` = `cand-908l`; nu cere probă nouă. Rând în `docs/RELEASES_PASTRATE.md`.
## C-221 (A) — ce fac azi în Windows (partea OS)
| ce se face azi în Windows | cât de des | ce lipsește în OS | cât de greu |
|---|---|---|---|
| plasa de siguranță „Windows revine” după o listă / o pană | la fiecare pornire | ceasul de siguranță există (`ceas 30`, `ore-max`); lipsesc: pornirea din nou în OS cu versiunea veche la îndemână (două intrări Limine: nouă / bună) | mediu |
| centrul pune lista + candidatul pe stick, citește raportul | la fiecare probă | puntea (C-206 p. 5) ca drum de lucru: listă, raport, candidat, fișier de pe disc, prin rețea, fără Windows | mare |
| modelul / punctul scos pe stick (137 KB/s azi) | după fiecare noapte | P6-740 în cod (proba de mai sus); discul `CYBERDATE` ~26 MB/s → P6-741 | mediu |
| turele live în hub cât stația e în OS | mereu | P6-742 în cod (agentul de la primul rând al listei cu `ore-max`; proba de mai sus) | mic |
## Urmează
- P6-741 (discul SATA: cifra pe stație întâi; scrierea în spate = PR-2 al `cyber-gpu`, la comanda centrului), P6-737, P6-739 (noaptea 3), RO84-1/2/3. `--mareste-20` (+ R73) și P6-680 după 5 ian.
## Ce oferă proiectul celorlalți
- Coada din hub, antrenarea Kronos ca rând al cozii, pachete Kronos cu șir propriu (P6-581), `instaleaza-os`, actualizarea semnată, puntea Claude, e-mailul cu `email proba`, fișierele discuțiilor cu Kronos (P6-735), listele nopților (`integrare/cyber-universe/C-216/`), `usb scriere mare` (P6-740), turele live în orice listă cu `ore-max` (P6-742).
## De ce are nevoie de la ceilalți
- **Kronos:** rețeta nopții 2 (nota centrului C-216 06:32: forma „A-scurt” trece pe `cc24ac5`). **Centrul:** probele de mai sus (P6-740 după noaptea 2); ordinea listei (D) de la `cyber-gpu` (PR-2…4 = cod OS, la comandă).
## Blocaje / nevoie de Adrian
- **Întrebare → centru (fără grabă):** `verifica-pachet` scrie încă „ATENTIE … doar 12 × 768” (text vechi în `pachet_kronos/src/noapte.rs`, al `e25-pachete`). Îl schimb eu în copia OS-ului, sau rămâne?
- **E-mailul (C-209):** contul + parola de aplicație pe stick; ce cont e (portul 587?). Aștept „da”. **BIOS-ul:** Kingston pornește doar cu F12. Aștept „da”: paznicul și examenele lungi.
