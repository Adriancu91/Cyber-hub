# ANONIM — scoaterea numelor de utilizator din firele de discuții (runda a șaisprezecea; e25-pachete, 24 dec 2026)

Cerut de centru (nota din 24 dec 18:01, punctul 1): cititorii de pe TUF scoteau multe fire vechi doar pentru nume de
utilizator rămase. Codul: `pachet_kronos::anonim` (`no_std + alloc`, fără dependențe), legat în `discutii`
(`Optiuni::anonim`), și programul **`anonimizeaza`** (= `discutii` cu `--anonim` din oficiu). Regulile sunt ale noastre.
Totul e SIMULARE pe procesor. **În hub nu intră niciun nume**: aici și în jurnal stau doar numărători și exemple inventate.

## 1. De unde știe programul care sunt numele (nu ghicește)
Pornește de la **arhivă**, nu de la `fire.jsonl`:
- **vorbitorii firului** = numele din semnături (legăturile spre `Utilizator:` / `User:` / `Discuție utilizator:` /
  `Special:Contribuții/…`) — ca în `DISCUTII.md` regula 5; plus nota „← Acest comentariu nesemnat a fost adăugat de …”
  (șablonul „nesemnat” scris ca text), care e tot o semnătură: se scoate și dă numele;
- **numele paginii** = toate numele spre care duce o legătură oriunde în pagină (de cel puțin 3 litere);
- pentru fiecare: și forma **fără diacritice** („Gikü” → „Giku”, dacă are cel puțin 4 litere) și **bucățile** numelor
  vorbitorilor firului („Andrei” din „Andrei Ionescu”: cuvinte de cel puțin 4 litere, cu literă mare);
- în text, fiecare loc unde stă un astfel de nume (cuvânt întreg), o legătură spre un utilizator sau un șablon de
  mențiune (`{{ping|…}}`, `{{re|…}}`, `{{u|…}}` …) primește un semn; `@Nume` și mențiunile primesc semnul „adresare”.

## 2. Ce se pune în locul numelui (propunerea mea)
**De regulă nimic: numele iese, iar fraza se pune la loc.** Un cuvânt neutru intră doar unde numele e o parte a frazei
care nu poate lipsi. Regulile, în ordinea în care se încearcă (de la dreapta la stânga în rând):

| # | unde stă numele | ce se face | exemplu (inventat) |
|---|---|---|---|
| e | lipit de o literă sau de o cratimă cu literă („Nume-ul”) | **nu se poate**: rămâne `[NUME]`, firul primește semnul `NUME` | „Pagina [NUME]-ului e veche.” |
| a | la începutul rândului, urmat de `:` `,` `!` `—` `.`, sau anunțat cu `@` / ping | adresarea iese, prima literă devine mare | „@Ana Nu cred.” → „Nu cred.” |
| b' | după „Stimate / Dragă / Domnule …”, urmat de virgulă | formula iese cu tot cu nume | „Stimate Ion, vă rog…” → „Vă rog…” |
| b | după un salut sau o mulțumire | numele iese, salutul rămâne | „Mulțumesc Ion pentru lămurire.” → „Mulțumesc pentru lămurire.” |
| f | după „utilizatorul / colegul / domnul / d-le …” | numele iese, substantivul rămâne | „utilizatorul Ion a afirmat” → „utilizatorul a afirmat” |
| c | vocativ: între virgulă și semn, `(Nume)`, `— Nume` la capăt, `@` în frază | numele iese cu virgula lui | „Cred, Ion, că e bine.” → „Cred că e bine.” |
| d | pomenit în frază | **„interlocutorul”**, în forma cerută: după „lui” → „interlocutorului”, după prepoziție → „interlocutor”, după „cu” → „interlocutorul”; 2+ nume legate cu „și / sau / ,” → „interlocutorii / interlocutori / interlocutorilor” | „Propunerea lui Ion e bună.” → „Propunerea interlocutorului e bună.” |

