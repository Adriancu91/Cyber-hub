# SIM-A3 — memoria eliberată, cheltuită pe model — predicția (scrisă 2026-12-24 20:15, ÎNAINTEA cifrelor probei)

Cerută de centru (nota din 24 dec 19:15): **la aceeași memorie (greutăți + starea optimizatorului) și același timp de ceas, ce e
mai bun: modelul de azi cu AdamW sau un model cu un strat în plus cu Adam-mini?** Întrebarea lui Adrian („un Kronos mai mare în
aceeași placă”), pusă la mic. Totul e **SIMULARE pe procesor** (2 fire, mașina comună PyTorch); nu spune nimic despre placă.

Ce am văzut înainte: doar prima notare a lui AdamW 8 × 256 sămânța 1 din SIM-A2 (pasul 250: 6,93 nats pe simbol) și viteza
din verificările SIM-A2 (sămânța 9). Nimic de la Adam-mini 9 × 256.

## Brațele
| braț | model | optimizator | greutăți | greutăți + starea optimizatorului (f32) |
|---|---|---|---|---|
| (a) „modelul de azi” | 8 × 256 | AdamW (rețeta lui Kronos, ca la SIM-A2) | 10.545.664 | w + m + v = 31.636.992 numere = **120,7 MiB** |
| (b) „un strat în plus” | 9 × 256 | Adam-mini (aceeași rețetă) | 11.335.424 | w + m + v-bloc = 22.734.024 numere = **86,7 MiB** |

(b) încape în memoria lui (a) cu loc de rămas (gradientul și activările nu intră în socoteala cerută; gradientul ar fi
4 × greutățile la amândouă). Informativ, dacă rămâne timp: (c) Adam-mini cu **cât încape în aceeași memorie** —
14 × 256, 15.284.224 greutăți, w + m + v-bloc = 30.657.264 numere = 116,9 MiB — o sămânță, nu intră în verdict.

## Același timp de ceas, fără zgomotul procesorului
- **Linia (a) e chiar AdamW 8 × 256 din SIM-A2** (aceleași 3 semințe, 4.000 de pași, aceleași loturi): nu o mai rulez o dată.
- **Ceasul** se măsoară o dată, pe rând, pe mașina liberă (după SIM-A2): câte secunde de antrenare ia un pas (fără notare),
  media pe 300 de pași cu sămânța 9 (nefolosită), pentru (a), (b) și (c). Bugetul lui (b) = **round(4.000 × t(a) / t(b))** pași,
  la (c) la fel. Programul ratei (5 / 70 / 25 %) se întinde pe pașii fiecăruia. Așa, toate brațele au același timp de ceas
  măsurat, dar rulările rămân deterministe și se pot tăia în bucăți. Cifrele ceasului: `rezultate/ceas.json`.
- Cinstit despre ceas: pe procesor, raportul vitezelor ține și de felul în care PyTorch face AdamW față de Adam-mini-ul nostru
  scris în Python; pe placă optimizatorul e o parte mică din pas. Scriu și raportul „calculului” (înainte + înapoi, ~6 × greutăți
  fără tabelul de poziții + atenția), ca să se vadă dacă cele două diferă; verdictul se dă pe ceasul măsurat, cum cere nota.

## Pragul (scris acum de noi: fișa nu are unul pentru această întrebare; nu se schimbă după cifre)
Pierderea = nats pe simbol pe cele 997 de ferestre nevăzute la capătul bugetului, media celor 3 semințe; zgomotul = abaterea
standard (n − 1) a lui (a) între semințe (din SIM-A2); marja = max(0,005; 2 × zgomotul) (regula „de două ori zgomotul” din
`SIMULARI-COMUN.md`, cu podeaua din fișa M).
- **(b) MAI BUN** dacă media (b) < media (a) − marja;
- **(b) MAI RĂU** dacă media (b) > media (a) + marja;
- altfel **NEDOVEDIT** (la egalitate, în limitele zgomotului).

