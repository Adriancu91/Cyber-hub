# Proba D2 — formulările, repetate cu încă 4 semințe (SIMULARE pe procesor, model 4 × 256) — REZULTAT

**Pe scurt (2026-12-24 11:55; (c) adăugat la 13:25): la pragul centrului TRECE.** Pe semințele noi 3–6, cele 5 formulări + ordinea amestecată dau în
medie **36,4 %** față de **7,3 %** cu o formulare (de **5,0 ori**), iar cea mai slabă sămânță (b) (**16,5 %**) e peste cea mai
bună sămânță (a) (**8,6 %**). Ambele jumătăți ale pragului sunt îndeplinite. Cu toate 6 semințele (doar informativ): (a) 7,7 %,
(b) 39,8 %; și aici cea mai slabă (b), 16,5 %, e peste cea mai bună (a), 10,4 %.
**Ce rămâne nesigur:** cât de mare e câștigul. La (b) semințele merg de la 16,5 % la 61,2 % (abaterea standard ~17 puncte pe
6 semințe), la (a) doar de la 6,3 % la 10,4 % (~1,6 puncte). Direcția e dovedită aici; mărimea, nu.

Totul e SIMULARE pe un procesor cu 2 fire, pe un model mic (4 × 256, ~3,6 mil. de parametri, vocabular 1.776 din textul lumii)
și pe o lume inventată (`../proba-d/genereaza.py`, sămânța lumii 2026): nu promite nimic pentru Kronos și nu spune nimic despre
placă. Datele sunt doar pentru simulare (oameni inventați, șabloane de probă), nu pentru textul de învățare al lui Kronos.
Predicția, scrisă înaintea rulărilor: `PREDICTIE.md`. **Pragul (centru, 2026-12-24 05:52), neschimbat:** trece dacă cea mai slabă
sămânță (b) e peste cea mai bună sămânță (a) ȘI media (b) ≥ 2 × media (a); verdictul doar pe semințele 3–6.

## Tabelul — 7.200 de pași de pregătire + 1.200 de întrebări, lot 16 × 128 (aceeași rundă a doua ca la proba D)
Nota = potrivire exactă pe cele 6.000 de întrebări ale celor 1.000 de oameni nevăzuți la întrebări. „Memoria” = paza:
a ținut minte biografia văzută (500 de oameni, ~2.700 de fapte). „Văzuți” = întrebările pe care le-a învățat.
| braț | sămânța | memoria | nota nevăzută | văzuți | memoria pe drum (1.800 / 3.600 / 5.400) | cât a durat |
|---|---|---|---|---|---|---|
| (a) o formulare | 1* | 100,0 % | 10,38 % | 99,5 % | 62 / 98 / 100 | 43,0 min |
| (a) o formulare | 2* | 100,0 % | 6,67 % | 99,2 % | 62 / 98 / 100 | 46,1 min |
| (a) o formulare | 3 | 100,0 % | **6,27 %** | 99,5 % | 55 / 99 / 100 | 36,9 min |
| (a) o formulare | 4 | 100,0 % | **8,63 %** | 99,1 % | 61 / 98 / 100 | 36,3 min |
| (a) o formulare | 5 | 100,0 % | **7,62 %** | 99,3 % | 59 / 98 / 100 | 40,8 min |
| (a) o formulare | 6 | 100,0 % | **6,60 %** | 99,2 % | 53 / 98 / 100 | 48,6 min |
| (b) 5 formulări + amestecat | 1* | 99,9 % | 32,15 % | 99,4 % | 6 / 74 / 99 | 45,2 min |
| (b) 5 formulări + amestecat | 2* | 99,9 % | 61,20 % | 99,6 % | 9 / 92 / 100 | 48,2 min |
| (b) 5 formulări + amestecat | 3 | 99,6 % | **16,52 %** | 99,2 % | 12 / 60 / 98 | 39,5 min |
| (b) 5 formulări + amestecat | 4 | 100,0 % | **57,38 %** | 99,6 % | 4 / 71 / 100 | 36,6 min |
| (b) 5 formulări + amestecat | 5 | 99,9 % | **40,42 %** | 99,4 % | 7 / 70 / 98 | 38,9 min |
| (b) 5 formulări + amestecat | 6 | 100,0 % | **31,32 %** | 99,5 % | 7 / 87 / 100 | 48,5 min |
\* din proba D (`../proba-d/rezultate/runda2/`), nu intră în verdict.

- **Paza trece la toate cele 8 rulări noi:** pierderea scade lin (nicio urcare de peste 5 % între două măsurători la 100 de pași;
  la capăt ~0,21 la (a), ~0,48 la (b)); memoria biografiilor 99,6–100 %; întrebările văzute 99,1–99,6 % (≥ 85 % la (a)).
- **Pragul:** cea mai slabă (b) 16,52 % > cea mai bună (a) 8,63 %: **da**. Media (b) 36,41 % ≥ 2 × 7,28 %: **da** (5,0 ori).
  → **TRECE**. (Pragul vechi din fișă, „(b) − (a) > 3 × zgomotul”, tot n-ar trece: diferența dintre semințele (b) e prea mare.
  Nu-l folosesc la verdict: centrul a scris pragul nou dinainte, iar eu îl raportez doar ca să se vadă.)
