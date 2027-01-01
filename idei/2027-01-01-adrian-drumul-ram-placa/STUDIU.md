# CĂRĂUȘUL — drumul RAM → placă, „mai rapid decât permite banda”

**STUDIU, nu comandă.** 1 ianuarie 2027. Cerut de Adrian (1 ian 05:47, `DECIZII.md`; punctul nou de la C-221 (D)), scris într-un chat separat de centru, pe Fable. Nimic de aici n-a rulat pe placă și nu schimbă nimic în proiecte. Ce se încearcă și când hotărăsc centrul, regula A / B a lui Kronos și „da”-ul lui Adrian. Legea lui Kronos nu e atinsă.

**Adus la zi 1 ian 2027, 07:56,** după răspunsul Cyber-GPU 567 (`integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md`, 07:20): studiul îl completează, nu îl înlocuiește. Unde cifrele se ating, ale lui (MĂSURATE pe noaptea 1) au întâietate. Numele „Cărăușul” e ales ca să nu se încurce cu „curierul” poștei din Dispecer.

Etichete: **MĂSURAT** = de pe placa noastră, din hub · **PROBĂ MICĂ** = măsurat de mine azi, pe procesor, pe un model de jucărie (nu Kronos; §6) · **CITIT** = din lucrări, cu sursa la §9 · **CALCUL** · **DEDUS** · **PRESUPUS** · **NECUNOSCUT**.

## 0. Pe scurt

- **Banda nu se poate grăbi.** Motorul de copiere o umple deja: jos 13.529 MB/s, adică ~99 % din plafonul unei legături Gen3 x16 cu pachete de 128 de octeți (CALCUL pe cifra MĂSURATĂ). „Mai rapid decât banda” poate însemna doar trei lucruri: **mai puțini octeți pentru aceeași treabă, niciun octet, sau banda folosită cât stă goală și în ambele sensuri deodată.**
- **La antrenarea de azi banda stă goală.** La 16 × 768 trec ~0,3 MB de loturi pe pas, plus comenzile, iar tot ce e în afara plăcii ia 1,784 ms din 349,5 (0,51 %, MĂSURAT de Cyber-GPU 567). De aici nu iese viteză la pasul de azi. Banda devine frână abia când starea antrenării iese de pe placă, ca să încapă un model mai mare: „V în RAM” costă +61,5 ms pe pas (MĂSURAT, 12 × 768).
- **Ce propun, în ordinea folosului:**
  - **A. Starea scurtă, pe placă.** v ținut pe 16 biți într-un cod simplu, „u8.8” (fără semn, 8 biți de exponent + 8 de mantisă, rotunjit „cu zar”, fără abatere în medie), lângă m pe f16 (trecut în SIM-M16). Eliberează aceiași 4 octeți pe greutate ca „V în RAM” (482 MiB la 16 × 768), cu **0 ms de bandă**. PROBĂ MICĂ: cu zar, nota iese la cel mult ±0,001 de AdamW pe aceeași sămânță; fără zar iese mai slab de 3 ori din 3. Schimbă biții → intră doar prin A / B-ul lui Kronos. E rândul 3 din lista Cyber-GPU 567 (PB-1 / PB-2), cu o îndreptare: pentru v, bf16 nu e bun.
  - **B. Dublu sens + a doua coadă**, pentru ce trebuie totuși ținut în RAM: aceiași biți, prețul benzii aproape la jumătate (61,5 → ~35 ms la 12 × 768, CALCUL). Se adună cu rândul 4 din lista Cyber-GPU (starea trimisă pe 8 / 16 biți).
  - **C. Cărăușul**: o regulă a OS-ului pentru orice drum RAM → placă. Ce e deja pe placă nu se mai trimite, se copiază acolo: 281 GB/s MĂSURAT, de 23 de ori banda (ideea lui Adrian cu datele dublate). Ce se poate reface se reface pe placă. Restul pleacă în forma scurtă. Folos la porniri, măriri de model și schimbat de modele, nu la pas.
  - **D. O citire gratuită:** mărimea pachetului legăturii. Dacă e 128 și ambele capete știu 256: până la +7 %.
