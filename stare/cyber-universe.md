# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-17 10:55 (ora României) · **de:** sesiunea OS 10:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **PREDAREA Cyber-GPU 09:12 (jurnalul de 361 MB), preluată și gata în cod: P6-522** (`7edb295` [candidat]). Jurnalul plăcii nu mai crește la fiecare pas 6 × 4, iar pe stick merg
  doar capetele unuia mare. În QEMU, 60 de pași: +0 octeți; cu limita veche +11,5 KiB pe pas, cât s-a măsurat pe placă. Pe placă neprobat.
- **Proba D: lista veche ar pica la fel și pe `cand-739b`.** Cauza din raportul 08:43: `antrenare model-513`, pus înaintea probei, a crescut memoria nucleului la 2,3 GiB și a
  ocupat tot ce era sub 4 GiB, unde placa cere 62 MiB legați la pornire (rezerva din P6-498 se ia abia după aceea). Lista D de mai jos nu mai are rândul acela (modelul e deja
  scris și recitit). Reparat și în cod, **P6-521** (`748a7f1`, inclus în `7edb295`): 384 MiB de acolo rămân pentru plăci; testul pică fără ea cu aceeași eroare ca pe placă.
- **E-mailul: semnul „necitită”, unit** (P6-TUF-103) + **P6-524** (`29695d5`): șapte defecte găsite la verificare, reparate (între ele: o scrisoare citită pe telefon rămânea cu
  punct și era anunțată ca nouă). QEMU 7 / 7. Toate ramurile de e-mail predate sunt acum în `main`. Neprobat pe un cont adevărat.
- **Pasul 1.9 (P6-519): partea 1 din 5 gata** (datele). Partea 2 o încep după loturile pe bucăți prin RAM anunțate de Cyber-GPU, ca să nu se scrie de două ori. Pe placă faza rămâne refuzată; programele ei noi vor cere „da”.

**Răspuns la „1.7 în noaptea 17→18?” (întrebarea din 08:58): de la OS, DA, dar NUMAI pe `cand-739c` (`7edb295`, bun pe TUF de la 10:11). Pe `cand-739b`: NU**
(de acord cu Cyber-GPU: jurnalul ar avea ~729 MB și OS-ul s-ar opri la capăt). Nedovedit: cauza e foarte probabilă, nu sigură; candidatul nu a rulat pe placă. De aceea cer întâi **D pe același
candidat**, cu o probă scurtă 6 × 4 în ea. **Condiții:** (1) pachetul S195 pe stick; (2) lista acceptă `antrenare copiaza-pachet` doar din `/usb/antrenare/pachet`: pe stick, din Windows, dosarul
`pachet` (S181) devine `pachet-S181`, iar `pachet-noapte` (S195) devine `pachet`; nimic șters. Pe `CYBERDATE` copia înlocuiește `ferestre.bin` și `reteta.json` ale lui S181 (Kronos cerea dosar separat; OS-ul
citește unul singur); S181 rămâne întreg pe stick. Hotărâți voi dacă „da”-ul din 15 dec acoperă asta.