De ce „interlocutorul”: într-un fir de discuție oricine scrie e interlocutorul celorlalți, cuvântul e neutru (nu spune
cine, nici bărbat ori femeie, deși e de gen masculin gramatical), și se declină fără să strice fraza. Variantele la care
m-am gândit: „celălalt utilizator” (lung, cere „celuilalt utilizator”), „cineva” (schimbă sensul: „cum a spus cineva”),
nimic (strică fraza: „Sunt de acord cu.”). Cuvântul e o constantă (`anonim::NEUTRU`): centrul îl poate schimba.

Toate cele 41 de fraze inventate din `tests/anonim.rs` (`frazele_raman_romanesti`) arată ce iese; de exemplu:
„Cum au spus Ana și Ion, sursa e veche.” → „Cum au spus interlocutorii, sursa e veche.” · „I-am scris lui Ana și Ion.” →
„I-am scris interlocutorilor.” · „Salut, Ion! Am o întrebare.” → „Salut! Am o întrebare.” · „Mersi, Ion, pentru ajutor!”
→ „Mersi pentru ajutor!” · „Ai dreptate, Ion.” → „Ai dreptate.” · „Ion are dreptate.” → „Interlocutorul are dreptate.”

## 3. Ce iese
- `fire.jsonl` ca la `discutii`, **fără `[utilizator]`**; firele cu `[NUME]` rămas au în plus `"semne": ["NUME"]`.
- În `manifest.json` (sau `numaratori.json` la `--spatiu 1`) blocul `anonim`: câte nume au ieșit pe fiecare regulă
  (`adresari_scoase`, `dupa_salut_scoase`, `formule_scoase`, `apozitii_scoase`, `vocative_scoase`,
  `pomeniri_inlocuite_cu_cuvant_neutru`, `din_ele_grupuri_la_plural`), `ramase_cu_semnul_NUME`, `fire_cu_semnul_NUME`,
  `bucati_de_nume_ale_vorbitorilor_gasite`. **Doar numere** — acesta e „jurnalul” cerut; niciun nume.
- Comanda: `anonimizeaza --arhiva rowiki-…-pages-articles-multistream.xml.bz2 --iesire <dosar gol> [--tokenizer …]
  [--sha256-sursa …]` (aceleași argumente ca `discutii`; `RULARE-TUF.md` §C).

## 4. Proba (24 dec 2026)
- **Fraze și fire inventate** (`cargo test --release --test anonim`, la sfârșit 6 teste, 41 de fraze): la prima rulare **1 din 4 teste a trecut**;
  din cele 27 de fraze de atunci a picat una („Da, Ion, e corect.” → „Da e corect.”: regula salutului stătea, din
  greșeala mea, sub regula formulei), iar numărătoarea și firul întreg au picat din același loc și din alt lucru: un
  grup „Corina, Testescu-ul” era pus tot sub `[NUME]` (acum doar numele lipit). După reparații: 5 / 5.
