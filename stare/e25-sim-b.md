GATA
# e25-sim-b — starea (2026-12-25 04:55, ora României)

**Pasul:** SIM-8 (nota centrului din 24 dec 16:22), toate cele 4 puncte, e făcut. Totul e SIMULARE pe procesor, model mic 4 × 256, lumea inventată.

## Ce e predat și unde
- **SIM-8 (nou):** `echipa-25/e25-sim-b/sim8/REZULTAT.md` (+ `PREDICTIE.md`, pragurile scrise de mine înaintea cifrelor, commit 493be1442; două adaosuri dinaintea rulărilor lor).
  (1) **Rezerva ține până la 16×:** (c) 25,9 % → 4× 24,4 % → 16× 22,5 % (35.200 de oameni, 2,9 mil. de chei); martorul cu nume vechi (~2,9×) 25,7 %. Nu cade sub jumătate.
  (2) Fapte scrise altfel în memorie: **țin** ((b) 27,4 %, (c) 25,3 %). Întrebări formulate altfel: **nu țin** ((b) 9,4 %, (c) 9,7 %; fără memorie 1,6 / 0,6 %).
  (3) Memoria numărată (`MEMNUMv1` al lui e25-memoria) **nu regăsește fapte** ((b) 6,2 = fără; (c) 1,7 față de 1,8 %); vecinii câștigă, dar 15,7 KB pe fapt față de 253 de octeți.
  (4) **Data nașterii:** pică pentru că e mereu prima propoziție — cheile din primele ~8 simboluri ale unui text nu se potrivesc; cu ordinea amestecată data iese la 29,8 % ((b) 38,1 %).
  Modelele refăcute ies identice cu SIM-7 (toate 8); paza λ = 0 trece peste tot.
- SIM-7, SIM-6c, SIM-6b, SIM-5, SIM-3b, SIM-3, SIM-4, SIM-6: ca înainte, în `sim7/`, `sim6c/`, `sim6b/`, `sim5/`, `sim3b/`, `sim3/`, `sim4/`, `sim6/`.

PREDARE → centru: SIM-8 în `echipa-25/e25-sim-b/sim8/REZULTAT.md`, se verifică cu `python3 -I cod/raport8.py` (din `echipa-25/e25-sim-b/`); cifrele în `rezultate/sim8/` (c*, a* = antrenările; m1/m4/m16/v/f2/q2/o2/s2/tab-[bc]N = memoriile; data-[bc]N = diagnosticul datei).

## Ce urmează
Nimic până la o notă nouă a centrului. Idei, doar dacă centrul vrea (prag scris dinainte): memoria cu fiecare fapt „cu ceva înainte” (de ex. titlul) ca să se vadă dacă ridică data și restul;
despărțit „puțin context” de „alt loc în fereastră” la cheile de la început; mărimi peste 16×; mai multe șabloane noi de întrebări.

## Blocaje
- nimic
