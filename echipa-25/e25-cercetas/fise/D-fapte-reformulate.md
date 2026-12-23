# D · Același fapt spus în mai multe feluri (în loc de aceeași pereche repetată de 16 ori)

**Ce e:** un model mic poate „ține minte” un text fără să poată răspunde la întrebări despre el. O lucrare arată că ajută mult dacă
fiecare fapt apare în pregătire în câteva formulări diferite și cu propozițiile în altă ordine — făcute cu reguli, nu cu alt AI.
La noi felia de conversație e repetată de ~16 ori pe noapte; ideea: aceleași simboluri, dar împărțite pe formulări diferite.

**Sursa (deschisă):** Allen-Zhu, Li — *Physics of Language Models: Part 3.1, Knowledge Storage and Extraction* (arXiv 2309.14316,
v3 2024; licența arXiv obișnuită), https://arxiv.org/pdf/2309.14316 și https://arxiv.org/html/2309.14316v2 — §1–§4.2, Fig. 1–3
citite întocmai; §5 doar începutul; §6 („celebritățile ajută minoritatea”) și anexele necitite → nefolosite.

**Câștigul raportat și la ce mărime:** biografii fictive făcute din șabloane (100.000 de oameni, 6 atribute, ~50 de șabloane pe
propoziție), GPT-2 cu **12 × 768 (124 M)** — exact mărimea noastră — antrenat de la zero, ferestre de 512. Întrebări pentru
jumătate din oameni, notă pe cealaltă jumătate (potrivire exactă). O singură formulare: **9,7 %**; 5 formulări: 41,0 %; 2 formulări
+ ordine amestecată: 91,2 %; 5 + amestecat: **96,6 %** (Fig. 3, Rezultatul 3). Întrebările amestecate în pregătire (80 % din intrări
întrebări): 86,6 % chiar cu o formulare. Spun că lipsa formulărilor nu se repară „oricât de mare e modelul sau finețea” (§1).

**La noi:** amestecul există deja (felia de 10 % stă în toată noaptea), deci partea „amestecat” o avem. Ce lipsește: perechile C1–C2
(`e25-pachete/LANT-DATE.md`) dau fiecare fapt Wikipedia într-un singur șablon, iar `probe/conversatie.py` arată **16,15 treceri** pe
noapte prin aceleași 8,91 mil. simboluri (la fel cu `PROBE-1.md`). Formulările s-ar face cu șabloanele noastre, din același fapt.
**Ce cere de la motor:** nimic; doar generatorul de perechi (Kronos, `conversatie_chat.py`) cu 4–5 șabloane pe fapt și ordinea
propozițiilor amestecată, cu semințe fixe. Simbolurile pe noapte rămân aceleași.
**Costul:** cod de date (o seară); textul feliei crește de ~4–5 ori, trecerile scad de la ~16 la ~4 (repetarea iese mai ieftină).
**Riscuri:** lucrarea folosește date fictive curate, cu 6 atribute fixe; faptele din Wikipedia sunt mai murdare; șabloanele noi
trebuie trecute prin aceleași filtre față de EC-1 (bucățile comune de 6 / 8 cuvinte, C3); amestecarea propozițiilor poate strica
textul românesc legat („el”, „acolo”) — lucrarea pune numele întreg în loc de pronume (fullname, 48,9 % singur).

**Proba mică pe procesor (pentru e25-sim-a sau Kronos, model 4 × 256, motorul propriu în SIMULARE):** 2.000 de persoane fictive
românești × 6 atribute, din șabloane scrise de noi; întrebări pentru 1.000, nota pe celelalte 1.000; același număr de simboluri în
toate brațele: (a) 1 formulare; (b) 5 formulări + ordine amestecată; 2 semințe. **Pragul (scris acum):** trece dacă (b) ≥ 2 × (a) și
(b) − (a) > 3 × zgomotul dintre semințe. Apoi pe placă, față de linia de bază: N2 ≥ +3 / 200, N1 cel mult +0,01 biți pe octet, română
cel mult +0,005 (pragurile finale le scrie Kronos la pre-înregistrare).

**Verdict: ÎNCERCĂM — primul la tema 8.** Lovește chiar slăbiciunea de azi (faptele nevăzute, ~13–22 %), la mărimea noastră, fără
operație nouă în motor și fără alt AI; și mută felia de conversație din zona „după 16 treceri nu mai aduce” (fișa R-repetare).
