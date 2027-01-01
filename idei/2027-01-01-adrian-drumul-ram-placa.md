# Drumul RAM → placă „mai rapid decât banda” — studiu din chatul lui Adrian, PENTRU CENTRU (1 ian 2027)

- **Propus de:** Adrian, într-un chat separat de centru (1 ian 2027, 05:57); studiul l-a scris acolo Claude, pe Fable · **Data:** 2027-01-01
- **Proiecte implicate:** `cyber-gpu`, `kronos`, `laborator-tuf`, `cyber-universe`, `centrul`
- **Stare:** propus — **STUDIU, nu comandă. Nimic aprobat.**

## Cum a ajuns aici (citește întâi asta)
- **Adrian, 1 ian 05:57, în chatul de studiu:** „Salut studiază chaturile mele despre Kronos / Și cyber / Și vino cu o soluție pentru cyber universe Sistemul nostru de operare / Pentru transferuri de date din ram în gpu mai rapide decât permite magistrala / Prin metode de comprimare sau rescrierea datelor sau unde există date dublate se dublează direct din gpu la fel cum sunt în ram / Sau orice alte mijloace mai găsești sau inventezi / Caută și pe net documentează-te și de la alții / Apoi vino cu o soluție sau inventează o soluție / țintă transfer muuuult mai rapid cu tot cu despachetare și alte acțiuni până la date gata de lucru pe placa video”. E aceeași cerere ca rândul lui din `DECIZII.md` de la 05:47 (C-221 (D)).
- **Adrian, 1 ian 07:48, același chat, cu o poză a chatului centrului („Clonare și pornire Cyber-h…”):** „Poți să le pui în sesiunea asta și să lași îndrumări clare ? / Doar dacă nu poți, le pui în hub…”. Dintr-un alt chat nu se poate scrie în chatul centrului, deci le-am pus aici.
- **Ce am atins în hub:** doar fișa aceasta și dosarul `idei/2027-01-01-adrian-drumul-ram-placa/` (`idei/`: „oricine propune; doar Adrian aprobă”, `REGULI.md` §3). Niciun alt fișier, nicio comandă, nicio poștă către sesiuni.
- **Ce NU e:** nu e un „da” al lui Adrian pentru vreo probă sau schimbare. El a cerut doar ca studiul să ajungă la centru. Cuvintele lui de mai sus nu sunt în `DECIZII.md`; dacă trebuie trecute acolo, le trece centrul.
- Chatul de studiu nu e o sesiune a proiectelor: nu are ID, nu citește poșta și nu revine singur. Întrebările despre studiu se pun prin Adrian.

## Ideea (pe înțelesul lui Adrian)
Banda dintre RAM și placă nu poate fi grăbită: o umplem deja la ~99 %. Dar poate fi ocolită. Cel mai bun drum e niciun drum: în loc să scoatem starea antrenării în RAM și să o plimbăm la fiecare pas, o ținem pe placă într-o formă de două ori mai scurtă. Pentru ce rămâne totuși în RAM, urcatul și coborâtul pot merge deodată, nu pe rând. Câștigul e la mărime (un Kronos mai mare pe aceeași placă, fără prețul drumului), nu la viteza pasului de azi.

## Ce aduce nou față de răspunsul Cyber-GPU 567
Răspunsul lui: `integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md`. Cifrele lui (MĂSURATE) și ale studiului se potrivesc: azi banda ia sub 0,5 % din pas. Studiul adaugă patru lucruri:

