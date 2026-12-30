# PREDARE → cyber-universe: de ce cad `telecomanda` și `telecomanda-cec3` pe TUF, cu reparația (T1-g, C-211)

**Ce:** `telecomanda/predare/T1g-scenarii.diff` (3 fișiere, 20 de rânduri noi). Se aplică pe `main` la `4c7332f`: `git apply`. Nimic pentru placă, nimic schimbat pentru om: două numărători și ordinea unor rânduri de probă.
**Nu cere loc înaintea lucrărilor de până pe 5 ianuarie**; doar scapă bancul de două roșuri false.

| Scenariul | Pricina | Cât de sigur | Reparația |
|---|---|---|---|
| `telecomanda` (lipsește mereu doar „am scris 5 randuri pe ecran”) | proba scria rândurile la 1,5 s după legare. De la P6-614 primul cadru așteaptă 1 s un `salut`, deci prima `verifica` vine la ~1,4 s; pe un calculator încărcat vine **după** rânduri, iar `qemutest.py` caută textele în ordine | **sigur**: aici, cu procesorul încărcat, a căzut 5 din 5, cu același rând lipsă; liber, marginea era de 0,13 s | proba așteaptă prima `verifica`, nu un ceas: 5 din 5 cu procesorul încărcat (fără rândul de `CEC3` de mai jos), plus una liberă cu diferența întreagă |
| `telecomanda-cec3` (lipsesc „ecranul ascuns”, „CONTROL PORNIT”, „a spus gata”; 11 din 15) | dacă `salut` ajunge după acea secundă, pleacă întâi un cadru vechi, iar rândul „primul cadru CEC3” nu se mai scrie (`if frames == 1`); textele următoare se caută atunci în altă sesiune | mecanismul **sigur** (cu clientul întârziat 1,3 s: aceleași rânduri lipsă, 11 din 15); că pe TUF `salut` a întârziat: **probabil**, nu am jurnalul serial | rândul se scrie la primul `CEC3`, oricâte cadre vechi au plecat; clientul de probă primește un cadru vechi înaintea răspunsului: 3 din 3 cu întârzierea, 3 din 3 fără |

**De verificat la voi:** `tools/test.sh telecomanda telecomanda-cec3`. Predicția mea: trec din prima, 92 %; pe TUF nu mai cad cu aceste rânduri lipsă, 85 %.

## Ce am văzut la legarea voastră din P6-614
Pagina predată, neschimbată, a mers cu `main` la `72f9ec5` în QEMU, în cloud (`simulator/README.md`, „T1-g”): `CEC3`, control, taste cu ă â î ș ț, text copiat și fișiere în ambele sensuri, reluarea. Nimic de reparat la legare.
**Rămân, fără grabă:** forma nouă a lui `schimb/` (T1-d: fișierul început se termină după cele 10 minute; azi e șters, iar pagina o spune), `legari/`, `plafon/`, `avertizare/`, indiciul „fereastra s-a mutat”, rotița.
