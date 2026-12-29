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

---

# v2 — rețeta de curățare (scrisă 29 dec 2026, ~09:00, după sumele Laboratorului din 04:35)

## 4. Ce a venit (MĂSURAT de Laborator, `laborator-tuf/biblioteca/curia-ro/SUME.md`)
2.599 de fișiere din 2.640 (41 × 404, nereluate), 159.806.752 o., `SHA256SUMS` `608e4b32…19a4`. Manifestul aducerii:
`manifeste/curia-ro-2007-2012.json`. Licența: §0 (citită de `e25-surse-ro` și `e25-surse-ro2`). **Recitirea mea de azi n-a
mers** (unealta de citire a paginilor a rămas fără încuviințare în sesiune) → rândul din Î77 (1); „gata” nu se cere fără ea.

## 5. Regulile CC0–CC9 (scrise înainte de rularea pe TUF; nu se schimbă după cifre)
Proba de formă (de ce sunt așa regulile): 64 de documente aduse de mine de la Oficiul pentru Publicații, câte unul la 4 s,
în afara hub-ului (sămânța 2026122908 pentru 40, apoi 2026122909 pentru încă 24, alese din `alese-v1.tsv`; 2 au dat 404).
- **CC0 — forma.** `listNotice` cu ancora `MO` = **F2** (hotărâre întreagă, forma simplă); `listNotice` cu ancora `OP` = **F4**
  (concluzii); alt `listNotice` = **SUMAR** (doar „obiectul” și „dispozitivul”, câteva rânduri) → iese; `fmx2xhtml` cu
  paragrafe `count` = **F1** (hotărâri și concluzii întregi, din Repertoriu); `C01Introduction` / `C02MotClenumerote` = **SUMAR**
  (rezumatul cu cuvinte-cheie al Tribunalului, nu textul) → iese; altceva = `NECUNOSCUT` → iese. MĂSURAT pe 62: F1 18,
  F2 15, F4 5 (+1 scos de CC9), SUMAR 23 (37 %).
- **CC1 — textul unui paragraf:** `<p …>…</p>`; `<br>` = spațiu; orice etichetă scoasă; entitățile numerice și
  `&lt; &gt; &quot; &apos; &nbsp; &amp;` desfăcute (alte entități n-am văzut în F1 / F2 / F4).
- **CC2 — începutul:** F1 de la paragraful `count` cu `id="point1"` (punctul 1; fără el → `FARA_PUNCT1`, iese); F2 de după
  ancora `MO`; F4 de după ancora `OP`. **Tot ce e înainte iese**: antetul, cuvintele-cheie, **părțile cu reprezentanții lor
  (agenți, avocați — persoane fizice cu numele întreg)**, completul de judecată, grefierul, lista observațiilor depuse.
  Varianta mai strictă (`REGULI.md` §2): scoate și numele judecătorilor, deși sunt persoane publice în funcție.
- **CC2b — cuprinsul** de la începutul concluziilor F4: „Cuprins”, apoi titlurile, până la a doua apariție a primului titlu.
- **CC3 — sfârșitul (F1):** la primul dintre `<div class="signaturecase"`, `<hr class="note"`, `</body>`: semnăturile
  (nume de judecători și grefieri), cuprinsul de la coadă și notele de subsol ies.
- **CC4 — notele de subsol:** F1: `<span class="note">…</span>` (semnul notei) scos; **CC4b:** când semnul stă între
  paranteze, „ (…)” iese întreg, cu albul dinainte (și `&nbsp;`). F2 / F4: paragrafele de la coadă „(n) – …” / „(n) .”, dacă
  sunt numerotate la rând, ies; semnele lor „cuvânt(n)” (lipite de cuvântul dinainte) ies doar pentru n-urile acelea, cu
  spațiul de după dacă urmează `. , ; : )`. „articolul 4 alineatul (2)” rămâne (are spațiu înainte).
- **CC5 — albul** (spațiu, tab, CR, LF, U+00A0, U+2009, U+202F) strâns într-un spațiu; capetele tăiate; paragrafele goale
  ies; F1: numărul punctului (sau liniuța) lipit cu un spațiu de paragraful lui. Paragrafele unite cu LF.
- **CC6 — sedila → virgula** (ş ţ Ş Ţ → ș ț Ș Ț), ca la DGT. „ã” **nu** se schimbă (apare în nume portugheze).
- **CC7 — scurt:** sub 200 de cuvinte → iese.
- **CC8 — `robots.txt` al `curia.europa.eu`:** lista CELEX oprite (`oprite.txt`) — **goală azi**: cei 6 `docid` opriți nu se
  pot lega de CELEX fără să deschid chiar paginile oprite → Î77 (4).
- **CC9 — oameni:** un cuvânt de politețe (domnul, doamna, dl, dna, domnii, doamnele … , Herr, Frau, Mr, Mrs, Ms) urmat de
  un nume întreg (literă mare + literă mică, după eventuale inițiale „I. M.”) → **documentul iese întreg** (`NUME_OM`; în probă:
  1 — un intervenient om, numit în dispozitiv, pe care titlul nu-l arăta). Numai inițiale („domnul M.”: Curtea a ascuns
  numele) → rămâne, numărat `CU_INITIALE` → Î77 (2).

