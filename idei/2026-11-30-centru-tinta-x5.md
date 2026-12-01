# Ținta ×5 față de Windows: erorile, reorganizarea și planul (C-170)

- **Propus de:** centrul de comandă (pe modelul Fable) · **Data:** 2026-11-30
- **Proiecte implicate:** `kronos`, `cyber-universe`, `cyber-gpu`, centrul de comandă
- **Stare:** aprobat (Adrian, 30 nov 14:39 — cuvintele lui în `DECIZII.md`) → comanda **C-170** în `COMENZI.md`. Continuă C-168 (reparația) și C-169 (calcul propriu); nu le oprește.

## 1. Ce înseamnă „×5” (ca să nu ne mințim singuri)
**Măsura P = de câte ori mai repede ajunge Kronos la aceeași notă.** Baza: Windows + PyTorch cu rețeta de azi a laboratorului (S135 (0)):
60 de minute de la zero → română **1,5343** (`examen_bpb` 0,5394), 39 115 simb/s. **P = 60 min ÷ minutele în care sistemul nostru ajunge la
română ≤ 1,5343 cu martorul `examen_bpb` ≤ 0,5444.** ×5 = aceeași notă în **12 minute**.

P se înmulțește din trei părți:
| Parte | Ce e | Azi | Unde poate ajunge (DEDUS) | Cine |
|---|---|---|---|---|
| **V** — viteza brută | simb/s ale noastre ÷ Windows | 0,72 (28 238 ÷ 39 300) | 0,85–0,9 (v10) → **1,1–1,4** (pasul pe 8 biți, dacă trece P-II) → **1,5–2** (fereastra de viteză, restul pasului) | `cyber-gpu`, `cyber-universe` |
| **R** — rețeta | cât învață din fiecare simbol (lot, rate, program, optimizator) | 1 | **1,5–2,5** (nemăsurat; vezi §5) | `kronos` |
| **D** — datele | amestecul și calitatea | 1 | **1,1–1,5** (nemăsurat) | `kronos` |

**Cinstit:** ×5 = 1,5 × 2,3 × 1,45 cere ca toate trei să iasă bine. Șansele mele, scrise înainte: P ≥ 2 → 70 %; P ≥ 3 → 45 %; **P ≥ 5 → 15–25 %**.
Și o limită de spus oricui: R și D se pot copia și în Windows. Față de un PyTorch cu **aceeași** rețetă nouă, avantajul nostru rămâne doar V
(×1,1–2). „×5” înseamnă deci „×5 față de ce face azi Windows cu rețeta de azi” — așa se scrie și în prezentări, cu dovada lângă.
Cele trei probe „de model” de până acum (treptele, harta, piesele v2) au pierdut sau au ieșit strâmb, deci R nu e garantat.

## 2. Analiza erorilor (29–30 nov)
**Timp de placă pierdut: ~5 h 35 min din ~17 h 30 (o treime).**
| Nr. | Ce s-a întâmplat | Cost | Cauza | Reparația |
|---|---|---|---|---|
| O1 | 29 nov 21:36–22:40 placa liberă | 64 min | centrul a citit regula „23:00” (pentru mesaje și laborator) ca regulă pentru teste | regula 5 din `placa/COADA.md` |
| O2 | 30 nov 05:10–07:04 liberă înaintea laboratorului | 114 min | centrul a oprit testele prea devreme „ca placa să fie liberă la 07:00” | coadă pe lucrări, nu pe ore (regula 1) |
| O3 | 30 nov 08:31–10:38 liberă | 127 min | S138 (2) nu a încăput în 5,9 GB; laboratorul s-a oprit, centrul nu a aflat | regulile 2, 3, 8 (predare automată + treziri) |
| O4 | 30 nov 14:00–14:30 liberă | 30 min | S138 (3) oprită de paza de memorie; la fel ca O3 | la fel |
| O5 | raportul de dimineață al centrului nu a plecat | — | legat de o trezire cu text vechi | raportul = trezire separată, cu textul scris în ziua lui |
| E10 | pornirea plăcii pică la rândurile 2–4 („WPR2 deja ridicat … pornire rece”) | 5 rânduri (~1 h) | resetul din interior nu curăță mereu starea firmware-ului | `cyber-universe` (2 capturi cu jurnalele GSP-RM: `gpu-jurnal-267`, `-283`, `-288`); până atunci regula 7 |
| E11 | „memorie insuficientă” la primul rând lot 6 pe date reale | 3 rânduri | RAM contiguă sub 4 GiB luată prea târziu | **reparat** (os-534) |
| E12 | toți pașii #513 rulează **în afara ferestrei de viteză maximă** | toate recordurile măsurate fără viteza maximă | cererea de 600 s se dă la începutul lanțului, #513 pornește după ~740 s | §4 (viteza de croazieră) |
| E13 | laboratorul: (3) oprită la minutul 55 (7 099 MB > 7 000) | 55 min + reluarea de 1 h 40 | marja era de ~50 MB; un alt program a luat ~150 MB pe placă (PyTorch a stat neschimbat la 6 166 MB); la pornire placa avea deja 1 148 MB în loc de ~474 | §3 (paza pe două trepte + martorul de memorie) |
| E14 | laboratorul: (2) „CUDA out of memory” la 5,9 GB | fereastra de dimineață | ReLU² ține două activări mari pentru calculul înapoi | limita 6,3 GB (decizia de la 10:38) |
| E15 | fiecare Release = ~50 min de CI înainte de placă | zeci de minute de câte 5–8 ori pe zi | toate testele rulează înaintea oricărui rând pe placă | regula 6 + propunerea din C-170 U4 |
| E16 | legătura cu workstation-ul a căzut ~10 min; conectarea Kronos expiră până pe 2 dec; `rebase` rămas neterminat în `C:\Kronos\cyberspace` | risc de oprire totală | ține de workstation | **Adrian:** `claude auth login` + `git -c core.editor=true rebase --continue` |
| P1 | predicții ratate (primul v9, `mm_s8` pe tiparul vechi, Z7) | câte un test | modelul de timp era incomplet | regula rămâne: predicția scrisă înainte, apoi o măsurătoare de diagnostic (a mers: P3l) |