- **Ce nu merită:** comprimarea fără pierdere a numerelor f32 pe drumul cald (se strâng doar de 1,1–1,3 ori, PROBĂ MICĂ și CITIT); Adam-mini (închis la noi; și proba mea îl arată mai slab); toate greutățile plimbate prin bandă la fiecare pas (+35 % la pas, CALCUL).

## 1. Ce avem măsurat la noi (din hub)

| Ce | Cifra | De unde |
|---|---|---|
| Legătura plăcii | PCIe 3.0 x16 (placa știe Gen4, stația e Gen3) | `cyber-gpu/docs/C-157_PCIE_LEGATURA.md` |
| RAM → VRAM („sus”), motorul de copiere, RAM fixată, bloc de 64 MiB | 12.379 MB/s | `rezultate/os-automat/2026-11-24/ciclu-auto-20261124-1356.txt` |
| VRAM → RAM („jos”) | 13.529 MB/s | același |
| VRAM → VRAM (copie pe placă) | 281.345 MB/s | același |
| Pe x8 (înainte de mutarea plăcii) | sus 6,26 / jos 6,76 GB/s | os-376, 23 nov |
| „V în RAM”, 12 × 768: v (373 MiB) urcă și coboară la fiecare pas | +61,5 ms pe pas; MV +124,0 ms | `integrare/cyber-gpu/C-210/verdict_C-210_M1_placa.md` |
| Copiile și calculul | pe același canal, una după alta (nu se suprapun) | același, §3 |
| Pasul de azi, 16 × 768 (faza pe simboluri) | mediana 349,462 ms; placa lucrează 347,633 ms; în afara plăcii 1,784 ms (0,51 %); 1.280 MiB liberi după arenă | Cyber-GPU 567: `integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md`; C-221 (D) |
| Prin bandă, pe pas | loturile: cel mult 307.712 B; comenzile: sute de KB; greutățile, m, v: 0 | Cyber-GPU 567 |
| Punctul de control | 1.447 MiB, ~58 s fiecare; din ele, legătura ~0,11 s | Cyber-GPU 567 |
| Starea azi | w, g, m, v: câte un tampon f32 cât numărul de greutăți | `echipa-25/e25-sim-d/simA/PENTRU-CYBER-GPU.md` |
| m pe f16 | trece pragul; **v a rămas pe 32 de biți, neîncercat** | `echipa-25/e25-sim-b/simM16/REZULTAT.md` |
| Adam-mini | închis (+0,018 mai slab la buget lung) | `centru/ANALIZA-2026-12-25.md` §6 |
| A doua coadă (copiere cât placa socotește) | parcată: câștigul socotit atunci era 0,3–1,0 ms | `echipa-25/e25-cercetas/fise/SITA-IDEILOR.md` |

## 2. Unde e plafonul și unde stă timpul

**Plafonul benzii (CITIT + CALCUL).** O legătură Gen3 x16 duce cel mult ~109,0 Gbit/s = 13,63 GB/s cu pachete de 128 de octeți și ~116,9 Gbit/s = 14,61 GB/s cu pachete de 256. Noi: jos 13,529 GB/s = 99,3 % din plafonul „128”; sus 12,379 = 90,9 %. Pe x8 ieșise la fel: 6,76 față de 6,81 = 99,2 %. **DEDUS: legătura merge cu pachete de 128 de octeți, iar motorul de copiere o umple.** Din motor nu mai e nimic de stors; din legătură, cel mult +7 % (§4.4).

**Bugetul benzii pe pas (CALCUL).** Într-un pas de 349 ms banda poate duce 4,3 GB în sus și 4,7 GB în jos. Azi duce ~0,3 MB de loturi și câteva sute de KB de comenzi (Cyber-GPU 567). Banda e liberă peste 99,9 % din timp.

**Deci** la forma de azi viteza pasului nu are ce câștiga din bandă. Banda contează în trei locuri:

1. când starea sau straturile ies de pe placă, ca să încapă un model mai mare;
2. la porniri, puncte, măriri și schimbat de modele;
3. pe ocolite: memoria eliberată pe placă ține lotul rapid la modele mai mari (`studiu/2026-12-28_mai-mare/REZUMAT.md`: la 20 de straturi, lotul mic înseamnă pas cu ~15 % mai lent).

## 3. Ce fac alții (documentare, 1 ian 2027)

