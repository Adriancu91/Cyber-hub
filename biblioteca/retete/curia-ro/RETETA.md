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

## 2. Pașii (Laboratorul, pe TUF; prioritate mică; ritm blând) — **v1, de rulat la noapte**
Lista aleasă e deja făcută de mine și stă în hub: **`alese-v1.tsv`** (doar identificatori: CELEX, felul, anul, forma, adresa
fișierului românesc la Oficiul pentru Publicații; 2.640 de rânduri, SHA-256 `7c467f0f…7af7`; niciun text din documente).
Ea vine din `lista.rq` (lista cu titluri) + `martor/alege_curia.py` v1 (CU0–CU3, CU1b) + `fisiere.rq` (adresele fișierelor).
1. (Doar citire, pe TUF) `op.europa.eu/robots.txt` — trebuie să aibă tot `Allow: /` și să nu oprească `/resource/cellar/`;
   altfel oprire și rând în hub.
2. Pentru fiecare rând din `alese-v1.tsv`: `GET <adresa>/DOC_1` (MĂSURAT de mine pe 7 documente: răspunde fișierul XHTML /
   HTML românesc, ~250 KB cu marcaj), **o cerere la 10 secunde**, o singură încercare pe document (un eșec se notează, nu se
   reia în buclă), fiecare fișier ca `<celex>.html` în `<biblioteca>/deoparte/curia-ro-2007-2012/`. Durata: ~7 ore 20 de minute
   (2.640 × 10 s); mărimea ~0,7 GB (SOCOTIT: 2.640 × ~250 KB). Nedesfăcut în rafturi până la rețeta de curățare (v2).
3. În hub (`laborator-tuf/biblioteca/curia-ro/SUME.md`): câte au venit, câte au eșuat (cu codul), octeții, SHA-256 al listei
   de sume `SHA256SUMS` (fișierul de sume rămâne pe TUF), ora începutului și a sfârșitului.

## 3. Ce urmează (eu, după sume)
- Rețeta de curățare v2: textul din `<body>`; fișierele de sub 200 de cuvinte ies (unele HTML sunt doar o notă, MĂSURAT: 1 din 7);
  numerele de paragraf păstrate; antetul cu numele judecătorilor și al avocaților generali rămâne (persoane publice în funcție).
- **Proba de 30 pe text:** „nume de om obișnuit în text” (într-o cauză între firme pot apărea angajați, directori) — trebuie 0
  sau o regulă de program care le scoate; semnul `DELICAT` (sancțiuni, azil, politică) numărat.
- Lângă date: atribuirea din §0. Raft separat „drept UE (traducere oficială)”, cu anul (ca DGT-Acquis), niciodată pe treapta 1.

## v0 rulat (28 dec ~20:05, pe lista mea) → **proba pică (2 / 30 greșite)** → v1, scrisă înainte de a doua rulare
- MĂSURAT pe lista din §2 (5.369 de documente, `lista.csv` `43a14c1c…91`): intră 2.399 de hotărâri + 603 concluzii; ies 1.946
  cu persoane, 421 ale Tribunalului Funcției Publice. Proba (sămânța 2026122820): **28 / 30 bune; 1 cu o persoană fizică**
  (cauza unui om din Țările de Jos, cu numele lui) și **1 cu titlul în altă formă** (a doua bucată e rezumatul, nu părțile).
- Cauza 1 e o **greșeală a programului**, nu a regulii: cuvintele din §1a cu spații („banca centrală”, „curtea de conturi”) au
  fost tăiate în bucăți, așa că „de” singur a ajuns semn de instituție. Îndreptat: §1a se citește pe bucăți despărțite de virgulă.
- **CU1b (nouă):** bucata a doua a titlului e socotită „părțile” doar dacă are ` împotriva `, sau dacă e o singură parte
  care trece CU2 și nu are ` - ` / ` – ` (semnul rezumatelor). Altfel documentul iese (`afara_titlu`).

### v1 rulat (28 dec ~20:15) → **proba 30 / 30**
- MĂSURAT (`martor/alege_curia.py` v1, aceeași listă): intră **2.168 de hotărâri + 510 concluzii** (2.678); ies 2.252 cu
  persoane, 421 ale Tribunalului Funcției Publice, 18 cu titlul în altă formă. Din cele 2.678, **2.640 au fișier XHTML / HTML
  românesc** (`fisiere.rq`) → `alese-v1.tsv`. Ies peste jumătate (50,1 %) din documente: e chiar regula hotărâtă de centru (Î73).
- **Proba (sămânța 2026122820, pe noua listă): 30 / 30 fără persoană fizică printre părți.** De știut: firme cu numele
  fondatorului în nume („… Helmut Lübke GmbH & Co. KG”) intră — partea e firma; o cauză de sancțiuni („Stichting Al-Aqsa”) intră
  cu semnul `DELICAT`.
- **Cuvinte (SOCOTIT din 5 documente aduse ca probă, 7.163–13.433 de cuvinte, media ~9.500):** ~25 mil. (între 15 și 30).
- `robots.txt` al `curia.europa.eu` (recitit azi): oprește 6 documente după `docid` și cauzele F-50/14, F-51/14 (2014, în afara
  anilor noștri); noi aducem de la Oficiul pentru Publicații, nu de pe `curia.europa.eu`, dar documentele acelea, dacă sunt
  printre ale noastre, ies la curățare (de legat `docid` → CELEX în v2).
