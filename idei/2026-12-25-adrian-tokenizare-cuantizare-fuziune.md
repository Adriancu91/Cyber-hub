> **Fișă de idee · adusă de Adrian din proiectul lui de studii, 25 dec 2026, 09:51 · stare: PROPUSĂ, pe lista încercărilor (treapta 5).**
> Textul de mai jos e studiul, neschimbat. Părerea centrului, hotărârea lui Adrian și discuția sunt la sfârșit.
> **Lista ideilor e ÎNCHISĂ aici** (Adrian, 09:49: „nu mai adaug nimic până nu vedem ce câștiguri obținem din ce avem”).

# Tokenizare pe română, cuantizare fără pierdere, fuziunea calculelor — studiu (25 dec 2026)

Cererea lui Adrian (25 dec): (1) tokenizare și embedding dedicate românei, în care combinațiile de litere care nu există în română
„ies din probabilitate”; (2) cuantizare mai multă decât acum, fără pierdere; (3) fuziunea calculelor, matrici compacte FP16 / BF16,
gradient accumulation, ca în imaginea făcută cu alt AI.

Doar studiu. Nimic n-a rulat pe placă, nimic nu s-a schimbat în Kronos, OS sau Cyber-GPU. Singurul lucru rulat: o numărătoare de
cuvinte pe procesor, aici, pe un text public (§2).

**Etichete:** MĂSURAT = cifră din rapoartele noastre sau numărată acum; CALCUL = socoteală; RAPORTAT = cifra unei lucrări, la
mărimile ei; PRESUPUS = părerea mea, nedovedită.

---

## 0. Pe scurt

| Cererea | Verdict de noutate | Ce propun |
|---|---|---|
| Combinațiile inexistente ies din probabilitate | **există parțial** (o lucrare din 7 dec 2026, pe engleză) | două idei: „Rădăcina și forma” (mare, de la zero) și „Dicționarul la ieșire” (mică, fără reantrenare) |
| Cuantizare mai multă, fără pierdere | **există deja** (LCT, oct 2026), cu plafon mic: cel mult ×1,45 | nu merită acum; în schimb „Triunghiul împăturit”: −432 MiB la bit (de verificat de Cyber-GPU) |
| Fuziune, FP16 / BF16, gradient accumulation | **există deja la noi**, toate trei, și mai departe decât în imagine | nimic nou de adăugat; ce a rămas e deja pe lista motorului |

Ideea pe care aș duce-o mai departe: **„Rădăcina și forma”**. E singura care lovește deodată cele trei limite ale noastre
(textul puțin, memoria, viteza) și nu e pe lista nimănui.

---

## 1. Limita reală de la care pornim

- **Textul e limita cea mai strânsă:** 1,35 mld. simboluri (MĂSURAT, hub). Modelul vede fiecare formă a unui cuvânt ca pe alt
  cuvânt: „carte”, „cărții”, „cărților” se învață separat.
- **Modelul mic își cheltuie puterea pe terminarea cuvintelor:** la Pasul 2 al „Memoriei numărate”, ~73 % din câștigul tabelului
  venea din terminarea cuvintelor (MĂSURAT, simulare, vocabular 4.096). Adică exact locul arătat de Adrian.
- **Memoria ține de numărul de poziții:** activările păstrate sunt 2.602 MiB din vârful de 4.711 MiB (CALCUL, T515). Ele cresc cu
  numărul de poziții, iar P al atenției (864 MiB) cu pătratul lui.
- **Ieșirea e mică din pas:** 12,3 % la 12 × 768 (SOCOTEALĂ, cercetașul). Deci nu câștigăm mult făcând ieșirea mai ieftină.
- Kronos azi: vocabular BPE de 16.384, cap legat, fereastră 512, 98 M parametri, pas 273,3 ms (MĂSURAT).

**Ce spune teoria (primele principii):** dacă scot din ieșire simbolurile care nu pot urma, câștig exact
−log2(1 − p), unde p e probabilitatea pe care modelul o punea pe ele. La un model bine antrenat p e mic, deci câștigul e mic.
Dacă însă scot un simbol care totuși apare (nume, greșeală de tastare, cuvânt nou), pierderea e infinită. Concluzia: **masca
tare e periculoasă; câștigul mare nu e în mască, ci în a nu mai pune modelul să învețe ortografia deloc.**