| Cine | Ce face | Cifra lor | Ce învățăm |
|---|---|---|---|
| NVIDIA nvCOMP | strânge pe o placă și desface pe cealaltă, ca să bată o legătură lentă | până la 150 GB/s „efectiv”, de 12 ori peste cazul legat de PCIe — pe coloane de date foarte repetitive | merge la date repetitive (tabele, text), nu la numere f32 de antrenare |
| NVIDIA, puncte de antrenare (apr. 2026) | aceeași bibliotecă pe puncte întregi (greutăți, stare, gradient) | doar ×1,14–1,27, fără pierdere | numerele antrenării nu se strâng |
| IBM ZipNN | strânge doar exponentul | cam o treime la modelele bf16; la exponent, 12 valori din 256 acoperă 99,9 % | mantisa e zgomot; doar exponentul se strânge, iar la f32 el e doar 8 biți din 32 |
| DFloat11 (NeurIPS 2025) | greutăți bf16 strânse, desfăcute pe placă, la bit | −30 %; de 2,3–46 de ori mai repede decât mutatul în RAM | desfacerea pe placă bate drumul prin bandă — la generare, unde greutățile nu se schimbă |
| ZipServ (2026) | înmulțirea citește direct greutățile strânse | — | „forma scurtă nativă”: fără pas separat de desfacere |
| FlexGen | greutăți pe 4 biți, ca să treacă mai puțin prin bandă | banda lor: 12 GB/s, ca a noastră | forma scurtă e pârghia mare |
| 8-bit Optimizers (ICLR 2022) | starea lui Adam pe 8 biți, pe blocuri | aceeași calitate ca pe 32 de biți, în probele lor | starea scurtă ține, dacă e făcută cu grijă |
| ZeRO-Offload, ZenFlow | starea în RAM; ZenFlow scoate așteptările | la ZeRO-Offload placa stă peste 60 % din pas după bandă și procesor; ZenFlow: până la ×5 | mutatul în RAM costă; suprapunerea îl ascunde |
| Adam-mini, APOLLO | v pe bloc / stare aproape zero | „la fel ca AdamW” în lucrările lor | **la noi Adam-mini a picat**: lucrările nu țin loc de probă |
| NVIDIA Blackwell | desfăcător în fierul plăcii | până la 600 GB/s | la upgrade: plăcile noi au asta din fabrică |

## 4. Soluția

### 4.1 A — Starea scurtă, pe placă (cel mai bun drum prin bandă e niciun drum)

Azi m și v țin câte 4 octeți pe greutate. „V în RAM” scoate v de pe placă și plătește banda la fiecare pas. Propun invers: **v rămâne pe placă, pe 2 octeți.** Cu m pe f16 (SIM-M16), starea scade de la 8 la 4 octeți pe greutate — exact cât eliberează „V în RAM”, fără niciun octet pe bandă.

**De ce nu merge v pe f16 simplu și nici pe bf16** (de ținut minte pentru rândul „Adam pe 16 biți” din `REZUMAT.md`):

- **v e prea mic pentru f16.** PROBĂ MICĂ: 99,1 % din valorile lui v sunt sub cel mai mic f16 normal, iar 18,9 % ar deveni exact zero. La Kronos, cu gradientul tăiat la 1,0 pe 126 de milioane de greutăți, v e și mai mic (DEDUS).
- **bf16 are loc destul, dar doar 7 biți de mantisă (al optulea e semnul):** treapta e de 0,4–0,8 %, iar v coboară cu cel mult 0,1 % pe pas (β2 = 0,999). Rotunjit la cea mai apropiată treaptă, v nu mai poate coborî, poate doar urca la un gradient mare: înțepenește sus, iar pașii greutății ies prea mici (DEDUS). PROBĂ MICĂ (`cod/intepenire.py`, cu 8 biți de mantisă, deci mai blând decât bf16): fără zar, v rămâne de 1,5–2,6 ori mai mare decât cel adevărat, deci pașii greutății ies cu 19–38 % mai mici; cu zar, raportul e 1,000.

**Codul propus, „u8.8”** — două rânduri de operații pe întregi:

