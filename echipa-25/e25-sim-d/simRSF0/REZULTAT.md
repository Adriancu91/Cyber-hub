# SIM-RSF-0 — „Rădăcina și forma”, Pasul 0 (doar numărat) · REZULTAT

e25-sim-d, 2026-12-25 14:00 (ora României). **Numărat pe procesor, fără model, fără antrenare.** Nimic nu atinge Kronos.
Predicția a intrat în hub înaintea primei numărători (commit `c28e6bee5`, 13:52; ora „13:55” scrisă în ea era estimată greșit).
Fișa: `idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md` §2 și §4. Definițiile și dicționarele: `PREDICTIE.md`.

## Verdictul, după pragurile din fișă (neschimbate)

| Prag | Ce cere | Ce a ieșit | Verdict |
|---|---|---|---|
| P0-a | BPE-ul lui Kronos ≥ 1,3 simboluri / cuvânt | **nenumărat aici** (tokenizerul lui Kronos nu e public; îl numără Kronos) | — |
| P0-b | Wikipedia: ≥ 90 % cuvinte cu analiză **și** ≤ 1,15 poziții / cuvânt cu tot cu rezervă | **90,33 %** (da) · **1,1994** poziții (nu) | **NU TRECE** |
| P0-c | conversație, raportat separat (sub 75 % = semn rău) | C1 Tatoeba: 99,61 % · 1,0176 — C2 Reddit: 94,81 % · 1,0954 | fără prag; niciun semn rău |
| P0-d | textul refăcut literă cu literă, 100 % | identic octet cu octet pe toate cele trei felii (20,3 MB) | **TRECE** |

**Pasul 0 nu trece**, din cauza mediei pozițiilor pe Wikipedia: 1,199 față de pragul 1,15. Nu e la limită: ca să coboare la
1,15 ar trebui ori acoperire ~93 %, ori rezerva mai ieftină de ~2,5 bucăți pe cuvânt (acum 3,05). După nota centrului
(09:55), **SIM-RSF-1 nu începe** (era „doar dacă Pasul 0 a trecut”). P0-a rămâne deschisă la Kronos, dar nu mai schimbă verdictul.

Se verifică: `sh aduce_rsf0.sh` (aduce fișierele publice în afara hub-ului, cu SHA-256 din `MANIFEST.json`), apoi
`python3 numara_rsf0.py <dosar>` (~2 minute; ieșirea `numara_rsf0-rezultat.txt`, cifrele în `numara_rsf0.json`; tabelul din json:
`python3 numara_rsf0.py <dosar> --tabel`) și `python3 numara_ud.py <dosar>/ud` (ieșirea `numara_ud-rezultat.txt`).

## Cifrele (UNIRE = D1 ∪ D2 ∪ D3; fiecare dicționar singur e informativ)

| Felia | Cuvinte | Acoperire UNIRE | Poziții / cuvânt | Rezervă (bucăți BPE pe cuvânt) | D1 singur | D3 (UD) singur | D2 (UniMorph) singur |
|---|---|---|---|---|---|---|---|
| Wikipedia, 5,0 MB, 1.304 articole | 673.377 | 90,33 % | 1,1994 | 9,67 % (3,05) | 89,37 % | 76,33 % | 37,78 % |
| C1 Tatoeba, 1,0 MB, 27.516 propoziții | 173.119 | 99,61 % | 1,0176 | 0,39 % (3,27) | 99,46 % | 91,92 % | 52,89 % |
| C2 Reddit, 13,2 MB, 26.517 texte | 2.204.853 | 94,81 % | 1,0954 | 5,19 % (2,84) | 94,44 % | 84,90 % | 45,70 % |

- **De unde vine rezerva pe Wikipedia** (% din cuvinte): nume și cuvinte cu majusculă necunoscute 7,11 · litere mici 2,04 ·
  TOT MARE 0,44 · amestecate 0,07. Adică mai ales nume proprii (felia are multe articole despre asteroizi, probabil făcute de un program) și
  cuvinte străine, plus resturi de formatare din text. Fiecare costă ~3 bucăți.
- **Semnele mici folosite** (% din cuvinte): Wikipedia — „Mare la început” 4,62, „fără diacritice” 0,27, „TOT MARE” 0,25;
  Reddit — **„fără diacritice” 9,30**, „Mare” 2,73; Tatoeba — „sedilă” 0,98. Cuvinte cu cratimă desfăcute în bucăți: 0,1–0,9 %.
- **Câte poziții economisește tot textul** (cu semne, cifre, rânduri noi) față de BPE-ul nostru de 16.384 de pe mașina comună:
  Wikipedia 1.304.520 → 1.072.650 (**×1,22**), Tatoeba ×1,32, Reddit ×1,30. Octeți pe poziție 3,84 → 4,66 (Wikipedia).
- **BPE-ul nostru 16.384 (făcut din 6 MB de Wikipedia; NU e P0-a):** 1,54 simboluri / cuvânt pe Wikipedia, 1,45 Tatoeba, 1,50 Reddit.
- **Cât vocabular ar cere** (`numara_radacini-rezultat.txt`, doar D1, informativ): felia de Wikipedia folosește 25.125 de rădăcini
  și 46.106 forme; cele mai dese 16.384 de rădăcini acoperă 98,45 % din cuvintele cu analiză, 32.768 → 100 %.

