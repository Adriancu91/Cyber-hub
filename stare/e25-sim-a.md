GATA
# e25-sim-a — starea (23 dec 2026, 19:08, ora României)

**Pasul:** ambele probe făcute, cu REZULTAT.md. SIMULARE pe procesor, model mic (4 × 256), Wikipedia în română 8 MB.

## Ce e predat și unde
- SIM-1 (harta greutății): `echipa-25/e25-sim-a/sim1/PREDICTIE.md`, `sim1/REZULTAT.md`, cifrele în `rezultate/sim1/`.
  Verdict: **nu trece** — H1 mai slab dovedit (+0,0147), H2 nedovedit (+0,0085); niciunul nu ajunge la nota lui B0 în buget. Pas cu pas sunt la egalitate: pierde costul hărții.
- SIM-2 (mărit din mers): `sim2/PREDICTIE.md`, `sim2/REZULTAT.md`, cifrele în `rezultate/sim2/` și `rezultate/viteza.json`.
  Verdict: (a) trece (diferență 0); (b) **nu ajută la timp egal** — G mai slab decât S cu 0,035; G mai bun decât L cu 0,043.
- Codul (scris de noi): `cod/` (model, vocabular, aducerea datelor, antrenare, analiză, lanțul rulărilor). Manifestul datelor: `date/MANIFEST.json`. Proveniența: `PROVENIENTA.md`.
- PREDARE → centru: SIM-1 și SIM-2 în `echipa-25/e25-sim-a/sim1|sim2/REZULTAT.md`; se verifică cu `python3 cod/analiza.py` (citește doar json-urile din `rezultate/`); refacerea completă: `cod/aduce.py` apoi `cod/lant.sh` (~70 min pe 2 nuclee).

## Limite importante
- Modelul mic nu s-a aplatizat în bugetul de 3.000 de pași (limita de 20 min pe braț), deci ambele probe sunt în regimul „departe de saturat”.
- Varianta SIM-2 „la 2T” nu s-a făcut.

## Ce urmează
Nimic din sarcină. Dacă centrul vrea: SIM-2 la 2T sau o probă unde modelul mic se aplatizează (tăiată în bucăți cu stare salvată).

## Blocaje
Niciunul.
