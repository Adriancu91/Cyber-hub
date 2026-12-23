# D · Conversația pusă mai ales în răcire (nu la fel în toată noaptea, nici într-o etapă separată după)

**Ce e:** la sfârșitul unei nopți rata scade („răcirea”, la noi ultimele 25 %). O lucrare a găsit că datele bune și întrebările-
răspuns aduc mult mai mult dacă intră în amestec chiar de la începutul răcirii, decât dacă vin abia într-o etapă separată de după.
La noi: aceleași simboluri de conversație pe noapte, dar mai puține pe palier și mai multe în răcire.

**Sursa (deschisă):** Hu, Tu, Han, He, Cui și alții (Liu, Sun) — *MiniCPM: Unveiling the Potential of Small Language Models with
Scalable Training Strategies* (arXiv 2404.06395v1, 2024, CC BY 4.0), https://arxiv.org/pdf/2404.06395v1 — §4.2–§6.3 și Tabelul 1
citite întocmai; ilustrația amestecului (Fig. 11) și anexele nu.

**Câștigul raportat și la ce mărime:** modele de 1,2 și 2,4 mld. (fără cap; vocabular 73.440 la 1,2 mld.), program WSD cu răcire
de ~10 % (§4.3). Tabelul 1: 2,4 mld., răcire doar pe text + 4 mld. simboluri de reglare → C-Eval 40,0 / MMLU 44,6 / GSM8K 27,7;
cu datele bune amestecate în răcire → **52,6 / 50,9 / 42,3**. La 1,2 mld.: dublarea reglării de după (6 → 12 mld.) nu schimbă
aproape nimic (MMLU 47,9 → 47,9), dar amestecul în răcire dă 49,6. Concluzia lor (§5): specializarea să înceapă din răcire.
Tot ei păstrează și o reglare separată la final (§6.2). Nu spun câte procente din răcire erau date de reglare.

**La noi:** socoteala `probe/conversatie.py`: azi răcirea vede 36 mil. simboluri de conversație (4,0 treceri); la 30 % în răcire,
108 mil. (12,1 treceri), dar noaptea întreagă urcă la 24 de treceri dacă palierul rămâne la 10 %. Varianta cinstită: **aceleași
simboluri de conversație pe noapte** — palierul (75 %) la 6,7 %, răcirea la 20 % — deci tot ~16 treceri, doar mutate.
**Ce cere de la motor:** nimic în pas; doar alegerea ferestrelor (`ferestre.bin`) după poziția în noapte.
**Costul:** cod de date (o oră); proba pe placă = o noapte cu braț față de linia de bază.
**Riscuri:** datele lor de reglare conțin seturi publice care, după nume, sunt scrise de modele (lucrarea nu spune) — noi luăm doar
ideea de timp, cu datele noastre; câștigul lor e la 10–25 × mărimea noastră și pe examene în engleză/chineză; mutarea poate lua din
nota română (mai puțin text curat la răcire). Se potrivește cu „lanțul de nopți” (fișa R-lant-nopti): ramura de răcire = locul ei.

**Proba mică pe procesor (aceeași lume fictivă ca la D-fapte-reformulate, 4 × 256):** WSD cu răcire 25 %, același număr de
întrebări văzute: (a) întrebările la fel în toată rularea; (b) 2/3 din ele în răcire; (c) toate într-o etapă separată după; 2 semințe.
**Pragul (scris acum):** trece dacă (b) − (a) > 3 × zgomotul dintre semințe și (b) > (c); nota pe text cel mult +1 % față de (a).
Pe placă (pragurile finale la Kronos): EC-1 ≥ +4 / 200, română cel mult +0,005.

**Verdict: ÎNCERCĂM — al doilea la tema 8,** după formulări (aceeași probă, un braț în plus). Ieftin și fără motor nou, dar
dovada vine de la modele mari, nu de la ale noastre, și nu adaugă text nou: doar îl mută.