## Față de predicție
| | Predicția | Ieșit |
|---|---|---|
| Wikipedia, acoperire | ~89 % (45 % șanse ≥ 90) | 90,33 % — trece la limită |
| Wikipedia, poziții / cuvânt | ~1,20 (30 % șanse ≤ 1,15) | 1,1994 — exact cât credeam |
| P0-b întreg | trece ~25 % | nu trece |
| Tatoeba / Reddit, acoperire | ~96 % / ~82 % | 99,6 % / 94,8 % — mult mai bine; la Reddit semnul „fără diacritice” prinde 9,3 % din cuvinte |
| P0-d | 100 % (95 %) | 100 % |
| BPE-ul nostru, simboluri / cuvânt | ~1,45 Wikipedia, ~1,6 Reddit | 1,54 / 1,50 |

## Refacerea numărătorii din §2 (UD_Romanian-RRT) — se potrivește
Codul studiului nu e în hub; l-am scris din nou (`numara_ud.py`). Cu citirea dedusă din numărul de cuvinte al studiului —
**doar cuvintele cu cel puțin o literă, proba = dev + test, eticheta = XPOS, totul cu literă mică** — cifrele ies la ±0,1 puncte:

| Măsura | Studiul | Noi |
|---|---|---|
| cuvinte train / probă | 158.141 / 28.443 | 158.162 / 28.447 |
| forme / leme distincte | 27.841 / 14.967 | 27.883 / 15.030 |
| cele mai dese 4.000: forme / leme | 76,1 / 89,8 % | 76,10 / 89,79 % |
| cele mai dese 8.000: forme / leme | 84,8 / 95,6 % | 84,78 / 95,56 % |
| probă: formă / lemă nevăzută | 10,83 / 5,49 % | 10,81 / 5,48 % |
| din formele nevăzute, lema cunoscută | 51,3 % | 51,32 % |
| etichete / câte acoperă 99 % | 445 / 207 | 446 / 208 |
| forma ambiguă | 38,8 % | 38,75 % |
| lemă + etichetă → mai multe forme | 8,62 % | 8,59 % |

Diferențele mici (21 de cuvinte, câteva forme) vin probabil dintr-o regulă puțin alta pentru „are literă”. Atenție: cu forma
„ca în text” (fără literă mică), „lemă + etichetă → mai multe forme” sare la ~55 % (aceeași formă cu și fără majusculă), deci
cifra de 8,6 % cere semnul de literă mare separat — cum propune și §4. Celelalte citiri (fără PUNCT, doar test, UPOS + FEATS): în
`numara_ud-rezultat.txt`.

## Ce nu a mers / abateri
- **Dicționarele din fișă nu s-au putut folosi:** RoLEX nu are nicio licență scrisă (deci nu-l folosesc); dexonline nu se poate
  descărca din nor (403). Am folosit dicționarul ortografic rospell (LGPL 2.1 / MPL 1.1), UniMorph (CC BY-SA 3.0) și lexiconul UD
  (CC BY-SA 4.0). Aproape toată acoperirea vine din rospell (D1 singur: 89,4 % pe Wikipedia).
- **Nu există o felie de conversație românească scrisă de oameni și cu licență** în ce am găsit; C1 și C2 sunt înlocuiri (vezi mai jos).

## Ce NU spune proba
- **Nu spune nimic despre calitate** (biți pe octet): asta era Pasul 1, care nu începe.
- **D1 nu are etichete gramaticale:** „forma” e regula ortografică a dicționarului, nu „plural, genitiv”. Schema cu 3–4 semne
  din §4 ar avea alt număr de variante; refacerea rămâne exactă pentru că poziția ține forma scrisă întreagă.
- **D1 acceptă și forme care nu există** (desface regulile mecanic; din 28 de cuvinte englezești dese încercate, acceptă 7 — unele,
  ca „are” și „do”, sunt și cuvinte românești). Acoperirea poate fi ușor umflată (probabil sub un punct; nemăsurat).
- **Conversația e înlocuită:** Tatoeba e îngrijită și scurtă (de aceea 99,6 %); setul Reddit pare să aibă cratimele scoase la
  pregătire („mam”, „intrun” cad pe rezervă), iar licența lui e necomercială (doar numărat). Un chat adevărat poate ieși altfel.
- **Felia de Wikipedia** are multe articole despre asteroizi (probabil făcute de un program) și resturi de formatare, care umflă numele de pe rezervă.
  Pe alt text cifra poate fi mai bună sau mai rea; pragul s-a judecat pe felia hotărâtă dinainte.
- **Rezerva e BPE-ul nostru**, nu al lui Kronos; un BPE mai mare sau făcut altfel ar putea scrie numele în mai puține bucăți.
- **Mărimea vocabularului:** o poziție pe cuvânt cere zeci de mii de rădăcini plus forme (25.125 / 46.106 doar în felia de 5 MB);
  costul ieșirii și al intrării pentru asta nu e socotit aici.
- Totul e numărătoare pe procesor: **nu promite nimic pentru Kronos.**
