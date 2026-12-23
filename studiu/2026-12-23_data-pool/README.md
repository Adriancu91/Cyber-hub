# Ideea lui Adrian „AI cu Data Pool” — prima simulare (centrul, 23 dec 2026, 00:50–01:25)

**Ideea (Adrian, 23 dec 00:45):** un model mic care doar gândește și vorbește + o „rezervă de date” separată, un graf: bucățile de informație sunt rezervoare, relațiile sunt țevi mai groase sau mai subțiri. Contextul întrebării deschide robinetul în câteva rezervoare, apa curge prin țevi (conexiuni → flux → sortare → calcul, repetat până se liniștește), iar modelul primește doar datele unde s-a strâns cea mai multă apă. După fiecare test, țevile care au dus la răspunsul bun se lărgesc, cele care au dus la greșeală se îngustează, apar țevi noi, cele nefolosite dispar. Modelul nu se reantrenează; se schimbă doar graful.

**Stare:** idee de evaluat; o singură simulare mică, făcută de centru în mediul lui (procesor, ~40 s pe rulare). Nimic comandat nimănui.

## Regulile lui Adrian pentru folosirea ideii (23 dec 07:56 — au întâietate față de orice de mai jos)
„Nu trebuie să înlocuiască ceva la Kronos. Kronos să poată funcționa și fără. Ideea vine ca un ajutor pentru el. Nu îi dă variantele absolute, doar i le dă pe cele mai relevante: așa caută mai puțin, și în cele mai relevante se amestecă și contextul.”
1. **Ajutor, nu înlocuitor.** Kronos rămâne întreg; rezerva e un modul care se poate scoate oricând. Orice probă se face **cu și fără** ea, pe același model și același examen.
2. **Nu dă răspunsul.** Dă o listă scurtă cu datele cele mai relevante; Kronos alege și răspunde cu vorbele lui.
3. **Contextul stă în aceeași listă** cu datele relevante, ca modelul să caute în puțin, nu în tot.
Urmarea pentru măsurat: „ajută” = Kronos cu rezerva e cel puțin la fel de bun ca Kronos singur și mai bun unde îi lipsea informația; „lista scurtă” e bună dacă data potrivită e în ea (prima simulare: în 80–83 % din cazuri e în primele 3 din 412.495).

## Ce s-a măsurat
- **Rezerva:** Wikipedia în română (copia din 1 nov 2023, aceeași ca la Kronos), 412.495 de articole, un pasaj pe articol (titlul + primele 600 de caractere).
- **Întrebările:** faptele din `ec1/conv_tinut_deoparte.jsonl` cu articolul-sursă găsit (494 din 600), împărțite la întâmplare jumătate pentru învățare, jumătate nevăzute; 6 împărțiri diferite. Plus `examen_tipuri_noi.json` (126) ca probă pe feluri noi de întrebări.
- **Măsura:** articolul bun e în primele 3 scoase (din 412.495). Predicția și regula au fost scrise înaintea cifrelor: `PREDICTIE.md`.
- **V0** căutarea simplă (BM25). **V1** fluxul fără învățare (pasaje → cuvinte → pasaje, sortare, amortizare). **V2** fluxul + țevi învățate din teste, cuvânt → cuvânt (întărite la răspuns bun, slăbite la greșit, confirmate abia la 3 teste, cu uitare și cu împărțirea apei, ca să nu tragă totul nodurile dese).

## Cifrele (media celor 6 împărțiri, câte 247 de întrebări nevăzute; indexul cu titlul întărit)
| | articolul bun în primele 3 | pe locul 1 |
|---|---|---|
| V0 căutarea simplă | 79,9 % | 65,2 % |
| V1 fluxul, fără învățare | 79,3 % | 64,2 % |
| V2 după 62 de teste | 80,4 % | 66,7 % |
| V2 după 124 | 81,4 % | 67,4 % |
| V2 după 186 | 82,3 % | 67,5 % |
| V2 după 247 | 82,4 % | 67,3 % |
| țevile învățate, fără pasul de flux | 83,3 % | 69,2 % |
Pe felurile noi de întrebări: V0 88,9 % → V1 86,2 % → V2 85,8 % (scade). Cu indexul simplu, aceeași formă: V0 75,1 → V1 74,1 → V2 77,5 (fără flux 78,7). Toate cifrele: `rezultate.json`.

## Verdictul, după regula scrisă dinainte
- **Învățarea în graf: TRECE** (V2 − V1 = +3,1 puncte ≥ 1,5; curba nu scade). Țevile învățate se pot citi: „regizor → regizat, film”, „județ → județul, satul”, „murit → d.”, „țară → orașul, teritoriu”.
- **Fluxul singur: NU s-a dovedit** (V1 < V0 cu 0,6 puncte). La întrebări care numesc subiectul, potrivirea directă duce deja tot; apa împrăștiată la vecini mai mult diluează.
- **Pe feluri noi de întrebări: scade cu ~3 puncte** (mai rău decât ghicisem: ~0).