- **Cele 5 fluxuri reale** (aceleași ca în `DISCUTII.md` §4; 17 pagini Oracol / Cafenea, 92 de nume în legături):
  prima rulare — 128 de nume prinse, 127 scoase (99 %), 1 fir cu `NUME` (un „'s” englezesc). **Citind cu ochii frazele
  schimbate am văzut trei lucruri pe care nu le prevăzusem**, și le-am reparat (după cifre, cinstit): (1) nota
  „← Acest comentariu nesemnat a fost adăugat de …” (6 bucăți) rămânea în text, cu „interlocutorul” în ea → se scoate
  ca semnătură; (2) „utilizatorul Nume a afirmat” devenea „utilizatorul interlocutorul” → regula f (apoziția);
  (3) „Nume si Nume” (fără diacritice) nu era grup, iar un nume scris fără diacritice scăpa → „si” și forma fără
  diacritice. A doua rulare: **111 nume prinse, 110 scoase** (adresări 55, vocative 31, pomeniri cu „interlocutorul” 16,
  apoziții 4, după salut 3, formule 1; grupuri la plural 9), **1 rămas cu `NUME`, 1 fir din 87 cu semnul `NUME`**.
- **Căutarea automată** (toate cele 92 de nume din legăturile celor 17 pagini, ca cuvânt întreg, în cele 558 de texte):
  **1 text cu nume** (același ca în runda a unsprezecea: oameni numiți într-o pagină în care nu au nicio legătură — din
  arhivă nu se poate ști că sunt utilizatori), **0 `[utilizator]`, 0 adrese IP, 0 semne rămase**.
- Predicția (`PREDICTIE.md`, runda a șaisprezecea; era pe cele 5 fluxuri): 100–250 de nume ✓ (128 / 111), ≥ 85 % scoase
  fără urmă ✓ (99 %), ≤ 10 % fire cu `NUME` ✓ (1 %), 0–1 texte cu nume ✓, 1–3 cazuri picate la prima rulare ✓ (o frază;
  trei teste au picat din aceleași două greșeli). Pe arhiva întreagă (fără predicție scrisă înainte pentru ea): 98,7 %
  scoase fără urmă, 1,6 % fire cu `NUME`.

- **Arhiva întreagă** (`rowiki-20261201-pages-articles-multistream.xml.bz2`, 859.470.269 o., SHA-256 `5294ee26…`; 302 pagini
  Oracol / Cafenea; **205 s pe un fir**, MĂSURAT). Prima rulare aici a picat (un spațiu de neîntrerupt în fața unui nume:
  am tăiat greșit un caracter de 2 octeți) — reparat, cu test. **Citind 30 de propoziții cu „interlocutorul” luate la
  întâmplare** am găsit încă două lucruri: semnăturile pe care regula 4 din `DISCUTII.md` nu le recunoaște (lună
  prescurtată „14 Dec 2004”, virgulă după an „17 ianuarie 2009, 15:25”, fără zonă) rămâneau ca „interlocutorul
  interlocutorul interlocutorul” (601 de ori), și rândurile care sunt doar liste de nume („Nume •”). Reparat **doar cu
  `anonim`** (ieșirile vechi ale lui `discutii` rămân la octet aceleași): forma „largă” a datelor și regula (g) —
  resturile de semnătură (2+ nume lipite doar prin spații, paranteze, `•`, `/`) și rândurile numai din nume ies întregi;
  plus adresele de pagină cu nume în ele → `[NUME]`, „@ Nume” cu spațiu, „Dragă Nume Îți…” fără virgulă, „IP-ul Nume”.
- **Ultima rulare, arhiva întreagă:** 9.269 de fire, 44.058 de răspunsuri (8.264 de fire până în 2022), 53.238 de
  semnături scoase. Nume scoase: **16.350** — pomeniri cu „interlocutorul” 7.620, adresări 3.127, vocative 2.229,
  resturi de semnătură 2.103, apoziții 933, după salut 195, formule 143 (grupuri la plural 480); **213 rămase cu `[NUME]`**
  (1,3 %), **150 de fire din 9.269 (1,6 %) cu semnul `NUME`**; 0 `[utilizator]`, 0 semne rămase. A doua citire de 30 de
  propoziții (sămânța 1720, din ieșirea finală): **24 bune** (fraza românească, numele dus), 3 la limită („Pentru
  interlocutor.” la un vot; „L-am creat aici interlocutorul.”), **3 greșite** (o legătură spre o pagină de utilizator
  scrisă ca text, „Discuție Utilizator: Interlocutorul”; „Interlocutorul P.P.S.:” — o semnătură nerecunoscută; „blogul lui
  Petru interlocutorul” — prenumele unui om fără legătură, rămas); **3 din cele 30 au încă un nume sau o poreclă fără
  legătură în pagină** (le prind doar cititorii, cu `NUME`).

## 5. Ce nu face (știut)
- Nu vede **numele fără legătură** în pagină (oameni pomeniți doar cu numele) și nici **poreclele** („Gik” pentru un nume
  lung): acolo rămâne cititorul, cu codul `NUME`, iar textul se recitește după ce numele intră în listă.
- „interlocutorul” poate fi impropriu când numele e al unui om care nu e în fir (un autor pomenit cu numele lui de
  utilizator); fraza rămâne românească, dar sensul se îngustează.
- O frază în engleză primește tot „interlocutorul” („send interlocutorul a message”): limba o judecă cititorul.
- Rândurile fără semne nu se ating (nici spațiile, nici punctuația).