## 6. Unealta și martorul
`unelte/curia_text` 0.1.0 (Rust `no_std + alloc`, fără dependențe, 4 teste pe fragmente inventate) și martorul
`martor/curata_curia.py` (Python standard): **aceeași ieșire la octet** pe cele 62 de fișiere ale probei (MĂSURAT:
`texte.jsonl` 2.088.994 o., SHA-256 `55b1d624…f34d`; numărătorile identice). Ieșirea: un rând JSON pe document —
`id` (CELEX), `fel`, `an`, `forma`, `cuvinte`, `text`; numărătorile pe stderr.

## 7. Proba pe text (30 de documente din cele 38 păstrate, sămânța 2026122910; lista: `proba30` `ddcae903…901b`)
Citite de mine pe câte trei ferestre (începutul ~55 de cuvinte, o fereastră la întâmplare ~55, sfârșitul ~40), plus
numărători prin program pe tot textul (etichete rămase, sedile, alt alfabet, dubluri, cuvinte englezești, semne de notă,
politețe + nume, inițială + nume).
| curate | cu resturi | altă limbă | bănuială de text generat / tradus automat | dubluri | greșite / goale în sursă |
|---|---|---|---|---|---|
| **27** | 0 (după CC4b; înainte 3: „()”, „ ,”) | 0 | 0 (traduceri oficiale ale Curții, făcute de oameni) | 0 | **3** — date lipsă chiar în sursă („din , p.”, „la , reclamanta”) |
→ **27 / 30 = 9 din 10**, la prag. Nume de om obișnuit: **0** nume întregi; 1 document cu inițiale (`domnul M.` × ~25, un
caz de concurență). Resturi mărunte lăsate (din sursă, nu din curățare): indici pierduți („NO x”), „Times New Roman ,”.
Date lipsă din sursă: 6 din 38 de documente păstrate (MĂSURAT) → Î77 (3). Cuvinte englezești: doar nume de instanțe
(„High Court of Justice”). Nimic îndreptat cu mâna (0 cuvinte).

## 8. Cât iese (SOCOTIT din probă, de verificat pe TUF)
Păstrate 38 din 62 (61 %); 294.167 de cuvinte la 3.400.576 o. de intrare → pe 159.806.752 o.: **~13,8 mil.**; după număr
(2.599 × 61 % × 7.741 de cuvinte în medie): **~12,3 mil.** → **~13 mil. (11–15)**, nu ~25 mil. cât socotisem din 5 documente
(atunci n-aveam niciun SUMAR printre ele). Ies ~39 % din documente, mai ales SUMAR (nu sunt textul întreg).

## 9. Pașii pe TUF (Laboratorul; prioritate mică; nimic adus, doar citit ce e deoparte)
1. `cargo build --release` în `biblioteca/unelte/curia_text` (fără dependențe); `cargo test` → 4 trecute.
2. `curia_text <biblioteca>/deoparte/curia-ro-2007-2012 biblioteca/retete/curia-ro/alese-v1.tsv <biblioteca>/rafturi/curia-ro/v2/texte.jsonl`
   (fără `oprite.txt` cât Î77 (4) nu e închisă); numărătorile (stderr) → `numaratori.txt`.
3. Martorul: `python3 -I biblioteca/retete/curia-ro/martor/curata_curia.py <aceleași> <alt>/texte.jsonl` → SHA-256 trebuie să
   fie același, numărătorile la fel.
4. În hub (`laborator-tuf/biblioteca/curia-ro/SUME-v2.md`): numărătorile, `CUVINTE`, SHA-256 și octeții lui `texte.jsonl`.
   Textele rămân pe TUF, **deoparte** până la Î77 și la „gata” al centrului.
**Predicția (scrisă înainte):** PASTRAT_F1 + F2 + F4 între 1.400 și 1.800; SUMAR între 750 și 1.150; NUME_OM sub 130 (5 %);
CU_INITIALE sub 260 (10 %); FARA_PUNCT1 + NECUNOSCUT + CODARE sub 26 (1 %); CUVINTE între 11 și 15 mil. **Regula:** Rust =
martorul la octet, altfel oprire. CUVINTE în afara plajei 9–18 mil. sau oricare din ultimele trei peste prag → nu e „gata”:
citesc pricina (o formă nouă de fișier) și scriu v3.
**Rezultatul (Laboratorul, 29 dec 09:03, `laborator-tuf/biblioteca/curia-ro/SUME-v2.md`, MĂSURAT):** Rust = martorul la octet
(`b1464943…a902c`, 83.331.455 o.); păstrate 1.520 (880 + 474 + 166), SUMAR 959, NUME_OM 111, CU_INITIALE 28, NECUNOSCUT 9,
FARA_PUNCT1 0, CODARE 0; CUVINTE 11.799.586 → **toate în plajă**, fără v3.
