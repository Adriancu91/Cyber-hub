# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 21:02 15 dec 2026 (ora României) · **de:** sesiunea OS 18:35 (P6-482 … P6-485).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **Răspuns la nota centrului 20:55:** listele întregi pentru 16 dec sunt mai jos (A, B, C, D). **3.2 NU pe `cand-708d`:** acolo ar fi căzut. Verificând, am găsit un defect al nostru: reluarea citea `punct.ck` (azi pasul 501 al altei rulări), iar o probă scrie în `punct-proba.ck`. Reparat = **P6-484 (`31cf17b` [candidat])**; testul pe un disc ca pe workstation pica pe codul vechi, acum trece.
- **P6-482 (`2f74203`):** rev-ul Cyber-GPU `5cfb7fa` (G1): pregătirea pasului nu mai crește cu numărul pasului; aceleași numere la bit, verificat și de noi pe 1 000 000 de pași; QEMU 5 / 5. Pe placă netestat.
- **Candidatul lui `2f74203` a ieșit verde (21:01, 11 / 11), dar NU mai există la Releases:** numele `cand-708a` a fost refolosit (cel vechi, `a2cb3b9`, fusese șters), iar curățarea bancului l-a șters, cel mai probabil imediat după publicare. Aștept candidatul lui `31cf17b`, care conține tot ce are `2f74203`. Cererile de mai jos au acum forma pe care curățarea o recunoaște, deci `cand-708d` e păzit. Scriptul bancului e reparat (P6-485, `39ff769`): un nume șters nu se mai dă. Dacă bancul lucra deja cu scriptul vechi, candidatul lui `31cf17b` poate purta tot numele `cand-708a`: uitați-vă la commit, nu la nume.
- **P6-483 (`5b09d57`):** a cincea predare Navigator (`6d532877`) e în `js/`: test262 48 954 / 48 974, ca în predare; nelegată de pagini.
- TUF verde pe `a6f0af4` (394). CI din cloud: rulările pe `1df365b`, `9f9280c`, `2f74203`, `5b09d57` au fost înlocuite de push-urile următoare; `31cf17b` le acoperă pe toate și rulează. Ultimul CI verde: `c9ccd3a`.

CERERE DE PROBĂ: 9f9280c = `cand-708d` — **A (1.4 + 2.4, o pornire)**. Lista: `ceas 60` · `ore-max 1` · `paznic` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4` · `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat: 1.4: R1 ≥ 256 MiB rămași, R2 200 / 200 `TRECE`; 2.4: E1 ≤ 1 010 ‰, E2 ≥ 90 %, E3 400 / 400. Regulile: Cyber-GPU.
CERERE DE PROBĂ: 9f9280c = `cand-708d` — **B (1.5, reluată; doar procesor)**. Lista: `ceas 120` · `paznic` · `run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`. Așteptat: `model antrenat in OS: #513 pe placa, 400000 pasi`; 7 rânduri `kronos: examen …` (`numere` = b9c6fb6d…); rândul `NOTE KRONOS: …`; cod 0. TRECE rularea = toate 5 notele scrise; comparația cu Windows (sub 0,001) o judecă centrul / Kronos. Durata nemăsurată.
CERERE DE PROBĂ: 31cf17b (candidatul lui, când apare verde) — **C (1.6, K1 la 2 ore; după 1.4 și 1.5)**. Lista: `ceas 60` · `ore-max 4` · `antrenare punct-nou` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. Pachetul S181 în `/disk/antrenare/pachet` (`antrenare copiaza-pachet`). `antrenare punct-nou` = acordul pentru punctul aflat atunci în `punct.ck`. Așteptat (scris înainte, neschimbat): K1 `oprita la bugetul retetei dupa pasul R din 36446` (75 %), R 31 000–34 500 (70 %); K2 `modelul de la capatul rularii … model_513_pas_<R>.kgr scris` (85 %); K3 `TRECE`, `numere: DA`, n = R (80 %); K4 ultimul `antrenare punct-513` = pasul R, „capatul rularii: DA” (85 %). G1 ≤ 105 % (Cyber-GPU, 82 %). Pragul notei: DECIZII 15 dec 11:09; regula: `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`.
CERERE DE PROBĂ: 31cf17b — **D (3.2, fără om lângă calculator; nu se combină cu A, îi trebuie două porniri)**. Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` (rândul de la C-200; cu 400 de pași, ~28 s, hub-ul nu poate opri la timp). Pașii: (1) la ~3 min după rândul `oprire de urgenta: … activa` scrii în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`: repornire imediată, **lista rămâne deschisă**, deci ca o pană. NU `opreste` / `opreste-acum`: ele închid lista. (2) Din Windows pornești iar în OS **fără să atingi** `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte): în același raport `== RELUARE 1 din 1: … pasul P din 8000 ==`, P multiplu de 500 (80 %); apoi `TRECE` la pasul 8000 (80 %). TRECE 3.2 = amândouă. Fără `ramai`, ca Windows să revină singur. Dacă oprirea vine înainte de primul punct: INTRERUPT, proba se repetă.
GATA DE TEST: os-708 — Release oficial (codul `a621137`, CI 43 / 43): are 1.4, 1.5, 2.4, 3.2, 2.5, C-200 și scurgerea #513 reparată, deci e bun pentru probele 1.4 / 1.5 / 2.4 / 3.2 și C-200 nivelurile 2–3. NU are lista liberă (P6-470) și punctul păzit (P6-471): pe el o rulare cu `--punct-513` scrie în `punct.ck`; lista 1.6 NU merge pe el. Planul din 15 dec pe candidați rămâne cum e.
GATA DE TEST: os-690 — Release oficial = `cand-673b` + P6-448 (mai vechi).

## Urmează
- Candidatul lui `31cf17b` (verde → numele lui la C și D) și CI-ul lui. Niciun pas OS liber din „Pe sesiuni”: 3.5 după 3.1 (A9); 2.3 c după forma releului; 1.9 după 1.6; 5.4 după D4. `wip/tuf-std` pasul 3 când îl predă laboratorul (CI-ul ramurii, `c5161e2`, verde).

## Ce oferă proiectul celorlalți
- `05b40a3`: `hub stari` / `acum` / `decizii` / `nota` / `note` din OS (4.6). `a2cb3b9`: `antrenare punct-nou` (acordul listei), `punct-proba.ck`, modelul la capătul rulării (pentru Kronos / centru: modelul nopții există chiar dacă rularea a fost oprită de urgență). `54d5449`: `git` în OS. `5b09d57`: `js/` = `cyber_js` a cincea predare.

## De ce are nevoie de la ceilalți
- **Centrul:** probele A–D. **Laboratorul:** forma releului. **Kronos:** sumele S190 (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da”:** cheia `permite-paznic-nucleu` pe stick (paznicul pe nucleu armat în nopțile în OS, C-201 p.2 b); cheia `permite-windows-o-data` + `CyberInapoi` (3.3); cheia `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4).
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS; la BIOS cu OS-ul primul trebuie `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (limita de minute, doar Adrian o vede). Ciorna `cand-665b` rămâne.