- v nu e niciodată negativ, deci bitul de semn e liber;
- scriere: `cod = (tiparul f32 al lui v + adaos) >> 15`; citire: `v = cod << 15`;
- rămân 8 biți de exponent (tot intervalul f32: fără scară pe bloc, fără căutat maxime) și 8 de mantisă — unul mai mult decât la bf16, fiindcă nu ține semn;
- `adaos` = un număr între 0 și 32.767 scos dintr-o funcție fixă de (numărul greutății, numărul pasului). Așa rotunjirea e **fără abatere în medie**, deci media lui v nu înțepenește, iar biții rămân ficși: oracolul și placa fac aceleași operații pe întregi, nimic nu depinde de `exp2` / `log2`;
- zero rămâne zero. Verificat (PROBĂ MICĂ): abaterea medie 0,00001 %, eroarea cea mai mare a unei valori 0,38 %;
- zarul adaugă puțin zgomot: după 3.000 de pași, la 98 % din valori pasul greutății se mișcă cu cel mult ±3,3 % față de cel socotit cu v întreg (PROBĂ MICĂ, `cod/intepenire.py`).

Pasul se socotește ca azi, în f32: `opt_step` desface v, face media nouă, împarte la radicalul ei și abia la scriere o scurtează.

**Legătura cu rândul 3 din lista Cyber-GPU 567.** Rândul 3 propune `opt_step` pe bf16 pentru m și v, cu PB-1 = pierderea în ±0,5 % după 4.000 de pași. Pentru m, bf16 sau f16 merg: m se schimbă cu până la 10 % pe pas, mult peste treaptă. Pentru v, nu: martorul meu „fără zar” (mai fin decât bf16) a ieșit cu +0,6 % la pierdere după 2.000 de pași, chiar la marginea lui PB-1, iar abaterea merge într-un singur sens și crește când gradientul scade. Propun ca rândul 3 să se facă cu v pe u8.8 cu zar și ca P-5 (§7) să ruleze înaintea programului nou.

**Ce ar elibera (CALCUL, față de m și v pe f32):**

| Forma | Greutăți | m pe f16 | v pe u8.8 | Împreună | Cât dă „V în RAM” | Banda pe pas |
|---|---|---|---|---|---|---|
| 12 × 768 | 98,0 M | 187 MiB | 187 MiB | **374 MiB** | 374 MiB | 0 ms, față de +61,5 ms |
| 16 × 768 | 126,4 M | 241 MiB | 241 MiB | **482 MiB** | 482 MiB | 0 ms, față de ~+80 ms |
| 26 × 768 | 197,3 M | 376 MiB | 376 MiB | **752 MiB** | 752 MiB | 0 ms, față de ~+125 ms |

**Ce spune proba mică** (§6): pe aceeași sămânță, față de AdamW: v pe u8.8 cu zar +0,0005 și −0,0003; m pe f16 + v pe u8.8 cu zar +0,0004, −0,0003, −0,0009 — nimic de văzut. Același cod fără zar: +0,0091, +0,0122, +0,0128 — mai slab la toate trei semințele.

**Treapta a doua, doar dacă mai trebuie loc:** v pe 8 biți (5 de exponent + 3 de mantisă, cu scară pe bloc și același zar) → încă 1 octet pe greutate. PROBĂ MICĂ, câte o singură rulare: v pe 8 biți −0,004; m și v pe 8 biți −0,018 (nu mai slab, dar dintr-o rulare nu trag nicio concluzie). E mai greu (cere scara blocului); nu l-aș porni înaintea lui u8.8.

**Ce s-ar schimba în motor** (după `simA/PENTRU-CYBER-GPU.md`, care a urmărit `opt_step`): un mod nou în `opt_step` (citește v ca u16, îl desface, socotește ca azi, îl scrie cu adaosul) și același cod în oracol; forma punctului; trecerea de la un punct f32 e o simplă rescriere a lui v. `gnorm`, tăierea, drumul înainte și înapoi, copiile int8 / f16: neatinse. Forma „V în RAM” nu mai are rost dacă A trece.

### 4.2 B — Dublu sens și a doua coadă (aceiași biți)

Pentru ce trebuie totuși ținut în RAM (forma V / MV de azi, sau modele peste ce dă A):

