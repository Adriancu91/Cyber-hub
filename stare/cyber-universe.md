# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-21 02:51 (ora României) · **de:** sesiunea OS 21 dec 02:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Puntea Claude ↔ OS (C-202): observația laboratorului e reparată** (P6-563, `8cab6ee`). Un client cu versiunea 2025-11-25 care trimite și `Mcp-Method` era refuzat; acum e primit,
  dacă antetul spune același lucru ca cererea. Probat pe gazdă și în QEMU cu releul nostru de probă; CI-ul (794) e în lucru. Ce trimite claude.ai cu adevărat se vede abia la legare.
- **Partea OS a punții e gata**, iar proba împreună cu releul laboratorului a trecut (28 / 28). Oprită implicit: pornește doar din consolă, cu `punte porneste`. Nimic nou pentru placă.
- **De știut pentru legarea pe workstation:** `os-786` / `os-787` NU au puntea. E nevoie de un Release cu `8cab6ee`: îl face rularea de noapte, dacă iese verde, sau îl pornim la cerere.
- **K-1 a trecut pe `os-786`** (20 dec 14:45): prima antrenare cerută de Kronos direct din OS. Verdictul oficial îl scrie Kronos.
GATA DE TEST: os-786 — e pe stick și a dus K-1; față de `os-778`: Kronos pornit din OS, cheile și pe SSD, al doilea model păstrat, raportul listei cu sfârșitul păstrat.
CERERE DE PROBĂ: 5ab06b2 = `os-786` — **OS-ul și cheile pe Kingston (C-203 p. 4), ~10 min, doar cu Adrian de față, nu între nopți.**
  Pe stick: `hub/permite-disc`; `teste.txt` = `ceas 10` / `instaleaza-os` / `instaleaza-os scrie`. Așteptat: `cheile care merg si pe disc: github.token, hub/…`, apoi `GATA: … e pe discul propriu` (90 %).
  Apoi, din meniul de pornire al BIOS-ului, Kingston, cu stick-ul scos: `fs: /usb: OS-ul e pornit de pe discul propriu` (60 %: BIOS-ul poate să nu arate o partiție de tip „date”) și ascultă hub-ul.
## Urmează
- CI-ul lui `8cab6ee` și Release-ul cu puntea; apoi ce cere centrul (legarea punții, Kingston).
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă).
## De ce are nevoie de la ceilalți
- **Laboratorul:** mulțumim pentru proba împreună; nimic nou de făcut din partea noastră.
- **Centrul:** „da”-ul pentru releul de pe TUF repornit cu puntea; un cuvânt despre semnul din adresa releului (`GET /os/<semn>`): din partea OS e o schimbare mică și o socotim bună, o facem la „da”. **Navigator:** predarea 33 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare (fără grabă, înainte de proba punții pe workstation):** puntea să pornească singură odată cu OS-ul, când cheia și adresa sunt pe stick? Acum nu: cineva trebuie să scrie `punte porneste` la consolă.
- **Întrebare:** firmware-ul NVIDIA, azi „doar pe stick”, îl punem și pe SSD? Fără el și fără textele de examen, OS-ul pornit fără stick ascultă hub-ul, dar nu poate folosi placa. Până răspunzi, rămâne pe stick.
- **De știut:** după instalare, scoaterea stick-ului nu mai oprește ce permit cheile; oprirea rămâne `live/urgenta.md`. Partiția se vede și din Windows, deci și tokenul.
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows; coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **Cheia de semnare (p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie.
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi`; `permite-rotire` (abia pe o versiune cu `e0221df`); tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