## Paza
Ca la SIM-A2: pierderea lui (b) scade lin, fără NaN și fără salturi; paza mărimilor (8 × 256 trece de 4 × 256 cu AdamW) e cea din
SIM-A2 și trebuie să fi trecut înainte de orice cifră A3.

## Ce cred că iese
- Ceasul: (b) are ~10 % mai mult calcul pe pas decât (a); pe procesor Adam-mini-ul nostru e cam cât AdamW, deci ~3.600–3.700
  de pași pentru (b). (c): ~2.700–2.900 de pași.
- (b) − (a): între **−0,03 și +0,02**. Un strat în plus la 8 × 256 aduce puțin (un model mic, cu 40 % din greutăți în tabel), iar
  pașii pierduți iau o parte din câștig; Adam-mini singur a fost la egalitate (SIM-A).
- **Verdict prezis: NEDOVEDIT** (~55 %); MAI BUN ~30 %; MAI RĂU ~15 %. (c): mai rău decât (a) cu 0,0–0,06 (prea puțini pași
  pentru un model aproape dublu).
- Ce nu va spune: la Kronos (12 × 768, activările mari) un strat costă mult mai multă memorie de activări decât aici
  (`../simA/PENTRU-CYBER-GPU.md` §2), deci „cât încape” acolo e ~1 strat, nu 6.

## Adaos 1 — 2026-12-25 03:45 (pragul, brațele și predicția NU se schimbă; nicio cifră a lui (b) văzută)
Prima măsurare a ceasului (03:13–03:40, `rezultate/ceas-1-nevalid.json`) **nu e valabilă**: cât a măsurat AdamW 8 × 256, mașina nu
era liberă (am scris și am trimis în hub rezultatul SIM-A2 în paralel), iar semnul se vede în cifre: AdamW **9** × 256 ieșea mai
rapid decât AdamW 8 × 256 (0,813 față de 0,833 s pe pas), ceea ce nu se poate la același cod. Am oprit lanțul după ~6 minute din
prima rulare (b) (sămânța 1, oprită fără să-i citesc jurnalul; jurnalul păstrat local) și refac măsurarea **la fel** (`ceas.py`,
neschimbat), de data asta fără nimic altceva pe mașină. Regula pentru cifrele noi, scrisă acum: dacă și a doua măsurare dă un
model mai mare mai rapid decât unul mai mic cu același optimizator, scriu zgomotul ceasului în rezultat și verdictul rămâne pe
ceasul măsurat, cum cere nota.

## Adaos 2 — 2026-12-25 04:20 (pragul, brațele și predicția NU se schimbă; nicio cifră a lui (b) văzută)
A doua măsurare (03:45–04:15, mașina liberă: doar eu, în așteptare) a dat **AdamW 9 × 256 cu 21 % mai rapid decât AdamW 8 × 256**
(0,753 față de 0,957 s pe pas, `rezultate/ceas-2-nevalid.json`). Deci viteza mașinii din nor se schimbă de la un sfert de oră la
altul cu 10–20 %, iar o măsurare „pe rând” nu poate da un ceas egal. Lanțul pornise prima rulare (b) cu 4.280 de pași; l-am oprit
după câteva minute, fără să-i citesc jurnalul. Regula de acum, scrisă înaintea oricărei cifre (b), **înlocuiește** regula din
Adaosul 1: a treia măsurare, `ceas3.py`, cu brațele **alternate** (5 runde × 50 de pași pe braț, mediana), ca schimbările de viteză
ale mașinii să cadă la fel pe toate. **Paza:** dacă AdamW 9 × 256 tot iese mai rapid decât AdamW 8 × 256, bugetul se ia din
**raportul calculului** (9 straturi = 1,0774 × 8 straturi → 3.713 pași; 14 straturi → 2.732), care e și cel mai apropiat de placă.
Ce iese se scrie în `rezultate/ceas.json` (câmpul `bugetul_din`); toate trei măsurările rămân în rezultat.