1. **Dublu sens.** Legătura PCIe are linii separate pentru dus și pentru întors. Azi, la „V în RAM”, bucata urcă, se socotește, coboară — pe rând: 33,2 + 28,9 ms (CALCUL din 373 MiB la 11.780 și 13.529 MB/s; MĂSURAT 61,5). Dacă bucata k + 1 urcă în timp ce bucata k coboară, rămâne cel mai lung dintre cele două drumuri: **~35 ms** (CALCUL; PRESUPUS că sensurile nu se încurcă). Proba din noiembrie „4 în paralel nu crește” era în același sens; în sensuri opuse nu s-a măsurat.
2. **A doua coadă** (ideea lui Adrian „copierea progresivă”, parcată fiindcă atunci aducea 0,3–1,0 ms): acum are ce ascunde, zeci de ms. Fără ea, dublul sens nu se poate porni cu motorul de copiere.
3. **Sau fără a doua coadă: placa lucrează direct în RAM.** Programul optimizatorului citește v direct din RAM fixată, legată în adresele plăcii (`map_sys` există din C-210 M-2), și scrie v nou tot acolo. Cititul și scrisul curg deodată: dublul sens vine de la sine, fără loc de așteptare în VRAM și fără motor de copiere. CUDA are același lucru („mapped pinned memory”, bun pentru date citite o singură dată, la rând). **NECUNOSCUT: cu ce viteză citește un program al nostru din RAM legată** — o probă de 10 minute (P-3).
4. **Bucățile în ordinea drumului înainte** (tabelele, stratul 0, 1, …): primul drum înainte al pasului următor poate porni în urma optimizatorului; încă ~5–7 ms ascunse (CALCUL).

**Cu rândul 4 din lista Cyber-GPU** (starea trimisă pe 16 sau pe 8 biți: 78 / 39 ms la 16 × 768, fără suprapunere) dublul sens se adună: ~42 / ~21 ms (CALCUL).

**Ce nu se poate ascunde de tot, cu aceiași biți:** v trebuie să fie pe placă între ultimul gradient și prima folosire a greutăților noi, iar loc pentru el pe placă nu e (de aceea stă în RAM). Rămân deci ~30–35 ms la 12 × 768. Cine vrea 0 ms ia drumul A.

### 4.3 C — Cărăușul: regula OS-ului pentru orice drum RAM → placă

O singură poartă în OS / driver: „vreau zona Z gata de lucru pe placă”. Cărăușul alege cel mai ieftin drum, în ordinea de mai jos, și scrie în raport octeții trecuți prin bandă și ms până la „gata”:

1. **E deja acolo?** OS-ul ține o amprentă (sumă scurtă) pe bucăți de 64 KiB–1 MiB pentru tot ce a urcat. Amprentă egală → nimic prin bandă: aceeași zonă legată a doua oară (0 octeți) sau copie pe placă, 281 GB/s (MĂSURAT, de 22,7 ori banda). Unde apare la noi: mărirea modelului din cel antrenat (straturile noi sunt copii), modelul de vorbit lângă cel care se antrenează, întoarcerea la un punct, mai târziu „experții” crescuți din același trunchi (urcă doar diferența).
2. **Se poate reface pe placă?** În loc de date pleacă rețeta: „zero” (umplere pe placă); „sămânța S” (greutățile de pornire făcute pe placă dintr-un singur număr, cu un generator doar pe întregi, ca oracolul să dea aceiași biți); „făcut din zona X” (copiile int8 / f16 ale greutăților — le scrie deja `opt_step_h16*`). Măștile și tabelele sunt deja făcute pe placă (rândul 7 din lista Cyber-GPU).
3. **Are o formă scurtă pe care programele o citesc direct?** int8 (de 4 ori mai puțin decât f32; o avem), f16 (de 2 ori), u8.8 pentru v, simbolurile pe 16 biți. Fără pas separat de desfacere.
4. **Altfel, brut:** motorul de copiere, bucăți mari (≥ 16 MiB; la 1 MiB urcarea scade cu ~7 %, MĂSURAT), pe a doua coadă când există.

Desfacerea fără pierdere pe placă (felul DFloat11) rămâne pentru **date reci**: fișiere de model și puncte pe disc, unde veriga lentă e discul, nu banda, și, mai târziu, pentru generarea cu un model mai mare decât placa. Punctul prin RAM (placa se oprește ~0,11 s, discul scrie în urmă) e deja rândul 2 din lista Cyber-GPU (PR-2); nu-l repet aici.

### 4.4 D — Pachetul legăturii (gratuit)

