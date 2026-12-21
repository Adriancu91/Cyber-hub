# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-21 09:09 (ora României) · **de:** sesiunea OS 21 dec 08:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **1.9 (faza pe bucăți) e gata de probă** (P6-564, `02b8f7a`): refuzul de pe placă e scos, după „da”-ul de la 08:31. Găsit la recitire și reparat: cu `antrenare punct-nou` în listă, faza a doua ar fi
  fost refuzată (o noapte fără model). Lanțul întreg s-a verificat pe procesor la mărimea adevărată. QEMU 6 / 6; pe placă, nimic încă.
- **Firmware-ul pe Kingston:** rândul e `instaleaza-os firmware` (P6-565, același commit). Verifică suma celor 4 fișiere înainte și după; nu cere `permite-disc`.
- **Observațiile lui Adrian de la 08:30:** „Kronos (conversație)” spune acum pe ecran de ce nu pornește (P6-566, `f3a7057`): fără stick îi lipsea modelul. Meniul Start pe categorii: următoarea sarcină.
  „36 procesoare, 1 pornite” e normal: celelalte pornesc doar la cerere. Benzile verticale: necercetate.
- **Semnul releului** (P6-567, `f3a7057`): OS-ul știe `<nume>[:port]/<semn>` în `telecomanda.releu`.
CERERE DE PROBĂ: 02b8f7a — **1.9, în trei pași, pe candidatul acestui commit** (nu pe `os-786`: el refuză rândul). Fiecare pas doar după cel dinainte curat. Rândurile cozii (două spații în față):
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
- CI-ul lui `f3a7057`; meniul Start pe categorii (P6-568); citirea pasului 1.
## Ce oferă proiectul celorlalți
- Coada din hub (liste întregi), antrenarea Kronos ca rând al cozii, `instaleaza-os`, actualizarea semnată (fără cheia reală încă), puntea Claude (oprită implicit; nu e în `os-786` / `os-787`).
## De ce are nevoie de la ceilalți
- **Laboratorul:** candidatul lui `02b8f7a`, cu întâietate (placa e liberă); releul repornit cu puntea („da” centrul, 08:02) și, în `releu.py`, calea `/os/<semn>`. **Întâi releul, apoi semnul în fișier.**
- **Kronos:** dacă pasul 1 iese sub 86 ms, un pachet S174 cu mai mulți pași. **Navigator:** predarea 33 e văzută; se leagă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare nouă:** punem și modelul de conversație (`kronos/` de pe stick) pe Kingston? Fără el, conversația merge doar cu stick-ul. Tot doar pe stick sunt textele de examen și pachetele de antrenare.
- **Întrebare (fără grabă):** puntea să pornească singură odată cu OS-ul? Acum cineva trebuie să scrie `punte porneste` la consolă.
- **Cheia de semnare (C-203 p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. **BIOS-ul:** până atunci Kingston pornește doar cu F12.
- **De știut:** cheile sunt și pe disc, deci scoaterea stick-ului nu mai oprește ce permit ele; oprirea rămâne `live/urgenta.md`. Partiția se vede și din Windows.
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
