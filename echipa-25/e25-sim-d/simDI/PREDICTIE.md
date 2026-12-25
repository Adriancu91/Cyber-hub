# SIM-DI „Dicționarul la ieșire” — predicția, scrisă ÎNAINTEA oricărei cifre (2026-12-25 21:00, ora României)

Fișa: `idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md` §5. Hotărârea centrului: `SARCINA.md`, nota din 25 dec 20:41. Totul SIMULARE pe procesor, model mic.

## Pragurile (copiate neschimbate)
- **Din fișă (§5):** „Trece: ≥ 3 % biți pe octet pe text nevăzut **și** ≥ 1 % în plus peste tabelul numărat. Altfel: respinsă, cu motivul «cuprinsă în Memoria numărată».”
- **Regula centrului (25 dec 20:41), copiată:** „verdictul îl dă prima condiție a fișei (≥ 3 % biți pe octet mai puțin pe text nevăzut, cu arborele pornit, portița ε pentru cuvintele din afara lui). A doua condiție («≥ 1 % peste tabelul numărat») se măsoară și se raportează, dar nu mai hotărăște: memoria numărată nu se pornește (Kronos S240). În plus, din lecția S240: pe o felie cu numere și pe una de cod, nota nu are voie să iasă mai rea cu mai mult de 0,2 % (altfel: «trece doar pe proză»). Raportezi și mărimea arborelui în MiB și timpul pe simbol.”
- Zgomotul (`SIMULARI-COMUN.md`): linia de bază (6 × 384) se antrenează de 2 ori, cu semințe diferite; câștigul arborelui se dă pe fiecare sămânță. O diferență mai mică decât de două ori zgomotul se scrie „nedovedit”.

## Cum se măsoară (fixat acum)
- Modelul: forma comună (poziții învățate, LayerNorm, GELU, cap legat, AdamW), **6 straturi × 384**, 6 capete, fereastră 128, vocabular BPE 4.096 din textul de antrenare; 4.000 de pași × 32 de ferestre (ca la „Memoria numărată” pasul 1). Antrenat pe 50 MB de Wikipedia ro (sub o trecere prin date).
- Arborele: toate formele scrise din rospell ro_RO 3.3.10 (formele desfăcute de noi din .aff; LGPL 2.1 / MPL 1.1) + UniMorph ron (CC BY-SA 3.0), litere mici, ş/ţ cu sedilă aduse la ș/ț. Un simbol „iese din arbore” dacă, pus după textul de până acum, termină un cuvânt care nu e în listă sau începe / continuă unul care nu poate fi început de cuvânt din listă.
- Cu arborele pornit: p'(s) ∝ p(s) pentru simbolurile din arbore și ε · p(s) pentru cele care ies (renormalizat la fiecare poziție). ε = 1 dă exact modelul. **ε se alege pe felia `reglaj`** (Wikipedia nevăzută, alta decât proba), dintr-o listă fixă (1, 0,5, 0,3, 0,2, 0,1, 0,05, 0,02, 0,01, 0,005, 0,001), și se aplică neschimbat pe toate feliile.
- Tabelul numărat (pentru a doua condiție, doar raportată): numărări de 1…4 simboluri pe textul de antrenare, amestecate cu modelul la ieșire (o pondere aleasă tot pe `reglaj`); arborele pus peste amestec.
- Feliile nevăzute: `proba` (1 MB Wikipedia, verdictul), `cifre` (paragrafe cu ≥ 15 % cifre), `cod` (Python din biblioteca standard), `conv` (Tatoeba, doar raportat).

## Ce cred că iese
- Prima condiție (≥ 3 %): **cred că NU trece** (șanse ~25 %). Un model de 12 M parametri care a citit 16 M simboluri știe deja bine ce cuvinte există; masa pusă pe simboluri care ies din arbore e mică acolo unde textul e în arbore, iar unde textul iese (nume, cuvinte străine, cuvinte lipsă din listă) ε costă. Câștigul pe `proba`: **între 0,3 % și 2 %**, cu ε ales mic-mijlociu (0,1–0,3).
- Felia cu cifre: schimbare sub 0,2 % (cifrele nu sunt litere, arborele atinge doar cuvintele dintre ele); felia de cod: **mai rea cu peste 0,2 %** (identificatorii nu sunt cuvinte românești) → dacă prima condiție ar trece, ar fi „trece doar pe proză”.
- A doua condiție (peste tabel): câștigul arborelui peste amestecul cu tabelul e mai mic decât fără tabel; **sub 1 %**.
- Conversația (Tatoeba): câștig mai mic decât pe Wikipedia sau chiar pierdere, din cauza cuvintelor fără diacritice (în afara arborelui).
- Linia de bază: pe la 1,5–1,7 biți pe octet la 4.000 de pași (ca B0 6 × 384 din „Memoria numărată”: 1,58), cu pierderea scăzând lin; zgomotul între semințe ~0,3 %.

## Abaterea 1 (~21:03, scrisă ÎNAINTEA oricărei cifre de pierdere sau de notă; n-am văzut încă niciun punct al antrenării)
- Măsurat pe mașina asta: cele două semințe merg în paralel, câte un nucleu fiecare, și niciuna n-a ajuns la pasul 250 în ~18 minute → **peste 4 s pe pas**,
  adică ~4,5 ore pentru 4.000 de pași. Socoteala din `COST.md` (1,2–1,4 s pe pas) era greșită: pornea de la S6 cu lot 16, nu 32.
- Ca să rămân în costul aprobat (~3,5 h, o sesiune): **2.000 de pași × 32 de ferestre** pe sămânță (8,2 M simboluri, jumătate din textul de antrenare),
  aceeași rețetă, cosinusul pe 2.000 de pași. Rularea se reia de la punctul salvat la pasul 250 (în încălzire se schimbă nimic; după, rata la pasul 250
  diferă cu sub 0,2 % între cosinusul pe 4.000 și cel pe 2.000).
- Ce schimbă: modelul e mai slab decât B0 6 × 384 din „Memoria numărată” (acolo 4.000 de pași). **Un model mai slab lasă probabil mai mult loc arborelui**,
  deci câștigul măsurat aici e mai degrabă o margine de sus pentru același model antrenat mai mult. Pragul nu se schimbă.
- Predicția pentru linia de bază devine: ~1,65–1,80 biți pe octet la 2.000 de pași.
- (21:14) Lista ponderilor tabelului (α, aleasă pe `reglaj`): 0 … 0,4 lărgită la 0 … 0,7, după o probă a drumului cu un model **neantrenat** (sămânța 9, ștearsă), unde α ieșea la margine. Nicio cifră a modelului antrenat nu era văzută.
- Tabelul numărat, socoteala lui: contexte de 0–4 simboluri (până la 5-grame), Witten-Bell, numărat pe tot textul de antrenare (16,3 M simboluri); amestecat liniar cu modelul.
- (21:16) Cum se citește pragul pe două semințe (fixat acum, fără cifre văzute): câștigul pe `proba` = media celor două semințe; prima condiție trece dacă media ≥ 3,00 %. Zgomotul câștigului = diferența dintre semințe; dacă media e sub de două ori zgomotul, se scrie „nedovedit”. „Mai rea cu peste 0,2 %” pe `cifre` / `cod` = media câștigului sub −0,20 %.
