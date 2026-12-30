# C-216, nota centrului 30 dec 12:10 — partea Kronos: ce lipsește până la noaptea 1, regula de creștere, raftul `chat-kronos`

Supraveghetorul Kronos, 30 dec 2026, 14:15–14:40 (ora României), în cloud. **Doar hârtie:** nimic rulat, nimic descărcat,
nicio sarcină nouă în coada Kronos, ciorna liniei 16 (`cyberspace/plan/ciorna_preinregistrare_linia_noua.md`) neatinsă.
Ordinul: nota 12:10 (după Adrian 12:06 / 12:09, `DECIZII.md`). Tot ce e mai jos e **propunere**; regula de creștere (§2)
și regula raftului (§3) intră în vigoare doar cu „da”-ul lui Adrian, **înaintea primei nopți** (deci înaintea oricărei cifre).

**Etichete:** MĂSURAT · CALCUL (aritmetică pe cifre scrise) · DEDUS (estimare, neprobată la noi) · NECUNOSCUT.

## 1. Ce îi mai lipsește lui Kronos ca să pornească noaptea 1 (și în cât timp)
| # | Ce | Cine | Cât durează | Starea |
|---|---|---|---|---|
| 1 | Hotărârile lui Adrian: Î78 (FineWeb-2 iese, recomand da), §6 a–g ale ciornei (tokenizer, 16 din prima, economii + paza, numerele programului, `punct-deoparte`, paza CM-X, rafturile noi + Europarl RO + `adrian-carti`), apoi „da”-ul pornirii | Adrian, prin centru | minute, după lista centrului | **așteaptă** |
| 2 | Rafturile „gata” (lista semnată) mutate de pe TUF pe workstation, cu sumele lor verificate la sosire | centrul / Laboratorul (+ Adrian dacă e prin stick) | < 1 h de copiat (DEDUS) | nu e început |
| 3 | `surse_zero.json` al amestecului final (din lista mutată la 2) | supraveghetorul | o trecere (≤ 3 h) | după 1 + 2 |
| 4 | Scurgerile CM-1 + R4 zero pe amestecul final (unealta `examene`, CM-1 §3.2), lista de scos fixată cu sumă | executantul, Windows, procesor | ~1–2 h (DEDUS) | după 3 |
| 5 | B2: pachetul amestecului (`unelte/amestec_linia_noua.py`, S251) pe ~0,65 mld. de simboluri unice + B3: setul deoparte (S252) | executantul, Windows, procesor | ~2–4 h (DEDUS: tokenizarea întregului text) | uneltele gata și testate; după 4 |
| 6 | §8 al ciornei: sămânța, lotul × adunarea cu sursa (A3 / PF-4), orele nopților (centrul), predicția mea; ciorna copiată neschimbată în `docs/preinregistrari/` | supraveghetorul + centrul | o trecere | după 5 |
| 7 | Candidatul OS cu toate reparațiile (`b976dc1` sau `7cfb89d`, alegerea centrului; bancul TUF verde) | OS / centrul | — | în lucru, în paralel |
| 8 | **CONTINUUM:** pauza „doar observă” se termină pe 31 dec 23:59 — fără prelungire s-ar putea bate pe placă cu noaptea 1 | Adrian | un „da” | **așteaptă** |

- **Pe scurt (CALCUL pe tabel):** după hotărârile lui Adrian (1, 8) și textul pe stație (2), Kronos are nevoie de
  **~o zi de Windows** (pașii 3–6, ~4–7 h de procesor + două treceri ale mele). Dacă 1 + 2 sunt gata într-o dimineață,
  noaptea 1 poate porni **în aceeași seară sau în cea de după** (fereastra 19:00–07:00). Cel mai devreme realist:
  hotărârile pe 31 dec → noaptea 1 pe **1→2 ian** (sau chiar 31 dec→1 ian, dacă 2 se face pe 31 dec dimineața).
- **Bugetul (CALCUL):** ~2,5 mld. de simboluri văzute; la ~349 ms / pas pe simboluri (PT-5, PF-4, MĂSURAT) și 12.288
  simboluri / pas → ~35.000 / s → ~1,3–1,4 mld. pe o noapte de ~11 h → **2 nopți**, ca în ciornă.
- **Textul (SOCOTIT pe lista semnată):** româna unică fără web ~0,29–0,30 mld.; cu engleza „gata” și codul ~0,63–0,70 mld.
  — exact cât cere 16 × 768 (≥ ~0,63). Textul lui Adrian scris de el (fără dictat, DECIZII 11:59) + `adrian-carti`
  ≈ 45.500 + 8.700 cuvinte ≈ ~0,12 mil. de simboluri ≈ pragul meu de ~200 de pagini.

## 2. Regula de creștere — când spunem că 16 × 768 „nu mai crește” și spre ce mergem
*Scrisă acum, înaintea oricărei cifre a liniei noi. Se aplică doar după ce linia 16 și-a terminat bugetul (2 nopți) și are
verdict; până atunci notele de după fiecare noapte rămân informative, ca în ciornă §3.*