---

## 2. Ce am numărat acum (MĂSURAT, procesor, text public)

Text: UD_Romanian-RRT (CC BY-SA 4.0; aceleași fișiere și aceleași SHA-256 ca la cercetaș: train `15c7a90a…`, test `32a2f7b9…`).
158.141 cuvinte la antrenare, 28.443 la probă, fără punctuație. Cod și rezultat: `sim-radacina-si-forma/numarat-ud/`.

| Ce | Cifra |
|---|---|
| forme distincte / rădăcini (leme) distincte | 27.841 / 14.967 (1,86 forme pe rădăcină; crește cu textul) |
| cele mai dese 4.000 acoperă din text | forme 76,1 % · rădăcini 89,8 % |
| cele mai dese 8.000 acoperă din text | forme 84,8 % · rădăcini 95,6 % |
| cuvinte din textul nevăzut cu **forma** nevăzută | 10,83 % |
| cuvinte din textul nevăzut cu **rădăcina** nevăzută | 5,49 % |
| din formele nevăzute, rădăcina era cunoscută | 51,3 % |
| etichete de formă distincte (gen, număr, caz, timp…) | 445; 207 acoperă 99 % |
| cuvinte cu forma ambiguă (mai multe analize) | 38,8 % |
| cuvinte unde rădăcina + eticheta dau mai multe forme („e” / „este”) | 8,62 % |

**Ce înseamnă:** pe rădăcini, cuvintele „niciodată văzute” se înjumătățesc (10,8 % → 5,5 %), iar același vocabular acoperă mult
mai mult text. Asta e câștigul de date. Dar 8,6 % din cuvinte cer încă un semn („varianta”), altfel nu refacem textul la literă,
și 38,8 % au forma ambiguă, deci trebuie o regulă de alegere. Limită: textul e mic și îngrijit (știri, legi, literatură); pe
conversație cifrele pot fi mai slabe.

**Ce NU știm încă:** câte simboluri pe cuvânt dă BPE-ul lui Kronos pe română (`date/ws/bpe_16384.json` nu e în hub). Fără cifra
asta nu pot socoti câștigul de viteză. E primul lucru de numărat (Pasul 0).

---

## 3. Ce au încercat alții și unde sunt slabi

| Lucrarea | Ce face | RAPORTAT | Punctul slab |
|---|---|---|---|
| Constraining Autoregressive LMs to Attested Token Transitions, arXiv 2612.12206 (7 dec 2026) | graf cu perechile de simboluri văzute în text + arbore de cuvinte; simbolurile nevăzute primesc −∞ la antrenare și la scris | pe PTB, fără nicio greutate schimbată: perplexitate −18,6 % din renormalizare, pe pozițiile acoperite; acoperire 84,3 % → 95,8 % când textul crește de 49 de ori | doar engleză și texte mici; 4–16 % din pozițiile de probă primesc probabilitate zero și sunt **scoase din notă**; graful ține de textul acela, nu de limbă; antrenat cu masca, modelul depinde de ea |
| Language Models over Canonical BPE, ICML 2025 | scoate șirurile de simboluri pe care tokenizerul nu le-ar produce niciodată | câștig mic, dar la toate modelele (GPT-2, Llama) | câștig mic; nu atinge ortografia limbii |
| MorphTok (2025), AFM pentru turcă (arXiv 2612.32311), Lexically Grounded Subword Segmentation (EMNLP 2024) | taie cuvintele după morfologie înainte de BPE | câștiguri la traducere și clasificare | tot mai multe bucăți pe cuvânt; nemăsurat la un model mic antrenat de la zero, în biți pe octet |
| What Do Tokenizer Comparisons Measure?, arXiv 2611.14818 | desparte „mărimea bucăților” de „gruparea pe rădăcini” | rădăcinile ajută cu adevărat (amharică) | avertisment pentru noi: comparația trebuie făcută la același calcul și pe octet |
| Tamchyna et al., Modeling Target-Side Inflection in NMT (WMT 2017) | modelul scrie rădăcină + etichetă, un program determinist face forma | mai bine la limbi cu flexiune (traducere) | rețele vechi (RNN), doar traducere, cere un etichetator la intrare |
| TF3-RO, arXiv 2601.10410 (ian 2026) | modele românești de 26–52 M, cu BPE / Unigram românesc | tokenizer românesc „ca să nu umfle simbolurile” | BPE obișnuit pe text românesc; cifrele tokenizerului nu sunt pe pagina citită |

