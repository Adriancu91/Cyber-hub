# SIM-MA · Media punctelor din răcirea lui A — PREDICȚIA (scrisă 2026-12-24 17:36, înaintea oricărei cifre)

**SIMULARE pe procesor**, model 4 × 256, același montaj ca SIM-L. Cerută de nota centrului din 24 dec, 11:16, p. (2).
Codul: `cod/simT.py` (salvează punctele), `cod/mediaA.py` (face mediile). **Abatere:** nota cere „pe ce ai deja”, dar punctele
SIM-L au stat în afara hub-ului și s-au pierdut odată cu mașina; refac n1 și A (aceeași mașină de antrenare, aceleași semințe).
Paza: n1 și A refăcute trebuie să dea notele finale din `rezultate/simL/` la cel mult 0,002; altfel mă opresc și caut.
- **Punctele:** brațul A (noaptea a doua „ca azi”), în răcirea liniară (pașii 1.125 … 1.500): pașii 1.200, 1.275, 1.350, 1.425 și 1.500
  (la câte 75 de pași; 1.500 = punctul final, lr = 0). Media 3 = 1.350, 1.425, 1.500; media 5 = toate cinci. Media uniformă a greutăților.
- **Pragul (al centrului, neschimbat):** „ajută” dacă media − final ≤ −2 × zgomotul, zgomotul = |A-s1 − A-s2| la final (cel refăcut).
  Judec pe media celor 2 semințe; scriu și fiecare sămânță. În plus (fără prag): aceleași medii pe A′.
- **Ce cred că iese:** pe un model mic, departe de capăt, nota scade încă repede în răcire (în SIM-L, de la 1,953 la 1,918 în ultimii
  150 de pași). Punctele mai vechi sunt mai slabe, iar media lor stă undeva „la mijloc” → **nu ajută**. Media 3 − final ≈ +0,002 … +0,010;
  media 5 − final ≈ +0,010 … +0,030. Probabilitatea să treacă: ~10 % la media 3, ~5 % la media 5.
