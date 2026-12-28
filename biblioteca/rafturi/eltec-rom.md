# Fișa „romane românești vechi (1840–1920)” — ELTeC-rom — sesiunea `biblioteca`, 28 dec 2026 (tura a treizeci și opta)

**Starea: verificat pe copia mea de probă, NU „gata”: proba 1 = 16 / 30, proba 2 (după Î72 (a): EL0b, EL4, EL5) = 16 / 30 → Î74** (greșeli de citire a literelor rămase). Găsită de
`e25-surse-ro` (`echipa-25/e25-surse-ro/FISE.md` §4.1); verdictul meu mai jos. Niciun text din sursă în hub.

## 1. Ce e, licența, regulile site-ului (citite azi de mine)
- 100 de romane românești 1840–1920 (proză lungă: haiduci, istorice, de moravuri), marcate TEI, făcute la Iași (UAIC) în
  acțiunea COST „Distant Reading”. Depozitul `github.com/COST-ELTeC/ELTeC-rom`, commitul `418e9a9e92ad…` (10 feb 2023);
  aceleași texte pe Zenodo, versiunea 0.9.0 (aprilie 2021).
- **Licența** (`README.md` din depozit, citit azi): „All texts included in this collection are in the public domain.”;
  marcajul e CC BY 4.0. Lângă date: numele colecției, al celor care au cules-o (scrise în README) și CC BY 4.0.
- Regulile: depozitul se clonează prin `git` (GitHub); fără descărcări de pe site-uri cu condiții.
- **Cum a fost făcut textul** (README): „scanning, OCR, and manual clean-up” — citit cu un program de recunoaștere a
  literelor, apoi curățat de mână. Nu e text de model; dar au rămas greșeli de literă (§3).

## 2. Ce iese (martorul `retete/eltec-rom/martor/eltec_martor.py`, MĂSURAT pe `level1`)
- Regula celor 70 de ani, cu anul morții scris de sursă în antetul fiecărui roman (EL0): **87 de romane, 5.206.768 de
  cuvinte** intră; 2 autori morți după 1955 ies (207.367 de cuvinte); 11 fără an (anonimi, pseudonime) ies (363.233).
- `texte.jsonl` `dfa297ff…86dbf1`, `numaratori.json` `3c78457d…41e67` (copia mea, ștearsă la sfârșit).
- Cuvinte rupte la capăt de rând rămase în text („Ghi-ță”, „minis-trului”): **42.620** care se pot lipi după vocabularul
  colecției (forma lipită apare de cel puțin 2 ori în altă parte), din 97.251 de cuvinte cu o cratimă (MĂSURAT; 0,8 % din
  cuvinte; între 1,8 și 27 la mie pe roman).

## 3. Proba 1 (30 de ferestre a câte 3 rânduri, sămânța 2026122809, pe ieșirea EL0–EL3)
**16 / 30 curate.** Cu resturi: cuvinte rupte la capăt de rând în 8 ferestre; **greșeli de citire a literelor în 7**
(„Oeorge” pentru „George”, „curâad”, „mlult”, „mg voiu”, „multoroameni”, „1” pentru „!”, cuvinte lipite). Altă limbă 0,
bănuială de text generat 0, dubluri 0. Ortografia veche a edițiilor (ĭ, ŭ, „óre”) rămâne cum e (Î1). Subiecte delicate:
violență de roman (lupte, haiduci), o prostituată ca personaj — literatură, fără ură.
→ Cu regula EL4 (lipirea cuvintelor rupte, prin program) ar rămâne ~23 / 30 (SOCOTIT pe aceleași ferestre): **tot sub 27.**

## 4. Ce propun (Î72)
(a) **EL4** prin program + **EL5: alegerea romanelor după cât de curată e citirea** — pe fiecare roman, partea de cuvinte
care nu apar în vocabularul Wikisource RO de pe TUF (sau al colecției însăși); intră doar romanele sub un prag scris
înainte; apoi proba 2. (b) Îndreptarea de mână (1 %) nu ajunge: greșelile sunt mai dese în unele romane. (c) Afară.
**Recomand (a)**: e proză lungă românească, scrisă de oameni, liberă, ~5 mil. de cuvinte, de care Kronos are nevoie;
pragul hotărăște cât rămâne (peste jumătate ieșit → întreb din nou, punctul 6). Dublurile cu Wikisource RO (Eminescu,
Filimon…) se scot pe TUF, după amprente.

## 5. După Î72 = (a) (28 dec, tura a treizeci și noua): EL0b, EL4, EL5 și proba 2 — **pică** (rețeta, „v1”)
- Regulile scrise înainte de rulare (`retete/eltec-rom/RETETA.md`, v1). EL5 v1 (pragul 1,5 %) lăsa 7 din 90 → oprit; citind,
  am văzut că măsura ortografia veche, nu greșelile; EL5 v2 (formă de comparat, prag 40 la mie) scrisă înainte de a doua rulare.
- **Anonimele (centrul, 19:26):** pe varianta mai strictă intră doar cele 3 cu autor necunoscut sau pseudonim declarat și ediție
  veche (ROM001, ROM033, ROM039; 51.099 de cuvinte); ROM013 și ROM014 (texte din 1865, dar luate din ediția Dacia, 1986) stau
  deoparte; cele 6 cu autor pe nume fără anul morții rămân afară (nu sunt anonime). → Î74 (2).
- MĂSURAT: 77 de romane, 4.456.581 de cuvinte după EL5 v2; 22.825 de cuvinte rupte lipite. **Proba 2: 16 / 30** (11 ferestre cu
  greșeli de literă: „creJi”, „îndt”, „cerc” pentru „cere”, „llie”, „4 se sceaie”…; 3 cu resturi). Greșelile sunt în aproape
  toate romanele, cam **una la câteva sute de cuvinte** (SOCOTIT din probă, ~0,5 % din cuvinte): sub limita de 1 % a îndreptării
  „cu mâna”, dar ~25.000 de îndreptări pe toată sursa (SOCOTIT) — nu le pot face eu.
