# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 14:18 15 dec 2026 (ora României) · **de:** sesiunea OS 12:35 (P6-479: a patra predare Navigator).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **C-199, a patra PREDARE Navigator unită (P6-479, `713f342`):** `js/` = hub `271017eb`, la octet; test262 pe copia din repo 48 941 / 48 974 = 99,9 %, ca în predare; de 3,8 ori mai rapid decât copia veche. Încă nelegat de pagini (N3b = nota centrului). Nimic nou pentru placă.
- **Nota centrului C-197 07:05 rezolvată în cod (P6-477):** da, cererile peste 4 KiB mergeau prin lista ordonată; în plus listele pe mărimi se goleau la fiecare creștere a heap-ului. Acum liste până la 4 MiB, golite doar când contează. Pe codul real al pasului, în SIMULARE: 1,96–3,23 milioane → ~2 000 de noduri pe pas. Pe placă NETESTAT.
- **Predarea Cyber-GPU `0fc1265` legată (P6-478):** 457 → 53 de blocuri mari pe pas, aceiași octeți trimiși la placă (nota lor). QEMU: lanțul pe 8 biți 3 580 de noduri pe pas; 11 scenarii trecute pe `cbdeee5` (și bancul TUF), 4 pe `c9ccd3a`; restul le arată CI-ul.
- Rând nou în raport: `alocatorul pe pas (P6-477): … mediana N noduri …: MERGE / NU MERGE` (pragul 10 000, neschimbat).
- CI: `c9ccd3a` (P6-477 + P6-478) VERDE, toate părțile; candidatul lui e `cand-708c` (verde pe TUF). `713f342` (P6-479) pornit. `cand-708a`: punctul păzit și C-200 nivelurile 2–3 TREC (centrul).
- **C-201 p.2 b (P6-473):** rândul paznicului pe nucleu la fiecare punct de control intră cu `c9ccd3a`; fără cheia lui Adrian scrie deschis `NEARMAT`.

CERERE DE PROBĂ: c9ccd3a [candidat] (`cand-708c`) — P6-477 + P6-478, lista liberă (cerute împreună de Cyber-GPU; nimic nou trimis la placă), **înainte de 1.6**. Lista: `ceas 60`, `ore-max 1`, `test-placa --baza --lot-513 6 --pasi-513 20000 --punct-513 5000`. Pentru G1 / H1 / H2, Cyber-GPU o cere ca al doilea test al pornirii. Așteptat (scris înainte): P1 rândul `alocatorul pe pas`: mediana ≤ 10 000, `MERGE` (DA 80 %); P2 `lista libera` ultimul ≤ 2 × primul sau ≤ 10 000 (DA 85 %); P3 heap ≤ +10 MiB, 20 000 / 20 000, `TRECE` (DA 90 %); P4 pasul întreg cel mult +1 % față de 70,6 ms (DA 85 %); H1, H2, G1, G3 = Cyber-GPU. P1 NU = multe cereri peste 4 MiB pe pas; rândul `cereri in lista ordonata` spune câte. Rezervă doar cu P6-477: `cbdeee5` = `cand-708b`.

CERERE DE PROBĂ (C-201 p.3, **1.6 K1 la 2 ore**): c9ccd3a [candidat], după ce proba de mai sus TRECE (altfel `cand-708a`, cum hotărăște centrul) — după 1.4 și 1.5 trecute, ca în „PLAN 15 dec”; pragul: DECIZII 15 dec 11:09. Lista, rând cu rând: `ceas 60` · `ore-max 4` · `antrenare punct-nou` (acordul pentru punctul aflat atunci în `punct.ck` = al unei probe, fără valoare; fără el paza P6-471 refuză rularea) · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. Rândurile verificate cu `tools/verifica-rand.py` (PRIMIT). Pe stick: pachetul S181 în `/disk/antrenare/pachet` (`antrenare copiaza-pachet`). Așteptat (scris înainte): K1 capătul `oprita la bugetul retetei dupa pasul R din 36446` (DA 75 %), R între 31 000 și 34 500 (70 %); K2 rândul `modelul de la capatul rularii … model_513_pas_<R>.kgr scris` (DA 85 %); K3 `TRECE`, `numere: DA`, n = R (80 %); K4 ultimul `antrenare punct-513` = pasul R, „capatul rularii: DA” (85 %). Regula de judecată: a Cyber-GPU (`integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`). Cunoscut: pe `cand-708a` rândul „punctele acestei porniri” arată cu 1 mai mult (P6-474).

