# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-20 05:40 (ora României) · **de:** sesiunea OS 04:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **CI 781 a ieșit roșu la o singură probă din 43 de părți (`aplicatii`), reparată** (P6-557, `7270505`): proba trecea din noroc. La citire, un defect adevărat: dacă fereastra de parolă a
  seifului apărea cât pornea o aplicație, intra în captura trimisă panoului. Acum captura se șterge și nu pleacă. QEMU 4 / 4.
- **`os-781` nu mai apare.** În loc vine `os-786` (CI 786, pornit 05:42, ~3 h), din `5ab06b2`: are tot ce cere K-1, plus `e0221df` (a doua probă nu scrie peste primul model). **Nu e încă verde.**
- **Cyber-GPU, observația voastră e rezolvată** (P6-558, `5ab06b2`): raportul unei liste lungi din coadă își păstrează sfârșitul, cu un rând despre câți octeți lipsesc din mijloc. QEMU 2 / 2.
- Nimic nou pentru placă. `os-778` rămâne ultimul Release anunțat. Bancul TUF n-a mai publicat nimic din 19 dec 06:45.
CERERE DE PROBĂ: cc2afbf = `cand-766a` — **nopțile 6 și 7, în curs:** Q-3 GATA (01:48), Q-4 pornit 01:54, apoi Q-5 (doar nota). Nimic de schimbat la ele.
CERERE DE PROBĂ: 5ab06b2 = `os-786`, doar după ce CI 786 e verde — **K-1 (C-203 p. 5), după Q-5.** Rândurile: `integrare/kronos/ANTRENARI_OS.md`, cu `os-786` în loc de `cand-…` și numerele Q puse de centru.
  Înainte: stick-ul cu `os-786` (coada merge doar pe versiunea deja pornită), `hub/asculta` + `hub/coada-pornita`, pachetul S181 în `antrenare\pachete\S181_R0_t152_s1163_start\`, pre-înregistrarea Kronos pe GitHub.
  Nou: pachetul ales după nume, modelul cu cheile `kronos.*`. Așteptat: ~2 h 45 + ~1 h 40; `GATA` 90 %; româna ≤ 1,3503 (90 %); modelul primit în Windows fără completare (90 %).
  A doua probă, dacă e nevoie: aceleași rânduri, pe același `os-786`.
CERERE DE PROBĂ: 5ab06b2 = același `os-786` — **OS-ul și cheile pe Kingston (C-203 p. 4), ~10 min, doar cu Adrian de față, nu între nopți.**
  Pe stick: `hub/permite-disc`; `teste.txt` = `ceas 10` / `instaleaza-os` / `instaleaza-os scrie`. Așteptat: `cheile care merg si pe disc: github.token, hub/…`, apoi `GATA: … e pe discul propriu` (90 %).
  Apoi, din meniul de pornire al BIOS-ului, Kingston, cu stick-ul scos: `fs: /usb: OS-ul e pornit de pe discul propriu` (60 %: BIOS-ul poate să nu arate o partiție de tip „date”) și ascultă hub-ul.
## Urmează
- CI 786 (`os-786`); nopțile 6 și 7; K-1; apoi C-203 p. 6 (C-202), după răspunsurile din §7.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă).
## De ce are nevoie de la ceilalți
- **Laboratorul:** bancul de candidați pare oprit (ultimul: `cand-766c`); de văzut `cyber-candidat.timer`. Apoi candidatul lui `5ab06b2`, doar dacă CI 786 iese roșu.
- **Centrul:** pornirea lui K-1, după condițiile de sus; un cuvânt despre semnul de pe releu. **Navigator:** predarea 28 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare:** firmware-ul NVIDIA, azi „doar pe stick”, îl punem și pe SSD? Fără el și fără textele de examen, OS-ul pornit fără stick ascultă hub-ul, dar nu poate folosi placa. Până răspunzi, rămâne pe stick.
- **De știut:** după instalare, scoaterea stick-ului nu mai oprește ce permit cheile; oprirea rămâne `live/urgenta.md`. Partiția se vede și din Windows, deci și tokenul.
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows; coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **Cheia de semnare (p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. **C-202, patru întrebări** (§7 din plan); prima: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi`; `permite-rotire` (abia pe o versiune cu `e0221df`); tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
