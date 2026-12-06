# Rezultatele simulărilor de pe TUF (#90–#93)

## Bancul de probă (#90)
- **Placa:** RTX 3060 Laptop, 6 GB (Ampere, ca workstation-ul). Driverul NVIDIA 620 era deja instalat. Secure Boot e oprit, deci n-a trebuit nimic de la Adrian.
- **Unelte:** PyTorch într-un mediu separat, doar pentru laborator: `~/laborator-sim/venv`, în afara oricărui depozit Git.
- **Modelul:** GPT mic pe octeți (fără tokenizator, deci pierderea e direct în biți pe octet, **bpb**): 6 straturi, lățime 512, 8 capete, fereastră de 512 octeți, ~19 M parametri.
- **Rulare-martor:** AdamW, încălzire 150 de pași, apoi scădere cosinus până la 10 %; 3 000 de pași × 32 × 512 octeți.
- **Datele:** doar text local, nimic descărcat:
  - paginile de manual din Ubuntu (~47 MB);
  - biblioteca Python (~10 MB);
  - `/usr/share/doc` (~3 MB).

  Sunt împărțite pe documente, iar fiecare al 20-lea document merge în **setul de validare**, folosit doar la măsurare, niciodată la antrenare. Aceleași ferestre de validare la fiecare rulare.
- **Paza termică:** temperatura plăcii e citită la 5 s. La 80 °C rularea face pauză până la 70 °C, iar la 85 °C se oprește. QEMU-ul și panoul rămân pornite.
- **Codul de probă:** scris de laborator de la zero (`simulari/banc.py`), cu ideile luate doar din descrierile publice.

## Predicții (scrise ÎNAINTE de rulări, 5 dec)
Valoarea e diferența de bpb față de martor la același număr de pași; negativ = mai bine. Zgomotul așteptat între două semințe e ±0,005.

| Idee | Predicție | De ce |
|---|---|---|
| L1 WSD (constantă, scădere în ultimele 20 %) | 0 … −0,01 | La capăt e cam la fel; câștigul real e că rularea se poate prelungi fără s-o iei de la capăt |
| L2 ghicește 2 octeți înainte (greutate 0,3) | +0,01 … 0 | La modele mici, studiile arată că ajută puțin sau strică; câștigul apare la modele mari |
| L3 ferestre scurte întâi (128 → 256 → 512) | −0,005 … +0,005 | Pașii de început sunt mai ieftini, dar aici numărăm pași, nu timp. Câștigul ar fi în timp |
| L4 fără duplicate și texte slabe | +0,01 … 0 | Validarea are aceeași „murdărie” ca datele brute, deci curățenia poate strica pe ea. Contează pe date mai mari |
| L5a value embeddings | −0,01 … −0,02 | Unul dintre câștigurile mari din cursă (rec. 14) |
| L5b legături U-net | −0,005 … −0,015 | rec. 11 (împreună cu lr dublu) |
| L5c plafonarea logiturilor (15) | −0,005 … 0 | rec. 18; ajută mai mult la vocabular mare |
| L5d QK-norm | −0,005 … 0 | Mai ales stabilitate; câștigul apare cu lr mai mare |

## Predicții pentru viteză (#92), scrise ÎNAINTE de rulări (6 dec)
Toate se măsoară pe placa TUF (RTX 3060 Laptop, 30 SM, **3 MB L2**, nu 4 MB ca pe workstation), față de PyTorch obișnuit, pe aceeași muncă. Câștigul e de câte ori e mai rapid.

| Idee | Cum se măsoară | Predicție |
|---|---|---|
| V1 „2 din 4” | Înmulțiri de matrici dense față de rare 2:4 (`F.linear`), forme mici (512×2048) și mari (2048×8192) | mari 1,2–1,5×; mici 0,9–1,1×. Câștigul apare doar la matrici mari |
| V2 pas înregistrat | Pasul întreg de antrenare (înainte + înapoi + AdamW) înregistrat o dată ca graf CUDA, față de pas obișnuit | lot 32 × 512: 1,02–1,10×; lot mic (8, lățime 256): 1,3–2×. Câștigul e la pașii mici, unde lansările costă |
| V3 un singur program | Un nucleu persistent adevărat e CUDA scris de mână (săptămâni). Se măsoară pasul intermediar: lipirea operațiilor cu `torch.compile` (implicit și `max-autotune`) | 1,1–1,3× implicit; 1,15–1,4× cu `max-autotune`. Lipirea a mai fost încercată în proiect, deci aici e doar confirmare pe TUF |
| V4 date fierbinți în L2 | O matrice de 2 MB folosită des, cu 128 MB de alte date trecând prin cache; „persistență L2” activată din CUDA | 1,0–1,1×. L2 e mic (3 MB), deci câștigul e mic |