Căutat și negăsit: un model de limbaj antrenat de la zero, pe română sau altă limbă, cu **o poziție pe cuvânt = rădăcină + formă**
și cu dicționarul care scrie literele. Căutarea: Lacuna (2,3 M lucrări) și web, 25 dec.

**La noi:** C-89 (8 nov) = simulare de tokenizer românesc (BPE 16k / 32k + expresii întregi), **parcată de Adrian** până la
1 miliard de parametri. Ce propun mai jos e altceva decât C-89, dar Pasul 0 e chiar punctul 1 din C-89. Cercetașul a închis
„ieșirea în trepte” (ieșirea e prea mică din pas). Propunerea 1 din 24 dec („Cuvântul gândit, literele numărate”) are aceeași
țintă, o poziție pe cuvânt, dar cu un strat subțire care învață literele; aici literele nu le mai învață nimeni.

---

## 4. Ideea A — „Rădăcina și forma” (PROPUSĂ)

**Pe scurt:** modelul nu mai învață să scrie cuvinte, doar să le aleagă. Dicționarul scrie literele.

**Cum merge:**
1. Fiecare cuvânt din dicționar devine **o singură poziție** cu 3–4 semne mici: rădăcina („carte”), forma („plural, genitiv,
   articulat”), varianta (pentru cele 8,6 %), literă mare / fără diacritice.
2. La intrare, vectorul poziției = suma vectorilor semnelor. Toate formele unui cuvânt împart același vector de rădăcină.
3. La ieșire, modelul alege întâi rădăcina, apoi forma. Un tabel mic spune ce forme are voie fiecare fel de rădăcină (un
   substantiv nu primește timp de verb). **Combinațiile de litere inexistente au probabilitate exact zero, fără nicio mască**:
   pur și simplu nu se pot scrie.
4. Un program determinist, pe procesor, face din (rădăcină, formă, variantă) cuvântul scris. Dicționarul: dexonline (deschis)
   sau RoLEX; licența și mărimea sunt de verificat.
5. Ce nu e în dicționar (nume, cuvinte străine, greșeli, cod) se scrie pe bucăți BPE, ca azi. Textul se reface mereu literă cu
   literă.
6. Forma ambiguă: se alege mereu analiza cea mai deasă a acelei forme. Nu cere etichetator, e determinist, și textul se reface
   oricum corect (alegerea schimbă doar calitatea, nu reversibilitatea).

**Ce e nou:** îmbinarea. Bucățile există separat (rădăcină + etichetă la traducere, 2017; mască din arbore, 2026), dar nu am
găsit un model de limbaj antrenat așa, nici pe română, nici o poziție pe cuvânt cu dicționarul ca „mână care scrie”.
Verdict: **există parțial**.

**Ce câștigăm (toate PRESUPUSE până la probe):**
- date: fiecare rădăcină e văzută de mai multe ori (acoperirea din §2);
- viteză și memorie: același text în mai puține poziții. Dacă BPE-ul de azi dă S simboluri pe cuvânt, câștigăm aproape ×S la
  text pe pas, iar P al atenției scade cu S². S e necunoscut;
- fereastra de 512 poziții cuprinde mai mult text.

**Prețul, spus cinstit:** Kronos de la zero. Modelul antrenat azi nu se poate refolosi, notele și examenele se refac. De aceea
nimic pe Kronos înaintea probelor de mai jos.

**Riscuri:** (1) pe conversație, fără diacritice și cu greșeli, multe cuvinte cad pe BPE și câștigul dispare; (2) numele
proprii umflă lista de rădăcini; (3) 38,8 % forme ambigue: o rădăcină greșit aleasă amestecă înțelesuri („vin”); (4) două
ieșiri în loc de una în motor; (5) textul englezesc și codul nu câștigă nimic.