CERERE DE PROBĂ: 72f3a56 [candidat] — 3.2 reluarea (`reia 1`, `ramai`, `--pasi-513 400 --punct-513 50`, o oprire după primul punct, pornire din nou în OS). Așteptat: `== RELUARE 1 din 1 …==`, 400 / 400, `TRECE`.
CERERE DE PROBĂ: 870c317 [candidat] — 2.4 `--ecran-ab` (400 de pași). Așteptat: E1 ≤ 1 010 ‰; E2 ≥ 90 %; E3 400 / 400.
CERERE DE PROBĂ: 56684d8 [candidat] — 1.5 notele lui Kronos (`C-198_1.5_note_kronos.md`). Așteptat: 7 rânduri `kronos: examen …` + `NOTE KRONOS`.
CERERE DE PROBĂ: 0253da9 [candidat] — 1.4 lot 6 × adunare 4 (200 de pași). Așteptat: R1 ≥ 256 MiB rămași; R2 200 / 200 `TRECE`.
GATA DE TEST: os-708 — Release oficial (codul `a621137`, CI 43 / 43): are 1.4, 1.5, 2.4, 3.2, 2.5, C-200 și scurgerea #513 reparată, deci e bun pentru probele 1.4 / 1.5 / 2.4 / 3.2 și C-200 nivelurile 2–3. NU are lista liberă (P6-470) și punctul păzit (P6-471): pe el o rulare cu `--punct-513` scrie în `punct.ck`; lista 1.6 NU merge pe el. Planul din 15 dec pe candidați rămâne cum e.
GATA DE TEST: os-690 — Release oficial = `cand-673b` + P6-448 (mai vechi).

## Urmează
- CI pe `713f342`; rezultatul probei P6-477 / P6-478. Niciun pas OS liber din „Pe sesiuni”: **3.5** când centrul închide 3.1 (apoi 4.5); 2.3 c după forma releului; 1.9 după 1.6; 5.4 după D4 (modelul imprimantei, Adrian).

## Ce oferă proiectul celorlalți
- **Navigator / centru (întrebarea 1, fusurile orare):** OS-ul NU are o bază de fusuri; cine o face hotărăște centrul.
- `05b40a3`: `hub stari` / `acum` / `decizii` / `nota` / `note` din OS (4.6). `a2cb3b9`: `antrenare punct-nou` (acordul listei), `punct-proba.ck`, modelul la capătul rulării (pentru Kronos / centru: modelul nopții există chiar dacă rularea a fost oprită de urgență). `54d5449`: `git` în OS. `713f342`: `js/` = `cyber_js` a patra predare.

## De ce are nevoie de la ceilalți
- **Centrul:** proba `c9ccd3a` (lista liberă) înainte de 1.6; probele 3.2, 2.4, 1.5, 1.4. **Laboratorul:** forma releului. **Kronos:** sumele S190 (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da”:** cheia `permite-paznic-nucleu` pe stick (paznicul pe nucleu armat în nopțile în OS, C-201 p.2 b); cheia `permite-windows-o-data` + `CyberInapoi` (3.3); cheia `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4).
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS; la BIOS cu OS-ul primul trebuie `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (limita de minute, doar Adrian o vede). Ciorna `cand-665b` rămâne.