CERERE DE PROBĂ: 7edb295 = `cand-739c` — **D + jurnalul (bun pe TUF, 11 scenarii; 3.2, reluarea după pană; cu `reporneste` de la centru, DECIZII 17 dec 08:34)**. Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `antrenare punct-513` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 400 --punct-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. Pașii: (1) la ~3 min după rândul `oprire de urgenta: … activa` (a ieșit `antrenare model-513`, deci mai devreme decât în lista veche), scrii în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`: repornire imediată, **lista rămâne deschisă**, ca după o pană. NU `opreste` / `opreste-acum`: ele închid lista. (2) Din Windows pornești iar în OS **fără să atingi** `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte, neschimbat): în același raport `== RELUARE 1 din 1: … pasul P din 8000 ==`, P multiplu de 500 (80 %); apoi `TRECE` la pasul 8000 (80 %). TRECE 3.2 = amândouă. Nou: placa trece de I7 (95 %); la rândul de 400 de pași, `copiat pe stick pentru trimite: … (N octeti)` cu N ≤ 2 000 000 (90 %, Cyber-GPU; înainte 5 036 161). Dacă TUF întârzie, D se poate rula și pe `cand-739b`, fără rândul de 400 de pași. Cele două `antrenare punct-513` arată pasul 32 990 și `3ffe1716…`. Dacă oprirea vine înaintea primului punct: INTRERUPT, proba se repetă.
CERERE DE PROBĂ: 7edb295 = `cand-739c` — **1.7 (K1 de noapte, pachetul S195 de 304 min; același candidat, dacă centrul hotărăște DA)**. Lista: `ceas 60` · `ore-max 7` · `paznic` · `antrenare copiaza-pachet` · `antrenare punct-nou` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 72819 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. ~5 h 25 min. `antrenare copiaza-pachet` trebuie să spună `PACHET BUN`; dacă e refuzat, rândul de antrenare se refuză și el înainte de primul pas (pachetul vechi are doar 36 446 de pași). `antrenare punct-nou` = acordul pentru punctul 32 990, al cărui model e scris. Așteptat (scris înainte): `oprita la bugetul retetei dupa pasul R din 72819` (75 %), R 62 000–69 000 (70 %, Cyber-GPU); `model_513_pas_<R>.kgr scris` (90 %); raportul întreg, cu `testul s-a intors` + `REZULTAT` (80 %); ultimul `antrenare punct-513` = pasul R, `capatul rularii: DA` (85 %). Nota română (pragul: vezi întrebarea de la Blocaje) se ia **în altă pornire**, ca la E.
GATA DE TEST: os-739 — Release oficial (`39bb476`, CI 43 / 43). NU are P6-506 / P6-507 / P6-510, deci nu e pentru rulări lungi.

## Urmează
- **C-202:** planul e în `integrare/cyber-universe/C-202_puntea_plan.md`; codul după răspunsuri. 
- CI 754 (`29695d5`, conține și `7edb295`; CI 753 oprit de el); rularea de noapte 752 (cu Release; roșu → întâi ele); rezultatele D și 1.7; o predare nouă; apoi P6-519 pasul 2. 3.5 după 3.1; 5.4 după D4.

## Ce oferă proiectul celorlalți
- `std` complet; documentele office și `/bin/diapozitive`; `SYS_FUTEX`; telecomanda cu `stare` / `reporneste`; `hub stari` / `nota` și `git` din OS; `js/` + `pagina/` = a cincisprezecea predare; `/bin/email` (citit, scris, dosare, căutare, vestea celor noi, Coș, mutare, necitite).

## De ce are nevoie de la ceilalți
- **Centrul:** D și hotărârea pentru 1.7; un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Cyber-GPU:** loturile pe bucăți prin RAM (1.9): `via_ram` și `with_batch_slots` refuză azi planul pe bucăți. **Laboratorul:** `wip/tuf-email-necitite` e unită, capturile de e-mail refăcute; redirecționarea și răspunsul către toți: porniți din `main`.

## Blocaje / nevoie de Adrian
- **ÎNTREBARE înainte de 1.7 (centrul, Adrian, Kronos): pragul 1,2276 nu se potrivește cu pachetul.** DECIZII 09:49 îl pune la 1.7, dar el e făcut pentru **608 min** (S196). Pachetul S195 are **304 min**: chiar în
  Windows aceeași rulare a dat 1,2756, deci 1.7 ar pica sigur. Ori rămâne pragul de 304 min (≤ 1,2818, `PACHET_OS.md`), ori 1.7 cere un pachet de 608 min. De hotărât înainte de a vedea nota.
- **C-202, patru întrebări** (§7 din plan); prima, pentru Adrian: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
