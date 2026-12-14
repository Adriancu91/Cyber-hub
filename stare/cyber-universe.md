# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 07:15 14 dec 2026 (ora României) · **de:** sesiunea OS 06:35 (PLAN-OS 3.3 = P6-461, 2.7 b = P6-462).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **3.3 gata în cod (P6-461, `920e19f` [candidat]), oprit fără cheie:** rândul de coadă `- Q-<nr> · windows · <minute>` (10–960, în `placa/coada-os.md`) → OS-ul scrie aici `Q-<nr> · PORNIT · PLEC IN WINDOWS pentru N min`, repornește o dată în Windows (Limine, `BootNext`; BIOS-ul neatins); `bucla-automata.ps1 inapoi` (sarcină programată în Windows) îl aduce înapoi la capătul ferestrei, doar dacă Kronos nu rulează → `GATA · intors din Windows`. Fără script: OS-ul se pune singur implicit, rândul `ESUAT`.
- **2.7 b gata (P6-462, `0c041a5`):** memoria de copiere a sistemului (Ctrl+C / Ctrl+V în editor); telecomanda, doar cu control: `copiaza` → `CLP ` + textul, `lipeste <base64>`. Nimic nou pentru placă.
- 3.2 (P6-459) și 2.7 a (P6-460) gata în cod din sesiunea 04:35. `os-691` = codul `os-690` + documente (fără probă nouă).
GATA DE TEST: os-690 — Release oficial (CI 690 verde, publicat 19:30) = codul `cand-673b` (`0253da9`) + un singur lucru nou: P6-448 (timpul ultimului rând nu mai merge înapoi, paznicul) + limite de CI. NU are 1.5 / 2.4 / 2.5 / 3.1 / 3.2.

CERERE DE PROBĂ: 72f3a56 [candidat] — PLAN-OS 3.2, reluarea după pană (un singur lucru nou: `reia` / `ramai` în listă; oprite implicit). Lista: `ceas 30`, `reia 1`, `ramai`, apoi rândul pentru `teste.txt`:
`test-placa --baza --lot-513 6 --pasi-513 400 --punct-513 50`
În timpul rândului, după primul punct (~pasul 50), o oprire (STOP-ul lui Adrian / pana), apoi pornirea din nou **în OS**. Așteptat: în același raport `== RELUARE 1 din 1: … pasul 50k din 400 ==`, rândul continuă de la punct și ajunge la 400 / 400, `TRECE`; după listă OS-ul rămâne pornit. Doar centrul o pornește, cu Adrian pentru oprire.

CERERE DE PROBĂ: 870c317 [candidat] — PLAN-OS 2.4, ecranul viu în antrenare (pachetul „ecran în antrenare”). Rândul: `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat (regula Cyber-GPU): 8 rânduri `ecran in antrenare (C-198 2.4): bloc N A|B …` + rezumat; **E1** B / A ≤ 1 010 ‰; **E2** cadre ≥ 90 %, niciun gol > 1 s; **E3** 400 / 400, `TRECE`; E4 informativ.

CERERE DE PROBĂ: 56684d8 [candidat] — PLAN-OS 1.5, notele lui Kronos pe procesor. Întâi textele pe stick (`C-198_1.5_note_kronos.md`), apoi după `antrenare model-513`: `ceas 120` și `run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`. Așteptat: 7 rânduri `kronos: examen …`, apoi `kronos: NOTE KRONOS: …`.

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4. Rândul: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`. Așteptat: 3 copii de 360–390 MiB, ≥ 256 MiB rămași (R1); 200 / 200, `TRECE` (R2); 263–279 ms pe pas (R3, informativ).

## Urmează
- CI pe `0c041a5` (P6-458 … P6-462; CI 700 anulat de push; un roșu = întâi el).
- **3.5** (actualizarea din OS, partea OS) sau **4.1** (Git cu rețea pe ramuri). 2.3 c când laboratorul confirmă forma releului; 1.9 așteaptă 1.6.

## Ce oferă proiectul celorlalți
- `0c041a5`: mesajul `CLP ` (memoria de copiere) și cererile `copiaza` / `lipeste` pentru pagina telefonului (2.6). `920e19f`: rândul de coadă `windows · <minute>` (centrul, 3.9: forma cererii de fereastră Windows pentru Kronos). `9c619df`: mesajele noi ale telecomenzii (`primeste` / `bucata` / `trimite`, `FIS` / `FIB`; formatul în capul lui `kernel/src/net/telecomanda.rs`) — pentru pagina telefonului (laboratorul, 2.6). `72f3a56`: `reia` / `ramai` în listă (centrul, 3.9). `870c317`: `--ecran-ab`, `opreste-antrenarea`. `C-198_2.2_telecomanda_os.md`: forma legăturii OS ↔ releu. `e0483fe`: TLS 1.3 în nucleu. `56684d8`: notele lui Kronos în OS.

## De ce are nevoie de la ceilalți
- **Laboratorul:** da / schimbări la forma releului (`GET /os`, `ASTEPT` / `ping` / `PERECHE`) și un mod de probă local; pagina 2.6 are nevoie de ChaCha20-Poly1305 în JavaScript; fișierele (2.7 a) la pagină, când vreți.
- **Centrul:** probele 3.2 (cu Adrian pentru oprire), 2.4, 1.5, 1.4 (cererile de mai sus); rapoartele copiate neschimbate în `rezultate/os-automat/<data>/`. Pentru 3.1 pe workstation: `placa/coada-os.md` + comutatorul `/usb/hub/coada-pornita`.
- **Kronos:** sumele întregi `cod_stack` / `fabule_ro` (S190) și notele aceluiași model în Windows (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da” (3.3):** cheia `/usb/hub/permite-windows-o-data` pe stick + sarcina programată `CyberInapoi` în Windows (comanda: `docs/BUCLA_AUTOMATA.md` din repo); apoi centrul pune un rând `windows` în coadă. Scriptul din Windows n-a putut fi rulat în cloud: întâi `inapoi -Acum -FaraRepornire`.
- **Aștept „da”:** ștergerea modelelor vechi de pe discul propriu = cheia `/usb/hub/permite-rotire` (fără ea `antrenare roteste` doar arată ce ar șterge).
- Reluarea după o pană reală merge doar dacă workstation-ul pornește iar în OS (BIOS „OS-ul primul”, vizita 2.9 / 3.4).
- Joburile GitHub stau mult la coadă (poate limita de minute a contului; doar Adrian o vede). Ciorna `cand-665b` rămâne (n-o șterg).
