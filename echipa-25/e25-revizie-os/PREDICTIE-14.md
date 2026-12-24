# Predicția trecerii 14 (nota centrului 21:08) — scrisă 2026-12-24 21:31, ÎNAINTEA oricărei comenzi pe codul OS

Întrebarea: de ce `be9219b` nu reia punctul 88.000 scris de `36dee32`, și care cale e mai sigură.
Ce cred că iese, din nota centrului și din raport (încă necitit codul):
1. Punctului vechi îi lipsește un câmp nou din K5 (o sumă / amprentă a datelor pachetului, poate a fișierului de bucăți).
   Cred că amprenta se socoate doar din pachetul de pe disc (citire), deci se poate socoti fără să se scrie în punct — probabil.
2. Cea mai sigură cale pentru punct: OS-ul nou, cu primirea punctului fără amprentă DOAR sub `--nefinit-unde` (care nu scrie),
   pentru că `36dee32` nu are nici reparațiile de scriere de după (R10-1 etc.) și peste el ar trebui pus cod nou nerevizuit.
   Mă aștept totuși să găsesc că și calea (2) are nevoie de o pază: amprenta socotită din pachet trebuie să se potrivească
   cu ce ar fi scris `36dee32`, altfel nu știm că pachetul e același.
3. Alte deosebiri care ar putea opri reluarea: cred că semnătura rândului (dacă K5 a adăugat ceva în semnătură) — probabil una.
Pragurile: un răspuns „sigur” doar pentru un drum urmărit de două ori în cod.

## Ce a ieșit (2026-12-24 21:38)
1. Prezis „un câmp nou, probabil o sumă a datelor”: **da** — coada `; date ferestre … index …` din semnătură; se socoate doar din citiri (sigur),
   dar nu dovedește datele punctului (n-am prezis partea asta).
2. Prezis calea 2 mai sigură, cu pază de potrivire: **da**.
3. Prezis „probabil semnătura”: **greșit** — semnătura e identică în afară de amprentă (sigur). Opritorii posibili sunt alții: K2 și Z4-2.
