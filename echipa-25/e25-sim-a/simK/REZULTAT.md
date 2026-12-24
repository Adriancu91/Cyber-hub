# SIM-K — „țin în loc să refac, la răspuns” (R-5): rezultatul

**SIMULARE pe procesor (2 fire), model mic scris de noi. Nu e o măsurătoare pe placă și nu promite nimic pentru Kronos.**
Predicția: `simK/PREDICTIE.md` (în hub la 21:50, înaintea cifrelor). Pragul centrului (nota din 24 dec 21:26), neschimbat:
trece dacă simbolurile sunt aceleași și (1) e de cel puțin 3 ori mai rapid la 200 de simboluri.

## Verdict
**TRECE.** La 4 × 256, context 512: **aceleași 200 de simboluri din 200** în toate cele 4 încercări (început 56 / 256, alegerea
celui mai probabil / T = 0,8 cu aceeași sămânță), iar (1) e de **×7,8 mai rapid pe simbol la 200 de simboluri scrise**
(×9,4 pe un răspuns întreg de 200 după un început de 56; ×8,0 după 256). Cea mai mare abatere a logiturilor: 3,8e-6 pe 32 de
biți și 7e-15 pe 64 de biți, deci e doar rotunjire.
**Și pe un model mai adânc, 8 × 256** (7,5 M parametri, antrenat doar 400 de pași, 2,66 biți/octet): tot 200 / 200 în toate
cele 4 încercări (abatere 1,9e-6), ×7,6 la 200. **Ceasul tremură:** măsurat altfel (aceeași formă repetată de 15 ori, `cod/ceasK.py`),
câștigul la 200 iese ×5,4–×5,5 (4 × 256) și ×5,8–×6,2 (8 × 256); în toate felurile de măsurat e peste ×3.

## Ce am rulat
- Model: forma din `cod/model.py` (poziții învățate, LayerNorm înainte, GELU, cap legat), **4 × 256, context 512**, 4.339.200
  parametri, antrenat de la zero 900 de pași (lot 8 × 512, AdamW, lr 1e-3, cosinus până la 10 %), pe aceeași Wikipedia ca la
  SIM-1 (`cod/aduce.py`, aceeași sumă SHA-256). Pierderea a scăzut lin: nota pe proba nevăzută 3,94 → 2,66 → 2,43 → 2,33 → 2,30
  biți/octet (pașii 0 / 250 / 500 / 750 / 899). Modelele vechi au fereastra 128, de aceea am antrenat unul nou.
- **(0)** trecere întreagă prin tot contextul la fiecare simbol (capul doar pe ultima poziție, ca (0) să nu fie dezavantajat).
  **(1)** chei și valori ținute pe fiecare strat, loc rezervat pentru 512; simbolul nou rulează o singură poziție; începutul trece
  tot odată. **(1c)** aceeași memorie, dar lipită la fiecare simbol (o copie a întregii memorii pe simbol, cum face
  `inferenta_bruta` cu `np.concatenate`, după `RISIPA.md` §5 al lui e25-revizie-motor; n-am citit eu acel cod).
- La T = 0,8: același număr aleator pe pas pentru (0) și (1), alegerea prin suma probabilităților pe 64 de biți.
- Timpii: mediana a 3 repetări, pe un șir scris de la poziția 8 până la 512; „la poziția n” = mediana pașilor n−4 … n+4.

## Tabelul (4 × 256, context 512)
| Simboluri deja scrise | (0) refac, ms | (1) țin, ms | (1c) lipit, ms | (1) e mai rapid de | (1c) |
|---|---|---|---|---|---|
| 50 | 8,25 | 2,53 | 2,05 | **×3,3** | ×4,0 |
| 200 | 19,05 | 2,45 | 2,84 | **×7,8** | ×6,7 |
| 456 | 44,56 | 2,87 | 2,97 | **×15,5** | ×15,0 |
| 510 | 50,94 | 3,00 | 3,11 | ×17,0 | ×16,4 |

- (0) crește aproape în linie dreaptă cu poziția (~0,09 ms pe simbol de context, plus ~4 ms fix); (1) e aproape plat (2,5 → 3,0 ms).
- La un pas singur, pe procesor, costul fix al celor ~40 de operații mici domină; de aceea câștigul e „doar” ×8 la 200, nu ×200.
- (1c) față de (1): la 512, lipirea costă puțin (−20 % … +16 %; la 50 (1c) a ieșit chiar mai rapid, adică zgomot de ceas).
  Cu context mai lung copia ar crește cu pătratul lungimii; la 512 nu contează.