- **Pe atribute (nevăzuți, semințele 3–6):** (a) aproape doar universitatea (8–21 %) și puțin firma (4–13 %); data ~0–1 %.
  (b) urcă peste tot, dar diferit de la sămânță la sămânță: firma 4–84 %, data 3–41 %. La b3 firma a rămas la 4 %.
  Orașul firmei tot nu iese mai ușor decât firma (modelul nu leagă cele două fapte), ca la proba D.
- **Ce n-a mers / ce nu știm:** de ce o sămânță (b) „găsește” extragerea mult mai bine decât alta, la aceeași memorie finală.
  b3 (cea mai slabă) a ținut minte și cel mai încet (60 % la 3.600 de pași), dar b4 (cea mai bună) n-a fost cea mai rapidă (71 %),
  deci nu e o legătură simplă. N-am căutat cauza (n-a cerut-o proba).
- **Cât a durat:** 8 rulări, ~5 h 26 min (06:21–11:47), pe rând, 2 fire; cu (c) ~7 h (până la 13:23). Înainte: verificarea reluării (100 de pași din a1,
  pierderea 4,0081 / 1,7235 la pașii 100 / 200, **aceeași** cu cea din proba D).

## Față de predicție (`PREDICTIE.md`)
- (a): media 7,3 % (prezis ~8 %, 5–12 %) — **da**; cea mai bună 8,6 % (prezis 10–13 %) — puțin sub.
- (b): media 36,4 % (prezis ~45 %, 30–60 %) — **da**, spre capătul de jos; cea mai slabă 16,5 % (prezis 25–35 %) — **sub**;
  întinderea la (b) 41 de puncte (prezis 20–35) — **mai mare**. Verdict TRECE (prezis TRECE, ~80 %) — **da**.
  Eșecul de care mă temeam (o sămânță (b) sub ~13 %) n-a venit, dar b3 a fost aproape.

## Brațul (c) — o formulare + întrebările amestecate în pregătire (informativ, semințele 1 și 2)
Același total de 8.400 de pași, toți într-o singură fază (biografiile + întrebările jumătății „învățare”, amestecate); fără pragul
lui, doar ca să se vadă. Rulat 11:47–13:23.
| braț | sămânța | memoria | nota nevăzută | văzuți | cât a durat |
|---|---|---|---|---|---|
| (c) o formulare + întrebări amestecate | 1 | 99,7 % | **23,10 %** | 99,9 % | 48,6 min |
| (c) o formulare + întrebări amestecate | 2 | 99,9 % | **59,55 %** | 100,0 % | 46,1 min |
- Media (c) **41,3 %**: cam cât (b) (36–40 %) și mult peste (a) (7–8 %), tot cu o întindere mare între semințe (36 de puncte).
  Deci, la noi, **și doar amestecarea întrebărilor în pregătire** (cu o singură formulare) scoate faptele la oameni nevăzuți.
  Pe atribute, (c) urcă mai ales la universitate (54–83 %) și specializare; orașul nașterii rămâne jos la c1 (7,5 %).
- Predicția mea pentru (c) era 15–35 %: **greșit**, a ieșit mai sus. Cu 2 semințe nu se poate spune dacă (c) e mai bun sau mai slab
  decât (b); se poate spune doar că amândouă sunt de multe ori peste (a).

## Ce ar urma (propunere pentru centru, nu fac nimic fără notă)
- Proba pe placă la Kronos, cu pragul scris dinainte: (b) și (c) față de (a), cel puțin 3 semințe pe braț (zgomotul e mare).
- Separat, de ce variază atât de mult semințele la (b) și (c) (de pildă rata la pasul de întrebări); asta n-am încercat.

## Ce nu spune proba
- Nimic despre Kronos sau despre placă: model de ~35 de ori mai mic decât cel din lucrare, 2.000 de oameni, 5 formulări pe
  atribut, numele întreg în fiecare propoziție, o singură lume. Cu text adevărat (fapte murdare, nu 6 atribute fixe) nu știm.
- Că 5 formulări costă: la același număr de simboluri, (b) ține minte mai încet (4–12 % la 1.800 de pași, față de 53–62 % la (a)).
  La un buget scurt, (b) poate pierde (proba D, runda întâi).
- 6 semințe arată că întinderea la (b) e mare; nu spun cât de mare ar fi la un model mai mare.

## Cum se reface
Din `echipa-25/e25-cercetas/proba-d2/`, cu Python 3 și PyTorch pentru procesor: `python3 ../proba-d/genereaza.py` (lumea, în
`/home/claude/proba-d-date`, nu stă în hub), apoi `bash lant3.sh` (~40 min pe rulare, în bucăți de 1.800 de pași; starea între
bucăți local). Verificare fără calcul: `python3 analiza.py` (câteva secunde, din `rezultate/*.json` și din proba D);
ieșirea de la scriere: `analiza-rezultat.txt`. Programul de antrenare e cel din `../proba-d/antreneaza_d.py`, neschimbat.
