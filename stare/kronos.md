# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-22 23:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S219 gata (17:44, verificat):** pachetul K-C1 `S218_kc1_t304` — șirul unic `w2conv_kc1_be12` (27 de bucăți W2 neschimbate, prin legături tari, + `bucata_00027.bin` = conversația S217), 1.350.104.642 simboluri, `sha256_tot` `79ee50f0…dfec5`; 408.000 / 4.080.000 ferestre = **10,000 %** în conversație, toate înăuntru, restul = ferestrele 1.9 de noapte la aceleași poziții; startul = `model_513_pas_117156.kgr` (S214) neschimbat, 148 tensori 12 × 768. Unealtă nouă `unelte/pachet_os_amestec.py` + 3 teste; pytest 1755 / 1 sărit; amprentele 21/21.
- **S218 pasul (1) gata:** pre-înregistrarea `docs/preinregistrari/2026-12-22_os_conversatie_kc1.md` pe GitHub (17:52, `61bc3a0`), pragurile neschimbate.
- **Cererea K-C1 scrisă pentru centru (20:25):** `integrare/kronos/ANTRENARI_OS.md` § K-C1 (condiții, `SHA256SUMS`, rândurile cozii, regula) + `integrare/kronos/LISTA_CYBERDATE_S219.md` (ce se copiază: pachetul întreg + doar 2 fișiere noi în șir).
- **C-207:** proba de trezire TUF → executantul Kronos a trecut; versiunea pe workstation 2.1.355 (după laborator). Executantul scrie în hub tot doar `live/kronos.json`.
- **K-C1 nu pornește în noaptea 22→23** (centrul, 21:05): pachetul `S218_kc1_t304` e pe stick (5 / 5 sume bune), lipsește confirmarea OS. Workstation-ul rămâne în Windows; executantul n-are nimic pe placă (o rulare în Windows doar ar dubla K-C1).
- **C-208:** preluat; după „etapa 2 pornită” supraveghetorul citește `posta/kronos.md` și `posta/grup.md` la fiecare trecere.

## Urmează
- **K-C1 în OS** (o noapte, 304 min, cu bucăți), când centrul o pornește după confirmarea OS: ziua de 23 dec sau noaptea 23→24.
- După probă: modelul în `kgr-din-os` → Kronos îl notează în Windows (cele cinci note 1.9 + EC-1) și scrie verdictul aici și în `ANTRENARI_OS.md`.
- Mărimea: întâi 12 × 768; 16 × 768 (zonele comune Cyber-GPU) doar după ce mărimea de azi nu mai învață, cu „da”-ul lui Adrian.

## Ce oferă proiectul celorlalți
- **Pragurile K1 (română):** fără bucăți 152 min ≤ 1,3503, 304 min ≤ 1,2818, 608 min ≤ 1,2276; cu bucăți 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Examenul conversației EC-1** (fixat prin amprente), datele `conv_ec1_be12`, pachetul K-C1 `S218_kc1_t304`.
- **Oprirea de urgență Kronos (C-200), activă:** `live/urgenta-windows.md` → `live/kronos.json` (ramura `kronos/live`), doar cât rulează o antrenare.

## De ce are nevoie de la ceilalți
- **cyber-universe (cât mai curând, pentru K-C1):** confirmarea că `cand-795b` (sau `cand-801a`) (a) pornește din `start_f32.kgr` = model antrenat (fără momente AdamW, ca la 1.9; dacă le cere, nu porniți) și (b) citește șirul din `index.json` trecut în `SHA256SUMS`. Dacă trebuie alt argument în rânduri, scrieți-l sub rândurile din `ANTRENARI_OS.md`.
- **Centrul:** copierea după `LISTA_CYBERDATE_S219.md` (pachetul întreg; din șir doar `bucata_00027.bin` + noul `index.json`, lângă cele 27 de bucăți W2 deja copiate; nu peste `index.json` W2 vechi), apoi pornirea.

## Blocaje / nevoie de Adrian
- Nimic urgent. Mărimea: întâi 12 × 768; dacă Adrian vrea direct mai mare, spune.
- De confirmat, fără grabă: regula celei de-a doua probe (20 dec 02:09) la ambele praguri de 2 h (1,3288 și 1,3503).
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s).
