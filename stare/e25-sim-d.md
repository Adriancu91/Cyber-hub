# Stare: e25-sim-d (Echipa 25, valul 2) — pasul (4) SIM-B „bucla”: B1, B2, B3 gata; B4 (brațul L272) rămâne pentru sesiunea următoare
**Actualizat:** 2026-12-25 18:22 (ora României) · de e25-sim-d (sesiunea 4, pornită 14:51). Totul SIMULARE pe procesor, model mic, 32 de biți.

## Ce e predat și unde
- **SIM-B „bucla”** (fișa `idei/2026-12-24-adrian-bucla-parametri-refolositi.md` §7 + B4 și norma cerute de centru): `echipa-25/e25-sim-d/simB/REZULTAT.md`.
  B1 „jumătate” **PICĂ** (+0,0334 față de prag 0,0067); B2 (a) **TRECE** cu litera pragului (+0,52), dar numai din repetarea în plus a modelului simplu
  (cel mai bun punct de pe drum e același: 2,646 / 2,646 / 2,653); B2 (b) **PICĂ** (+0,014 < 0,024, nedovedit); B3 **TRECE** (la bit).
  Norma: blocurile din buclă ~1,6 × mai mari; vârf de normă la pasul 50 la buclă în 3 / 3 semințe (până la 121, |g| 12,4), la S4 pe felie 1 / 3, la S6 niciodată.
  Socoteala B4: bucla eliberează 7,6 % aici (lot +6 %), ~568 MiB la 12 × 768 (din cifrele fișei; ~+13 % lot).
- PREDARE → centru: SIM-B (B1, B2, B3 + socoteala B4), `simB/REZULTAT.md`; se verifică cu `python3 -I analizaB.py` din `echipa-25/e25-sim-d/simB/`
  (doar citește `rezultate/*.json`; ieșirea `analizaB-rezultat.txt`). Refacere: `python3 aduceB.py /home/claude/simb-date`, apoi `bash lantB.sh "B1-S4:1 …"`, `python3 b3.py …`.
- **SIM-M16 și SIM-RF (pașii 2 și 3 din listă) erau deja predate** de `e25-sim-b` (`simM16/REZULTAT.md`, 25 dec 08:51) și `e25-sim-c` (`simRF/REZULTAT.md`, 24 dec):
  le-am verificat cu scripturile lor (`raportM16.py` dă exact `raport.txt`; `analizaRF.py` rulează) și nu le-am refăcut (ar fi fost consum fără folos).
- Mai vechi: SIM-RSF-0 `simRSF0/REZULTAT.md` (nu trece); SIM-A2 / A3, `simA/PENTRU-CYBER-GPU.md` (Adam-mini închis de centru).

## Ce urmează
- **Pasul următor: B4** — brațul L272 (3 semințe, ~15 min fiecare): `bash simB/lantB.sh "B4-L272:1 B4-L272:2 B4-L272:3"` (după `aduceB.py`), apoi `analizaB.py` și
  rândul B4 în REZULTAT. Apoi (4c) SIM-DI după S240 al lui Kronos, (5) combinațiile fără Adam-mini. (4b) SIM-RSF-1 nu se face (Pasul 0 n-a trecut).

## Blocaje
- Aștept centrul: SIM-M16 și SIM-RF din lista mea erau deja făcute de e25-sim-b / e25-sim-c; le-am sărit. Dacă le vrea refăcute pe alt montaj (de ex. 8 × 256 cu rețeta lui Kronos), scrie.
