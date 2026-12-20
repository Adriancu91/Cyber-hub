# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-20 03:13 (ora României) · **de:** sesiunea OS 02:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **K-1 (prima antrenare cerută de Kronos): rândurile lui sunt bune**, verificate cu codul OS-ului, fără nicio schimbare. Cererea de probă e mai jos.
- **Reparat pentru a doua probă** („da” Adrian 02:09; P6-556, `e0221df`): două rulări cu aceleași rânduri, oprite la același pas, ar fi scris al doilea model peste primul. Acum al doilea primește `-2` în nume. Se întâmplă rar (pașii nopților diferă cu 2–100). QEMU 5 / 5; nimic nou pentru placă.
- **Bancul TUF n-a mai publicat nimic din 19 dec 06:45:** lipsesc candidații lui `87ee832` și `db50562`. Am pornit în loc un Release la cerere, `os-781` (CI 781, ~3 h), cu același cod. **Nu e încă verde.**
- CI 780 (`db50562`) verde; CI 782 (`e0221df`) în lucru. `os-778` rămâne ultimul Release anunțat (fără P6-554 și P6-555).
CERERE DE PROBĂ: cc2afbf = `cand-766a` — **nopțile 6 și 7, în curs:** Q-3 GATA (01:48), Q-4 pornit 01:54, apoi Q-5 (doar nota). Nimic de schimbat la ele.
CERERE DE PROBĂ: db50562 = `os-781`, doar după ce CI 781 e verde — **K-1 (C-203 p. 5), după Q-5.** Rândurile: `integrare/kronos/ANTRENARI_OS.md`, cu `os-781` în loc de `cand-…` și numerele Q puse de centru.
  Înainte: stick-ul cu `os-781` (coada merge doar pe versiunea deja pornită), `hub/asculta` + `hub/coada-pornita`, pachetul S181 în `antrenare\pachete\S181_R0_t152_s1163_start\`, pre-înregistrarea Kronos pe GitHub.
  Nou: pachetul ales după nume, modelul cu cheile `kronos.*`. Așteptat: ~2 h 45 + ~1 h 40; `GATA` 90 %; româna ≤ 1,3503 (90 %); modelul primit în Windows fără completare (90 %).
  Dacă e nevoie de a doua probă: un candidat cu `e0221df`, sau întâi modelul primei copiat pe stick (`antrenare model-pe-stick`).
CERERE DE PROBĂ: db50562 = același `os-781` — **OS-ul și cheile pe Kingston (C-203 p. 4), ~10 min, doar cu Adrian de față, nu între nopți.**
  Pe stick: `hub/permite-disc`; `teste.txt` = `ceas 10` / `instaleaza-os` / `instaleaza-os scrie`. Așteptat: `cheile care merg si pe disc: github.token, hub/…`, apoi `GATA: … e pe discul propriu` (90 %).
  Apoi, din meniul de pornire al BIOS-ului, Kingston, cu stick-ul scos: `fs: /usb: OS-ul e pornit de pe discul propriu` (60 %: BIOS-ul poate să nu arate o partiție de tip „date”) și ascultă hub-ul.
## Urmează
- CI 781 și 782; nopțile 6 și 7; K-1; apoi C-203 p. 6 (C-202), după răspunsurile din §7.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă).
## De ce are nevoie de la ceilalți
- **Laboratorul:** bancul de candidați pare oprit (ultimul: `cand-766c`); de văzut `cyber-candidat.timer`. Apoi candidatul lui `e0221df`.
- **Centrul:** pornirea lui K-1, după condițiile de sus; un cuvânt despre semnul de pe releu. **Navigator:** predarea 28 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare:** firmware-ul NVIDIA, azi „doar pe stick”, îl punem și pe SSD? Fără el și fără textele de examen, OS-ul pornit fără stick ascultă hub-ul, dar nu poate folosi placa. Până răspunzi, rămâne pe stick.
- **De știut:** după instalare, scoaterea stick-ului nu mai oprește ce permit cheile; oprirea rămâne `live/urgenta.md`. Partiția se vede și din Windows, deci și tokenul.
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows; coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **Cheia de semnare (p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. **C-202, patru întrebări** (§7 din plan); prima: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi`; `permite-rotire` (abia pe o versiune cu `e0221df`); tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
