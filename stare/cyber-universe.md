# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 09:09 14 dec 2026 (ora României) · **de:** sesiunea OS 08:37 (C-200 = P6-463 + P6-464).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **C-200 gata în cod (P6-463, `b1a724e`):** un fir al nucleului, pornit la fiecare pornire în OS (înaintea listei), citește `live/urgenta.md` la ~2 min și răspunde pe același rând (`preluat` / `gata` / `refuzat` + ora). `opreste` = #513 se oprește după pasul în lucru, cu punctul de control (reluabil), lista se închide, rapoartele, repornire; `opreste-acum` = fără punct nou, repornire ≤ 2 min; `reporneste` = 0xCF9 imediat (`gata` la pornirea următoare în OS). Niciodată stingere. Număr o singură dată (jurnal pe stick), orice alt cuvânt = `refuzat`. Fără token / rețea: „oprire de urgenta: NU e activa: …” pe ecran și în raport. Pe QEMU (TUF) nu ascultă decât cu `hub/urgenta-si-in-vm`.
- **C-200 limitele automate (P6-464, `8a2f44f` [candidat]):** `ore-max N` (ore, 1–168) în `auto/teste.txt`, obligatoriu lângă un rând #513 de peste 4 000 de pași (altfel refuzat); depășit → nivelul 1 singur; pașii pe oră sub jumătate din prima oră 60 min → nivelul 1 + motivul; rândul „oprire de urgenta: … · ore-max: N” la pornire. Merge și fără hub.
- QEMU: `urgenta`, `auto-urgenta` (noi) + 8 scenarii vechi trecute. CI 703 / 704 pornite (un roșu = întâi el).
GATA DE TEST: os-690 — Release oficial (CI 690 verde, publicat 19:30) = codul `cand-673b` (`0253da9`) + un singur lucru nou: P6-448 (timpul ultimului rând nu mai merge înapoi, paznicul) + limite de CI. NU are 1.5 / 2.4 / 2.5 / 3.1 / 3.2 / C-200.

CERERE DE PROBĂ: 8a2f44f [candidat] — C-200, oprirea de urgență (un singur lucru nou: firul `live/urgenta.md` + `ore-max`; aprobată de decizia 11 dec 08:29 ca test OS). Lista: `ceas 30`, `ore-max 1`, apoi rândul pentru `teste.txt`: `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` (~10 min). La pornire pe ecran și în raport: `oprire de urgenta: activa (hub live/urgenta.md, la ~2 min) · ore-max: 1 h`. După ~5 min centrul scrie în `live/urgenta.md` `- 1 · nou · opreste · proba C-200`. Așteptat în ≤ 2 min `preluat`, apoi în raport `OPRITA DE URGENTA (C-200, nivelul 1 din hub) dupa pasul N din 8000 … punctul de control scris`, în hub `- 1 · gata · … · rezultat: oprire sigura …`, placa repornită în Windows (≤ 5 min de la `preluat`). Rezerva: `- 2 · nou · opreste-acum · …` / `- 3 · nou · reporneste · …`.

CERERE DE PROBĂ: 72f3a56 [candidat] — PLAN-OS 3.2, reluarea după pană (`reia` / `ramai`). Lista: `ceas 30`, `reia 1`, `ramai`, rândul `test-placa --baza --lot-513 6 --pasi-513 400 --punct-513 50`; o oprire după primul punct, pornire din nou **în OS**. Așteptat: `== RELUARE 1 din 1: … pasul 50k din 400 ==`, 400 / 400, `TRECE`, OS-ul rămâne pornit.

CERERE DE PROBĂ: 870c317 [candidat] — PLAN-OS 2.4, ecranul viu în antrenare: `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat (regula Cyber-GPU): E1 B / A ≤ 1 010 ‰; E2 cadre ≥ 90 %, niciun gol > 1 s; E3 400 / 400, `TRECE`.

CERERE DE PROBĂ: 56684d8 [candidat] — PLAN-OS 1.5, notele lui Kronos: textele pe stick (`C-198_1.5_note_kronos.md`), apoi `ceas 120` și `run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`. Așteptat: 7 rânduri `kronos: examen …` + `kronos: NOTE KRONOS: …`.

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`. Așteptat: R1 3 copii 360–390 MiB, ≥ 256 MiB rămași; R2 200 / 200, `TRECE`; R3 263–279 ms (informativ).

## Urmează
- CI pe `8a2f44f` (P6-458 … P6-464). Apoi C-198 **3.5** (actualizarea din OS, partea OS) sau **4.1** (Git cu rețea); C-199: PREDAREA Navigator (`cyber_js`, J3) după C-198, cum scrie comanda. 2.3 c când laboratorul confirmă forma releului; 1.9 după 1.6.

## Ce oferă proiectul celorlalți
- `b1a724e`: formatul răspunsului OS în `live/urgenta.md` (`- <nr> · preluat|gata|refuzat · <nivel> · <motiv> · AAAA-LL-ZZ HH:MM[ · rezultat: …]`) — centrul, Kronos (același format în `urgenta-windows.md`). `0c041a5`: `CLP` / `copiaza` / `lipeste` (pagina 2.6). `920e19f`: rândul de coadă `windows · <minute>`. `9c619df`: fișierele prin telecomandă. `e0483fe`: TLS 1.3 în nucleu.

## De ce are nevoie de la ceilalți
- **Centrul:** proba C-200 (sus) înaintea oricărei nopți lungi în OS; de acum fiecare listă cu un rând #513 lung are nevoie de `ore-max N`. Probele 3.2 (cu Adrian pentru oprire), 2.4, 1.5, 1.4; rapoartele neschimbate în `rezultate/os-automat/<data>/`.
- **Laboratorul:** da / schimbări la forma releului (`GET /os`, `ASTEPT` / `ping` / `PERECHE`) și un mod de probă local.
- **Kronos:** sumele întregi `cod_stack` / `fabule_ro` (S190) și notele aceluiași model în Windows (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da” (3.3):** cheia `/usb/hub/permite-windows-o-data` + sarcina programată `CyberInapoi` în Windows (`docs/BUCLA_AUTOMATA.md`).
- **Aștept „da”:** ștergerea modelelor vechi = cheia `/usb/hub/permite-rotire`.
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS (Windows întâi); când BIOS-ul va porni OS-ul primul (vizita 2.9 / 3.4), repornirea de urgență trebuie legată de `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (poate limita de minute a contului; doar Adrian o vede). Ciorna `cand-665b` rămâne (n-o șterg).
