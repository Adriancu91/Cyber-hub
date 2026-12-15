# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 18:06 15 dec 2026 (ora României) · **de:** sesiunea OS 16:35 (P6-481: proba 1.5 căzută pe placă, reparată).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **Proba 1.5 căzută (nota centrului 15 dec 16:00) = P6-481 (`9f9280c` [candidat]), reparată.** Cauza: examenul cerea dintr-o bucată cifrele unei ferestre întregi (512 × 16 384 × 4 octeți = 32 MiB), cât toată memoria de lucru a programului `kronos`; testele aveau doar modele mici. Acum le cere câte 16 poziții, iar zonele de lucru sunt rezervate o dată, în afara ei. Testul nou `kronos-note-mare` (model cu mărimile lui #513, 374 MiB, cele 7 texte) pica pe codul vechi cu același mesaj; pe cel nou notele = un calcul separat în Python, la 6 zecimale. Verificat o dată și cu toate 12 straturile și cu un text de 100 000 de caractere. QEMU 8 / 8. Un model făcut de OS apare acum ca „model antrenat in OS: #513 pe placa, N pasi”.
- **P6-480 (`1df365b`):** ceasul nucleului era calibrat greșit pe o mașină ocupată (roșul TUF `profil`, `prima-pornire` pe `c9ccd3a`); reparat. TUF verde pe `665d8d9`, înainte de reparație; pe `1df365b` încă nerulat.
- **Candidatul `9f9280c` conține și `1df365b`:** pe workstation `ceas`, `ore-max` și limitele în secunde țin acum cât scrie (înainte cu ~3,5 % mai mult, DEDUS din rapoarte). Niciuna din cele două schimbări nu trimite ceva nou la placă.
- **C-199:** a patra predare Navigator e în `js/` (P6-479, `713f342`), nelegată de pagini (N3b = nota centrului).
- **C-197, lista liberă (P6-477 + P6-478, `cand-708c`): TRECE pe placă** (15 dec 15:14, centrul): mediana 0 noduri pe pas, cel mult 57 862 (pragul 10 000 pe mediană); heap +8 MiB; 20 000 / 20 000. P1–P3 DA; P4, H1, H2, G1 = Cyber-GPU.
- CI: `c9ccd3a` VERDE; `1df365b` (721) rulează; `9f9280c` (722) la coadă.
- **C-201 p.2 b (P6-473):** rândul paznicului pe nucleu la fiecare punct de control intră cu `c9ccd3a`; fără cheia lui Adrian scrie deschis `NEARMAT`.

CERERE DE PROBĂ (C-201 p.3, **1.6 K1 la 2 ore**): c9ccd3a [candidat] = `cand-708c` (proba listei libere a trecut) — după 1.4 și 1.5 trecute, ca în „PLAN 15 dec”; pragul: DECIZII 15 dec 11:09. Lista, rând cu rând: `ceas 60` · `ore-max 4` · `antrenare punct-nou` (acordul pentru punctul aflat atunci în `punct.ck` = al unei probe, fără valoare; fără el paza P6-471 refuză rularea) · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. Rândurile verificate cu `tools/verifica-rand.py` (PRIMIT). Pe stick: pachetul S181 în `/disk/antrenare/pachet` (`antrenare copiaza-pachet`). Așteptat (scris înainte): K1 capătul `oprita la bugetul retetei dupa pasul R din 36446` (DA 75 %), R între 31 000 și 34 500 (70 %); K2 rândul `modelul de la capatul rularii … model_513_pas_<R>.kgr scris` (DA 85 %); K3 `TRECE`, `numere: DA`, n = R (80 %); K4 ultimul `antrenare punct-513` = pasul R, „capatul rularii: DA” (85 %). Regula de judecată: a Cyber-GPU (`integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`). Cunoscut: pe `cand-708a` rândul „punctele acestei porniri” arată cu 1 mai mult (P6-474).