**Ce se măsoară după fiecare noapte (aceleași fișiere, aceleași sume ca în ciornă):** D = `bpc_deoparte` (setul deoparte,
S252), C = CM-D (CM-1), R = `romana_bpb` (paza), semnul „pe de rost” (ciornă §3.4: `recita_vazut − recita_deoparte` > 0,10
sau `diferenta` > 0,30).

1. **„Încă învață”:** față de noaptea dinainte, D scade cu ≥ 1 % (relativ) **sau** C scade cu ≥ 3 % (pragul ×0,97 al CM-1).
   → mai continuăm la 16 (încă o noapte pe aceeași linie, cu text nou dacă există).
2. **„Nu mai crește”:** **două nopți la rând** cu D scăzut < 1 % **și** C scăzut < 3 %, **în nopți care au avut text nou**
   (altfel e doar repetiție, nu dovadă). O singură noapte proastă nu ajunge (S258 a arătat cât „tremură” notele).
3. **De ce nu mai crește — alegerea drumului:**
   - **cu semnul „pe de rost”** → frâna e **textul**, nu mărimea: **nu creștem**; scădem trecerile (Adrian 16 → 8) și
     așteptăm text unic nou. Un model mai mare ar învăța pe de rost și mai repede.
   - **fără semn** → frâna e **mărimea**: creștem, după U = textul unic real (`surse_zero.json`) din acel moment:
     - U ≥ ~1,1 mld. și linia 16 „crește” → **24 × 768 prin mărire** (regula C-216 §4, M);
     - ~0,92 ≤ U < ~1,1 mld., sau linia 16 „nu crește” → **24 × 768 de la zero** (Z, ~5 nopți);
     - ~0,77 ≤ U < ~0,92 mld. → **20 × 768 prin mărire 16 → 20** (cere `--mareste-20` în OS, ~o sesiune, și proba P20 a
       Cyber-GPU; încape pe placă, CALCUL 550 / 556);
     - U < ~0,77 mld. → **nu creștem** încă; strângem text.
4. **Paza română** (R ≤ pragul liniei) rămâne la orice pas; un model mărit are **pre-înregistrarea lui**, scrisă înainte,
   și „da”-ul lui Adrian pentru antrenarea adevărată peste 16 straturi (C-216, neschimbat).
5. **Spus deschis (CALCUL):** cu textul de azi (U ~0,63–0,70) regula duce la **„nu creștem încă”** chiar dacă 16 se
   oprește din învățat: pentru 20 × 768 mai trebuie ~0,1 mld. de simboluri unice, pentru 24 ~0,25–0,3 mld. Conversațiile cu
   Kronos (§3) nu umplu golul ăsta: 10.000 de cuvinte / zi ≈ 0,65 mil. de simboluri / lună (~0,0007 mld.).

## 3. Raftul `chat-kronos` — cum intră în amestec și de câte ori
*Hotărârea lui Adrian din 28 dec 19:07 și 30 dec 12:06: discuțiile lui cu Kronos, verificate și îndreptate de el.*

1. **Ce intră:** mesajele scrise de Adrian (tastate, nu dictate — DECIZII 11:59) și răspunsurile lui Kronos **doar după
   verificarea lui Adrian**: un răspuns îndreptat intră în forma lui Adrian; unul lăsat neschimbat intră doar dacă Adrian
   l-a marcat „bun”; un răspuns neverificat **nu intră** (altfel Kronos ar învăța din propriile greșeli — „text scris de AI”).
   Forma „Dialog” din `FORMAT-TEXT-ADRIAN.md`; biblioteca doar primește și numără, nu rescrie.
2. **Înainte de amestec:** unealta de scurgeri CM-1 / R4 pe fiecare felie (Adrian poate pune întrebări ca la examen);
   ce se potrivește iese. **1 din 10 zile (fișiere întregi) rămâne deoparte**, ca la textul lui Adrian, pentru semnul
   „pe de rost” și pentru măsura lui: **numărul de greșeli îndreptate pe 1.000 de cuvinte** (informativ, fără prag).
3. **De câte ori:** fiecare felie nouă **≤ 8 treceri în total** (cât am recomandat pentru textul lui Adrian la modele mai
   mari, C-215 §4): **4 în prima noapte după ce intră, 4 împărțite pe nopțile următoare**. Plafon: ≤ 2 % din ferestrele unei
   nopți (CALCUL: o săptămână de 10.000 cuv. / zi × 4 ≈ 0,6 mil. din ~1,4 mld. = ~0,04 %, departe de plafon).
4. **Când:** felii doar după ce linia 16 are verdictul (Adrian, 28 dec: „după ce știe româna binișor”). Adrian poate vorbi
   cu Kronos-ul nou de după noaptea 1 — discuțiile se păstrează, intră la prima noapte de după verdict. Fiecare noapte cu
   `chat-kronos` = încă o rulare pe linia existentă, cu amestecul schimbat, cu pre-înregistrare scrisă înainte.
5. **Ce aduce, spus cinstit:** caracterul și felul de a răspunde al lui Kronos (al lui Adrian), nu volumul de cunoaștere;
   nu e drumul spre 20 / 24 de straturi (§2.5).

## 4. Ce n-am făcut
Nimic rulat, nimic descărcat, nicio sarcină în `plan/coada.md`; ciorna liniei 16 neschimbată; §2 și §3 nu sunt în vigoare.