Un rând în turul plăcii: din „Device Capabilities” și „Device Control” ale plăcii și ale portului, mărimea cea mai mare de pachet pe care o știu și cea setată, plus mărimea cererii de citire. Dacă e setat 128 și ambele capete știu 256: plafonul urcă de la 13,6 la 14,6 GB/s (+7 %, CITIT). Scrierea se face la ambele capete; e o scriere în configurația plăcii, deci cu procedura obișnuită. Dacă placa știe doar 128, se închide cu cifra.

La upgrade: o placă de bază Gen4 dublează banda cu aceeași placă video (3070 Ti știe Gen4 x16).

### 4.5 Ce NU propun (cu cifre)

- **Comprimare fără pierdere pe drumul cald.** PROBĂ MICĂ, pe numerele unei antrenări: greutățile ×1,08–1,19, gradientul ×1,13–1,23, m ×1,09–1,19, v ×1,13–1,29. La „V în RAM” ar scoate ~5 ms din 35, cu împachetat și desfăcut la fiecare pas, pe ambele părți. Nu.
- **Diferența față de versiunea dinainte** (două versiuni vecine ale greutăților): ×1,8 (PROBĂ MICĂ). Bună doar pentru puncte dese pe disc; pe bandă nu ajută, fiindcă placa nu ține versiunea veche.
- **Adam-mini:** închis la noi; PROBĂ MICĂ: +0,032 mai slab pe aceeași sămânță, de ~30 de ori peste cât mișcă u8.8. Rămâne închis.
- **Toate greutățile în RAM la antrenare** (w, m, v urcă și coboară la fiecare pas): 24 de octeți pe greutate pe pas → ~95 ms în dublu sens la 12 × 768, adică +35 % la pas (CALCUL). Nu.

## 5. Ce câștigăm (CALCUL; de verificat cu `model_mare`)

| Forma | Pasul fără RAM | „V în RAM” azi | Cu B (dublu sens) | Cu A (stare scurtă) |
|---|---|---|---|---|
| 12 × 768 | 273 ms | +61,5 ms → 82 % din viteză (MĂSURAT / CALCUL) | ~+35 ms → ~89 % | 0 ms; aceiași 374 MiB eliberați |
| 16 × 768 | 349 ms | ~+80 ms → ~81 % | ~+45 ms → ~89 % | 0 ms; 482 MiB |
| 26 × 768 | ~643 ms | ~+125 ms → ~84 % (DEDUS de Cyber-GPU) | ~+69 ms → ~90 % | 0 ms; 752 MiB |

- **Cu m și v amândouă în RAM, pe f32** (socoteala Cyber-GPU 567 la 16 × 768): 156 ms fără suprapunere → ~84 ms în dublu sens (CALCUL).
- **La mărime:** 4 octeți pe greutate eliberați = cât forma V. După `echipa-25/e25-cercetas/probe/memoria-rezultat.txt`, asta duce 3 × 8 de la 24 la ~27 de straturi și se adună cu „stratul refăcut” (39 → 48).
- **La viteză:** nimic la pasul de azi. Indirect, memoria eliberată ține lotul rapid la 20–24 de straturi.
- **Cinstit:** peste ~20 de straturi frâna e textul, nu placa (`REZUMAT.md`). A și B pregătesc locul; nu grăbesc învățarea.

## 6. Proba mică (a mea) — ce e și ce nu e

**Ce e:** un model de jucărie (4 straturi × 64, 4 capete, context 64, octeți ca simboluri, 236.928 greutăți), antrenat pe procesor 2.000 de pași, lot 32 × 64, AdamW ca la noi (β 0,9 / 0,999), rata 1e-3 cu încălzire de 100 de pași și coborâre în cosinus, tăiere la 1,0. Textul: ~12 MB din sursele bibliotecii Python de pe mașina mea de lucru (engleză și cod), 10 % ținut deoparte. Aceeași sămânță = aceleași greutăți de pornire și aceleași loturi la toate felurile. Nota: pierderea pe textul ținut deoparte, în nați pe octet (mai mic = mai bine).

**Rezultatul:**