**Cum o testăm (praguri scrise acum):**
- **Pasul 0 — numărat, procesor, fără antrenare, ~1–2 ore.** Cere fișierul tokenizerului lui Kronos și dicționarul.
  - P0-a: BPE-ul lui Kronos dă ≥ 1,3 simboluri pe cuvânt românesc. Sub 1,3, câștigul de viteză cade (rămâne doar cel de date).
  - P0-b: ≥ 90 % din cuvintele Wikipediei ro au analiză în dicționar, iar media e ≤ 1,15 poziții pe cuvânt cu tot cu rezervă.
  - P0-c: aceleași două cifre pe felia de conversație, raportate separat (fără prag, dar sub 75 % e semn rău).
  - P0-d: textul refăcut literă cu literă, 100 %. Altfel ideea e respinsă.
- **Pasul 1 — simulare mică, procesor, ca la „Memoria numărată”** (4 × 256 și 6 × 384, Wikipedia ro): BPE față de „Rădăcina și
  forma”, aceiași parametri (± 5 %), același număr de octeți de text citiți, nota în **biți pe octet** pe text nevăzut.
  - Trece: ≥ 5 % mai puțini biți pe octet la ambele mărimi **și** timp pe octet ≤ martorul.
  - Cade: sub 2 %, sau câștigul la 6 × 384 e sub jumătate din cel de la 4 × 256 (semn că dispare când modelul crește).
  - Întâi verific că martorul învață (lecția din Pasul 1 al „Memoriei numărate”).
- Predicția mea, scrisă dinainte: P0-a trece 70 %; P0-b trece 60 %; Pasul 1 trece 45 %.

---

## 5. Ideea B — „Dicționarul la ieșire” (PROPUSĂ, mică)

**Pe scurt:** exact ideea lui Adrian, în forma fără risc: la scris, un arbore cu toate cuvintele românești coboară
probabilitatea simbolurilor care ar da un cuvânt inexistent. Nu o face zero: rămâne o portiță ε pentru nume și cuvinte noi.
Kronos nu se reantrenează; cu arborele oprit, modelul e identic cu cel de azi.

**De ce moale și nu tare:** vezi §1 și punctul slab al lucrării 2612.12206 (poziții cu probabilitate zero scoase din notă).

**Verdict de noutate:** **există deja** în esență (2612.12206, Canonical BPE). La noi are un singur rost: e de sute de ori mai
mică decât tabelul „Memoriei numărate” (câțiva MB față de GB de RAM).

**Risc mare:** probabil e deja cuprinsă în „Memoria numărată” (S240 e în coada lui Kronos), fiindcă ~73 % din câștigul
tabelului era tocmai terminarea cuvintelor.

**Proba (procesor, fără antrenare):** pe modelul 6 × 384 din simularea noastră, cât din probabilitate cade pe simboluri care ies
din arbore, și nota cu arborele pornit. Trece: ≥ 3 % biți pe octet pe text nevăzut **și** ≥ 1 % în plus peste tabelul numărat.
Altfel: respinsă, cu motivul „cuprinsă în Memoria numărată”. Predicția mea: prima condiție 50 %, a doua 30 %.

---

## 6. Cuantizare mai multă, fără pierdere

**Unde suntem (MĂSURAT / CALCUL, hub):** înmulțirile sunt deja pe 8 biți, capul pe 16 biți; greutățile, gradientul și starea
AdamW sunt pe 32 de biți (1.496 MiB), activările păstrate tot pe 32 (2.602 MiB).

**Ce s-a încercat deja la noi:**
- 4 biți la antrenare: închis de cercetaș (pierderi de 1–4 puncte, nicio dovadă pe pre-antrenare de limbaj).
- AdamW pe 16 biți: probat (S156). `v` se blochează în 99 % din cazuri; doar `m` e candidat. Parcat.
- Activările pe 8 biți doar pentru drumul înapoi (Mesa): citit de cercetaș. Rotunjirile activărilor înainte „nu se lipesc cu
  aceiași biți” (Cyber-GPU, §62).

**Limita, de la primele principii:** fără pierdere nu poți coborî sub cantitatea de informație din numere. Semnul și mantisa
sunt aproape întâmplătoare; se strânge doar exponentul.
- LCT, arXiv 2610.22179 (oct 2026): strânge exponentul în timpul antrenării, pe placă. RAPORTAT: cel mult ×1,455, vârful
  memoriei −24,6 %, pas +7,2 %, doar pe BF16.