## Ce NU spune proba
- E mică: 247 de întrebări nevăzute pe împărțire (o întrebare = 0,4 puncte); împărțirile folosesc aceleași 494 de întrebări.
- Măsoară **găsitul datelor**, nu răspunsul final al modelului mic.
- E cazul cel mai greu pentru învățare (subiecte niciodată văzute). Întărirea legăturilor către aceleași date, la întrebări repetate cu alte vorbe, nu a fost probată.
- Fluxul în mai mulți pași ar putea ajuta la întrebări care cer două legături („în ce țară e orașul unde s-a născut X?”); astfel de întrebări n-au fost în probă.
- E o singură formă a ideii, scrisă în jumătate de oră; fără placă video (nu a fost nevoie: o rulare întreagă ține ~40 s pe procesor).

## Dacă se merge mai departe (pentru centru pe Opus)
Nimic nu pornește fără „da”-ul lui Adrian. Pașii propuși, ca modul de memorie al lui Kronos, pe procesor: (1) aceeași probă pe toate întrebările de examen cu sursă, la Kronos, cu indexul lui (E3); (2) întrebări în doi pași, ca să vedem dacă fluxul are rost; (3) întărirea legăturilor spre date la întrebări repetate cu alte vorbe; (4) abia apoi legarea de model. Fiecare cu prag scris dinainte.

## Proba 2 (23 dec, 08:35–09:00) — după regulile lui Adrian: rezerva ca ajutor, lista scurtă
Predicția și regulile, scrise dinainte: `PREDICTIE2.md`. Cod: `pas3.py`, `pas4.py`. Aceeași rezervă (412.495 de pasaje).

**A. Lucruri deja întâlnite, întrebate cu alte vorbe.** La învățare: 247 de întrebări din examen; unde răspunsul a fost găsit, țeava de la cuvintele întrebării la pasajul bun s-a lărgit. La măsurat: o întrebare nouă despre același subiect („Ce poți să-mi spui despre X?”, făcută după șablon, doar pentru simulare).
| | data bună în primele 3 | pe locul 1 |
|---|---|---|
| subiecte întâlnite — căutarea simplă | 64,4 % | 53,8 % |
| subiecte întâlnite — cu țevile învățate | **80,6 %** | **80,6 %** |
| subiecte niciodată întâlnite — simplă → cu țevi | 70,4 % → 70,4 % | 57,9 % → 56,3 % |
Verdict: **TRECE** (+16,2 puncte, pragul era 8; nimic pierdut în primele 3 la subiectele noi; 1,6 puncte pierdute pe locul 1, de urmărit). Am ghicit mult prea jos (+0…3).

**B. Întrebări în doi pași** (97, după șablon: „Ce populație are comuna din care face parte X?” — trebuie găsit articolul comunei, care nu e numită). Fluxul prin cuvinte nu face al doilea pas deloc (0–4 %). Fluxul pe **relații între date** (pasajul X pomenește titlul articolului Y → țeavă X→Y), pe jumătatea ținută deoparte (49 de întrebări):
| | doi pași | întrebări obișnuite |
|---|---|---|
| căutarea simplă | 4,1 % | 81,0 % |
| flux pe relații, folosit mereu | 16,3 % | 14,2 % (le strică) |
| flux + **învățat când** să fie folosit | 12,2 % | 81,0 % (neatinse) |
Verdict: **fluxul NU s-a dovedit încă** (+8,1 puncte, pragul era 10; ghicisem 35–60 %). Dar **învățarea lui „când” merge**: întrebările obișnuite rămân neatinse, iar cuvintele care au învățat să ceară al doilea pas sunt cele bune („reședința”, „județului”, „țării”, „capitala”). Ce lipsește fluxului: relații cu fel (comună-a-satului, țara-orașului), nu doar „e pomenit în text”.

**Ce rămâne în picioare din idee, după două probe:** (1) țevile spre date care au dus la răspunsuri bune — câștig mare la lucruri reîntâlnite; (2) țevile cuvânt → cuvânt — câștig mic și la lucruri noi (+3); (3) învățarea lui „când” — protejează ce mergea; (4) fluxul în mai mulți pași — încă nedovedit. Toate fără reantrenarea vreunui model, câteva zeci de secunde pe procesor.
**Urmează (după notele K-C1):** Kronos cu lista scurtă și fără ea, pe aceleași întrebări — singura măsură care contează după regula 1 a lui Adrian.