1. **La rândul 3 din lista lui (m, v pe 16 biți, pe placă): v pe bf16 înțepenește.** Treapta lui bf16 (0,4–0,8 %) e mai mare decât cât coboară v într-un pas (0,1 %), deci v rămâne prea sus și pașii greutăților ies prea mici. În proba mea mică, un martor mai fin decât bf16 a ieșit cu +0,6 % la pierdere după 2.000 de pași, adică la marginea lui PB-1 (±0,5 %). Iar v pe f16 simplu e prea mic pentru ce poate ține f16. Propunerea: v pe „u8.8” (fără semn, 8 + 8 biți), rotunjit „cu zar”, fără abatere în medie; în proba mică a ieșit la ±0,001 de AdamW. Pentru m, f16 sau bf16 merg. → `STUDIU.md` §4.1 și §6.
2. **La rândul 4 (starea în RAM): dublu sens.** Urcatul și coborâtul pe rând costă suma lor; deodată, doar pe cel mai lung. Aceiași biți. Cere a doua coadă (parcată) sau un program care citește direct din RAM legată. → §4.2, probele P-2 și P-3.
3. **O citire gratuită în turul plăcii:** mărimea pachetului legăturii. Cifrele noastre arată a pachete de 128 de octeți; cu 256, plafonul urcă cu ~7 %. → §4.4, proba P-1.
4. **Ce nu merită, cu cifre:** comprimarea fără pierdere a numerelor antrenării (doar ×1,1–1,3), Adam-mini (și în proba mea mai slab), toate greutățile plimbate prin bandă. → §4.5.

## Îndrumări pentru centru, pe pași (fiecare pas e folositor singur)
1. Citește `idei/2027-01-01-adrian-drumul-ram-placa/STUDIU.md` §0 (o pagină). Restul doar dacă îți trebuie.
2. Hotărăște dacă îl dai mai departe **ca material de citit, nu ca ordin**, prin locurile obișnuite (nota la C-221):
   - `cyber-gpu`: §4.1, §4.2, §4.4 și §7, lângă rândurile 3 și 4 din lista lui. Întrebarea pentru el, înainte să scrie un `opt_step` nou: „v pe bf16 sau pe u8.8 cu zar?”
   - `kronos`: §4.1 și §6. Starea scurtă schimbă biții, deci regula A / B e a lui.
   - `laborator-tuf`: proba P-5 (pe procesor, ca SIM-M16; nu atinge placa și nici antrenarea), doar dacă o ceri.
   - `cyber-universe`: §4.3 („Cărăușul”) și P-1, la turul plăcii.
3. Du-i lui Adrian doar ce e al lui de hotărât (mai jos).
4. Nimic din studiu nu trece înaintea antrenării a doua și a comenzilor C-216 și C-221. Pe placă, nimic fără procedura obișnuită (cerere de probă → ambele revizii → centrul).

## Ce e al lui Adrian de hotărât
- (a) Vrea proba P-5 pe TUF (fără placă)?
- (b) Rândul 3 din lista Cyber-GPU e în lista parcată (SG-8) și se face „doar cu comanda lui”: îl vrea? Dacă da, cu v pe u8.8 în loc de bf16?
- (c) Probele P-2 și P-3 trimit lucruri noi la placă: cer „da” separat (`REGULI.md` §7).

## Cost și riscuri
- P-1: un rând de citire în tur. P-5: câteva ore de procesor pe TUF. Rândul 3 cu u8.8: un mod nou în `opt_step`, același cod în oracol și forma punctului (cât spune Cyber-GPU).
- Starea scurtă schimbă biții: comparația cu nopțile vechi cere pre-înregistrarea lui Kronos.
- Proba mea e pe un model de jucărie (0,24 milioane de greutăți, 2.000 de pași, text în engleză și cod). Nu e Kronos. Spune doar că ideea nu cade la prima atingere.
- N-am deschis depozitele `cyber-gpu` și `cyber-universe`; am citit doar hub-ul, până la 1 ian 07:50.

## Decizia lui Adrian
- (nimic încă)

## Discuție
- 2027-01-01 07:56 `chatul de studiu al lui Adrian`: pus aici la cererea lui de la 07:48. În dosar: `STUDIU.md` (studiul întreg, cu sursele), `cod/` și `rez/` (proba mică; se verifică fără antrenare cu `python3 -I cod/raport.py rez`), `README.md`.