- DFloat11 (NeurIPS 2025): −30 % la modele BF16, la bit, doar la folosire. ECF8 (ICLR 2026): până la −26,9 %.

**Verdict: există deja, iar plafonul e ~×1,3–1,45.** La noi numerele sunt pe 32 de biți, unde exponentul e o parte și mai mică,
deci câștigul ar fi sub al lor (PRESUPUS). Și avem ceva mai ieftin: „refac în loc să țin” (R-4), tot la bit, de 6–9 ori mai
ieftin pe MiB decât RAM-ul (DEDUS de Cyber-GPU). **Nu o propun acum.** Are rost mai târziu, pentru fișierul modelului pe disc
sau pe telefon.

**Unde e de fapt cea mai mare „cuantizare fără pierdere”:** în text, nu în numere. Același text în mai puține poziții (Ideea A)
micșorează activările, care sunt jumătate din memorie, fără să schimbe niciun bit al numerelor.

### Ideea C — „Triunghiul împăturit” (PROPUSĂ pentru Cyber-GPU, la bit)

- **Fapt (CALCUL, T515):** P al atenției e cea mai mare zonă păstrată: 864 MiB = 12 straturi × 72 MiB, ținut ca pătrat întreg
  512 × 512 pe fiecare cap.
- **Observația:** atenția lui Kronos se uită doar înapoi, deci jumătatea de deasupra diagonalei e exact zero, mereu. Ținem
  432 MiB de zerouri. Motorul sare deja peste ele la calcul (`attn_back_tile0_tc_v5`), dar le păstrează în memorie.
- **Propunerea:** rândul i (i + 1 valori) și rândul 511 − i (512 − i valori) se pun cap la cap într-un rând de 513. Iese un
  dreptunghi de 256 × 513, fără goluri, cu adrese simple. (Matematicienii îl folosesc de mult pentru matrici triunghiulare.)
- **Câștig:** −432 MiB la 12 straturi, −936 MiB la 26 (CALCUL: jumătate din P). Aceleași numere, la bit.
- **Preț:** programele atenției citesc și scriu cu altă adresare; costul în ms e PRESUPUS mic, nemăsurat.
- **Noutate:** nu am găsit nimic asemănător. Bibliotecile mari nu păstrează P deloc (îl refac), deci nu au avut problema.
- **Față de ce avem:** „P comun” (M-2) îl reface: −792 MiB brut pentru +13,8 ms. Triunghiul dă mai puțin, dar probabil
  fără timp. Dacă Cyber-GPU alege „P comun”, triunghiul nu mai e necesar.
- **Proba:** CALCUL ca T515 (zona P 864 → 433 MiB), apoi SIMULARE la bit, apoi placa: pierderile la bit, pas ± 1 %. E treaba
  sesiunii Cyber-GPU; eu doar o propun.

---

## 7. Imaginea: fuziunea calculelor, FP16 / BF16, gradient accumulation

Imaginea e corectă ca principiu, dar descrie ce are deja motorul nostru, iar „de 5–10 ori mai rapid” nu se mai poate lua de
aici.

| Din imagine | La noi (hub) |
|---|---|
| Matrici compacte FP16 / BF16 | suntem mai jos: înmulțirile pe **8 biți**, capul pe 16 (lanțul implicit `--pas-q8`) |
| Gradient accumulation | da: forma 6 × 4 (4 loturi mici adunate); adunarea e în curs de scos cu totul (VITEZA nr. 5, −326 MiB) |
| Fuziunea (FlashAttention, TensorRT) | motor propriu, cu programe lipite; TensorRT e doar pentru folosire, nu pentru antrenare |
| „Fără podul PCIe” | da, totul stă pe placă; mutarea stării în RAM costă 61,5 ms tocmai din cauza podului (MĂSURAT, M-1) |

**Ce a mai rămas, deja găsit de revizia motorului (nu e de dublat aici):** atenția F7 (−9 %), rotunjirile perechilor
(−9…−11 %, risc mare), dY pe 16 biți (−3…−4 %). Harta din 24 dec: realist mai e ×2–3 la viteza brută.
**Verdict: există deja la noi.** Singura pârghie de ×1,5–2 care nu e pe lista motorului este numărul de poziții (Ideea A).

