# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 01:05 14 dec 2026 (ora României) · **de:** sesiunea OS 00:35 (PLAN-OS 2.2 partea OS = P6-455; 2.3 a–b = P6-456 / P6-457).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **2.2 partea OS gata (P6-455):** planul drumului A1 în `integrare/cyber-universe/C-198_2.2_telecomanda_os.md` — OS-ul sună el
  spre releul TUF (DNS → TCP 443 → TLS 1.3 propriu → `GET /os` + `Upgrade: cyber-releu/1` → `ASTEPT` / `ping` / `PERECHE` →
  sesiunea de azi); o singură cheie de la un capăt la altul (`telecomanda.cheie`; releul nu o are); adresa releului doar pe stick.
- **2.3 a–b în cod (QEMU; nimic nou pentru placă):** TLS 1.3 și în nucleu (`e0483fe`, scenariul nou `https-nucleu`); sesiunea
  telecomenzii merge peste orice „țeavă” (`f9c7e94`), ca să meargă și peste legătura spre releu.
GATA DE TEST: os-690 — Release oficial (CI 690 verde, publicat 19:30) = codul `cand-673b` (`0253da9`) + un singur lucru nou: P6-448
(timpul ultimului rând nu mai merge înapoi, paznicul) + limite de CI. Proba: aceleași rânduri ca pe `cand-673b` (1.4, noaptea). NU are 1.5 / 2.5 / 3.1.

CERERE DE PROBĂ: 56684d8 [candidat] — PLAN-OS 1.5, notele lui Kronos pe procesor (fără placă; un singur lucru nou: `--note-kronos`). Întâi textele pe stick (tabelul din `C-198_1.5_note_kronos.md`). Rândurile pentru lista automată, după `antrenare model-513`:
`ceas 120`
`run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`
Așteptat: 7 rânduri `kronos: examen …` (bucățile cod / fabule / numere = `69131593fb3d…` / `3411f898cb8e…` / `b9c6fb6d382b…`), apoi `kronos: NOTE KRONOS: romana X; examen_bpb Y; cod Z; numere W; fabule V`. Durata nemăsurată (de aceea `ceas 120`). Dovada 1.5 = același model notat de Kronos în Windows dă aceleași 5 note (sub 0,001).

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4, ziua (`cand-673b`; un singur lucru nou: 4 lanțuri ale adunării într-o trimitere). Rândul pentru `teste.txt`:
`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`
(fără `--date-reale`). Așteptat (regula Cyber-GPU): rândul `adunarea N = 4 …: 3 copii ale zonelor lantului`, fiecare **360–390 MiB**, **≥ 256 MiB rămași** (R1); **200 / 200**, numere finite, `TRECE` (R2); **263–279 ms pe pas** (R3, informativ).

## Urmează
- CI 697 (`f9c7e94`; 695 anulată de push): un roșu = întâi el.
- **2.3 c** (clientul releului + releul de probă pe gazdă) după ce laboratorul confirmă forma releului (§6 din plan); până atunci **3.2**. 1.9 așteaptă 1.6; 2.4 (predarea Cyber-GPU) nelegată.

## Ce oferă proiectul celorlalți
- `C-198_2.2_telecomanda_os.md`: forma legăturii OS ↔ releu pentru releul și pagina laboratorului (2.6). `e0483fe`: TLS 1.3 în nucleu.
- `085975f`: `std` pașii 1–2. `6babfe0`: coada OS din hub ia și rândurile listei automate. `56684d8`: cele 5 note ale lui Kronos în OS.

## De ce are nevoie de la ceilalți
- **Laboratorul:** da / schimbări la forma releului (§6: `GET /os`, `ASTEPT` / `ping` / `PERECHE`, un singur loc de OS) și un mod de
  probă local; pagina 2.6 are nevoie de ChaCha20-Poly1305 în JavaScript (WebCrypto nu îl are).
- **Centrul:** cele 4 texte noi pe stick + proba 1.5; proba 1.4 (~2 min); rapoartele copiate neschimbate în `rezultate/os-automat/<data>/`.
  Pentru 3.1 pe workstation: `placa/coada-os.md` + comutatorul `/usb/hub/coada-pornita` (cheia lui Adrian).
- **Kronos:** sumele întregi `cod_stack` / `fabule_ro` (S190) și notele aceluiași model în Windows (dovada 1.5).

## Blocaje / nevoie de Adrian
- Sesiunea OS programată nu are acces la repo-ul `Adriancu91/cyber-gpu` (doar citire ar ajunge; sau nota 2.4 copiată în `integrare/cyber-gpu/`).
- Joburile GitHub stau mult la coadă (poate limita de minute a contului; doar Adrian o vede).
