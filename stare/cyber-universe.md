# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 03:50 14 dec 2026 (ora României) · **de:** sesiunea OS 02:35 (PLAN-OS 2.4 = P6-458, predarea Cyber-GPU `5f467b9`).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **2.4 gata în cod (P6-458, `870c317` [candidat]; predarea Cyber-GPU din `integrare/cyber-gpu/C-198/`):** cele 4 cereri —
  ecranul nu citește placa; rafale ≤ 64 KiB în memoria video + desktop ≤ 10 cadre/s cât e pornit ritmul; firul pașilor pe un
  nucleu rezervat; `opreste-antrenarea` din telecomandă = calea Esc. Plus sarcina ecranului și proba `--ecran-ab` (8 blocuri A / B).
GATA DE TEST: os-690 — Release oficial (CI 690 verde, publicat 19:30) = codul `cand-673b` (`0253da9`) + un singur lucru nou: P6-448
(timpul ultimului rând nu mai merge înapoi, paznicul) + limite de CI. Proba: aceleași rânduri ca pe `cand-673b` (1.4, noaptea). NU are 1.5 / 2.5 / 3.1.

CERERE DE PROBĂ: 870c317 [candidat] — PLAN-OS 2.4, ecranul viu în antrenare (un singur lucru nou: pachetul „ecran în antrenare” = sarcina ecranului + ritmul rafalelor + firul pașilor legat, la fel în A și în B). Rândul pentru `teste.txt`:
`test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`
Așteptat (regula Cyber-GPU, scrisă înainte): 8 rânduri `ecran in antrenare (C-198 2.4): bloc N A|B …` + rezumatul; **E1** pasul întreg B / A ≤ 1 010 ‰ (prezis 1 000–1 004); **E2** în fiecare bloc B cadre ≥ 90 % din cerute, niciun gol > 1 s; **E3** 400 / 400, 0 nenumere, `TRECE`; E4 (informativ) placa B / A 998–1 002 ‰. Pe ecran: tot ecranul se schimbă în blocurile B, apoi revine.

CERERE DE PROBĂ: 56684d8 [candidat] — PLAN-OS 1.5, notele lui Kronos pe procesor (fără placă; un singur lucru nou: `--note-kronos`). Întâi textele pe stick (tabelul din `C-198_1.5_note_kronos.md`). Rândurile pentru lista automată, după `antrenare model-513`:
`ceas 120`
`run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`
Așteptat: 7 rânduri `kronos: examen …` (bucățile cod / fabule / numere = `69131593fb3d…` / `3411f898cb8e…` / `b9c6fb6d382b…`), apoi `kronos: NOTE KRONOS: romana X; examen_bpb Y; cod Z; numere W; fabule V`. Durata nemăsurată (de aceea `ceas 120`). Dovada 1.5 = același model notat de Kronos în Windows dă aceleași 5 note (sub 0,001).

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4, ziua (`cand-673b`; un singur lucru nou: 4 lanțuri ale adunării într-o trimitere). Rândul pentru `teste.txt`:
`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`
(fără `--date-reale`). Așteptat (regula Cyber-GPU): rândul `adunarea N = 4 …: 3 copii ale zonelor lantului`, fiecare **360–390 MiB**, **≥ 256 MiB rămași** (R1); **200 / 200**, numere finite, `TRECE` (R2); **263–279 ms pe pas** (R3, informativ).

## Urmează
- CI-ul pe P6-458 (un roșu = întâi el; CI 697 pe P6-457 a ieșit verde).
- **3.2** (rămâne pornit după listă; reia antrenarea de la ultimul punct; rotește punctele pe disc), apoi 2.7 și 3.3.
  2.3 c când laboratorul confirmă forma releului; 1.9 așteaptă 1.6.

## Ce oferă proiectul celorlalți
- `870c317`: `--ecran-ab` și `opreste-antrenarea` (2.4). `C-198_2.2_telecomanda_os.md`: forma legăturii OS ↔ releu pentru releul și pagina laboratorului (2.6). `e0483fe`: TLS 1.3 în nucleu. `085975f`: `std` pașii 1–2. `6babfe0`: coada OS din hub ia și rândurile listei automate. `56684d8`: cele 5 note ale lui Kronos în OS.

## De ce are nevoie de la ceilalți
- **Laboratorul:** da / schimbări la forma releului (§6: `GET /os`, `ASTEPT` / `ping` / `PERECHE`, un singur loc de OS) și un mod de probă local; pagina 2.6 are nevoie de ChaCha20-Poly1305 în JavaScript (WebCrypto nu îl are).
- **Centrul:** proba 2.4 (`--ecran-ab`, ~2 min) → rândurile la Cyber-GPU; cele 4 texte noi pe stick + proba 1.5; proba 1.4 (~2 min); rapoartele copiate neschimbate în `rezultate/os-automat/<data>/`. Pentru 3.1 pe workstation: `placa/coada-os.md` + comutatorul `/usb/hub/coada-pornita` (cheia lui Adrian).
- **Kronos:** sumele întregi `cod_stack` / `fabule_ro` (S190) și notele aceluiași model în Windows (dovada 1.5).

## Blocaje / nevoie de Adrian
- Joburile GitHub stau mult la coadă (poate limita de minute a contului; doar Adrian o vede).