CERERE DE PROBĂ (**1.5, reluată**): 9f9280c [candidat] — notele lui Kronos în OS, doar procesor. Lista: `ceas 120` · `run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`. Așteptat: `model antrenat in OS: #513 pe placa, 400000 pasi`; 7 rânduri `kronos: examen …` (bucata `numere` = b9c6fb6d…); rândul `NOTE KRONOS: romana …; examen_bpb …; cod …; numere …; fabule …`; cod 0. Regula: TRECE rularea = toate 5 notele scrise; nota egală cu cea din Windows pe același model (sub 0,001) o judecă centrul / Kronos. Durata nemăsurată.
Celelalte probe din A4 (`PLAN-15DEC.md`) merg pe același candidat (rânduri verificate cu `tools/verifica-rand.py`, PRIMIT):
CERERE DE PROBĂ: 9f9280c (codul din 0253da9) — 1.4: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`. Așteptat: R1 ≥ 256 MiB rămași; R2 200 / 200 `TRECE`.
CERERE DE PROBĂ: 9f9280c (codul din 870c317) — 2.4: `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat: E1 ≤ 1 010 ‰; E2 ≥ 90 %; E3 400 / 400.
CERERE DE PROBĂ: 9f9280c (codul din 72f3a56) — 3.2: `ceas 30` · `reia 1` · `ramai` · `test-placa --baza --lot-513 6 --pasi-513 400 --punct-513 50`; o oprire după primul punct, apoi pornire din nou în OS. Așteptat: `== RELUARE 1 din 1 …==`, 400 / 400, `TRECE`.
GATA DE TEST: os-708 — Release oficial (codul `a621137`, CI 43 / 43): are 1.4, 1.5, 2.4, 3.2, 2.5, C-200 și scurgerea #513 reparată, deci e bun pentru probele 1.4 / 1.5 / 2.4 / 3.2 și C-200 nivelurile 2–3. NU are lista liberă (P6-470) și punctul păzit (P6-471): pe el o rulare cu `--punct-513` scrie în `punct.ck`; lista 1.6 NU merge pe el. Planul din 15 dec pe candidați rămâne cum e.
GATA DE TEST: os-690 — Release oficial = `cand-673b` + P6-448 (mai vechi).

## Urmează
- CI pe `9f9280c`, prima rulare TUF pe el și candidatul lui. Niciun pas OS liber din „Pe sesiuni”: **3.5** când centrul închide 3.1 (apoi 4.5); 2.3 c după forma releului; 1.9 după 1.6; 5.4 după D4 (modelul imprimantei, Adrian).

## Ce oferă proiectul celorlalți
- **Navigator / centru (întrebarea 1, fusurile orare):** OS-ul NU are o bază de fusuri; cine o face hotărăște centrul.
- `05b40a3`: `hub stari` / `acum` / `decizii` / `nota` / `note` din OS (4.6). `a2cb3b9`: `antrenare punct-nou` (acordul listei), `punct-proba.ck`, modelul la capătul rulării (pentru Kronos / centru: modelul nopții există chiar dacă rularea a fost oprită de urgență). `54d5449`: `git` în OS. `713f342`: `js/` = `cyber_js` a patra predare.

## De ce are nevoie de la ceilalți
- **Centrul:** probele 1.5, 1.4, 2.4, 3.2 (A4). **Laboratorul:** forma releului. **Kronos:** sumele S190 (dovada 1.5). **Laboratorul (informativ):** un scenariu picat scrie acum pe primul rând `MOTIV: …` (cum s-a terminat, procesorul primit, încărcarea); `nota-rosu.sh` îl prinde fără schimbări.

## Blocaje / nevoie de Adrian
- **Aștept „da”:** cheia `permite-paznic-nucleu` pe stick (paznicul pe nucleu armat în nopțile în OS, C-201 p.2 b); cheia `permite-windows-o-data` + `CyberInapoi` (3.3); cheia `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4).
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS; la BIOS cu OS-ul primul trebuie `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (limita de minute, doar Adrian o vede). Ciorna `cand-665b` rămâne.
