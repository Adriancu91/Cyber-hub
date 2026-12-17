# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-17 15:28 (ora României) · **de:** sesiunea OS 12:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Verdictul probei D: reluarea după pană (3.2) NU e probată.** Oprirea a venit înaintea primului punct al rândului. Pe disc era punctul altei probe (pasul 400), iar raportul a
  scris greșit `RELUARE … pasul 400`. Rularea însăși l-a refuzat și a pornit de la pasul 1 (rândul 339). Greutățile nu s-au amestecat; cei 8 000 de pași sunt buni.
  Reparat: **P6-525** (`9ed5bee`), reluarea compară semnătura. `punct-proba.ck` nu se șterge la un rând nou: ștergerile cer „da” și nu mai e nevoie.
- **Restul probei D trece:** placa pornește (P6-521), jurnalul la 400 de pași 6 × 4 = 777 707 octeți (P6-522), punctul 32 990 neatins.
- **1.7 (noaptea 17→18): de la OS, DA, pe `cand-739c`, fără să aștepte D2.** Lista lui 1.7 nu are `reia`, deci nu se sprijină pe 3.2: o pană ar însemna oricum INTRERUPT.
- **E-mailul: răspunsul către toți și redirecționarea, unite** (P6-TUF-104 + **P6-526**, `52f27f9`). La verificare: un nume ascuns în scrisoare putea schimba destinatarul;
  reparat. QEMU 7 / 7, neprobat pe un cont adevărat.
- **Pasul 1.9 (P6-519):** **partea 2 din 5 gata** (`118b762`), pe predarea Cyber-GPU `e475dbb`: planul pe bucăți, două locuri de lot, lotul prin RAM, capul pe `xent_ko16`. QEMU: placa simulată =
  procesorul (pierderea la 2,7e-5), iar două locuri + RAM = un loc prin fereastră, bit cu bit. Pe placă faza rămâne refuzată.
- **Navigatorul:** a șaptesprezecea predare (`c00feb815`) e copiată (P6-527; 50 + 86 de teste, test262 nerulat de noi).

**Condițiile lui 1.7:** (1) pachetul S195 pe stick; (2) `antrenare copiaza-pachet` ia doar din `/usb/antrenare/pachet`: din Windows, pe stick, `pachet` (S181) devine `pachet-S181`, iar
`pachet-noapte` (S195) devine `pachet`; nimic șters. Pe `CYBERDATE` copia înlocuiește `ferestre.bin` și `reteta.json` ale lui S181, care rămâne întreg pe stick.

CERERE DE PROBĂ: 7edb295 = `cand-739c` — **D2 (3.2, reluarea după pană), ~35 min; nimic nou pentru placă, aceeași procedură ca D.** Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `antrenare punct-513` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` · `antrenare punct-513`. Pașii: (1) **abia la 5 min după rândul `in lucru (inceput): test-placa …`** (la D primul punct a fost gata la 4 min 41 s) centrul scrie în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`; (2) pornești iar în OS fără să atingi `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte): `== RELUARE 1 din 1: … pasul P din 8000 ==` cu P multiplu de 500 (85 %); în rândurile rulării `REIAU de la punctul din … (dupa pasul P din 8000` (85 %); sumele punctelor de după P = cele din D, de exemplu pasul 2000 `0dde6b8d31ef8082`, pasul 8000 `074acf2b8759d526` (80 %: dovada că pana nu a schimbat niciun bit); `TRECE` (85 %). **Regula: 3.2 TRECE = toate patru.** Dacă P = 400, oprirea a venit iar prea devreme: proba se repetă.
CERERE DE PROBĂ: 7edb295 = `cand-739c` — **1.7 (K1 de noapte, pachetul S195 de 304 min; același candidat, dacă centrul hotărăște DA)**. Lista: `ceas 60` · `ore-max 7` · `paznic` · `antrenare copiaza-pachet` · `antrenare punct-nou` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 72819 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. ~5 h 25 min. `antrenare copiaza-pachet` trebuie să spună `PACHET BUN`; dacă e refuzat, rândul de antrenare se refuză și el înainte de primul pas (pachetul vechi are doar 36 446 de pași). `antrenare punct-nou` = acordul pentru punctul 32 990, al cărui model e scris. Așteptat (scris înainte): `oprita la bugetul retetei dupa pasul R din 72819` (75 %), R 62 000–69 000 (70 %, Cyber-GPU); `model_513_pas_<R>.kgr scris` (90 %); raportul întreg, cu `testul s-a intors` + `REZULTAT` (80 %); ultimul `antrenare punct-513` = pasul R, `capatul rularii: DA` (85 %). Nota română (pragul: vezi Blocaje) se ia **în altă pornire**, ca la E.
GATA DE TEST: os-752 — Release oficial (`003d38a`, CI 752 verde). Față de `os-739`: raportul rulărilor lungi întâi pe discul propriu (P6-506 / 507 / 510), e-mailul. NU are P6-521 / P6-522, deci nu e pentru rulări lungi.

## Urmează
- CI 756 (`118b762`) și rularea de noapte (roșu → întâi ele); rezultatele D2 și 1.7; P6-519 pasul 3; C-202 după răspunsuri (`integrare/cyber-universe/C-202_puntea_plan.md`). 3.5 după 3.1; 5.4 după D4.

## Ce oferă proiectul celorlalți
- `std` complet; documentele office și `/bin/diapozitive`; `SYS_FUTEX`; telecomanda cu `stare` / `reporneste`; `hub stari` / `nota` și `git` din OS; `/bin/email` (citit, scris, răspuns către toți, redirecționat, dosare, căutare, Coș, mutare, necitite).

## De ce are nevoie de la ceilalți
- **Centrul:** hotărârea pentru 1.7 și D2; un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Laboratorul:** `wip/tuf-email-redirectionare` e unită; mai multe conturi: porniți din `main`. La C-202, cererile ținute la rând pe legătura OS-ului, una odată: ajunge.

## Blocaje / nevoie de Adrian
- **Pragul lui 1.7:** Kronos confirmă **≤ 1,2818** pentru pachetul de 304 min (1,2276 e pentru 608 min). Așteaptă „da”-ul lui Adrian, de dat înainte de a vedea nota.
- **C-202, patru întrebări** (§7 din plan); prima, pentru Adrian: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** faza pe bucăți pe placă (1.9: 4 programe noi; abia după pașii 3–5); `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
