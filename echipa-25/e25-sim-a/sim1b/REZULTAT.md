# SIM-1b · Harta greutății pe modelul aplatizat — REZULTATUL (24 dec 2026, ~21:20)

**SIMULARE pe procesor** (2 nuclee), model mic 4 × 256 (4,24 mil. parametri), Wikipedia în română 8 MB, brațele pe rând, pe 2 fire.
Regulile, bugetul și pragul: `sim1b/PREDICTIE.md` (în hub la 17:56, înaintea cifrelor brațelor). Cifrele: `rezultate/sim1b/*.json`;
tabelele le scrie `python3 cod/analiza1b.py` (citește doar json-urile; partea „ce fel de text e greu” cere și datele, aduse cu `cod/aduce.py`).

## Pe scurt
**Nici pe modelul aplatizat harta nu aduce aceeași notă cu mai puțin calcul.** H1 (harta de la început) **nu trece**: nu ajunge la nota
lui B0 în 85 % din buget, iar la capăt e cu +0,0056 mai slab (în zgomot). H2 (harta din a doua jumătate) **trece pragul doar formal**:
ajunge la nota lui B0 la 78 % din buget și e egal cu el la capăt (+0,0021 / −0,0015), dar **și două dintre cele trei semințe ale lui B0
„trec” la fel** (la 19 % și la 76 %). Pe acest palier nota tremură mai mult decât orice efect al hărții, deci trecerea lui H2 nu e un câștig.
Surpriza: textul „ușor” (învățat aproape pe de rost) e cel **plin de cifre**, nu cel greu; bănuiala din SIM-1 era pe dos.

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine; buget = 3.000 de pași-echivalenți de la P\* = 12.500)
| braț | la P\* | 25 % | 50 % | 85 % | 100 % | finala a doua (media 2.700–3.000) | ajunge la nota B0 (întâi / a doua) | pași de antrenare |
|---|---|---|---|---|---|---|---|---|
| B0-s1 | 1,8468 | 1,8454 | 1,8453 | 1,8414 | 1,8358 | 1,8354 | 2.631 (88 %) / 2.550 (85 %) | 3.000 |
| B0-s2 | 1,8468 | 1,8450 | 1,8403 | 1,8344 | 1,8349 | 1,8389 | 2.289 (76 %) / 2.250 (75 %) | 3.000 |
| B0-s3 | 1,8468 | 1,8399 | 1,8444 | 1,8417 | 1,8416 | 1,8422 | 579 (19 %) / 750 (25 %) | 3.000 |
| **H1** | 1,8468 | 1,8427 | 1,8437 | 1,8420 | **1,8430** | 1,8408 | 2.846 (95 %) / nu ajunge | 2.750 (+6 hărți = 250) |
| **H2** | 1,8468 | 1,8454\* | 1,8453\* | 1,8377 | **1,8395** | 1,8373 | 2.339 (78 %) / 2.250 (75 %) | 2.875 (+3 hărți = 125) |

\* H2 e B0-s1 până la 50 % (aceeași stare, reluată de la 1.500).

- **Nota finală B0** (măsura întâi, ca SIM-1) = media celor 3 semințe la 3.000 = **1,8374**; zgomotul (cea mai mare diferență între două
  semințe) = **0,0066** → 2 × zgomotul = **0,0133**. Măsura a doua (media ultimelor 3 note): B0 **1,8388**, zgomotul 0,0068 → 2× = 0,0137.
- Cu doar s1 și s2 (cum era la SIM-1) zgomotul ar fi ieșit 0,0008; a treia sămânță l-a arătat de 8 ori mai mare. De aceea am pus-o.

## Verdictul după pragul scris
- **H1: NU TRECE.** Măsura întâi: ajunge abia la 95 % (prag 85 %); la capăt +0,0056 (nedovedit). Măsura a doua: nu ajunge; +0,0020 (nedovedit).
- **H2: trece formal la ambele măsuri** (ajunge la 78 % / 75 %; la capăt +0,0021 / −0,0015, nedovedit, deci „nu e mai slab”).
- **Etalonul (regula scrisă dinainte):** B0-s2 și B0-s3 ajung și ei la nota medie a lui B0 sub 85 % (76 % și 19 %). Deci **prima jumătate a
  pragului nu deosebește brațele pe acest palier**, iar a doua („nu e mai slab”) arată doar că H2 e în zgomot. **Citirea mea: H2 nu aduce
  un câștig dovedit; trecerea vine din tremurul palierului.** Cât cântărește trecerea formală rămâne la centru.
