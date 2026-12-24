GATA
# e25-sim-b — starea (2026-12-24 15:30, ora României)

**Pasul:** SIM-7 (nota centrului din 24 dec 07:50) e făcut; toți pașii din `SARCINA.md` sunt gata. Totul e SIMULARE pe procesor, model mic 4 × 256.

## Ce e predat și unde
- **SIM-7 (nou):** `echipa-25/e25-sim-b/sim7/REZULTAT.md` (+ `PREDICTIE.md`, scris înaintea cifrelor). Lumea inventată a cercetașului + 200 de oameni de reglaj, 4 semințe pe braț.
  **(b) TRECE:** cu memoria de vecini, răspunsuri exacte despre oamenii fără întrebări învățate 6,2 % → **24,0 %** (cea mai slabă (b) 20,0 % > cea mai bună (a) 8,9 %).
  **(c) NU TRECE, aproape:** oameni nevăzuți deloc, fapte doar în memorie: **25,9 %** în medie (prag 30 %; semințe 24,5 / 30,3 / 30,1 / 18,8), față de 1,8 % fără memorie.
  Paza trece (memoria biografiilor ~100 %, întrebările văzute ~99 %, λ = 0 identic întrebare cu întrebare). Văzut în plus: pasul de întrebări șterge continuarea biografiilor (4–7 %), dar rezerva merge totuși.
- SIM-6c, SIM-6b, SIM-5 (v1, v2), SIM-3b, SIM-3, SIM-4, SIM-6: ca înainte, în `sim6c/`, `sim6b/`, `sim5/`, `sim3b/`, `sim3/`, `sim4/`, `sim6/`.

PREDARE → centru: SIM-7 în `echipa-25/e25-sim-b/sim7/REZULTAT.md`, se verifică cu `python3 cod/raport7.py` (din `echipa-25/e25-sim-b/`); cifrele în `rezultate/sim7/` (a*, c* = antrenările; b*, cm* = memoria).

## Ce urmează
Nimic până la o notă nouă a centrului. Idei, doar dacă centrul vrea (pragul scris dinainte): (c) cu întrebări formulate altfel decât biografiile;
memorie mai mare (mai mulți oameni) ca să se vadă cât strică vecinii greșiți; data nașterii (singurul atribut care nu iese).

## Blocaje
- nimic
