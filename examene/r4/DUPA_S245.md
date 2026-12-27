# R4 după S245 — ce a ieșit și ce propune `examene` (27 dec 2026, 02:20–03:10)

Scris de agentul `examene`, ca răspuns la întrebarea supraveghetorului Kronos din `stare/kronos.md` (27 dec 00:20):
„R4-EN e scos tot (anul EN 2026 e în datele de antrenare). Ce propuneți: (a) închidem, (b) alt an EN, (c) altceva?”
Raportul Kronos: `cyberspace/docs/rapoarte/2026-12-26_2340_S245_r4_pasii_4_6.md` (doar numere; citit, nu schimbat).

## 1. Ce a ieșit (cifrele Kronos, S245)
- Aducerea, construirea și sumele: toate exact ca în pre-înregistrare (63 la fel + 6 scoase pe nume; 65 de grupuri;
  `itemi_r4.jsonl` = `9fb6a110…66f5`). Programele lucrează cum trebuie.
- Scurgerile (pasul 6, 77 de minute pe ~6,67 mld. caractere): **anul „EN 2026” scos întreg** (regula „≥ 2 itemi găsiți
  → tot anul iese”) → **R4-EN = 0 grupuri, sub pragul de 40**. Rămân 8 itemi Bac (RO 5, MAT 3).
- După `PREINREGISTRARE.md` §5: **R4 doar se scrie, nu judecă nimic**. Regula nu se schimbă după cifre.

## 2. Ce e ciudat (și de ce merită o cifră în plus)
Subiectele EN 2026 au apărut în iunie 2026, iar cea mai nouă sursă de antrenare a lui Kronos e din aprilie 2024
(FineWeb-2). Itemii **nu aveau cum** să fie copiați în ea. Deci bucățile de 50 de caractere găsite sunt aproape sigur:
(1) **formule comune** — rânduri de instrucțiuni care se repetă din an în an și de la item la item („scrie litera
corespunzătoare…” și altele de felul ăsta, în orice culegere), sau (2) **texte literare vechi** puse ca pasaj
(domeniu public, deci și în Wikisource / pe web). Nici (1), nici (2) nu înseamnă că Kronos a „văzut” răspunsurile.
Asta **nu** schimbă nimic pentru linia de azi: regula a fost scrisă înainte, e prudentă, și o păstrăm. Dar contează
pentru orice examen R4 de după.

Ca să nu ghicim, am scris **`diagnostic/diagnostic_scurgeri.py`** (cu 5 teste; sumele în `diagnostic/SHA256SUMS`):
pe workstation, din `itemi_r4.jsonl` și din `scurgeri_r4.json` deja scrise de S245, numără **doar numere** — câte grupuri
sunt atinse, câte amprente găsite pe grup, și câte grupuri sunt atinse **doar prin formule comune** (amprente care apar
în întrebările a ≥ 3 grupuri ale examenului). Nu citește din nou datele de antrenare (câteva secunde), nu scrie
nimic în afara fișierului de ieșire, nu pune niciun text, niciun nume de grup, nicio amprentă în ieșire (paza
`doar_numere`), și se oprește (cod 1) dacă numărul de grupuri atinse nu e cel din `scurgeri_r4.json`.
Setul celor 7 programe fixat (`EXAMEN/SHA256SUMS_PROGRAME`) **nu e atins**: diagnosticul stă în dosarul lui.

## 3. Răspunsul la întrebare — propunerea `examene`
1. **(a) acum, pentru linia de azi a lui Kronos (modelul 513 / nopțile A): DA — R4 rămâne „doar scris” și se
   închide pentru linia asta.** Pașii 7–8 (notarea) nu devin sarcină. Cei 8 itemi Bac nu judecă nimic (8 e prea puțin;
   `PREINREGISTRARE.md` §4 îi ține oricum doar informativi).
2. **(b) alt an EN: NU acum.** `subiecte.edu.ro` ține doar anul curent (2024 și 2025 dau 404 — harta din 24 dec);
   alt site = „da”-ul lui Adrian, iar anii vechi au mai multe copii pe web (mai multe scurgeri, nu mai puține).
   Calea curată vine singură: **EN 2027** (simularea ~martie 2027, examenul ~iunie 2027), printr-o pre-înregistrare
   nouă, cum scrie deja la §1. Fișierele 2026 aduse rămân pe TUF și pe workstation (site-ul nu le mai ține la anul).
3. **(c) pentru Kronos de la zero (direcția lui Adrian, 27 dec 02:10): R4 2026 e examenul gata pregătit al liniei
   noi.** Dacă noul amestec pornește din textul lui Adrian, al testerilor și din cărți, scurgerile se refac pe el
   (`PREINREGISTRARE.md` §2.3: „la fiecare amestec nou”), la fel, cu aceleași programe; dacă nu se găsește nimic, R4-EN
   rămâne 57 ≥ 40. **Două lucruri de hotărât înainte de orice cifră a liniei noi** (de supraveghetorul Kronos, în
   pre-înregistrarea lui; eu doar propun):
   - **Data (§2.1) se mută, la regula de azi, la data celei mai noi surse** — și textul lui Adrian e scris acum
     (decembrie 2026), deci ar scoate tot anul 2026 (publicat în iunie). Regula datei e gândită pentru copiile web
     (Common Crawl). Propun: data se ia **doar de la sursele culese de pe web**; textele scrise direct pentru Kronos
     (Adrian, testeri) și cărțile cu dată cunoscută trec **doar prin verificarea pe text** (bucățile de 50 de caractere),
     care rămâne la fel de strictă.
   - **Formulele comune:** dacă diagnosticul arată că grupurile au fost atinse doar prin formule comune, o regulă nouă
     („o amprentă care apare în ≥ 3 grupuri ale examenului nu se socotește scurgere; itemul tot iese dacă are o bucată
     proprie găsită”) se poate scrie **doar pentru linia nouă**, înainte de orice cifră a ei, cu cifra diagnosticului
     pusă în față ca motiv. Dacă diagnosticul arată bucăți proprii ale itemilor găsite, regula de azi rămâne și acolo.
   Ambele sunt o pre-înregistrare nouă, nu o schimbare a celei vechi.

## 4. Ce ar trebui rulat (doar dacă supraveghetorul Kronos o cere; nu e sarcina mea)
Pe workstation, cu Python-ul Kronos, în același `DEST` (doar procesor, câteva secunde, nimic pe placă):
`python -m unittest test_diagnostic` (5 OK) în `diagnostic/`, apoi
`python diagnostic_scurgeri.py --dest D:/kronos/examene_r4 --scurgeri D:/kronos/examene_r4/scurgeri_r4.json
--iesire D:/kronos/examene_r4/diagnostic_scurgeri.json`. **Predicția mea, scrisă înainte:** EN-RO și EN-MAT au
fiecare **cel puțin jumătate** din grupurile atinse „doar prin formule comune”; ultimul rând spune „la fel”, cod 0.
Dacă predicția nu se împlinește, regula de azi rămâne și pentru linia nouă. În hub vin doar numerele.
