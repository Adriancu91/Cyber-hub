# Predicții (scrise ÎNAINTE de orice rulare)

## P-V1 · Calculatorul de „valuri” pentru înmulțirile pasului (tema V, fișa `V-stream-k`) — 2026-12-23 17:40
**Ce rulez:** `probe/valuri.py`, un MODEL pe procesor (socoteală, nu măsurare): câte blocuri de 128 × 128 (și 64 × 64) are fiecare
înmulțire din pasul unui strat 768 (înainte, dX, dW), cum se așază în „valuri” pe 48 de unități ale plăcii, cât din ultimul val
stă gol, și cât s-ar câștiga dacă munca s-ar împărți egal (ideea Stream-K), cu un cost de lipire a sumelor parțiale.
Formele: micro-lotul 6 × 512 = 3 072 simboluri și 3 × 512 = 1 536; 1 sau 2 blocuri pe unitate în același timp.
**Ce cred că iese:**
- la 128 × 128, 1 bloc pe unitate, 3 072 simboluri: folosirea medie (ponderată cu calculul) a plăcii pe înmulțiri 85–92 %;
  câștigul ideal din împărțirea egală 5–10 % din timpul înmulțirilor;
- la 1 536 simboluri: folosirea 78–88 %, câștigul 8–15 %;
- cele mai pierdute: dW la matricele 768 × 768 (36 de blocuri pe 48 de unități → cel mult 75 %);
- capul de 16 384 aproape fără pierdere (> 95 %).
**Ce NU spune:** viteza reală pe placă (cache, memorie, ocupare, costul lipirii sunt doar presupuse).

### Ce a ieșit (2026-12-23 17:50, `probe/valuri-rezultat.txt`; MODEL, nu măsurare)
- 3 072 simboluri, 128 × 128, 1 bloc pe unitate: folosirea **96,9 %**, câștigul ideal **2,9 %** → predicția (85–92 %, 5–10 %) **greșită**: pierderea e mai mică decât credeam.
- 1 536 simboluri (forma 3 × 8, cea a modelului mărit), 128 × 128, 1 bloc: **86,2 %**, câștig **11,9 %** → în predicție.
- Cu **2 blocuri de 128 × 128 pe unitate** (ocuparea spre care merge motorul): **77 %**, câștig **19–20 %** la ambele forme → peste predicție.
- Cele mai pierdute: dW la `proj` (36 de blocuri) și `qkv` (108), cum am prezis; capul: fără pierdere, cum am prezis.
- Blocuri de 64 × 64: aproape fără pierdere în model, dar modelul nu socotește că blocurile mici sunt mai lente pe iterație.

## P-M1 · Calculatorul de memorie pentru ideile temei M — 2026-12-23 18:22 (scrisă ÎNAINTE de rulare)
**Ce rulez:** `probe/memoria.py`, un MODEL pe procesor (socoteală, nu măsurare). Pornește de la marjele CALCULATE de Cyber-GPU
(`integrare/cyber-gpu/C-205/nota-Kronos_C-205_marimea_pe_placa.md`, tabelele 2; E 768), întinse liniar pe straturi, și scade
ce ar elibera fiecare idee, după mărimile buferelor din `Plan::build_cap` (depozitul cyber-gpu, `train_step.rs`):
(a) P comun refăcut la întoarcere (ideea „selectivă”); (b) stratul întreg refăcut (`with_recompute`); (c) un singur v pe bloc
(Adam-mini); (d) activările păstrate pe 8 biți doar pentru întoarcere (Mesa); și combinațiile. Pragul de „încape” = cel din M-1c:
≥ 300 MiB peste rezervă. Formele: 3 × 8 cu zonele pe rând (baza drumului de mărire) și 6 × 4 cu zonele de azi.
**Ce cred că iese (3 × 8, zonele pe rând; azi încap cel mult 24 de straturi):**
- verificarea: modelul meu dă V-ul din M-1 la 26 de straturi la ±30 MiB de +523 (cifra Cyber-GPU);
- (a) P comun: cel mai mare model 27–29 de straturi (~200 M) → 26 × 768 încape **fără** nimic în RAM;
- (b) stratul întreg refăcut: 36–44 de straturi (~270–320 M);
- (c) Adam-mini singur: 25–27 de straturi (cât V în RAM);
- (b) + (c): 42–52 de straturi; (d) singur: între (a) și (b), 30–34.
**La 6 × 4 cu zonele de azi** (azi doar 12): (a) 14–16 straturi; (b) 18–22.
**Ce NU spune:** viteza (doar socotită din surse și din notele Cyber-GPU), nici nota modelului; zonele de după arenă rămân cum le
dă C-205 (nu scad cu ideile), deci cifrele sunt mai degrabă prudente.

