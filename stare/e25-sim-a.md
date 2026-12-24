# e25-sim-a — starea (2026-12-24 16:57, ora României)

**Pasul:** gata SIM-1, SIM-2, SIM-2b, SIM-R, SIM-N, SIM-R2 (23–24 dec) și acum, după nota centrului din 24 dec 11:42,
**SIM-Z (capătul răcirii)** și **SIM-R3 (cât text de conversație)**. Rămas: SIM-1b („dacă rămâne timp”). SIMULARE pe procesor, 4 × 256.

## Ce e predat și unde (`echipa-25/e25-sim-a/`)
- SIM-1 … SIM-R2: `sim1/`, `sim2/`, `sim2b/`, `simR/`, `simN/`, `simR2/` (`REZULTAT.md` în fiecare).
- **SIM-Z:** `simZ/PREDICTIE.md` (în hub la 11:47, înaintea cifrelor), `simZ/REZULTAT.md`; cifrele `rezultate/simZ/`; cod `cod/simZ.py`,
  `cod/lantZ.sh`, `cod/analizaZ.py`. **Capătul răcirii nu contează:** 10 % / 3 % / 1 % / 0 din vârf → 1,8300 / 1,8290 / 1,8295 / 1,8300
  (prag 0,021; pe aceeași sămânță sub 0,0014) → toate „nedovedit”. Noaptea 2 (10 % → N2 față de 0 → N2): −0,0007, în zgomot.
  Deci cele −0,05 de la SIM-N vin, probabil, din forma programului (WSD față de cosinus), nu din capăt. Z0 reface SIM-N A la bit.
- **SIM-R3:** `simR3/PREDICTIE.md` (11:54; §7 la 15:17, înaintea cifrelor lui f3), `simR3/REZULTAT.md`; cifrele `rezultate/simR3/`;
  cod `cod/lantR3.sh`, `cod/analizaR3.py` (+ reparație mică în `cod/simR2.py`, fluxul vechi neschimbat). Conversația nevăzută:
  1× 1,833 → 2× 1,750 → 4× 1,722 → 5,33× 1,719. **Dublările 1→2 (−0,083) și 2→4 (−0,028) ajută** (prag 0,011); 4→5,33: −0,003,
  nedovedit. Pe de rost: +0,67 / +0,27 / +0,12 / +0,085. **Felia de 20 %** (text 5,33×): conversația −0,076, Wikipedia +0,023.
- PREDARE → centru: SIM-Z în `simZ/REZULTAT.md` (se verifică cu `python3 cod/analizaZ.py`) și SIM-R3 în `simR3/REZULTAT.md`
  (`python3 cod/analizaR3.py`); ambele citesc doar json-urile; refacerea în fiecare REZULTAT; deterministe.

## Ce urmează
SIM-1b (harta greutății pe modelul aplatizat, cu costul hărții numărat), dacă centrul nu spune altfel.

## Blocaje
- Aștept centrul: la SIM-R3, treapta 8× nu încape (Tatoeba în română are 2.242 de ferestre, 8× cere 3.040); am mers până la 5,33×.
  Dacă vreți 8×, trebuie altă sursă de conversație românească scrisă de oameni, cu licență liberă (nu am amestecat alta).
