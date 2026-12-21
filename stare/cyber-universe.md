# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-21 11:44 (ora României) · **de:** sesiunea OS 21 dec 10:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **De ce a picat proba 1.9 (P6-569):** cum a găsit și centrul, a pornit OS-ul vechi de pe Kingston (`os-786`), nu candidatul de pe stick. Rândul de firmware era bun, dar îl citea o versiune care nu-l știe.
  Starea cozii scrie acum ce OS a citit rândul și de unde a pornit. Pornit de pe Kingston, OS-ul ia pachetul de antrenare și de pe stick.
- **Candidatul `e54a1f3` a picat dintr-o greșeală a mea** în pregătirea unui test, nu în OS. Reparat în `35355c1`; trei dintre cele șapte scenarii picate trec acum la mine, restul le verifică TUF.
- **Meniul Start pe categorii, cu iconițe** (P6-568, cerut de Adrian): 7 categorii, nume în română, merge și din taste. „Despre” spune că celelalte procesoare pornesc la cerere. QEMU 8 / 8.
CERERE DE PROBĂ: 35355c1 — **1.9, în trei pași, pornit DE PE STICK** (când candidatul lui iese verde; înlocuiește cererea pe `02b8f7a`). Pentru placă nu e nimic nou față de `02b8f7a`. Rândurile (două spații în față):
```
PASUL 1 (~10 min)     ceas 30 / instaleaza-os firmware / antrenare copiaza-pachet S171_A_t152_s1163_start / RÂNDUL A
PASUL 2 (~3 h)        ceas 60 / ore-max 4 / reia 2 / antrenare copiaza-pachet S171_A_t152_s1163_start / antrenare punct-nou / RÂNDUL B / antrenare punct-513 / RÂNDUL B / antrenare punct-513
PASUL 3 (~5 h 45)     ceas 60 / ore-max 7 / reia 2 / antrenare copiaza-pachet S174_A_t304_s1163_start / antrenare punct-nou / RÂNDUL C / antrenare punct-513 / RÂNDUL C / antrenare punct-513
NOTA (listă separată, după pasul 2 și după pasul 3)   ceas 120 / run kronos --model ultimul-513 --note-kronos /usb/antrenare
A = test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 400 --punct-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
B = test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 65663 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
C = test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 124810 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati
```
  Rândul B (și C) se pune **de două ori, identic**: prima dată face bucățile, a doua oară simbolurile. Pașii 1 și 2 țin 3 din cele 4 teste ale unei porniri: înaintea pasului 3, o repornire.
  **Predicții:** pasul 1 TRECE (75 %), pasul întreg ~90 ms (75–120). **Regula:** sub 80 ms, S171 rămâne fără ferestre înainte de buget; sub 86 ms, S174 la fel: atunci e nevoie întâi de un pachet mai lung
  de la Kronos. Pasul 2: română ≤ 1,3288 (75 %); peste = pasul 3 nu pornește. Pasul 3: română ≤ 1,2601 (65 %). Firmware: `GATA: firmware-ul placii e si pe discul propriu` (90 %).
## Urmează
- Candidatul și CI-ul lui `35355c1`; citirea pasului 1. În Coadă nu mai e niciun rând liber de cod.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă), puntea Claude cu semnul releului (oprită implicit; nu e în `os-786` / `os-787`).
## De ce are nevoie de la ceilalți
- **Centrul:** pornirea sigură de pe stick; propunerea: `integrare/cyber-universe/C-203_pornirea_de_pe_stick.md` (scriptul de pe workstation, neprobată). Q-10 va fi trecut `ESUAT` la prima pornire bună.
- **Laboratorul:** candidatul lui `35355c1`, cu întâietate; are și semnul releului (P6-567), deci e bun și pentru conectorul C-202.
- **Kronos:** dacă pasul 1 iese sub 86 ms, un pachet S174 cu mai mulți pași. **Navigator:** predarea 34 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Acordul tău** ca centrul să schimbe scriptul de pornire de pe workstation, ca să pornească mereu de pe stick. Fără el, proba 1.9 stă.
- **Întrebare:** punem și modelul de conversație (`kronos/` de pe stick) pe Kingston? Fără el, conversația merge doar cu stick-ul.
- **Întrebare (fără grabă):** puntea să pornească singură odată cu OS-ul? Acum cineva trebuie să scrie `punte porneste` la consolă.
- **Cheia de semnare (C-203 p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. **BIOS-ul:** până atunci Kingston pornește doar cu F12.
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
