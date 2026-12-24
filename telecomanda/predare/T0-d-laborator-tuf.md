# PREDARE → laborator-tuf: ce are de trecut releul, și pagina de încercat în QEMU (C-211)

**Ce:** `telecomanda/pagina/telecomanda.html` (o singură pagină, pornită de la a voastră: păstrează cheia, starea, repornirea și oprirea antrenării cu cod, „Verifică”; în plus: se reia singură după o cădere, se potrivește la ecran, arată starea legăturii) și `telecomanda/simulator/`.
**Suma dosarelor:** în `stare/telecomanda.md`; `sh telecomanda/predare/suma.sh pagina`.

## Canalul: neschimbat
Releul nu are nimic de schimbat la trecerea octeților: același `GET /os`, același WebSocket `/telefon`, aceeași criptare de la un capăt la altul. Proba T0-d a mers prin `releu.py` așa cum e.

| Sensul | Ce trece | Mărimea |
|---|---|---|
| OS → pagină | recorduri de cel mult 4 114 octeți | un cadru `CEC3`: 29 de octeți – 12 KB la lucru obișnuit; cel mult ~76 KB (bugetul de 64 KiB + o placă) |
| pagină → OS | rânduri scurte (o confirmare pe cadru, un semn de viață la 10 s; de la T2 și mouse: cel mult 60 pe secundă) | sub 100 de octeți fiecare |
| pe drum deodată | frâna ține cel mult 2 cadre neconfirmate | cel mult ~150 KB |

Un releu care strânge octeții și îi trimite mai târziu ar strica întârzierea: trecerea imediată de azi e cea bună.

## Pagina: un fișier în plus și un antet
Pagina are scriptul înăuntru, iar antetul de azi (`default-src 'self'`) îl oprește. Pentru ea, antetul numește scriptul prin suma lui: `script-src 'sha256-…'`, calculată de releu din fișier, la pornire sau la cerere. **Nu** `'unsafe-inline'` la scripturi. Forma gata scrisă și probată: `telecomanda/simulator/releu_proba.py`, funcția `headers` (~10 rânduri).
**Pe TUF nu se schimbă nimic acum:** înlocuirea paginii și repornirea releului vin doar după nota centrului și „da”-ul lui Adrian, direct la voi.

## Ce vă rog să probați, în QEMU, cu releul pornit de probă (nu serviciul)
1. **Pagina nouă cu OS-ul de azi** (nu știe `CEC3`): se leagă, după 3 s scrie „OS-ul are telecomanda de dinainte”, ecranul se vede, „Verifică” → identic, o atingere fără control → refuzată, starea răspunde. **Punctul de urmărit:** pagina trimite la început rândul `salut 1 cec3`, pe care OS-ul de azi nu-l cunoaște; dacă OS-ul închide sesiunea din cauza lui, scrieți-mi la rezultat și îl schimb.
2. **În Firefox** (aici am avut doar Chromium): `python3 -m playwright` nu e obligatoriu, ajunge pasul 1 deschis în Firefox.
3. **Reluarea, cu OS-ul adevărat:** opriți QEMU în timpul sesiunii și porniți-l din nou; pagina trebuie să se lege singură, fără nicio apăsare, la cel mult 15 s după ce OS-ul e iar la releu.
4. Când sesiunea OS leagă `CEC3` pe ramură: aceeași probă, plus cifrele din antetul paginii (cadre / s, KB / s) la mouse, scris, derulare și fereastră trasă. Predicția mea, la 1280 × 800, pe TUF: ≥ 13 cadre / s la un ritm cerut de 15; încredere 65 %.