| Felul de a ține starea | Stare, octeți pe greutate | Diferența față de AdamW, pe aceeași sămânță | Media |
|---|---|---|---|
| AdamW, m și v pe 32 de biți (referința) | 8 | notele: 1,9560; 1,9397; 1,9455 | — |
| v pe u8.8, cu zar | 6 | +0,0005; −0,0003 | +0,0001 |
| **m pe f16 + v pe u8.8, cu zar (propunerea A)** | **4** | +0,0004; −0,0003; −0,0009 | **−0,0003** |
| v pe u8.8, fără zar (martorul) | 6 | +0,0091; +0,0122; +0,0128 | +0,0114 |
| v pe 16 biți, cod logaritmic pe bloc, cu zar | 6 | +0,0009; +0,0003 | +0,0006 |
| v pe 8 biți, cod logaritmic pe bloc, cu zar | 5 | −0,0040 | o rulare |
| m și v pe 8 biți, cu zar | 2 | −0,0175 | o rulare |
| v pe bloc (Adam-mini) | 4,04 | +0,0316 | o rulare |

**Cum citesc tabelul:**

- Zgomotul dintre semințe e mare aici: 0,016 (max − min la AdamW). După regula lui SIM-M16 („diferența sub zgomot”) ar trece toate, afară de Adam-mini. De aceea mă uit pe aceeași sămânță.
- Pe aceeași sămânță, o schimbare fără importanță mișcă nota cu cel mult ~0,001 (cele 7 rulări „cu zar” pe 16 biți). Asta e podeaua.
- Fără zar: +0,009 … +0,013, de 3 ori din 3, de ~10 ori peste podea. Pricina, măsurată separat (`cod/intepenire.py`, 100.000 de valori, 3.000 de pași): v înțepenește de 1,5–2,6 ori prea sus.
- Adam-mini: +0,032 — același sens ca verdictul nostru din 25 dec.

**Cât se strâng numerele fără pierdere** (starea salvată la pasul 2.000, sămânța 0; `cod/strange.py`):

| Ce | zlib | zlib pe plane de octeți | cod ideal pe exponent | Exponentul |
|---|---|---|---|---|
| greutăți w | ×1,08 | ×1,18 | ×1,19 | 2,9 biți din 8 |
| gradient g | ×1,13 | ×1,23 | ×1,17 | 3,5 |
| stare m | ×1,09 | ×1,19 | ×1,16 | 3,5 |
| stare v | ×1,13 | ×1,29 | ×1,20 | 3,6 (semnul: 0) |
| w(pasul t) față de w(t − 1), XOR | — | ×1,80 | ×1,84 | — |

**Ce NU e:** nu e Kronos, nu e text românesc, nu e placa, nu sunt zeci de mii de pași. Spune doar că ideea nu cade la prima atingere și că martorii se poartă cum mă așteptam. Adevărata probă e P-5, apoi A / B-ul lui Kronos.

**Cum se reface:** dosarele `cod/` și `rez/` de lângă studiu — `cod/corpus.py` (textul), `cod/proba.py` (AdamW, Adam-mini, codurile logaritmice), `cod/proba3.py` (u8.8 cu și fără zar, m pe f16), `cod/intepenire.py`, `cod/strange.py`, `cod/raport.py` și `rez/*.json`. `python3 -I cod/raport.py rez` reface tabelul din fișierele mici. Codul e descriere, nu cod de pus în proiecte: sesiunile îl scriu de la zero.

## 7. Probe propuse (regulile, scrise aici înaintea oricărei cifre de pe placă)