### Ce a ieșit (2026-12-23 18:24, `probe/memoria-rezultat.txt`; MODEL, nu măsurare)
- Verificarea: V în RAM la 26 de straturi, 3 × 8 → **+573 MiB** față de +523 la Cyber-GPU: diferența 50 MiB > ±30 prezis → **pică
  puțin**. Probabil Cyber-GPU ține pe placă și o zonă de trecere pentru v (≈ 2 straturi × 27 MiB); nu am urmărit-o în cod. Toate
  cifrele de mai jos pot fi deci cu ~50 MiB prea optimiste.
- 3 × 8, zonele pe rând (azi 24 de straturi): (a) P comun **27** (prezis 27–29 ✓), (a') P + att 28; (b) stratul întreg **39**
  (36–44 ✓); (c) Adam-mini **27** (25–27 ✓); (d) Mesa **33** (30–34 ✓); (b) + (c) **48** (42–52 ✓), ~353 M greutăți.
- 26 × 768 (197 M, ținta M-1): încape cu (a) +720 MiB, (c) +573, (b) +2 408 — **fără nimic mutat în RAM** la (a) și (b).
- 6 × 4, zonele de azi (azi 12): (a) **15** (14–16 ✓); (b) **23** (prezis 18–22 ✗, puțin peste); (b) + (c) 26.

## P-C1 · Bugetele la timp egal pentru probele temei „Creșterea din mers” — 2026-12-23 19:17 (scrisă ÎNAINTE de rulare)
**Ce rulez:** `probe/crestere.py`, o SOCOTEALĂ pe procesor (nu antrenare). Din vitezele măsurate de e25-sim-a
(`echipa-25/e25-sim-a/rezultate/viteza.json`: 4 straturi ~0,243 s/pas, 6 straturi ~0,339 s/pas) presupun costul pe pas liniar
în numărul de straturi și scot: câți pași are fiecare braț al probelor propuse (mărire 4 → 8 × 256) la același timp T = 3.000 de
pași ai modelului 4 × 256; cât din T costă modelul mic dacă mărirea se face la 10 % față de 50 % din T; și, pentru Kronos, ce
mărimi intră azi pe placă după `probe/memoria-rezultat.txt` (12 → 24 cu g = 2; 12 → 48 cu g = 4).
**Ce cred că iese:** un pas de 8 straturi costă ~1,7–1,9 pași de 4; brațul mare de la zero are ~1.600–1.750 de pași; brațul
mărit la 10 % are cu ~5–10 % mai puțini pași mari decât cel de la zero; 12 → 24 încape azi fără nicio idee din tema M (la limită),
12 → 48 doar cu (b) + (c).

### Ce a ieșit (2026-12-23 19:18, `probe/crestere-rezultat.txt`; SOCOTEALĂ, nu măsurare)
- Un pas de 8 straturi = **1,79** pași de 4 (prezis 1,7–1,9 ✓); L8 are **1.675** de pași (prezis 1.600–1.750 ✓).
- Mărit la 10 % din T: 1.507 pași mari, **10,0 %** mai puțini decât L8 (prezis 5–10 %, la margine). De notat cinstit: cifra e
  chiar fracția aleasă (costul modelului mic = f × T), deci n-a fost o predicție adevărată.
- Kronos: 12 → 24 (g = 2) încape **azi, fără nicio idee din tema M** (la limită: 24 e maximul modelului); 12 → 48 (g = 4) doar cu
  (b) + (c) ✓.

## P-E1 · Cât din pasul lui Kronos se poate evita, pe hârtie — 2026-12-23 20:16 (scrisă ÎNAINTE de rulare)
**Ce rulez:** `probe/evitate.py`, o SOCOTEALĂ pe procesor (nu antrenare, nu placă). Număr înmulțirile (FLOP) dintr-un pas, pe
simbol, pentru 12 × 768 și 24 × 768, fereastra 512 (din „lot 9 × 512”), vocabular 16.384, cap legat: straturile, atenția,
ieșirea. Apoi cât ar tăia, teoretic, fiecare idee din fișele E: (1) ieșirea în trepte (cap de 2.048 + coadă cu d/4), (2) straturi
sărite progresiv (θ̄ = 0,5, mai rar jos), (3) simboluri sărite în straturile din mijloc (o treime din simbol-straturi).
**Ce cred că iese:** ieșirea e ~10–13 % din pas la 12 × 768 și ~6–8 % la 24 × 768; ieșirea în trepte taie cel mult ~7–9 % din
pas la 12 × 768 (și mai puțin la 24); straturile sărite taie ~20–24 % din pas; simbolurile sărite ~25–30 %. Pe placă câștigul
real ar fi mai mic (la lucrări, ceasul a dat 14–26 % din 33 % teoretic).

### Ce a ieșit (2026-12-23 20:17, `probe/evitate-rezultat.txt`; SOCOTEALĂ, nu măsurare)
- Ieșirea = **12,3 %** din pas la 12 × 768 (prezis 10–13 % ✓), **6,6 %** la 24 × 768 (prezis 6–8 % ✓).
- Ieșirea în trepte: pasul **−10,5 %** la 12 × 768 (prezis cel mult 7–9 % ✗, puțin peste), −8,2 % la 16, −5,7 % la 24.
  Acoperirea capului (70–90 %) aproape nu contează: costul rămas e chiar capul de 2.048.
- Straturi sărite: pasul **−23,5 %** (prezis 20–24 % ✓); simboluri sărite: **−24,5 %** la 12 straturi (prezis 25–30 % ✗,
  puțin sub), −28,7 % la 24.

## P-A1 · Cât „știe” un tabel de șiruri fără limită pe text românesc nevăzut + cât încape în RAM — 2026-12-23 21:17 (scrisă ÎNAINTE de rulare)
**Ce rulez:** `probe/memorie_ext.py`, pe procesorul din cloud (nu placa, nu mașina lui Adrian). (1) MĂSURARE mică: din textul
public UD_Romanian-RRT (CC BY-SA 4.0; `train` ca referință, `test` ca text nevăzut; cuvinte, nu simbolurile lui Kronos) fac un
tablou de sufixe scris de noi și, pentru fiecare cuvânt din `test`, caut cel mai lung șir de dinainte găsit în referință
(„n efectiv”). Notez: cât de des tabelul dă cuvântului adevărat peste 50 % („acord”), cât de des răspunsul e unic („rar”), media
lui n, la 25 %, 50 % și 100 % din referință (tendința pe mărime). (2) SOCOTEALĂ: câte simboluri încap în 100 GB de RAM ca tablou de
sufixe (7 octeți pe simbol, cifra lucrării) și ca magazie de vecini (cheie 768 pe 16 biți / pe 64 de octeți + simbolul).
**Ce cred că iese:** acordul pe tot textul ~15–25 %; „rar” ~20–35 % din cuvinte; media lui n ~2–3; acordul crește cu ~2–4 puncte
la fiecare dublare a referinței; în 100 GB încap ~14 mld. de simboluri ca tablou de sufixe, ~65 mil. ca vecini pe 16 biți și
~1,5 mld. ca vecini comprimați la 64 de octeți.

### Ce a ieșit (2026-12-23 21:19, `probe/memorie_ext-rezultat.txt`; MĂSURARE mică pe procesorul din cloud + SOCOTEALĂ)
- Acordul pe tot textul: **7,9 %** la referința întreagă (185 mii de cuvinte) (prezis 15–25 % ✗, mult sub). „Rar”: **22,3 %**
  (prezis 20–35 % ✓). n mediu: **2,61** (prezis 2–3 ✓). Creșterea la dublare: **+1,1 și +1,4 puncte** (prezis 2–4 ✗, sub).
- Cuvântul adevărat primește 0 la 65 % din cuvinte (tabelul singur ar fi inutilizabil); acolo unde șirul găsit are ≥ 6 cuvinte,
  acordul e 61 %, dar asta e doar 2,5 % din text. Cu text puțin, tabelul nu știe aproape nimic.
- SOCOTEALĂ în 100 GB: 14,3 mld. ca tablou de sufixe ✓; 0,07 mld. ca vecini pe 16 biți ✓; 1,52 mld. comprimați ✓.
- Limite: cuvinte întregi, nu simbolurile lui Kronos (pe bucăți de cuvânt acordul ar fi mai mare: continuarea unui cuvânt început
  e ușoară); referința e de ~100.000 de ori mai mică decât textul mare propus.

## P-R1 · Cât text repetă Kronos, cât valorează repetarea și ce schimbă programul ratei — 2026-12-23 ~22:16 (scrisă ÎNAINTE de rulare)
**Ce rulez:** `probe/retete.py`, o SOCOTEALĂ pe procesor (nu antrenare, nu placă). (1) Din K-C1 (`stare/kronos.md`: 117.204 pași în
18.240 s; lot 24 × 512 = 12.288 simboluri pe pas, `e25-revizie-motor/PARITATE.md` r. 14–15) și textul unic de ~1,34 mld. de simboluri
(cifra din `idei/2026-11-24-centru-antrenarea-in-trepte.md`; amestecul V1 poate fi altul): câte treceri prin text face o noapte de
304 min și, cu formula datelor repetate (Muennighoff 2023, Ec. 5, R*_D ≈ 15, rescrisă de noi), cât „text nou echivalent” rămâne după
1–16 nopți la rând pe același text. (2) Programul ratei: aria ratei (cât „învață”) la o noapte de azi (încălzire 5 %, palier, răcire
liniară 25 %) față de răcirea 1-√ (Hägele 2024) și față de „lanțul” de nopți care continuă din punctul de dinaintea răcirii.
(3) Media ultimelor k puncte (LAWA) ținută în RAM: memoria și timpul de copiere la 11.780 MB/s (măsurat de OS, `PROBE-1.md`).
**Ce cred că iese:** o noapte ≈ 1,4 mld. de simboluri ≈ 1,0–1,1 treceri; după 4 nopți la rând textul echivalent e 90–95 % din cel
nominal, după 8 nopți 75–85 %, după 16 nopți 55–65 %; răcirea 1-√ scade aria ratei pe noapte cu 3–5 %; în lanț (răcirea doar pe o
ramură de 10 %), partea de noapte la rata de vârf urcă de la 70 % la 85–95 %; LAWA cu k = 5: ~2 GB de RAM, copierea ~30–40 ms / punct.

### Ce a ieșit (2026-12-23 ~22:17, `probe/retete-rezultat.txt`; SOCOTEALĂ, nu măsurare)
- O noapte = **1,440 mld.** de simboluri = **1,07 treceri** prin 1,34 mld. (prezis 1,4 / 1,0–1,1 ✓).
- Text echivalent după formula datelor repetate: 4 nopți **92,1 %** (prezis 90–95 ✓), 8 nopți **81,0 %** (75–85 ✓), 16 nopți
  **63,4 %** (55–65 ✓). Câștigul unei nopți în plus față de o noapte pe text nou: 80 % după 4 nopți, **60 % după 8**, 34 % după 16.
- Răcirea 1-√: aria ratei **−4,9 %** (prezis 3–5 %, la margine ✓). Lanțul cu ramura de 10 %: **90 %** din noapte la vârf (85–95 ✓).
- LAWA k = 5: **1,83 GiB** de RAM, **~32 ms** pe punct (✓). Toate în predicție — de spus cinstit: sunt socoteli simple, predicția a
  fost ușoară; ce nu se știe (dacă formula, potrivită pe C4 în engleză cu un singur program cosinus, ține pentru nopți la rând pe
  text românesc) rămâne de măsurat (proba din `fise/R-repetare.md`).

## P-S1 · Câte simboluri pe pas ar da ciornele luate din text (din rezervă și din propria conversație) + cât costă masca de formă — 2026-12-23 ~23:18 (scrisă ÎNAINTE de rulare)
**Ce rulez:** `probe/sabloane.py`, pe procesorul din cloud (nu placa, nu mașina lui Adrian). (1) MĂSURARE mică, pe cuvinte, pe
textul public UD_Romanian-RRT (CC BY-SA 4.0, același commit ca la P-A1): pentru fiecare loc din `test`, o ciornă de cel mult 10
cuvinte, luată după cel mai lung șir de dinainte (2–16 cuvinte) găsit (a) în rezervă = `train`, (b) în textul de dinainte al
aceluiași fișier (ultimele 1.024 de cuvinte, „propria conversație”), (c) din amândouă, cea cu potrivirea mai lungă. Pe ramuri
alegem urmașul cel mai des. Câte cuvinte din ciornă se potrivesc la rând cu textul adevărat = câte ar fi primite dacă modelul ar
scrie exact textul (înlocuitor pentru model; marcat așa). M = 1 + cuvintele primite, media pe pas de verificare. (2) SOCOTEALĂ:
viteza = M / (costul verificării relativ la un pas), la 1,0 / 1,2 / 1,5; și costul măștii de formă la vocabularul de 16.384.
**Ce cred că iese:** ciornă oferită (potrivire ≥ 2 cuvinte) la 25–35 % din locuri cu (a), 10–20 % cu (b); M: (a) 1,10–1,20,
(b) 1,05–1,15, (c) 1,15–1,25; deci la verificare cu cost 1,0 câștigul e 10–25 %, iar la cost 1,5 e pierdere; masca: 2 KiB pe
stare, sub 0,01 % din calculul unui simbol al lui Kronos (2 × 98 mil. operații).

### Ce a ieșit (2026-12-23 ~23:19, `probe/sabloane-rezultat.txt`; MĂSURARE mică pe procesorul din cloud + SOCOTEALĂ)
- Ciornă oferită: din rezervă la **43,1 %** din pași (prezis 25–35 % ✗, peste); din conversația proprie **12,1 %** (10–20 % ✓).
- M: rezervă **1,117** (1,10–1,20 ✓); proprie **1,035** (1,05–1,15 ✗, sub); amândouă **1,128** (1,15–1,25 ✗, sub). Ciorna se
  oferă des, dar se primește puțin: 0,27–0,29 cuvinte pe ciornă oferită.
- Viteza: la verificare cu cost 1,0 → 1,12–1,13 × (✓, în 10–25 %); la cost 1,2 deja pierdere (0,93 ×), la 1,5 → 0,74 × (✓).
- Masca: 5 stări × 2 KiB = 10 KiB, **0,008 %** din calculul unui simbol (✓).
- Limite: cuvinte întregi, nu simbolurile lui Kronos; textul omenesc ține locul modelului — răspunsurile lui Kronos (argmax) sunt
  probabil mult mai previzibile, deci cifra de aici e mai degrabă o margine de jos; ciornă pe un singur drum, fără arbore.

## P-C1 · Câtă conversație românească scrisă de oameni există liber + cât din ea ar vedea răcirea — 2026-12-24 00:19 (scrisă ÎNAINTE de rulare; ora corectată, scrisesem greșit „~00:40”)
**Ce rulez:** `probe/conversatie.py`, pe procesorul din cloud (nu placa, nu mașina lui Adrian). (1) MĂSURARE: prin serverul public
de citire al Hugging Face (fără descărcarea seturilor), câte rânduri în română au (a) setul Aya (scris de oameni, Apache 2.0) și
(b) OpenAssistant oasst1 / oasst2 (mesaje scrise de oameni; licența o citesc din fișa setului), câte caractere au, câte sunt
replici ale „asistentului” (scrise tot de oameni) și câte conversații întregi (≥ 2 replici) ies în română. (2) SOCOTEALĂ: la o
noapte K-C1 (1,440 mld. simboluri, `PREDICTIE.md` P-R1), cu răcirea pe ultimele 25 % și felia de conversație 10 % (8,91 mil.
simboluri, `e25-pachete/LANT-DATE.md`), câte treceri prin conversație face răcirea azi și câte dacă felia urcă la 30 % doar în
răcire (ideea MiniCPM), cu textul echivalent după formula datelor repetate (R*_D ≈ 15, ca la P-R1).
**Ce cred că iese:** Aya: română fie lipsește, fie are 0–1.000 de rânduri; oasst1: 0–300 de mesaje în română, oasst2: 100–1.000;
în total < 0,5 mil. de simboluri scrise de oameni (sub 6 % din felia de azi) — adică sursa e prea mică să schimbe singură
conversația. Răcirea azi: ~36 mil. simboluri de conversație ≈ 4 treceri; la 30 %: ~108 mil. ≈ 12 treceri, iar textul echivalent
scade sub 60 % din cel nominal, deci câștigul se cumpără mai ales prin text nou, nu prin repetare.

### Ce a ieșit (2026-12-24 ~00:25, `probe/conversatie-rezultat.txt`; MĂSURARE pe statisticile publice + SOCOTEALĂ)
- Română: **0** rânduri în Aya (train 202.362, test 1.750; 70 de limbi), **0** în oasst1 (84.437 + 4.401), **0** în oasst2 (128.575 +
  6.599). Prezis: Aya 0–1.000 ✓ (la margine), oasst1 0–300 ✓, oasst2 100–1.000 ✗ (sub). Total 0 < 0,5 mil. ✓. Licențele: Apache 2.0.
- Răcirea azi: **36,0 mil.** simboluri de conversație = **4,04 treceri** (✓); la 30 %: **108 mil.** = 12,1 treceri (✓). Ce n-am prezis:
  noaptea întreagă trece deja de **16,15** ori prin felie (la fel cu `PROBE-1.md`); la 30 % în răcire ar fi 24,2 treceri și textul
  echivalent 52,9 % (prezis „sub 60 %” ✓). Deci varianta de probat e cu aceleași simboluri pe noapte, doar mutate (6,7 % / 20 %).
- Limite: statisticile serverului sunt pe coloana de limbă pusă de autori; un mesaj românesc etichetat greșit nu se vede.
