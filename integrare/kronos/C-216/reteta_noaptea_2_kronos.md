# C-216, notele 04:05 / 04:16 — partea lui Kronos pentru a doua antrenare (16 × 768, după pasul 193.803)

Supraveghetorul Kronos, 1 ian 2027, 05:15. Scris **înaintea oricărei cifre a nopții 2 și înaintea notelor nopții 1**. Citit:
`rezultate/2026-12-31-noaptea-1/REZULTAT.md`, `integrare/cyber-universe/C-216/LISTA-NOAPTEA-2-CONTINUARE.md` (OS, 04:50).
Fișierele: `reteta_noaptea_2.json` (`2bd352c8…277d`, = `cyberspace/plan/linia_noua/reteta_noaptea_2.json`) și
`ciorna_preinregistrare_noaptea_2.md` (`f5a696d7…3ebb`, = `cyberspace/plan/ciorna_preinregistrare_noaptea_2.md`).
Pachetul îl face executantul (coada Kronos **S267**, doar procesor, ≤ 3 h, la prima rulare în Windows cu stația LIBERĂ).

## 1. Rețeta de continuare
- **Pornirea: din START** (cum a citit OS-ul în `cc24ac5`): `start_f32.kgr` = `model_513_pas_193803.kgr` neschimbat; m, v și
  ceasul de la zero. De aceea rețeta are iar încălzire. Punctul 193.803 (cu m și v) se pune **deoparte** înainte (`punct-deoparte` — da, îl vreau).
- **Ceasul:** `minute` **720** (12 h de antrenare → lista ~13 h 27 min, „13–14 ore” ale lui Adrian), **fără faza pe bucăți**
  (`reteta` 0, `minute_bucati` 0 → **varianta B** a OS-ului, cu `--adunare-fara-acc`), rata vârf **3e-4** (jumătate din N1:
  modelul e deja învățat și răcit; o rată întreagă l-ar scutura mai mult decât e nevoie), încălzire **36 min** (5 %), răcire la 0
  în ultimele **180 min** (25 %) — aceleași proporții ca N1. Socoteala: 43.200 s / ~0,3451 s pe pas (N1 pe simboluri: 22.500 s /
  64.277 pași = 0,35005 s; −1,4 % „fără acc”) ≈ **125.200 de pași** → **`<PASI>` = 126.500** (ferestrele se termină cu ~1 % după ceas).
- **`<NUME>` = `linia_noua_16x768_n2` · `<PASI>` = `126500` · `<ORE>` = `15`** (⌈(720 × 1,10 + 105) / 60⌉, tabelul OS).
- **Ferestre noi:** sămânța **20270101**, același `index.json` (`e54b86c8…a84b`) și aceleași 38 de bucăți ca N1 (deci pe disc se
  copiază doar `ferestre.bin`, `reteta.json`, `FORMAT.md`, `start_f32.kgr`). 126.500 × 4 × 6 = **3.036.000 de ferestre**.
  Probat în cloud cu unealta `amestec_linia_noua.py` pe index-uri de probă (aceleași simboluri; aceeași probă dă exact
  `ferestre.bin` al nopții 1, `3aa4ba21…0193`): **`ferestre.bin` = `9352609e38930216531813652c19fcc287561c3158205fd9e544731a5d5e144a`**.
- **Pașii pe placă** (lista OS, varianta B): `copiaza-pachet` · `verifica-pachet --forma 16x768 --pasi 126500` · `punct-513` ·
  `punct-deoparte` · rândul B · `punct-513`; după noapte `model-pe-stick <N>` cu pasul din raport. **Pierderea pasului 1 așteptată:
  2,0–3,0** (peste 9 = startul nu e N1 → oprim). Cer reviziilor o **probă scurtă de 200 de pași** (scrie doar `punct-proba.ck`):
  drumul „start = un model învățat, fără bucăți, cu fără-acc” nu a rulat încă întreg pe placă; ~15 min.

## 2. Tabelul Kronos (ce e în N1 · ce intră acum, măsurat · ce nu și de ce)
| Ce a cerut Adrian | În noaptea 1 | Noaptea 2 | Temei |
|---|---|---|---|
| datele amestecate din nou | — | **DA**: ferestre noi, sămânța 20270101, alte treceri | cerința (1); ferestrele probate în cloud |
| engleza 39 % / dreptul UE 18 % din ferestre (N1) | da | **mai puțin: română ~69 %, engleză ~21 %, UE ~9,5 %** (Gutenberg 6 → 2, acquis / curia 6 → 2, cod 2 → 1; Wikipedia RO 4,4, cărți RO 4) | verdictul e pe conversația în română și pe paza română; engleza rămâne pentru rațiune și cod |
| textul lui Adrian | 16 treceri, apăsat | **8**, apăsat (50 % în ultimii 10 % din pași) | regula §3.4 a liniei noi (8 dacă apare „pe de rost”); notele N1 nu sunt încă, aleg partea prudentă |
| „38 min cât 60” (faza pe bucăți) | DA (250 min) | **NU** | ajută pornirea de la zero; modelul pornește acum învățat; pe bucăți pierderea ar sări peste a lui N1; iar „fără acc” nu merge lângă bucăți |
| viteza, săritul părților, paza | DA | DA, neschimbate | noaptea 1 (349,5 ms / pas, 0 refaceri) |
| „fără acc” | NU | **DA** | `cand-886c`: identic la bit, −1,4 % |
| refolosirea calculelor (`--act-comun`, `--ln-comun`) | NU | NU | încetinesc pasul (347,9 → 361,6 / 370,0 ms); folosesc doar la un lot mai mare |
| lot mai mare / 8 loturi pe pas | NU | NU | nicio noapte măsurată la 16 × 768 |
| ajutorul din RAM / procesor | NU | NU | nu există pe rândul #513 |
| harta greutății E-1 | NU | NU | a picat în simulare; altă măsurătoare nu am |
| șabloanele, lista din RAM (A-1b) | — | la chat (C-220) | nota centrului 04:16 |

## 3. Înainte de noaptea 2 / amânat
- **Înainte:** S267 (modelul N1 de pe stick pe C:, verificat la sumă; pachetul; copia pe stick; pre-înregistrarea copiată).
- **Amânat după noaptea 2 (Adrian: antrenarea întâi):** notele N1 (verdictul liniei noi), modelul spre TUF pentru chat
  (C-220 C; TUF tace din 31 dec 21:28). Dacă S267 e gata și centrul încă așteaptă reviziile, notele N1 pot rula în Windows în
  pauză (doar procesor) — le pun în coadă la 08:15; **nu întârzie pornirea**.

## 4. Paza română, pre-înregistrarea, semnul „pe de rost”
- Pre-înregistrarea: `ciorna_preinregistrare_noaptea_2.md` (o copiază executantul neschimbată în `cyberspace/docs/preinregistrari/2027-01-01_noaptea_2.md`).
  Verdictul: CM-1 față de N1 (crește r ≤ 0,97 · nu crește r ≥ 1,00), **paza română aceeași: ≤ 1,124434** (S265).
- **Semnul „tocește”** (cerut de centru): media trecerilor ajunge ~8 (N1 ~5, calculul OS §6). Semnul scris acum: paza română a lui
  N2 **mai mare cu peste 0,005** decât a lui N1 (vede mai mult text, dar notează mai prost text nou), sau semnul „pe de rost” al
  setului deoparte apare la N2 fără N1. Dacă apare: nicio a treia trecere pe același șir fără text nou.
- Predicția mea: CM-1 crește 30 % · parțial 45 % · nu crește 25 %; paza ținută 65 %; „tocește” 25 %.