- **Răspunsul la întrebare, în această simulare: nu** — nici pe modelul aplatizat, harta (cu costul ei numărat) nu aduce aceeași notă cu
  mai puțin calcul într-un fel care să se vadă peste zgomot.

## Ce s-a mai văzut (în afara pragului)
- **La aceiași pași de antrenare** (fără costul hărții): H1 1,8430 față de media B0 1,8382 (**+0,0048**); H2 1,8395 față de 1,8403 (−0,0008).
  Ambele în zgomot. În SIM-1 alegerea după hartă era la egalitate; aici H1 e puțin în urmă, dar nedovedit.
- **Costul hărții abia contează pe palier:** B0 câștigă foarte puțin din pașii în plus, deci cei 250 / 125 de pași lipsă nu se văd.
  Întrebarea devine doar „ajută alegerea?”, iar răspunsul e: nu se vede.
- **Hărțile:** pierderea pe o fereastră din fiecare bucată merge de la ~0,3 la ~5,6 nați/simbol; p_max / p_min = 4,9 … 6,1 (SIM-1: 2,9–3,7).
  Dar **două hărți la rând seamănă puțin** (corelația 0,34 … 0,41): o singură fereastră pe bucată (~10 % din ea) e o măsurare zgomotoasă,
  deci o mare parte din „greutate” e întâmplare. Probabil și de aceea alegerea nu ajută.
- **Ce fel de text e greu** (media celor 6 hărți ale lui H1, 200 de bucăți = 10 %): cele mai ușoare 10 % au **6,8 % cifre**, cele mai grele
  **1,8 %** (toate: 2,9 %; corelația cifre–pierdere −0,55). Literele din afara alfabetului românesc: 0,21 % față de 0,19 % (nicio legătură).
  Deci textul învățat aproape pe de rost e, **probabil**, cel cu tabele, liste și date (nu am citit bucățile), iar harta trimite modelul
  spre proză obișnuită — exact felul probei. Și totuși nu câștigă.
- Pierderea pe loturi la capăt: B0 ~3,21–3,23, H1 / H2 ~3,29 nați/simbol: brațele cu hartă chiar văd text mai greu.

## Paza liniei de bază
- **Punctul aplatizat refăcut la bit:** toate cele 51 de note ale lui F (pașii 0 … 12.500) sunt identice cu `rezultate/sim2b/F.json`; P\* = 12.500.
- **B0-s1 și B0-s2 = S-s1 și S-s2 din SIM-2b, la bit** (câte 13 note comune, diferența 0). Paza învățării (scădere lină, două mărimi)
  e cea din `sim2b/PAZA.md`, pe aceeași linie de bază. Nicio greșeală găsită.

## Predicția față de ce a ieșit
| ce | prezis | ieșit | |
|---|---|---|---|
| refacerile | identice | identice (0 diferență) | ✔ |
| p_max / p_min | 4 – 8 | 4,9 – 6,1 | ✔ |
| H1 | nu trece, ±0,006 de B0 | nu trece, +0,0056 | ✔ |
| H2 | nu trece | trece formal, fără câștig (etalonul) | ✘ formal / ✔ pe fond |
| bucățile grele au mai multe cifre și semne străine | da (~80 %) | **pe dos**: mai puține cifre; semne străine la fel | ✘ |
| zgomotul B0 | 0,002 – 0,008 | 0,0066 / 0,0068 | ✔ |

## Ce n-a mers / abateri
- **Bucățile refacerii lui F au durat ~23 de minute** (3.000 de pași la ~0,46 s/pas), peste limita de 20; starea s-a salvat după fiecare.
  Bucățile brațelor (1.500 de pași-echivalenți) au durat ~11–12 minute.
- Notele lui B0-s1 și B0-s2 le știam dinainte (din SIM-2b) și pe ele am ales bugetul (scris în `PREDICTIE.md`). H1, H2 și B0-s3 sunt cifre noi.
- H1 și H2 au o singură sămânță fiecare; zgomotul lor e presupus egal cu al lui B0.

## Ce NU spune proba
Nimic despre Kronos sau despre placă. Spune doar că, la un model de 4 mil. parametri aplatizat pe 8 MB de text repetat de ~10 ori,
cu lr constant, o hartă refăcută la 500 de pași (o fereastră pe bucată) nu aduce un câștig care să se vadă. **Proba nu poate vedea
efecte mai mici de ~0,013** (de două ori zgomotul acestui palier). Nu spune ce ar face o hartă mai bună (mai multe ferestre pe bucată,
sau pierderea scrisă gratis de motor în timpul antrenării), nici o hartă pe conversații repetate de 16 ori, nici cu lr care scade.