| Nr. | Unde | Ce | Regula |
|---|---|---|---|
| P-1 | turul plăcii, doar citire | mărimea de pachet știută și setată, la placă și la port; mărimea cererii de citire | se scrie cifra. Dacă e 128 setat și 256 știut de ambele → propunere de scriere, cu „da” |
| P-2 | placă, ≤ 10 min | dublu sens: 64 MiB sus și 64 MiB jos în același timp, pe două cozi de copiere | DA dacă fiecare sens ține ≥ 90 % din viteza lui de unul singur |
| P-3 | placă, ≤ 10 min | un program care citește 64 MiB din RAM legată și scrie 64 MiB în RAM legată, deodată | se scriu vitezele. Merită dacă fiecare sens ține ≥ 80 % din motorul de copiere |
| P-4 | SIMULARE, apoi placă | „V în RAM” pe pasul rapid, cu dublu sens (după P-2 sau P-3) | la bit cu martorul; pasul cu V minus martorul ≤ +40 ms la 12 × 768 (azi +61,5) |
| P-5 | TUF, pe procesor, ca SIM-M16; înaintea lui PB-1 | patru brațe pe 4 × 256, text românesc, 3 semințe, ≥ 1.500 de pași: (0) tot pe 32; (1) v pe u8.8 cu zar; (2) v pe u8.8 fără zar; (3) m pe f16 + v pe u8.8 cu zar | pragul lui SIM-M16: \|diferența față de (0)\| sub zgomotul dintre semințe. (2) e martorul: în proba mică a ieșit mai slab de 3 ori din 3; dacă la 4 × 256 nu se vede nimic pe aceeași sămânță, zarul se poate scoate. Pe lângă prag se scrie și diferența pe aceeași sămânță |
| P-6 | Kronos, A / B | (3) pe linia lui | regula lui Kronos, scrisă de el |

Ordinea pe care aș alege-o: P-1 (gratuit) → P-5 (fără placă, pe TUF) → P-2 / P-3 într-o fereastră dintre antrenări → restul după ce spun cifrele. Nimic nu întârzie a doua antrenare.

## 8. Ce nu știu

- Câte cozi de copiere pot merge deodată pe drumul nostru de firmware (P-2) și cu ce viteză citește un program din RAM legată (P-3).
- Ce mărime de pachet știu placa și portul (P-1).
- Dacă u8.8 ține la 126 de milioane de greutăți și la sute de mii de pași: proba mea are 0,24 milioane și 2.000.
- Cum se leagă u8.8 de pasul mixt pe 16 biți, de scara erorii și de corectura K1: n-am deschis depozitele `cyber-gpu` și `cyber-universe`, doar hub-ul.

## 9. Surse

Din hub: fișierele numite în §1, plus `integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md` (Cyber-GPU 567), `integrare/cyber-gpu/C-210/C-210_M1_STAREA_IN_RAM.md`, `studiu/2026-12-28_mai-mare/REZUMAT.md`, `echipa-25/e25-cercetas/probe/memoria-rezultat.txt`.

Din afară (citite 1 ian 2027):
- Plafonul Gen3 x16 după mărimea pachetului: Napatech, „Maximum PCI Express throughput” — https://docs.napatech.com/r/avWHnD8UOh7hGvF2~nVH7w/oXz70SllZxkZYtbgXHyJPQ ; Microchip, „PCIe AXI Slave IF Throughput” (128 → 86 %, 256 → 92 %) — https://onlinedocs.microchip.com/oxy/GUID-E54C85EF-C33B-4E1E-A006-276B04B0FF9B-en-US-12/GUID-F670E97B-3E86-4B54-9A66-270D8BB424BB.html
- NVIDIA nvCOMP: https://developer.nvidia.com/nvcomp ; „Optimizing Data Transfer Using Lossless Compression with NVIDIA nvcomp” — https://developer.nvidia.com/blog/optimizing-data-transfer-using-lossless-compression-with-nvcomp ; punctele de antrenare — https://developer.nvidia.com/blog/cut-checkpoint-costs-with-about-30-lines-of-python-and-nvidia-nvcomp/
- ZipNN (IBM): https://arxiv.org/abs/2411.05239 ; https://research.ibm.com/blog/Zip-NN-AI-compression
- DFloat11: https://arxiv.org/abs/2504.11651
- ZipServ, pomenit în: https://arxiv.org/pdf/2610.38210
- FlexGen: https://arxiv.org/abs/2303.06865
- 8-bit Optimizers via Block-wise Quantization: https://arxiv.org/abs/2110.02861
- ZeRO-Offload: https://arxiv.org/abs/2101.06840 ; ZenFlow: https://arxiv.org/abs/2505.12242 ; https://pytorch.org/blog/zenflow-stall-free-offloading-engine-for-llm-training/
- Adam-mini: https://arxiv.org/abs/2406.16793 ; APOLLO: https://arxiv.org/abs/2412.05270
- Memoria gazdei legată în adresele plăcii (CUDA „mapped pinned memory”): https://developer.download.nvidia.com/assets/cuda/files/CUDA2.2PinnedMemoryAPIs.pdf ; EMOGI — https://arxiv.org/pdf/2006.06890
