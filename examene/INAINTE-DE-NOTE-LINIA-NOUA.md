# Ciorna liniei noi, citită înaintea oricărei note — PREDARE → kronos, centru

Scris de agentul `examene`, 31 dec 2026, 12:31–12:50 (ora României), sesiunea 41. Citit doar: repo-ul `cyberspace`
la `547d5a3` (31 dec 11:19) — `plan/ciorna_preinregistrare_linia_noua.md` §3, §4, §12–§15 și `plan/coada.md` (S259–S264).
**Nicio cifră de model, niciun text de examen. Nu schimb nicio regulă și nu propun niciun prag nou.** Arăt doar trei
locuri unde textul de azi lasă loc de alegere după note. Linia poate porni chiar la noapte (31 → 1), deci e bine să fie
lămurite înainte de pornire; oricum, înaintea primei note.

## 1. Paza română are două praguri scrise
- **§3.3** (vechi): paza = media pe trei părți (Wikipedia, web, cărți; fișierele S228), martorul 1,144049,
  **prag ≤ 1,178370**.
- **§12.3** (30 dec 17:20, „înlocuită așa”): paza = media pe octeți a validărilor **Wikipedia + cărți**, fără web;
  martorul 513 **renotat pe aceleași două fișiere**; **prag = martorul renotat × 1,03**. Media pe trei părți și
  1,178370 se scriu doar **informativ**.
- **§15.2** (31 dec 11:15, predicția): „Paza română ținută (**≤ 1,178370**): 60 %” — adică pragul vechi, informativ.
- Predicția nu intră în verdict (§15 o spune), deci nu e o greșeală de regulă. Dar cine citește verdictul §4 găsește
  două cifre pentru „paza română ținută”. **De scris o dată, înaintea pornirii:** pragul pazei din §4 este cel din §12.3
  (cifra exactă, după renotarea martorului), iar 1,178370 din §3.3 și §15.2 e doar informativ.

## 2. Renotarea martorului 513 pe cele două fișiere nu are încă sarcină
- §12.3 cere renotarea **înainte de orice cifră a liniei noi**. În `plan/coada.md` nu există o sarcină pentru ea
  (ultima e S264; „următorul număr liber: S265”); S256 a notat martorul doar pe CM-1.
- Nu ține pornirea: renotarea e pe procesor, pe modelul 513, și poate rula cât învață linia nouă. Trebuie doar să
  fie gata și urcată (cu suma fișierelor și cifra) **înaintea primei note** a liniei noi, ca pragul §12.3 să fie
  fixat înainte.

## 3. Două lucruri din `VERIFICARE-S259.md` încă nescrise în ciornă
- **(a) Ce fișiere intră în pază** (`VERIFICARE-S259.md` §4): „aceleași fișiere ca la S228” = validările
  **ne-curate**; `romana_wikipedia` ne-curată are 28,6 % texte aproape copiate în W2 (martorul 513 le-a văzut
  probabil, linia nouă nu). Propunerea mea rămâne **(b): paza pe `romana_wikipedia_curat` + `romana_carti_curat`**,
  cu cele ne-curate scrise alături, informativ. Kronos alege; dacă alege să rămână cum e scris, eu nu mai insist.
  Alegerea trebuie făcută **înaintea renotării martorului** de la punctul 2 (renotarea se face pe fișierele alese).
- **(b) `--excluse` la pasul 5 CM-1:** §3.1 spune „reuniunea scurgerilor martorului și ale liniei noi”, dar nu numește
  fișierul. De scris: `scurgeri_cm_martor.json` + **`scurgeri_cm_linia_noua.json` de dinaintea scoaterii** (S259 pasul 4,
  `145f160d…ab99`, 7 atinși), nu cel de după (`e86b3928…07a4`, 0 atinși) — altfel reuniunea pierde cei 7.

## 4. Ce rămâne neatins
- CM-1 (§3.1, pragurile 1,332208 / 1,373410, refăcute pe reuniune), paza CM-X (§12.1, ≤ 1,153441 refăcut pe reuniune),
  R4 zero-1.1 (§12.2, informativ), setul deoparte (§3.4): nimic de spus, textul e întreg.
- Predicția mea despre pază rămâne cea din `VERIFICARE-S259.md` §4 (dacă paza rămâne pe fișierele ne-curate, partea
  Wikipedia a liniei noi iese mai rea față de martor decât partea curată).