## Predicții pentru ideile din recordurile 2026 (#91, partea a doua), scrise ÎNAINTE de rulări (6 dec)
Același banc, același martor (1,2439), 2 semințe fiecare. Diferența e față de martor; negativ = mai bine.

| Idee | Cum e făcută aici | Predicție |
|---|---|---|
| R1 aliniere pe documente | Fiecare fereastră începe la începutul unui document | 0 … +0,02. Validarea are ferestre luate oriunde, deci antrenarea vede mai rar mijlocul documentelor |
| R2 fereastră de atenție care crește | 128 → 256 → 512 de octeți, pe treimi | 0 … +0,01 la același număr de pași. Câștigul ar fi în timp, nu în bpb |
| R3 lot care crește | 16 → 32 → 48 de ferestre pe treimi (același total de octeți) | −0,01 … +0,01 |
| R4 „smear” | O parte din codificarea octetului anterior, cu poartă învățată (pornește de la ~0,05) | −0,005 … −0,02 |
| R5 poarta de atenție | Poartă sigmoid pe fiecare cap, din primele 12 numere ale fluxului | −0,005 … 0 |
| R6 fără primul MLP | Stratul 0 fără MLP | +0,005 … +0,02 (mai puțin calcul, la același număr de pași) |
| N1 perechi de octeți (#93) | Un tabel în plus pentru perechea (octetul anterior, octetul curent), 8 192 de rânduri (+4,2 M parametri) | −0,02 … −0,05. Pe octeți, perechea poartă multă informație |

## Rezultate (se completează după rulări)
Rulări: 3 000 de pași, 2 semințe fiecare. Diferența e media celor două semințe față de media martorului, **1,2439** bpb (1,2548 / 1,2330).

**Zgomotul:** martorul diferă cu 0,022 între semințe, deci **±0,011**. Sub ~0,015 nu se poate spune nimic. Negativ = mai bine.

| Idee | Predicție | Măsurat: diferența (cele 2 semințe) | Verdict | Cost de legare în Kronos |
|---|---|---|---|---|
| L1 WSD (scădere până la 0) | 0 … −0,01 | **−0,053** (1,1990 / 1,1822) | **DA**. Controalele: cosinus până la 0 = 1,2517 (+0,008, la fel ca martorul); WSD până la 10 % = 1,1954 (−0,049). Câștigul vine din faza lungă cu rată constantă, nu din coborârea până la 0. Și se poate prelungi noapte de noapte | mic: doar programul ratei de învățare |
| L2 ghicește 2 octeți (greutate 0,3) | +0,01 … 0 | +0,008 (1,2533 / 1,2496) | **NU** la mărimea asta (cum s-a prezis) | mediu: un cap în plus |
| L3 ferestre scurte întâi (128 → 256 → 512) | ±0,005 | **−0,064** (1,1780 / 1,1828), stabil pe ambele semințe | **DA**, de verificat la Kronos (vezi nota) | mic: doar încărcătorul de date |
| L4 fără duplicate și texte slabe | +0,01 … 0 | **+0,128** (1,3726 / 1,3703) | **NU** pe validarea asta. Validarea are aceleași „texte slabe” (tabele, cod), deci regula de curățenie le-a scos tocmai pe cele măsurate. Se reia doar cu validare curățată la fel | — |
| L5a value embeddings | −0,01 … −0,02 | +0,011 (1,2672 / 1,2423) | **NU** aici (în zgomot, semn invers față de cursă) | — |
| L5b U-net | −0,005 … −0,015 | −0,018 (1,2101 / 1,2421), semințele nu se potrivesc | **OPȚIUNE**: la limita zgomotului, ar mai trebui 2 semințe | mic |
| L5c softcap 15 | −0,005 … 0 | +0,005 (1,2654 / 1,2326) | **NU** (în zgomot; la 256 de simboluri nu are ce plafona) | — |
| L5d QK-norm | −0,005 … 0 | **−0,049** (1,2046 / 1,1852), stabil | **DA** | mic: două normări pe strat |

**Martorul e bine reglat:** la rata 1e-3 dă 1,3047, iar la 3e-3 dă 1,4307 (o sămânță), ambele mult mai rău decât la 1,5e-3. Deci L1, L3 și L5d câștigă singure, nu doar „repară” o rată proastă.

**De reținut:** e un model mic (19 M), pe octeți, cu 3 000 de pași. La Kronos (mai mare, pe cuvinte) câștigurile trebuie re-măsurate. Ordinea propusă: L3, L1, L5d, apoi poate L5b.

**Predicțiile au greșit mult la L1, L3, L5a și L4:** câștiguri reale de 5–10 ori mai mari la L1 / L3, iar semnul invers la L5a. Asta arată că trucurile din cursă nu se transferă orbește la alt model.

**L3 câștigă probabil și pentru că, la același număr de octeți pe pas, vede de 2–4 ori mai multe bucăți diferite de text la început.** Câștigul ar trebui să se păstreze și la Kronos, dar se măsoară acolo.

## Rezultate pentru ideile din recordurile 2026 (#91, partea a doua, 6 dec)
Față de martor (1,2439), 2 semințe; zgomotul e ±0,011. Datele: `simulari/rulari-91.jsonl` (40 de rulări în total).

| Idee | Predicție | Măsurat: diferența (cele 2 semințe) | Verdict | Cost de legare în Kronos |
|---|---|---|---|---|
| R1 aliniere pe documente (fereastra doar la începutul documentului) | 0 … +0,02 | **+5,12** (6,32 / 6,41) | **Test nevalid**: datele au doar ~4 600 de documente, deci doar ~4 600 de ferestre posibile, iar modelul le învață pe de rost. Nu spune nimic despre idee | — |
| R1b documente pe bucăți (ferestre de la începutul documentului, din 512 în 512) | 0 … +0,02 | +0,017 (1,2641 / 1,2570) | **NU** aici (ca predicția). În cursă ajută la loturi mari, pe date mari | — |
| R2 fereastră care crește (128 → 256 → 512) | 0 … +0,01 | **−0,017** (1,2298 / 1,2242) | **OPȚIUNE**: puțin mai bine, și pașii de la început sunt mai ieftini | mediu: mască de atenție pe pas |
| R3 lot care crește (16 → 32 → 48) | −0,01 … +0,01 | +0,072 (1,3257 / 1,3069) | **NU** | — |
| R4 „smear” | −0,005 … −0,02 | **−0,028** (1,2239 / 1,2084), ambele sub martor | **DA** (cel mai mic dintre câștigători) | mic: o poartă la intrare |
| R5 poarta de atenție | −0,005 … 0 | −0,010 (1,2415 / 1,2266) | **NU** (în zgomot) | — |
| R6 fără primul MLP | +0,005 … +0,02 | −0,021 (1,2482 / 1,1978), semințele nu se potrivesc | **OPȚIUNE**: nu strică și scoate calcul (~1/12 din MLP-uri) | mic |
| N1 perechi de octeți (#93) | −0,02 … −0,05 | −0,016 (1,2278 / 1,2290), stabil | **OPȚIUNE**: mai mic decât prezis. La Kronos, pe cuvinte, ideea se schimbă (perechi de cuvinte) | mediu: +4 M parametri |

**Pe scurt, pe tot #91:**
- câștigătoare clare: L3, L1, L5d (deja trimise la Kronos, C-187) și R4 smear;
- opțiuni: L5b, R2, R6, N1;
- restul NU pe acest banc.

## Rezultate viteză (#92, 6 dec)
Pe placa TUF, față de PyTorch obișnuit, pe aceeași muncă. Fiecare valoare e mediana a 20–30 de repetări. Datele: `simulari/viteza-92.jsonl`.

| Idee | Predicție | Măsurat | Verdict | Cost de legare în Cyber-GPU |
|---|---|---|---|---|
| V1 „2 din 4” | mari 1,2–1,5×; mici 0,9–1,1× | mici: 1,04× (512→2048), 1,18× (2048→512); mari: 1,16× (2048→8192), 1,21× (8192→2048). Eroare față de dens: rotunjire fp16 (≤0,25) | **OPȚIUNE**: ~1,2× doar pe înmulțiri, deci pe pas ar fi mai puțin. Cere greutăți tăiate „2 din 4”, care schimbă și învățarea (de măsurat separat) | mare: tăierea greutăților + reantrenare |
| V2 pas înregistrat (graf CUDA) | 1,02–1,10× la lot mare; 1,3–2× la lot mic | 1,00× (32×512), 1,015× (8×512), 1,02× (8, lățime 256) | **NU pe TUF**: la aceste mărimi placa e ocupată cu calculul, nu cu lansările. Pe plăci mai rapide cu pași mici poate ajuta (cursa nanogpt) | — |
| V3 mai puține nuclee (`torch.compile`, ca pas spre „un singur program”) | 1,1–1,3×; 1,15–1,4× cu `max-autotune` | 1,10× implicit; 1,11× cu `max-autotune` (compilare 75 s) | **DA, dar deja știut**: lipirea operațiilor e încercată în proiect. Un nucleu persistent adevărat nu e măsurat (CUDA scris de mână, săptămâni) | — |
| V4 date fierbinți în L2 (3 MB) | 1,0–1,1× | 1,012× (zgomot ±0,02) | **NU**: în zgomot. L2 e prea mic aici | — |

**Pe scurt:** pe TUF, doar V1 (~1,2× pe înmulțiri mari) și lipirea de la V3 (~1,1×) aduc ceva. V2 și V4 nu. Rezultatele sunt pe placa laptopului (30 SM, 3 MB L2). Pe workstation (Ampere mare) se re-măsoară doar cu „da”-ul lui Adrian.

## Idei noi găsite în recordurile publice (#93)
Surse:
- tabelul de recorduri din `KellerJordan/modded-nanogpt`, citit pe 5 dec;
- articolul LessWrong „How the NanoGPT speedrun WR dropped by 20% in 3 months” (oct. 2025), cu estimări pe idee.

Câștigurile sunt în secunde pe 8×H100. Sunt adesea legate de alte schimbări din același record, deci sunt orientative.

**Pentru învățare (L), încă neîncercate în proiect:**

| Idee | Ce face | Record / câștig declarat | Merită pe bancul nostru? |
|---|---|---|---|
| Fereastră de atenție care crește | Fereastra glisantă se lărgește în trepte | rec. 13 (~22 s); LW ~4 s | Da, cu ferestre mai mari decât 512 |
| Loturi aliniate pe documente | Fiecare fereastră începe la începutul unui document | rec. 26; LW ~3 s | **Da, ieftin**: avem deja granițele documentelor |
| „Smear” | Adaugă puțin din codificarea cuvântului anterior (poartă învățată) | rec. 34; LW ~1,5 s | Da, ieftin |
| Poarta de atenție rară | Poartă sigmoid pe ieșirea fiecărui cap | rec. 28; LW ~0,5 s | Da, ieftin |
| Scoaterea primului strat MLP (și a primei atenții) | Primul MLP aduce cel mai puțin | rec. 30 (~0,8 s), rec. 35 (~1,2 s) | Da |
| Cap de ieșire și codificare separate („untie”) | Matrice diferite pentru intrare și ieșire | rec. 8 (~72 s) | Martorul nostru le are deja separate |
| Codificare pe perechi de cuvinte (hash) | Un tabel suplimentar pentru perechea curentă | rec. 62 (~5,6 s) | **Da**: pe octeți ar trebui să ajute mult |
| „Backout” | Scade din ieșire o parte dintr-un strat de mijloc | rec. 40; LW ~2 s | Opțional |
| Partial Key Offset / Paired Head Attention | Variații ale atenției | rec. 49, rec. 58 | Opțional, după cele de mai sus |
| Cautious Weight Decay | Scăderea greutăților doar unde are același semn cu pasul | rec. 43, 50 | Da, ieftin (merge și cu AdamW) |
| Mărimea lotului care crește în timp | Loturi mici la început, mari la final | rec. 21, 46 | Da |
| Rata minimă la final 0,1 în loc de 0 | Scăderea nu merge până la zero | rec. 19 | Martorul are deja 0,1 |

**Pentru viteză (V), de adăugat lângă V1–V4:**
- activări bf16 (rec. 10);
- capul de ieșire în FP8 (rec. 19): Ampere nu are FP8, deci nu se aplică pe TUF / workstation;
- FlashAttention 3 (rec. 29): doar Hopper, nu se aplică;
- un nucleu care unește plafonarea cu pierderea (rec. 60);
- pasul întreg înregistrat ca graf CUDA (rec. 92): e chiar V2, deci V2 are și sprijin public.

**Deja încercate în proiect, nereluate:** Muon și variantele lui (Polar Express, NorMuon). ReLU² a venit în rec. 5.

**Propunere de ordine pe banc**, după L1–L5:
1. loturile aliniate pe documente;
2. codificarea pe perechi;
3. smear;
4. poarta de atenție;
5. cautious weight decay;
6. fereastra care crește.

Toate sunt ieftine de scris.

## Predicții pentru combinații (#94), scrise ÎNAINTE de rulări (6 dec, 18:30)
Bancul e același (#90), 3000 de pași, 2 semințe pentru fiecare variantă. Martorul de la #91 are media 1,2439, iar zgomotul e ±0,011. Câștigurile luate singure, din #91: L1 WSD −0,053, L3 curriculum −0,064, L5d QK-norm −0,049, R4 smear −0,028. Adunate, ar da −0,194.
- **(a) martor**, rulat din nou ca să vedem dacă bancul s-a mișcat: ~1,244 ± 0,011.
- **(b) L1+L3+L5d**: câștigurile **nu** se adună întreg. L1 și L3 lucrează amândouă pe ritmul învățării. Mă aștept la ~−0,11 (≈1,13), adică ~60 % din suma lor (−0,166).
- **(c) L1+L3+L5d+R4**: R4 adaugă puțin peste (b), ~−0,01 (≈1,12). E la marginea zgomotului. Șansa ca R4 să nu mai ajute deloc în combinație: ~40 %.
- **(d) „scoate câte una” din (c)**, cât pierde fiecare dacă lipsește:
  - fără L3: cea mai mare pierdere, ~+0,04;
  - fără L1: ~+0,03;
  - fără L5d: ~+0,03;
  - fără R4: e chiar (b), ~+0,01.

## Rezultate pentru combinații (#94, 6–7 dec)
Toate cele 12 rulări s-au terminat (6 variante × 2 semințe), pe același banc și cu același cod ca la #91. Paza termică a pus pauze, dar nu a oprit nimic; cel mai cald punct a fost 83,2 °C. Coloana „față de «toate»” arată cât pierde varianta față de combinația cu toate patru ideile; un număr mai mare înseamnă mai rău. Zgomotul e ±0,011.

| Variantă | sămânța 1 | sămânța 2 | media | față de „toate” | predicție |
|---|---|---|---|---|---|
| (a) martor | 1,2534 | 1,2344 | 1,2439 | +0,125 | ~1,244 ✔ |
| (b) L1+L3+L5d (= fără R4) | 1,1229 | 1,1149 | 1,1189 | **+0,000** | ~1,13 / +0,01 |
| (c) toate patru | 1,1141 | 1,1233 | **1,1187** | — | ~1,12 ✔ |
| (d) fără L1 | 1,1706 | 1,1835 | 1,1770 | **+0,058** | +0,03 |
| (d) fără L3 | 1,1769 | 1,1542 | 1,1656 | **+0,047** | +0,04 ✔ |
| (d) fără L5d | 1,1280 | 1,1348 | 1,1314 | +0,013 | +0,03 |

Martorul s-a repetat aproape exact (1,2439 acum, 1,2439 la #91), deci bancul nu s-a mișcat.

### Ce înseamnă
- **Câștigurile se adună în mare parte, dar nu întreg.** L1+L3+L5d dă −0,125 față de martor, cam 75 % din suma câștigurilor luate singure (−0,166). E puțin mai bine decât am prezis (60 %).
- **R4 „smear”: NU în combinație.** Media cu R4 e identică cu cea fără el (1,1187 față de 1,1189). Pe sămânța 1 a ajutat cu 0,009, pe sămânța 2 a stricat cu 0,008. Câștigul de −0,028 pe care îl avea singur dispare lângă celelalte trei. **Recomandare: R4 nu intră în C-187.**
- **L3 (curriculum): rămâne important.** Fără el se pierde +0,047, pe ambele semințe (+0,063 și +0,031). Pe Kronos e în lucru (S168), și e bine așa.
- **L1 (WSD): cea mai mare pierdere aici (+0,058).** Bancul nostru pornește însă de la un program cosinus. Kronos avea deja WSD, iar S167 a arătat „la fel”. Rezultatul de aici e consecvent cu asta: câștigul venea din faza constantă, pe care Kronos o are deja.
- **L5d (QK-norm): câștig mic, dar real.** Fără el se pierde +0,013 (+0,014 și +0,012), abia peste zgomot și la fel pe ambele semințe. Singur aducea −0,049, deci în combinație păstrează doar ~¼ din câștig. Probabil se suprapune cu WSD și curriculum: toate trei fac antrenarea mai stabilă la rata mare de învățare.

### Ordinea recomandată pentru Kronos (C-187)
1. **L3** (deja în lucru, S168).
2. **L5d: opțional, ultimul.** Pe bancul nostru aduce ~1 % în combinație. Dacă o noapte de placă e scumpă, se poate sări fără pierdere mare. Dacă se rulează, pragul „ajută” de pe Kronos trebuie să fie strâns, fiindcă efectul așteptat e mic.
3. **R4: nu.** Pe bancul nostru nu aduce nimic peste celelalte.

Fișiere: datele în `simulari/rulari-94.jsonl` (cu curbele de învățare), rularea în `simulari/ruleaza-c.sh`.