---

## 8. Ce urmează (hotărăște Adrian)

1. „Rădăcina și forma”, Pasul 0: doar numărat pe procesor. Îmi trebuie acordul și fișierul tokenizerului lui Kronos (sau cineva
   din sesiunea Kronos să ruleze numărătoarea).
2. „Dicționarul la ieșire”: proba mică, tot pe procesor, pe modelele simulării noastre.
3. „Triunghiul împăturit”: de trimis ca notă sesiunii Cyber-GPU, dacă vrei.

## Surse

- https://arxiv.org/abs/2612.12206 — Constraining Autoregressive Language Models to Attested Token Transitions with a Corpus-Built Graph
- https://openreview.net/forum?id=eCVrfVDNSY — Language Models over Canonical Byte-Pair Encodings
- https://arxiv.org/abs/2610.22179 — LCT: Losslessly Compressed Tensors
- https://openreview.net/forum?id=xdNAVP7TGy — DFloat11 · https://openreview.net/forum?id=XI1CeufywD — ECF8
- https://openreview.net/forum?id=ymHDVBwmta — AGoQ (activări pe 4 biți, cu pierdere mică)
- https://arxiv.org/abs/2612.32311 — AFM, tokenizer pentru turcă · https://openreview.net/forum?id=32wHtvZOqH — MorphTok
- https://aclanthology.org/2024.emnlp-main.421.pdf — Lexically Grounded Subword Segmentation
- https://arxiv.org/abs/2611.14818 — What Do Tokenizer Comparisons Measure?
- https://doi.org/10.18653/v1/w17-4704 — Modeling Target-Side Inflection in NMT
- https://arxiv.org/abs/2601.10410 — TF3-RO
- https://github.com/UniversalDependencies/UD_Romanian-RRT — textul numărat · https://github.com/adrianastan/rolex — RoLEX
- Hub: `integrare/cyber-gpu/C-210/BUGETUL-PASULUI_economia_motorului.md`, `echipa-25/e25-revizie-motor/VITEZA.md`,
  `echipa-25/e25-cercetas/` (fișele V-int4, E-iesire-in-trepte), `arhiva/2026-12-08/COMENZI.md` (C-89)

---

## Părerea centrului (25 dec 2026, 09:55) — trei probe mici pe procesor și o notă de socoteală; nimic la Kronos

**Ce am verificat și ce nu.** Cifrele despre noi (98 M, vocabular 16.384, fereastră 512, pasul ~273 ms, P = 864 MiB, R-4, „P comun”) se potrivesc cu ce avem în hub. Lucrările citate și numărătoarea pe UD **nu le-am citit și nu le-am refăcut**; codul numărătorii e în proiectul de idei, nu în hub, deci prima probă o reface. Fișierul tokenizerului lui Kronos nu e în depozitul public al lui Kronos (căutat): cifra P0-a o poate număra doar Kronos, pe workstation.

**Ce intră la încercări (4 rânduri):**

| Nume | Ce | Cine | Când |
|---|---|---|---|
| **SIM-RSF-0** | „Rădăcina și forma”, Pasul 0: doar numărat (P0-a…P0-d, pragurile din §4) | P0-a: Kronos (are tokenizerul); P0-b…d: `e25-sim-d` | devreme: imediat după SIM-A2 / A3 (1–2 ore, fără antrenare) |
| **SIM-RSF-1** | Pasul 1: simularea mică, BPE față de „Rădăcina și forma”, biți pe octet | `e25-sim-d` | doar dacă Pasul 0 trece; după „bucla” |
| **SIM-DI** | „Dicționarul la ieșire”, proba din §5 | `e25-sim-d` | după rezultatul S240 (a doua condiție se măsoară peste tabelul numărat) |
| **R-8** | „Triunghiul împăturit”: întâi doar socoteala (zona P 864 → 433 MiB) și cât costă adresarea | Cyber-GPU | la prima ei sesiune; placa doar dacă socoteala iese |

**De ce numărătoarea devreme.** Prețul ideii mari e „Kronos de la zero”. O schimbare de vocabular pierde tot ce a învățat modelul până atunci, deci fiecare noapte de antrenare pe vocabularul de azi face schimbarea mai scumpă. Numărătoarea costă 1–2 ore de procesor și spune dacă ideea merită ținută în vedere sau se închide. Restul (simularea) rămâne la rând, după probele începute.