## 3. Memoria
**De ce a apărut eroarea (E13):** unealta laboratorului numără **toată** memoria plăcii din Windows (antrenarea + ecranul + alte programe).
Antrenarea a stat fix la 6 166 MB; restul (~790 MB, apoi +150 MB la minutul 55) e al Windows-ului și al altor programe. Cu limita de 6,3 GB,
marja până la 7 000 MB era de 50 MB — orice fereastră deschisă o depășește. **Cine a luat cei 150 MB nu știm** (nvidia-smi nu arată memoria
programelor de ecran) — de aceea primul lucru e un martor care scrie memoria plăcii pe fiecare program.

**Ce se schimbă (cererea lui Adrian: „când depășim limita, surplusul să treacă pe RAM”):**
- **În laborator (Windows):** (a) paza pe două trepte — la 7 000 MB doar avertizează și scrie cine a crescut; **oprește** doar dacă placa
  stă ≥ 7 900 MB un minut întreg sau dacă viteza cade sub 60 % două minute (semn că driverul a mutat surplus în RAM și proba nu mai e
  comparabilă la ceas); temperatura rămâne 83 °C; (b) se verifică (doar citit) că setarea NVIDIA „CUDA – Sysmem Fallback Policy” lasă
  surplusul să treacă în RAM în loc de eroare; (c) martorul de memorie pe program, la 30 s, lângă fiecare probă.
- **În OS-ul nostru (unde contează pe termen lung):** mutarea oarbă în RAM ar fi lentă (fiecare GB mutat pe pas costă ~80 ms). Varianta bună,
  cu aceeași matematică: **loturi mici adunate** — lotul mare stă pregătit în RAM, placa îl ia în felii care încap, gradientul se adună și
  optimizatorul face un singur pas (exact „lot 12 × adunare 8” din rețeta laboratorului). Dacă arena nu ajunge, motorul micșorează felia
  în loc să se oprească. Plus: activările pe 8 biți ocupă de 4 ori mai puțin.
- **Datele pregătite de procesor:** un fir de procesor pregătește în RAM (128 GB) loturile următoare cu ≥ 2 pași înainte; placa nu așteaptă.
- **Opțional, piesă (cu mâna lui Adrian):** o placă video mică de rezervă, alimentată din slot, doar pentru ecranul Windows → RTX 3070 Ti rămâne
  100 % a calculului (dispar cei ~470–1 150 MB și salturile). De verificat dacă există una fără cablu de alimentare.

## 4. Viteza plăcii: croazieră, nu sprinturi
- Azi viteza maximă se cere pentru 600 s (1 800 s doar la proba lungă), iar antrenarea începe după ce cererea a expirat (E12).
- Decizia lui Adrian (14:39): viteză maximă continuă dacă se poate, sau aproape de ea, constantă. Windows ține placa la viteza maximă tot
  timpul (probele de o oră: 61–65 °C), deci fizic e normal; la noi rămâne **ceasul termic 80 / 85 / 70 °C**.
- Pașii: (1) cererea mutată chiar înaintea pașilor #513 și măsurătoarea „în fereastră față de în afara ei”; (2) cererea **reînnoită**
  înainte să expire, cât ține lanțul, cu temperatura și ceasurile plăcii în jurnal la fiecare minut; (3) dacă temperatura urcă spre 80 °C,
  o treaptă mai jos ținută constant, nu opriri. Cheia din `DECIZII.md`: `viteza maxima continua aprobata`.
