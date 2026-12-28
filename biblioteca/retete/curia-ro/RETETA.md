# Rețeta `curia-ro` v0 — Curtea de Justiție a UE în română, 2007–2012, fără persoane fizice (Î73 = (a))

Scrisă de sesiunea `biblioteca`, 28 dec 2026, ~19:55 (pornirea centrului 19:28; răspunsul centrului 19:26 p. 2). Catalog 9.13.
Fișa sursei: `echipa-25/e25-surse-ro/FISE.md` §3.1 și `e25-surse-ro2/FISE.md` fișa 3 (două citiri ale paginilor de licență);
eu am recitit azi `robots.txt` al Oficiului pentru Publicații (`op.europa.eu/robots.txt`: `Allow: /`; serviciul SPARQL nu e oprit).
**Trece pe la centru** (sursă nouă de adus, punctul 7). Niciun text din documente în hub.

## 0. Licența (citită de `e25-surse-ro` și `e25-surse-ro2`; de recitit de mine înainte de „gata”)
Pagina CURIA „Drepturi de autor” (`curia.europa.eu/site/jcms/d2_5167/ro/drepturi-de-autor`): deciziile din baza de jurisprudență
pot fi reproduse cu sursa numită, fără denaturare, cu indicarea modificărilor. Lângă date: „Sursa: Curtea de Justiție a
Uniunii Europene, curia.europa.eu; text neautentic, modificat prin program: marcaj scos (lista regulilor în această rețetă)”.

## 1. Regulile de alegere (scrise ÎNAINTE de a le aplica pe listă; nu se schimbă după cifre)
Lista vine dintr-o interogare SPARQL la `publications.europa.eu/webapi/rdf/sparql` (§2): CELEX, felul, data, titlul românesc.
- **CU0:** doar hotărârile (`cdm:judgement`) și concluziile avocaților generali (`cdm:opinion_advocate-general`) datate
  1 ian 2007 – 31 dec 2012, cu expresie românească. Ordonanțele: nu în v0.
- **CU1 — părțile:** a doua bucată a titlului (între primul și al doilea `#`). Se taie în părți la ` împotriva `, `, `, ` și `,
  `; `; se scot parantezele (numerele cauzelor) și „ș.a.”.
- **CU2 — o parte e „nu persoană” doar dacă** conține (fără să țină seama de litere mari) un cuvânt din lista statelor și
  instituțiilor (§1a) **sau** un semn de formă juridică de firmă / organizație ca **cuvânt întreg** (§1b). Altfel e
  socotită persoană (inclusiv inițialele „X”, „A și G”: oameni cu numele ascunse).
- **CU3:** documentul intră doar dacă **toate** părțile sunt „nu persoană”. Cauzele Tribunalului Funcției Publice (CELEX cu
  `FJ`) ies toate (funcționari = persoane). Documentele ale căror cauze sunt oprite în `curia.europa.eu/robots.txt` ies.
- **Proba (înainte de aducere):** 30 de documente alese la întâmplare dintre cele care intră (sămânța 2026122820): citesc
  părțile; **„persoană fizică printre părți” trebuie să fie 0**; altfel regula se strânge (v1, cu motivul) și proba se repetă.
- **§1a (state, instituții, autorități):** comisi, consiliul, parlamentul, republic, regat, statul, stat , ducat, irland,
  minister, guvern, bundesrepublik, land , stadt, gemeente, comune, comunidad, finanzamt, zollamt, agenzia, agencia, agence,
  agenția, administración, administration, administrația, oficiul, autoritat, autorité, autorità, commissioners, staatssecretaris,
  état, staat, valsts, úřad, urząd, inspector, ombudsman, banca centrală, curtea de conturi, comitetul, institutul, bundesamt,
  bundesanstalt, landkreis, provincia, region, kommune, kunta, municipiul, prefect, procuror, ufficio, tesoro, hacienda,
  belastingdienst, skatteverket, revenue, customs, council, authority, national, consejo, consiglio, conseil, kamer, kammer.
- **§1b (forme juridice, cuvinte întregi):** ltd, limited, plc, gmbh, ag, kg, kgaa, sa, s.a., spa, s.p.a., srl, s.r.l., sarl,
  s.à r.l., sàrl, sas, sca, scrl, nv, bv, cv, vof, oy, oyj, ab, as, a/s, aps, asa, kft, zrt, nyrt, rt, sp., s.r.o., a.s., spol.,
  d.o.o., d.d., ood, eood, ad, ead, ehf, inc, llc, corp, corporation, company, co, sl, s.l., sal, coop, cooperativa,
  coöperatie, eg, ev, e.v., asbl, vzw, vereniging, stichting, verband, verein, association, asociația, federația, federation,
  union, uniunea, fondazione, fundația, foundation, consorzio, bank, banca, banque, holding, group, sc, s.c., se.
  (Fără `GbR`, `OHG`, „Ingenieurbüro”: sunt firme ale unor persoane cu numele lor.)

## 2. Pașii (Laboratorul, pe TUF; prioritate mică; ritm blând)
1. Lista: interogarea `lista.rq` (în acest dosar) la serviciul SPARQL, ieșirea CSV; în hub doar numărătoarea și SHA-256.
2. Alegerea: `martor/alege_curia.py lista.csv alese.tsv` (regulile CU0–CU3; aceeași listă de la mine, MĂSURATĂ, e în §4).
3. Aducerea: pentru fiecare CELEX din `alese.tsv`, documentul XHTML românesc de la Oficiul pentru Publicații (adresa și forma
   cererii: v1 a rețetei, după ce încerc un document de probă), **o cerere la 10 secunde**, fără reluări în buclă; totul în
   `<biblioteca>/deoparte/curia-ro-2007-2012/`, nedesfăcut în rafturi până la rețeta de curățare.