- Răspuns întreg de 200: după 56 → 3,11 s față de 0,33 s (**×9,4**); după 256 → 5,05 s față de 0,63 s (**×8,0**).

## Modelul mai adânc (8 × 256) și verificarea ceasului
| Simboluri deja scrise | (0), ms | (1), ms | (1c), ms | (1) mai rapid de |
|---|---|---|---|---|
| 50 | 13,45 | 3,50 | 3,76 | ×3,8 |
| 200 | 30,19 | 3,96 | 4,15 | **×7,6** |
| 456 | 58,66 | 4,18 | 4,85 | ×14,1 |
| 510 | 59,70 | 4,41 | 5,14 | ×13,5 |

Răspuns întreg de 200: după 56 ×4,6 (3,81 s / 0,82 s); după 256 ×13,1 (9,40 s / 0,72 s). Memoria: 8,00 MiB, ca formula.
Peste 512: alunecarea exactă 58,1 ms pe simbol, saltul cu 256 păstrate 5,0 ms (×11,6).
**Ceasul (`cod/ceasK.py`, `rezultate/simK/ceas.json`):** la poziția 200, aceeași trecere repetată de 15 ori, 3 runde alternate:
4 × 256: (0) 9,7–10,0 ms, (1) 1,8 ms, **×5,4–×5,5**; 8 × 256: (0) 18,8–20,7 ms, (1) 3,2–3,4 ms, **×5,8–×6,2**.
În scrisul adevărat (0) a ieșit de ~2 ori mai lent decât aici (19 față de 10 ms la 4 × 256): acolo fiecare pas are altă lungime,
deci altă formă de calcul la fiecare simbol; probabil procesorul nu-și refolosește pregătirile (n-am urmărit cauza).
Între rulări, aceeași măsură a variat și cu ~30–50 % (de pildă (0) la 8 × 256 a ieșit doar ×1,6 față de 4 × 256, nu ×2).
**Concluzia rămâne:** raportul la 200 e între ×5,4 și ×7,8 în toate măsurătorile, deci peste pragul de ×3 cu marjă.

## Memoria lui (1)
Măsurat: **4,00 MiB** pe un șir la 4 × 256 (8,00 MiB la 8 × 256), exact formula **2 (chei + valori) × straturi × context × lățime × octeți**.
- **12 × 768, context 512:** 2 × 12 × 512 × 768 × 4 = **36 MiB pe 32 de biți, 18 MiB pe 16 biți**, pe un șir
  (72 KiB pe 32 de biți pentru fiecare simbol ținut). Cu mai multe șiruri deodată se înmulțește cu numărul lor (6 × 4 = 24 de șiruri:
  864 / 432 MiB). 26 × 768 la 512, pe 16 biți: 39 MiB pe șir.

## Când contextul e plin (512) și fereastra alunecă
Cu **poziții învățate (absolute)**, la fiecare alunecare cu un simbol toate pozițiile se schimbă, deci toate cheile ținute devin
greșite: memoria nu se poate păstra. Am măsurat trei feluri (început 256, apoi 600 de simboluri, deci peste 512):
| Regula | ms pe simbol după ce s-a umplut | cel mai lung pas | total 600 simboluri |
|---|---|---|---|
| (0-a) fereastra alunecă exact: trecere întreagă de 512 pe simbol (ce face azi `inferenta_bruta` după 512, după `RISIPA.md`) | 49,1 | 56,0 | 25,8 s |
| (1-j256) la plin, păstrez ultimele 256, refac o dată memoria, apoi iar o poziție | **3,1** | 24,5 | 1,9 s |
| (1-j384) păstrez 384 | 3,5 | 39,8 | 2,0 s |
| (1-j128) păstrez 128 | 3,2 | 14,9 | 1,9 s |

**Viteza:** saltul e de ~×16 mai rapid decât alunecarea exactă. **Dar schimbă simbolurile** (fiecare simbol vede 256–511 simboluri
în loc de 511), deci la Kronos ar intra doar prin regula lui de A/B.
**Cât se pierde la notă** (8.192 de simboluri nevăzute citite în flux, aceleași pentru toate regulile; biți/octet):
alunecare exactă 2,4198 · salt-384 2,4136 · salt-256 2,4086 · salt-128 2,4044 · de la capăt (fereastră goală) 2,4060.
**Pe acest model nu se poate spune cât se pierde:** contextul lung nu-l ajută deloc (biți pe simbol după poziția în fereastră:
7,42 la 0–15, 7,26 la 64–127, 7,21 la 256–383, 7,41 la 384–511 — sus-jos, fără pantă), iar diferențele dintre reguli (≤ 0,015)
sunt de mărimea acestui tremur. Predicția mea (+0,005 … +0,02 pentru salt) **n-a ieșit**, dar nici contrariul nu e dovedit.
Pentru răspunsul adevărat trebuie un model care folosește contextul lung (Kronos însuși, pe o probă a lui).

