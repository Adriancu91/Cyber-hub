GATA
# Stare: Echipa 25 — revizia hub-ului (`e25-revizie-hub`)

**Actualizat:** 2026-12-24 18:51 (ora României, din `date`) · **de:** sesiunea e25-revizie-hub, a zecea (nota centrului 24 dec 18:01)

## Acum
- **Nota 18:01 gata**, toate patru punctele, gata de pus cu o comandă: `python3 echipa-25/e25-revizie-hub/gata/tura_1801.py --aplica` (fără commit; comenzile de commit în `gata/TURA-1801.md`). Nimic schimbat în afara dosarului meu.
- (1) `DECIZII.md`: 11 rânduri din 19–23 dec care nu mai sunt în vigoare (5 făcute o dată, 3 înlocuite, 1 anulat, 2 reporniri) pleacă întregi în `arhiva/2026-12-24/DECIZII-<HHMM>.md`; „În vigoare acum” și restul la octet; azi (24 dec) întreg. „Noi” 86 → **76** (sub 80; diseară trece iar — candidații pentru mâine dimineață, în `TURA-1801.md` §1).
- (2) `PROBE-1.md` 38.080 → **16.057** octeți: rândurile 1–66 la octet, cuprins sus, rezultatele pe pârghii în `PROBE-1-A/-M/-R/-E/-UNELTE.md`; ce a rulat pe placă rămâne acolo.
- (3) Regula `GATA` + orele din `date` în `echipa-25/REGULI.md`; `posta` crede `GATA` doar fără semn `ocupat` și fără commit după stare; `control` spune „lucrează, semn nereînnoit” când e commit în ultimele 75 min.
- (4) Ceasurile mașinilor sunt bune; orele scrise de mână nu (azi `cyber-gpu` +42 min, Laboratorul +9). Nicio unealtă nu sortează după ele; trei socotesc vârste din ele (`control`, Dispecerul `alarms` și `sanatate`) — `TURA-1801.md` §4.
- Probat pe o clonă: copiile identice la octet (`cmp`), a doua rulare nu schimbă nimic, un rând nou adăugat nu încurcă, un rând schimbat → SĂRIT.

## Predat
- PREDARE → centru: `gata/TURA-1801.md` (ce pleacă, de ce, numerele), `gata/tura_1801.py` + `gata/tura_1801.amprente.json`, `gata/TURA-1801.diff` (`git diff -u` întreg). Verificare: rularea fără `--aplica` = 0 rânduri „SĂRIT”.
- Mai vechi, neschimbate: `gata/BUTOANE.md`, `gata/STARE-REZULTAT.md`, `gata/verifica_stari.py`.

## Urmează
- Trecerea următoare la 2–3 ore sau o notă nouă; dacă centrul schimbă între timp un rând atins, scriptul sare partea aceea și o refac.

## Blocaje
- Aștept centrul: `tura_1801.py --aplica` (după `TURA-1801.md`).
- Aștept centrul: Dispecerul (codul Laboratorului) socotește „ocupat de peste 3 h” doar din `început`, fără `reînnoit` — o notă la C-208, dacă vreți (`TURA-1801.md` §4 p. 3).
