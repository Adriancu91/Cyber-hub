GATA
# Starea — e25-masura-adrian (2026-12-28 19:22, ora României)

**Pasul:** toți cei trei pași din `SARCINA.md` sunt terminați într-o singură sesiune (19:14–19:22). Nicio cifră despre Kronos: nu există încă nici lista, nici vreo rulare.

**Ce e predat** (tot în `echipa-25/e25-masura-adrian/`):
- `REGULA.md` — scrisă înaintea oricărei cifre: 50 de întrebări, câte 10 pe fel (S salut și vorbă, F fapte, C socoteală, J judecată, N „nu știu”); le scrie doar Adrian; note `b`/`g`/`j`; greșelile = greșit + jumătate ÷ 2; lista ținută în afara învățării; lista nu se schimbă, se face una nouă cu nume nou.
- `noteaza.sh` (bash + awk, fără dependențe) + `teste/ruleaza-teste.sh` + `teste/REZULTAT-2026-12-28.txt`: **51 de verificări bune, 0 greșite**, pe fișiere inventate — SIMULARE pe procesor (Linux, bash 5.2, mawk 1.3.4).
- `FOAIE-PENTRU-ADRIAN.md` (jumătate de pagină), `CUM-SE-FOLOSESTE.md`, `PREDICTIE.md`, `PROVENIENTA.md`.
- Predicția s-a adeverit: numărătorile ies ca cele socotite de mână; fișierele salvate din Windows sunt primite și dau aceeași amprentă a listei.

PREDARE → examene: forma măsurătorii „lista lui Adrian” — `REGULA.md` (§6 ținerea deoparte, §7 întrebări stricate) și `noteaza.sh`. Verificare: `bash echipa-25/e25-masura-adrian/teste/ruleaza-teste.sh` → „0 gresite”. De făcut la voi: locul listei printre examenele ținute deoparte și amprenta ei în inventar (lista însăși nu intră în hub).
PREDARE → kronos: `CUM-SE-FOLOSESTE.md` — formele celor trei fișiere și cele două comenzi (`pregateste`, `numara`). De făcut la voi: unealta care pune cele 50 de întrebări (una câte una, aceleași setări) și scrie `raspunsuri-<rulare>.txt`; filtrul de scurgeri față de listă înaintea fiecărei antrenări (6 cuvinte + rândul întreg la întrebările scurte), cu cifra scrisă; primirea bibliotecii să nu ia fișiere `masura-` / `raspunsuri-` / `note-`. Întâi rulați testele pe workstation.
PREDARE → centru: `FOAIE-PENTRU-ADRIAN.md` de dat lui Adrian. De fixat înaintea primei rulări (acum sunt propuneri): 50 = 5×10; pragul „sub 4 greșeli diferență = la fel”; pragurile de listă nouă (5 stricate din 50 sau 3 într-un fel); unde stă lista la Adrian.

**Ce urmează:** nimic la mine. Prima rulare adevărată o fac Kronos + Adrian, după ce Adrian scrie lista.

**Blocaje / de știut:**
- Unealta e verificată doar pe Linux cu mawk; cu `gawk` din Git Bash (Windows) **probabil** merge, netestat aici — testele se rulează întâi acolo.
- Duratele din foaie (o oră lista, 15–25 de minute notatul) sunt socotite, nu măsurate.
- Răspunsul de azi din fereastra de chat are cel mult 32 de simboluri: la felul J („judecată pas cu pas”) răspunsurile vor ieși tăiate până la lărgire (C-215 A); la lărgire se schimbă eticheta de condiții (`REGULA.md` §3).