## Predicția față de ce a ieșit
- Simboluri aceleași: prezis da → **da** (200 / 200 peste tot). Abaterea: prezis 1e-5 … 1e-4 → **mai mică**, 1,9e-6 … 3,8e-6;
  pe 64 de biți prezis ~1e-12 → 3,6e-15 … 7e-15.
- Viteza la 50 / 200 / 456: prezis ×3 / ×8 / ×15 → **×3,3 / ×7,8 / ×15,5** (4 × 256; la ceasul repetat ×5,5 la 200). Prezis „trece” → **trece**.
- (1c) sub +20 % → **da** (−20 % … +16 %, în zgomot). Memoria 4 MiB / 36 / 18 MiB → **exact**.
- Fereastra plină: saltul prezis ~×10 mai rapid → **×16** (4 × 256), ×11,6 (8 × 256); prezis că pierde +0,005 … +0,02 → **n-a ieșit**
  (−0,011), dar pe acest model nu se poate hotărî (vezi mai sus).

## Ce se mută la placă și ce nu
- **Se mută (sigur, e aritmetică):** că (1) dă aceleași numere până la rotunjire, dacă memoria e ținută în același fel de numere
  ca restul calculului; formula memoriei; faptul că pozițiile absolute nu lasă memoria să supraviețuiască alunecării ferestrei.
- **Probabil se mută:** semnul câștigului: (1) face un singur rând de calcul pe simbol în loc de până la 512.
- **Nu se mută:** cifrele ×3,3 / ×7,8 / ×15,5. Aici costul fix al pașilor mici pe procesor e măsurat la un model de 4,3 M;
  pe placă un simbol e o sumă de lansări (88 pe simbol la OS, după `RISIPA.md`) și raportul depinde de cât costă lansările față de
  calculul pe 512 poziții. Pe 16 / 8 biți abaterea (1) față de (0) poate fi mai mare decât 3,8e-6: acolo trebuie verificat din nou.
- **Unde e câștigul, după `RISIPA.md` §5 (citirea lui e25-revizie-motor, nu a mea):** OS-ul pe placă ține deja memoria; la Kronos,
  `ModelGPT.genereaza` reface tot contextul la fiecare simbol, iar `inferenta_bruta` reface tot după 512. Acolo s-ar aplica.

## Ce n-a mers / ce nu spune proba
- Modelul e slab (2,30 biți/octet, 900 de pași): la alegerea celui mai probabil se repetă („1968)” la nesfârșit). Pentru
  „aceleași simboluri” nu contează, iar T = 0,8 dă text variat și tot 200 / 200; dar proba nu spune nimic despre calitatea textului.
- Nota „cât se pierde la fereastra plină” nu e hotărâtă (vezi mai sus).
- Un singur șir (lot 1), 2 fire de procesor, PyTorch pe 32 de biți. Nimic despre loturi mari, 16 biți sau placă.
- Antrenarea a pornit întâi cu 1.500 de pași și am oprit-o la pasul ~250 (ar fi ținut ~30 de minute, peste bucata de 20);
  am refăcut-o cu 900. Scris în `PREDICTIE.md` înaintea cifrelor de viteză.

## Cum se verifică
- `python3 cod/analizaK.py` (citește doar `rezultate/simK/k4.json`, `k8.json`, `ceas.json`; nu cere date sau modele) — tabelele și verdictul.
- Refacerea: `python3 cod/aduce.py /home/claude/sim-date`, apoi
  `python3 cod/antreneazaK.py --straturi 4 --pasi 900 --iesire /home/claude/simK-modele/m4.pt --jurnal rezultate/simK/antrenare-4.json`
  și `python3 cod/simK.py --model /home/claude/simK-modele/m4.pt --iesire rezultate/simK/k4.json --flux 8192` (rulate din `cod/`,
  cu căile `../rezultate/...`). Pentru 8 × 256: `--straturi 8 --pasi 400 --incalzire 50`, apoi `simK.py ... --parti rapid`;
ceasul: `python3 cod/ceasK.py` (din `cod/`). Timpii vor diferi pe altă mașină; simbolurile și abaterile ar trebui să iasă la fel.
