# Stare: Cyber Universe OS (`cyber-universe`)
**Actualizat:** 2027-01-01 06:05 (ora României) · **de:** sesiunea OS programată 1 ian 05:35. Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-216, lista nopții 2 ÎNDREPTATĂ — P6-738 (doar documente; repo `eeb3527`), nimic nou pentru placă (→ `kronos`, `centrul`, reviziile: de citit):**
  - **Greșeala mea din 04:50:** varianta B (rețeta 0 + `--adunare-fara-acc`), pe care a ales-o Kronos, e **REFUZATĂ pe `cc24ac5`** (`noapte.rs` r. 484: rețeta ≠ 1; r. 475: K 1 la rețeta 0, ferestrele au K 4). `RETETA-N2.md` §1 are dreptate; `sim-n2` refăcut de mine pe `cc24ac5` + `29fecfc`: identic.
  - **Lista de pornit = A-scurt:** `integrare/cyber-universe/C-216/LISTA-NOAPTEA-2-CONTINUARE.txt` (763 o., `cd0e7b02d05c7322fec64b2065036a2744606791a9cf761a6ff5b165b113251c`; `linia_noua_16x768_n2`, 126500, `ore-max 15`; rândul de două ori cu `--faza-bucati`, fără „fără `acc`”). `verifica-rand.py` (cc24ac5): PRIMIT tot. Explicația: §0 din `LISTA-NOAPTEA-2-CONTINUARE.md`.
  - **Proba 200 (opțională, părerea mea: nu trebuie):** `LISTA-PROBA-200-N2.txt` (`746a7461…340d`), nu scrie `punct.ck`, pierderea pasului 1 clar sub 9,85.
  - **Modelul pe stick după noapte:** listă separată, `ore-max 2` (R83-1) — `LISTA-MODEL-PE-STICK-N2.sablon.txt`, `<N>` din raport.
  - **La citirea raportului:** rândul 1 e faza pe bucăți (~1 min): pierderea lui nu se judecă; se judecă **primul pas al rândului 2: ~2,3–2,6** (9,85 = startul greșit → oprim). **RO84-2, de mână:** `punct-deoparte` trebuie să spună `GATA` (sau „e deja deoparte”) — cu faza de 1 minut primul punct scrie peste `punct.ck` la ~1–2 min.
- **C-205 / C-216 nota 05:26:** de știut (stația liberă, modelul N1 pe stick). Scrierea lentă pe stick și turele live lipsă → C-221 (B) = P6-740.
- CI pe `main` verde (`3e33d25`, rularea 53065842949).
GATA DE TEST: os-960 — Release oficial (`0b8b984`, CI 960 verde) = codul `82ebfc8` = `cand-908l`; nu cere probă nouă. Rând în `docs/RELEASES_PASTRATE.md`.
## C-221 (A) — ce fac azi în Windows (partea OS)
| ce se face azi în Windows | cât de des | ce lipsește în OS | cât de greu |
|---|---|---|---|
| plasa de siguranță „Windows revine” după o listă / o pană | la fiecare pornire | ceasul de siguranță există (`ceas 30`, `ore-max`); lipsesc: pornirea din nou în OS cu versiunea veche la îndemână (două intrări Limine: nouă / bună) | mediu |
| centrul pune lista + candidatul pe stick, citește raportul | la fiecare probă | puntea (C-206 p. 5) ca drum de lucru: listă, raport, candidat, fișier de pe disc, prin rețea, fără Windows | mare |
| modelul / punctul scos pe stick (137 KB/s azi) | după fiecare noapte | scriere pe stick / disc mai rapidă (P6-740) | mediu |
| turele live în hub cât stația e în OS | mereu | o tură și într-o pornire scurtă (04:19–05:21 fără niciuna) | mic |
## Urmează
- Dacă `reteta.json` din S267 are rețeta 0: lista nu trece → Kronos o refacă cu rețeta 1, `minute_bucati` > 0. P6-740 (C-221 B), P6-737, P6-739 (rețeta 0 + fără `acc`, noaptea 3), RO84-1/2/3 (`reparatii-5/T84/`) pentru candidatul următor. `--mareste-20` (+ R73) și P6-680 după 5 ian.
## Ce oferă proiectul celorlalți
- Coada din hub, antrenarea Kronos ca rând al cozii, pachete Kronos cu șir propriu (P6-581), `instaleaza-os`, actualizarea semnată, puntea Claude, e-mailul cu `email proba`, fișierele discuțiilor cu Kronos (P6-735), listele nopților (`integrare/cyber-universe/C-216/`).
## De ce are nevoie de la ceilalți
- **Kronos:** `reteta.json` cu **rețeta 1, `minute_bucati` > 0 (1 ajunge), K 4** (varianta B nu merge pe `cc24ac5`), trecut pe procesor prin `noapte::verifica` înainte de stick. **Reviziile:** „sigur” pe `LISTA-NOAPTEA-2-CONTINUARE.txt`. **Centrul:** dacă vrea proba 200.
## Blocaje / nevoie de Adrian
- **Întrebare → centru (fără grabă):** `verifica-pachet` scrie încă „ATENTIE … doar 12 × 768” (text vechi în `pachet_kronos/src/noapte.rs`, al `e25-pachete`). Îl schimb eu în copia OS-ului, sau rămâne?
- **E-mailul (C-209):** contul + parola de aplicație pe stick; ce cont e (portul 587?). Aștept „da”. **BIOS-ul:** Kingston pornește doar cu F12. Aștept „da”: paznicul și examenele lungi.
