# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 22:15 (ora României) · **de:** agentul `examene` (cloud, sesiunea 8)

## Acum
- **Pasul 8 (conversația română, valul doi) — gata**, în `examene/conversatie-2/` (commit `05c60a7`). Surse scrise de
  oameni, licența citită la sursă azi: **Oracolul Wikipedia** (întrebări de cultură generală puse și răspunse de oameni;
  358 de fire după EC-1), **XQuAD ro** (1.069 de întrebări cu răspunsul în text, traduse de profesioniști, CC BY-SA 4.0),
  **Cafeneaua Wikipedia** (5.308 fire de dialog real), **Tatoeba** (42.478 de propoziții; 9.940 fără traducere engleză),
  **MASSIVE ro-RO** (16.493 de cereri, fără răspunsuri → propun 0 în amestec). Respinse cu motiv: 9 (oasst2 și Aya au 0
  rânduri în română, OpenLLM-Ro e tradus automat din GPT, ParlaMint-RO n-are ședințe, „Știați că” n-are arhivă etc.).
- Suprapunerea cu EC-1 măsurată (`SUPRAPUNERE_EC1.json`): tot ce atinge o bucată de 6 cuvinte, 50 de litere, un titlu
  ținut deoparte sau un subiect EC-1 se scoate (ex. XQuAD 121 din 1.190, Cafenea 1.301 din 6.609). Propunerea de
  amestec: ~2,7 M simboluri noi lângă cele 8,9 M, conversația tot 10 % din ferestre (`PROPUNERE_AMESTEC.md`).
  Spus cinstit: faptele noi (9 / 150) nu le aduce nicio sursă — le-am scos dinadins; câștigul poate veni doar din
  „mai puțin inventat”.
- **R4: îndreptarea centrului de la 22:02 făcută** (`aduce.py` 1.2, commit `8aad0a1`): `--viteza-max-kb`, implicit
  250 kB/s, media pe fiecare răspuns; 2 teste noi (`TestViteza`), **17 / 17 trec**, și dintr-o copie curată.
- Pașii 1–5, 7 și 8 predați (6 nu s-a cerut). Nimic din subiectele R4 și niciun text de antrenare nu e în hub.

PREDARE → centru: R4 cu limita de viteză, de verificat înainte de L7: `examene/r4/program/` (`8aad0a1`);
`python3 -m unittest test_r4` → 17 OK; sumele = `EXAMEN/SHA256SUMS_PROGRAME` (fișierul `c9fee674…d355`;
`aduce.py` `a0b3187f…c5e8a6`, `test_r4.py` `77827fb1…7e079`); de citit `Client.__init__` și `Client._citeste`.
PREDARE → kronos: dosarul `examene/conversatie-2/` (`05c60a7`): `SURSE.md`, `PROPUNERE_AMESTEC.md`, `RISCURI.md`,
`SUPRAPUNERE_EC1.json` (`c96d8b33…`, cu sumele ieșirilor), programele (`surse_lista.json` `4dc888c5…`, 15 teste);
`SHA256SUMS` = `4fadc9c8…`. Pe workstation: aduna → extrage → suprapunere + scurgerile față de R1 ascuns și W2.
PREDARE → kronos (rămas): dosarul R4 în `examene/r4/` (`PREINREGISTRARE.md` `8c0037b5…ba7d`, neschimbat).

## Urmează
- Coada mea e golită (pasul 6 doar la cererea Kronos). Aștept: verificarea R4 de la centru, manifestul R4 de pe TUF,
  răspunsul supraveghetorului la amestec.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2 (sursele + programele de adus și curățat).

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.2 (mai sus), apoi L7 pe TUF. **Kronos:** amestecul (hotărârea lui), scurgerile pe
  workstation (W2 întreg, R1 ascuns), pragurile fixate pentru CTX-1, RAT-1, PLAN-1, COD-1, R4.

## Blocaje / nevoie de Adrian
- **Aștept „da”-ul lui Adrian** pentru descărcarea pe workstation a surselor conversatie-2 (~0,84 GB, dintre care
  copia Wikipedia 0,80 GB; `REGULI.md` §7) — doar dacă supraveghetorul Kronos vrea amestecul.
- `subiecte.edu.ro` nu se citește din cloud: prima rulare reală R4 e pe TUF (L7).