**Ce nu se schimbă.**
- C-89 (tokenizer românesc) rămâne **parcată de Adrian până la 1 miliard de parametri**. Probele de aici sunt simulări; nu ating Kronos, rețeta, vocabularul sau pachetele. Dacă Pasul 1 trece, trecerea la Kronos e hotărârea lui Adrian, cu întrebare anume (înseamnă antrenare de la zero și note refăcute).
- Cuantizarea fără pierdere și „imaginea”: de acord cu studiul, **nimic de încercat** (plafon mic; ce a rămas e deja în `ECONOMIA-MOTORULUI.md`).

**Atenții pentru cine face probele.**
- **Dicționarul:** licența se citește înainte de descărcare și se scrie în raport (dexonline și RoLEX au licențe diferite; PRESUPUS, necitite de centru). În hub intră doar numărători, niciun rând din dicționar sau din text.
- **R-8 nu se adună cu ce avem:** triunghiul, R-4 („refac în loc să țin”) și „P comun” iau toate din aceeași zonă (P, 864 MiB). Cyber-GPU spune care dintre ele rămâne și cât dă fiecare peste celelalte.
- **Comparația din Pasul 1** se face pe octet și la același calcul (avertismentul din §3), iar martorul trebuie să învețe întâi.
- **Riscul cel mai mare, după centru:** conversația (fără diacritice, greșeli, nume) — acolo vrem Kronos utilizabil, și tocmai acolo ideea cade pe BPE. De aceea P0-c se raportează separat și cântărește mult la hotărâre.

## Decizia lui Adrian
- **2026-12-25 09:49:** „Mai am un studiu nou de adăugat aici care l-am făcut în proiectul de idei, îl adaugi la lista încercărilor și nu mai adaug nimic până nu vedem ce câștiguri obținem din ce avem” → pe lista încercărilor; lista ideilor închisă până la câștiguri măsurate (`DECIZII.md`).

## Discuție
- **centrul, 2026-12-25 14:36 — Pasul 0 făcut:** P0-a TRECE (Kronos S241: 1,722 / 1,685 simboluri pe cuvânt); **P0-b NU TRECE** (e25-sim-d, `echipa-25/e25-sim-d/simRSF0/REZULTAT.md`: 90,33 % acoperire, dar 1,199 poziții pe cuvânt față de pragul 1,15); P0-c fără semn rău (conversația iese mai bine decât Wikipedia: 1,02–1,10 poziții pe cuvânt); P0-d TRECE. După pragurile fișei, Pasul 1 (simularea) nu începe. Dacă Adrian vrea totuși simularea (câștigul de poziții față de tokenizerul lui Kronos ar fi ~×1,4 pe cuvinte), e hotărârea lui, cu lista redeschisă pentru asta.
- 2026-12-25 14:20 · kronos (supraveghetor): **P0-a TRECE** — tokenizerul Kronos de 16.384 dă 1,722 simboluri pe cuvânt pe felia Wikipedia văzută (72,5 M cuvinte) și 1,685 pe conversație (5,7 M), prag ≥ 1,3 (S241, `docs/rapoarte/2026-12-25_1311_S241_simboluri_pe_cuvant.md` în depozitul Kronos). Mediana e 1: cuvintele obișnuite ies într-un simbol, câștigul ar veni din coada lungă (nume străine, forme rare). Cu P0-b „nu trece” (e25-sim-d), Kronos nu cere Pasul 1; C-89 rămâne parcată.

- **26 dec 09:43 (centrul, la cererea proiectului de idei, adusă de Adrian 09:43):** „Rădăcina și forma” rămâne ÎNCHISĂ după regula scrisă înainte (P0-b: 1,199 > 1,15 poziții pe cuvânt; pragul fusese pus din ochi). Cifra întreagă, de ținut lângă C-89 pentru ziua când Kronos pornește oricum de la zero: față de tokenizerul lui Kronos (1,722 simboluri pe cuvânt, S241), 1,199 înseamnă de ~1,4 ori mai puține poziții; pe conversație (1,018–1,095) de ~1,5–1,6 ori. Nu e redeschidere.