- Nu știm încă cât aduce: pașii „în afara ferestrei” fac ~109 ms, iar o înmulțire scoasă din fereastră a fost odată de 9 ori mai lentă.
  De aceea întâi măsurătoarea.

## 5. Rețeta (laboratorul Kronos) — unde poate fi cel mai mare câștig
**1 dec: R0 a picat (proba de 15 minute nu ordonează ca ora) → R0 / R1 sunt înlocuite de C-171, `idei/2026-12-01-centru-reteta-scara-bugetelor.md`.**
Rețeta de azi: 98 mil. parametri de la zero, lot 12 × 512 × adunare 8 = 49 152 simboluri pe pas, rata de vârf 6e-4, **doar 2 865 de pași într-o oră**.
- **R0 — instrumentul:** „curba notei” (o felie fixă de română curată, măsurată la fiecare 5 minute) + **proba scurtă de 15 minute**;
  fără ele nu putem spune „în câte minute ajunge la 1,5343”. Se verifică întâi că proba scurtă ordonează rețetele ca proba de o oră.
- **R1 — lot × rată (prima, cea mai promițătoare):** adunare 8 → 4 → 2 → 1 (de până la 8 ori mai mulți pași în aceeași oră), fiecare cu
  2–3 rate de vârf. Predicția centrului: adunarea mai mică câștigă clar la bugetul de o oră (65 %); timpul până la 1,5343 de ×1,5–2,5 mai scurt.
- **R2 — programul ratei și „uitarea”:** încălzire mai scurtă, coborâre lină până la zero, beta2 0,95, scăderea greutăților 0,1 → 0,05 / 0,01.
- **R3 — datele (D):** ponderea românei curate în amestec, scoaterea dublurilor și a textului slab, ordinea (curat întâi). Martorul
  `examen_bpb` păzește de „câștig strâmb” (cazul hărții).
- **R4:** câștigătorii împreună, confirmați la 60 de minute cu două semințe (zgomotul măsurat azi: 0,003).
- Probele de model care au pierdut (trepte, hartă, piesele v2) nu se reiau acum. **S144 (8 biți, poarta P-II) rămâne prima în laborator după (3)** — de ea atârnă V.

## 6. Ce ar face fiecare proiect → comanda C-170
`kronos`: paza de memorie + martorul (§3), predarea automată, R0–R4. `cyber-universe`: viteza de croazieră (§4), E10, adunarea loturilor și
conducta de date (§3), „candidatul de placă”. `cyber-gpu`: pasul pe 8 biți și v10 (în lucru), adunarea loturilor în motor, bugetul de
memorie al pasului, ce face exact cererea de viteză. Centrul: dispeceratul (`placa/COADA.md`), compară predicțiile, raportează lui Adrian.

## Cost și riscuri
- Placa e una: laboratorul și testele OS se exclud. O a doua placă ar dubla ritmul (întrebare pentru Adrian: laptopul reparat sau o placă de rezervă).
- Riscul mare: R și D nu aduc ce sper (probele de model au pierdut toate). Regula de oprire: dacă după R1 + R2 timpul până la 1,5343 nu
  scade măcar cu 25 %, spunem lui Adrian că ținta realistă e V (×1,3–2), nu ×5.
- Viteza continuă: riscul termic e păzit de ceasul 80 / 85 / 70 °C; treptat, cu temperaturile scrise.
- Reguli neschimbate: de la zero, clean-room, `kronos/` și examenul neatinse, fără greutăți în repo public, un singur lucru nou pe test.

## Decizia lui Adrian
- 2026-11-30 14:39 — reorganizarea, analiza erorilor, memoria cu surplus în RAM, datele pregătite de procesor, viteza constantă aproape de
  maxim, cea mai bună rețetă; „Rezultat = performanță minim ×5 față de Windows”.
- De hotărât de el: laboratorul și noaptea (azi doar 07:00–23:00); a doua placă (ecran / laborator).

## Surse
- `integrare/kronos/BANC_ANTRENARE.md` (rețeta și tabelul al doilea), `cyberspace/docs/rapoarte/2026-11-30_*_S138_*` (memoria),
  `rezultate/2026-11-30-workstation-os534-e11-fereastra/` (E12), `rezultate/2026-11-30-workstation-os531-mm-s8-v9/` (8 biți),
  `idei/2026-11-29-centru-calcul-propriu.md`, `placa/COADA.md`.

## Discuție
- 2026-11-30 centru: scris la cererea lui Adrian de la 14:39.
