# Fișa raftului `wikipedia-ro-proiect` (catalog 2.10) — sesiunea `biblioteca`, 29 dec 2026, tura a patruzeci și șasea

Politicile, îndrumările, eseurile și paginile de ajutor ale Wikipediei în română (spațiile „Wikipedia:” și „Ajutor:”):
text explicativ, scris de voluntari, despre surse, neutralitate, titluri, punctuație, purtarea între editori.
Rețeta: `retete/wikipedia-ro-proiect/RETETA.md` (v0.3); unealta: `unelte/proiect_wiki` 0.3.1 (12 teste).
**Raftul NU e „gata”**: proba 3 trece pragul doar după o îndreptare de program (§5) → întrebarea **Î80**.
Nimic din texte nu e în hub: aici doar numărători, titluri de pagini și concluziile mele.

## 1. Licența și sursa
- CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citită 24 dec; ca la 2.1). Atribuirea: „contribuitorii
  Wikipediei în limba română”, `ro.wikipedia.org`; aceeași licență mai departe.
- **O excepție găsită la citire:** o pagină spune singură că e copia unui tabel (și a unei note) dintr-un dicționar din
  2005, cu drepturi → scoasă (`LICENTA`, PW3b). Aceeași grijă ca la „fair use” din `legal.html`.
- Arhiva de pe TUF: `rowiki-20261201-pages-articles.xml.bz2` (aceeași ca la `wiki_nou`). **Nicio descărcare nouă.**

## 2. Cum am adus proba (în afara hub-ului, șterse la sfârșit)
- Indexul copiei multistream din 1 dec (16.200.837 o., SHA-1 = cel din `dumpstatus.json`, doar titluri), apoi **doar
  fluxurile paginilor alese**, cu cereri pe bucăți (o conexiune, ≤ 3 MB/s, User-Agent cu numele proiectului): 2.800 de
  pagini, ~130 MB comprimat. Serverul de arhive răspunde din cloud; `ro.wikipedia.org` dă 429 (nu l-am folosit).
- Cadrul: 22.982 „Wikipedia:” + 108 „Ajutor:” (MĂSURAT pe index); după PW1 rămân **3.021** titluri (150 la explorare +
  2.871). Am tras din ele, cu semințe scrise înainte, **2.650** (proba 1: 700, proba 2: 900, proba 3: 1.050).

## 3. Proba 1 (v0.1.0) — 35 de pagini pe raft, toate citite: **25 curate** (71 %)
Citite cuvânt cu cuvânt la început (~400–500 de cuvinte) și la sfârșit (~150); restul căutat cu programul (marcaj, `[…]`,
adrese, rânduri englezești, nume). Cele 10: găuri `[…]` 6, marcaj și adrese web 2, fără diacritice 1, un rând rupt la
început 1. **1 nume de utilizator rămas** (o legătură `en:User:…` într-o listă „Vezi și”). `DELICAT` 3: un eseu-listă cu
ideologii, religii și etnii; exemplul din politica de neutralitate cu doi politicieni numiți; un eseu despre știință și
creaționism. Toate `INTERN` (vorbesc despre treburile site-ului). → v0.2 (rețeta §2b).

## 4. Proba 2 (v0.2.0) — 34 de pagini pe raft, toate citite: **27 curate** (79 %)
0 nume, 0 date de contact. Cele 7: **5 goluri ascunse** („Această casetă arată astfel:” și apoi nimic — exemplul e un
șablon sau o imagine pierdută la desfacere, fără `[…]`), **1 copie dintr-o lucrare cu drepturi** (§1), 1 listă goală
lăsată chiar de autori (o număr curată: e textul lor). Pagina despre folosirea inteligenței artificiale generative la
Wikipedia: scrisă de om (greșeli de tastare, vorbă de zi cu zi), dar cu un gol ascuns → deoparte. → v0.3 (rețeta §2c).

## 5. Proba 3 (v0.3.0, apoi 0.3.1) — 33 de pagini pe raft, toate citite: **29 curate** (87,9 %)
- Cele 4: 2 pagini-meniu (tabele de butoane, frânturi: „Ce vrei să faci?”, „Aș dori să propun eliminarea… pentru că…”),
  1 pagină de ajutor cu programe vechi date drept de azi (`VECHI`: playere și legături „download”), **1 propunere
  neadoptată** care trebuia scoasă de PW3: categoria ei avea la capăt un semn invizibil (U+200E) și programul n-a
  recunoscut-o. Tot atunci: titlurile „Vezi și” cu spațiu de nedespărțire (U+00A0) nu erau prinse de PW5b.
- **Îndreptarea de program 0.3.1** (regula scrisă rămâne aceeași; doar compararea numelor curăță acum semnele invizibile
  și spațiile Unicode): pe aceleași pagini iese propunerea, iar la 3 pagini dispare lista „Vezi și”, nimic altceva
  (MĂSURAT, comparat pagină cu pagină). **Cu 0.3.1: 29 / 32 curate = 90,6 %** — peste prag, dar prin îndreptare după
  citire; de aceea întreb centrul dacă proba 3 se socotește sau fac proba 4 (Î80).
- 0 nume de utilizator, 0 date de contact, 0 `MASINA` (niciun semn scris: fraze fără sens, traducere cuvânt cu cuvânt).
  `VECHI` ca semn: 2 pagini cu date trecute („până în iulie 2021”, „în iunie 2011”). `DELICAT`: 0 pe raft (propunerea
  despre așezămintele religioase a ieșit).

## 6. Cât e — MĂSURAT pe 2.800 din cele 3.021 de pagini ale cadrului (cu 0.3.1)
| | pagini | cuvinte |
|---|---|---|
| **pe raft** | **98** | **91.075** (politici 19 / 22.191; îndrumări 32 / 34.946; eseuri 20 / 19.239; ajutor 25 / 14.106; suplimente 2 / 593) |
| **deoparte** (găuri `[…]` 35, goluri ascunse 14 — „de citit după”) | 49 | 74.387 |
| afară | 2.653 | — (redirecționări 1.531, fără semn 761, semnate 295, glume 15, inactive 13, marcaj 9, propuneri 8, scurte 8, fără diacritice 4, contact 5, alte 4) |
- Pe toată arhiva (SOCOTIT: +~7 % pentru cele 221 de titluri neaduse): **~105 pagini / ~0,1 mil. de cuvinte pe raft**,
  ~0,08 mil. deoparte. **Predicția P1** (200–450 de pagini, 0,15–0,5 mil.): cuvintele raft + deoparte ~0,18 mil. intră în
  plajă; **paginile (~158) nu** → P1 ratată la pagini. P2 (`TITLU` cel mai des) ratată: titlurile au fost scoase din cadru
  înainte, iar în cadru câștigă `FARA_MARCAJ`. „20–40 % deoparte”: ratată (45 % din cuvinte).
- **Pe scurt:** raft mic (~0,1 mil.), dar fără descărcare și cu text explicativ bun; aproape jumătate stă deoparte până
  știe `pachet_kronos` șabloanele mărunte (`{{mdash}}` ș.a.).

## 7. Ce rămâne
- Rularea pe TUF (rețeta §4) și `numaratori.json` în hub; o rulare dă cifrele întregi.
- După Î80: proba 4 pe cele 221 de titluri neaduse (sau declararea „gata”), și v0.4 cu regula pentru paginile-meniu
  (rânduri foarte scurte) și secțiunile „Galerie” goale.
- Lista „de citit după” (49 de pagini cu găuri) → `e25-pachete` / Laborator, când desfacerea știe șabloanele.
