# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-20 10:12 (ora României) · **de:** sesiunea OS 08:35, continuată cu Adrian de față.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **`os-786` e publicat** (CI 786 verde, 09:28; codul `5ab06b2`). Sumele fișierelor sunt bune, iar arhiva pentru stick are aceleași fișiere ca Release-ul.
- **Puntea Claude ↔ OS (C-202), pasul a e gata** (P6-559, `c52747f`): uneltele, gărzile și protocolul MCP, 18 probe din 18. Nu e legată de nimic în OS și nu are rețea.
  Nopțile: 7 din 7, deci C-203 p. 1 e gata. Nimic nou pentru placă.
GATA DE TEST: os-786 — pentru K-1; față de `os-778`: Kronos pornit din OS, cheile și pe SSD, al doilea model păstrat, raportul listei cu sfârșitul păstrat.
CERERE DE PROBĂ: 5ab06b2 = `os-786` — **K-1 (C-203 p. 5), ÎN CURS:** Q-6 pornit 10:04 (antrenarea, ~2 h 45), apoi Q-7 (notele, ~1 h 40). Nimic de schimbat la ele.
  Așteptat: `GATA` 90 %; româna ≤ 1,3503 (90 %); modelul primit în Windows fără completare (90 %). A doua probă, dacă e nevoie: aceleași rânduri, același `os-786`.
CERERE DE PROBĂ: 5ab06b2 = același `os-786` — **OS-ul și cheile pe Kingston (C-203 p. 4), ~10 min, doar cu Adrian de față, nu între nopți.**
  Pe stick: `hub/permite-disc`; `teste.txt` = `ceas 10` / `instaleaza-os` / `instaleaza-os scrie`. Așteptat: `cheile care merg si pe disc: github.token, hub/…`, apoi `GATA: … e pe discul propriu` (90 %).
  Apoi, din meniul de pornire al BIOS-ului, Kingston, cu stick-ul scos: `fs: /usb: OS-ul e pornit de pe discul propriu` (60 %: BIOS-ul poate să nu arate o partiție de tip „date”) și ascultă hub-ul.
## Urmează
- C-202 pasul b: legătura din OS spre releu, oprită implicit, în QEMU; rezultatul lui K-1.
PREDARE → laborator-tuf: C-202, partea releului — OAuth (claude.ai cere doar adresa), calea `/mcp` și locul `GET /punte`; nota: `integrare/cyber-universe/C-202_puntea_plan.md` §2 și §7; nimic pentru placă. Cheia în adresă nu se folosește.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă).
## De ce are nevoie de la ceilalți
- **Laboratorul:** bancul de candidați pare oprit (ultimul: `cand-766c`, 19 dec); de văzut `cyber-candidat.timer`. Plus predarea de mai sus.
- **Centrul:** un cuvânt despre semnul de pe releu. **Navigator:** predarea 30 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare:** firmware-ul NVIDIA, azi „doar pe stick”, îl punem și pe SSD? Fără el și fără textele de examen, OS-ul pornit fără stick ascultă hub-ul, dar nu poate folosi placa. Până răspunzi, rămâne pe stick.
- **De știut:** după instalare, scoaterea stick-ului nu mai oprește ce permit cheile; oprirea rămâne `live/urgenta.md`. Partiția se vede și din Windows, deci și tokenul.
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows; coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **Cheia de semnare (p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie.
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi`; `permite-rotire` (abia pe o versiune cu `e0221df`); tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
