# Runda a cincea (3) — Noaptea A2 față de rețetă și de pre-înregistrare (brațul A, noaptea 2, pachetul `S230_A2_v1_t304`)

**e25-revizie-motor · partea 1 scrisă 24 dec 2026, 11:33–11:45, ÎNAINTEA oricărui rând al lui A2** (Q-26 nu e încă în coadă; Q-23 rulează).
Doar citire de cod și de rapoarte (cloud, fără placă). Partea 2 (citirea rapoartelor) se scrie după capătul lui A2, fără să schimb nimic din partea 1.
- **Reperul:** noaptea 1 (`NOAPTEA-MA.md`; rapoartele `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-0007*.txt`, `…-0324*.txt`, `ciclu-20261224-0325.txt`).
- **Kronos:** `cyberspace` la `89cabc4`: `docs/preinregistrari/2026-12-24_bratA_noaptea2.md` (r. 23-44), `plan/coada.md` S230 (r. 233-250).
- **Codul (îndreptat 12:45, nota centrului 11:42):** A2 rulează ca **Q-25 pe `cand-801k` = `36dee321` (P6-593), același candidat ca noaptea 1** (Cyber-GPU `f4cc9ec`), pornit 11:54 (`placa/coada-os-stare.md` r. 50). Notarea lui A2 = **Q-26** (`run kronos --model ultimul-513 --note-kronos`, ceas 120). Partea 1 de mai jos presupunea `cand-801n` = `1017dd39` (P6-600) și Q-26/Q-28: rândurile atinse sunt îndreptate și marcate „(îndreptat)”; predicția nu se schimbă.

### Îndreptarea din 12:45 (ce se schimbă pentru că A2 e pe `cand-801k`)
- **A2-2 cade** (sigur): același candidat ca noaptea 1, deci regula pre-înregistrării („același candidat OS”) e respectată fără notă; A2 e mai comparabilă cu noaptea 1 decât credeam.
- **Rândul 8 nu va apărea** (sigur, din istoria OS: `8be04046` P6-599 nu e strămoș al lui `36dee321`; `git log 36dee321..1017dd39`): semnătura punctelor se termină la „bucati 4”, ca la noaptea 1 (`0325` r. 52). **Urmarea pentru B (`B-PORNIRE.md` § „Perechea (a)” 1):** coada semnăturii lui B nu se mai poate pune lângă raportul lui A2. Se pune lângă **sumele din `SHA256SUMS` al lui S230** pentru `ferestre.bin` (`a9e175fd…`) și `index.json` (`fb5501ec…`), pe care A2 le-a verificat la `copiaza-pachet` (rândul 1 de mai jos; refuz dacă diferă). Probabil echivalent: amprenta din semnătură e suma acelorași două fișiere (citit o dată).
- **A2-5:** rămâne un singur gard, `antrenare punct-nou` (al doilea, P6-599, nu e pe 801k). Suficient, fiindcă rândul e în listă înaintea antrenării.
- **Rândul 11:** „niciun `.nefinit`” e un gard P6-599: pe 801k nu există; se citesc doar greutățile finite din rândul de la capăt, ca la noaptea 1.
- **Rândul 12:** în Q-25 nu e niciun `model-pe-stick`; lista se termină cu `antrenare punct-513`, iar Q-26 notează direct `ultimul-513`. Modelul scos se cere separat, dacă trebuie (centrul).
- **A2-3 (D1)** și predicția rămân: pe 801k pornirea ceasului e exact cea a nopții 1 (sigur: același cod).

## Pe ce trebuie să fiu atent (constatări înainte de cifre)
| # | Ce | Unde | Cât de sigur | Ce înseamnă | Propunerea |
|---|---|---|---|---|---|
| A2-1 | **Ferestrele nevăzute intră DOAR în faza pe bucăți.** Ele sunt primele 1.267.104 = **52.796 de pași** (× 24). Faza pe bucăți ține 7.296 s ≈ **77.100 de pași** (la 93,7 ms, ca noaptea 1), deci nevăzutele se termină pe la minutul **~84** al ceasului (5.013 s), iar restul fazei 1 și **toată faza pe simboluri (inclusiv răcirea de 76 min) merg pe ferestre deja văzute** (99,8 %; doar ~3.150 din cele 5.760 nevăzute din partea amestecată). | pre-înreg. r. 30-35; trecerea după ceas `0007` r. 289; `0324` r. 342 | sigur (aritmetică; ca nevăzutele să ajungă în faza 2, pasul ar trebui să dureze peste 138 ms) | Nu e o abatere: e chiar ordinea cerută. Dar la citirea notelor (măsurate pe următorul simbol), textul nou a fost învățat doar cu ținta pe 4 simboluri. | Kronos s-o scrie la citirea lui A2 (S233), lângă verdict; nu schimbă pragurile. |
| A2-2 | **(îndreptat: cade, A2 e pe 801k)** **Candidatul OS diferă de noaptea 1** (801k → 801n, sau 801o dacă Q-26 ia P6-601). Pre-înregistrarea cere „același candidat OS ca la noaptea 1, dacă centrul nu scrie altfel”. | pre-înreg. r. 27-28 | sigur (citit) | Pe drumul nopții (fără `--zone-comune`, `--greutati-o-data`, `--mareste-16`) n-am găsit nicio schimbare a calculului: în `gpu_i14.rs` codul nou e sub `if shared_on` / `once_on`, iar în Cyber-GPU doar funcții noi (`weights_once`, `ckpt_guard`, `model_mare`). | **Probabil la fel** (am urmărit drumul o dată). Centrul scrie în coadă, la Q-26, candidatul și „centrul a scris altfel”, ca regula din pre-înregistrare să fie respectată pe față. |
| A2-3 | **D1 rămâne:** ceasul rețetei tot pornește înaintea pasului 1 (~70 s de pornire intră în buget, la ambele faze). | niciun commit 801k → 801n nu atinge pornirea ceasului | probabil | La fel ca noaptea 1 → A2 e comparabilă cu noaptea 1 și cu B (dacă B merge pe același cod). | — |
| A2-4 | **Pierderea la pasul 1 va fi mare (~7,3-7,9), nu ~2,1.** La fel a fost la ambele porniri dintr-un model antrenat: K-C1 7,3839 (`2026-12-23/ciclu-auto-20261223-0757.txt`), noaptea 1 7,6508 (`0007` r. 340). Modelul vine din faza pe simboluri și se măsoară întâi pe ținta pe bucăți. | rândurile „pasul 1: pierderea” | cifrele: sigur; explicația: probabil | Nu e semn de start greșit. Semnul de start greșit ar fi ~9,70 (ghicitul la întâmplare, ln 16.384): raportul scrie „pornire de la zero, în 2 % de ln V: nu, model antrenat”. | — |
| A2-5 | **Punctul de control al nopții 1 nu se poate relua din greșeală:** Q-26 cere `antrenare punct-nou`; în plus, din P6-599 un punct fără amprenta datelor nu se reia (punctul nopții 1, scris pe 801k, n-o are). | `1017dd39`, mesajul P6-599 | probabil (citit în mesaj și în coadă, nu urmărit în cod de două ori) | Două garduri, bine. | — |

## Foaia de citire: ce rând, ce valoare așteptată (A2 față de noaptea 1)
| # | Ce se verifică | Rândul din raport (ca la noaptea 1) | Așteptat | Dacă pică |
|---|---|---|---|---|
| 1 | Pachetul copiat | `copiaza-pachet` (`0325` r. 25-32) | `SHA256SUMS` **`9c290426…`**; `ferestre.bin` 36.720.108 o, `a9e175fd…`; `reteta.json` `459d6cb3…`; `index.json` `fb5501ec…` „deja pe disc”; `FORMAT.md` `57dac49b…` | rularea nevalidă (alt pachet) |
| 2 | Startul = modelul nopții 1 | `startul din pachetul Kronos` (`0007` r. 291) | `start_f32.kgr` 392.361.792 o, **`98c154eb…`**, 148 tensori, sursa „… 116964 pasi” | nevalidă |
| 3 | AdamW gol, `t` de la 1 | același rând + rândul punctelor (fază 1) | m = v = 0, „pornesc de la pasul 1”, punct nou | nevalidă (nu e rețeta) |
| 4 | Rețeta | `rata după ceasul rețetei` (`0007` r. 288-289) | vârf 6e-4, încălzire 912 s, răcire 4.560 s, buget 18.240 s, bucăți 7.296 s | nevalidă |
| 5 | Rata pe pași | `pasul 2` (`0007` r. 344); rândul `rata după ceas` (`0324` r. 2103) | pasul 1 rata 0; pasul 2 ~4,5e-5 (D1); vârful pe la pasul ~9.000; ultimul pas < 1e-7 | de scris (D1 mai mare / mai mic) |
| 6 | Tăierea | `0007` r. 2237, `0324` r. 2119 | „la **1,000** pe media celor 4 micro-loturi; check_clip: DA” | nevalidă (K1 pierdut) |
| 7 | Ferestrele, aceleași 4.080.000 | rândul `banc antrenare` (`0324` r. 2150) | grupele **la unitate** ca la S225: wiki 1.234.935 · web 1.158.169 · cărți 347.301 · ro_alt 44.033 · cod 592.610 · numere 294.952 · conversație 408.000 | alt fișier → nevalidă |
| 8 | **(îndreptat: nu apare pe 801k; vezi îndreptarea)** Semnătura cu datele (P6-599) | rândul semnăturii / punctului | coada „; date ferestre a9e175fd… index fb5501ec…” (verificarea 3 din `B-PORNIRE.md`: B o va avea la caracter la fel) | de scris; B nu pornește până nu se lămurește |
| 9 | Trecerea la simboluri | `0324` r. 342 | după pasul ~77.100 (±300), ceasul ~7.296,8 s; „prima lui fereastră = inceput[24 × pas]”; m, v, contorul și ceasul merg mai departe | dacă reia de la 0: abatere de rețetă |
| 10 | Oprirea și pașii | `0324` r. 2102 | oprită la buget, ceasul ≥ 18.240 s; pași **~116.700-117.300**, oricum în banda pre-înregistrării **111.116-122.812** | în afara benzii → nevalidă (pre-înreg. (c)) |
| 11 | Totul finit | rândul greutăților la capăt; pierderile și normele | 98.032.128 greutăți finite; niciun `.nefinit` (P6-599) | nevalidă |
| 12 | **(îndreptat: nu e în Q-25)** Modelul scos | Q-28 `model-pe-stick <pasul>` | SHA-256 nou (≠ `98c154eb…`), aceeași sumă pe stick; **centrul scrie pasul real** în rândul Q-28 | — |

## Predicția mea (scrisă înainte; nu o schimb)
- Pași: **116.900 ± 400** (aceeași mediană a pasului ca noaptea 1; codul pasului neschimbat, A2-2). Faza 1 ~77.100, faza 2 ~39.800.
- Pierderea pe bucăți la pasul 1: **7,3-7,9** (A2-4). Media pașilor 1-500 pe bucăți **mai mică** decât la noaptea 1 (5,77), pe la **5,0-5,6**: modelul e mai bun decât K-C1, deși ferestrele sunt nevăzute.
- Pierderea pe simboluri la capăt (ultimii 500 de pași): **sub 2,085** (noaptea 1), pe la **1,95-2,06**: faza 2 vede texte deja învățate (A2-1).
- Tăierea: la 1,000, aproape niciun pas tăiat după pasul 10 (ca la noaptea 1, 0,1 %).

## Partea 2 — citirea rapoartelor (după capătul lui A2)
### 2a. Faza 1 (pe bucăți) — raportul `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1418.txt` („`1418` r. N”), citit 24 dec 14:43
Partea 1 de mai sus e neschimbată. Lipsesc încă: raportul fazei 2, raportul listei Q-25 (rândurile 1, 7, 8 ale foii, `copiaza-pachet`, semnătura) și Q-26 (notele).
| # (foaia) | Ce | Rândul | MĂSURAT la A2 | Noaptea 1 | Verdict |
|---|---|---|---|---|---|
| 2 | Startul | r. 291 | `start_f32.kgr 392361792 octeti, SHA-256 98c154eb04181477... = SHA256SUMS`, 148 tensori, sursa „antrenat in OS: #513 pe placa, 116964 pasi …” | — | ✓ (sigur) |
| 3 | AdamW gol, `t` de la 1 | r. 331, 340 | „pornesc de la pasul 1”; pasul 1 rata 0 | la fel | ✓. **A2-5 confirmat:** punctul nopții 1 era pe disc și **n-a fost reluat** („e al altui rand … dupa bucati 4”, r. 331); semnătura diferă doar prin faza punctului — gardul real a fost `antrenare punct-nou` (pe 801k nu e amprenta datelor) |
| 4 | Rețeta | r. 288-289 | vârf 6e-4, încălzire 912 s, răcire 4.560 s, buget 18.240 s; bucăți 7.296 s | la fel | ✓ |
| 5 | Rata | r. 344, 2210 | pasul 2 **4,489809e-5** (ceasul ~68,2 s: D1, ca noaptea 1 cu 4,498e-5); vârful la pasul **9.016**; la capătul fazei 6e-4 | vârful ~9.000 | ✓ (A2-3 / D1 rămâne, cum am prezis) |
| 6 | Tăierea | r. 2237 | „la 1,000 pe media celor 4 micro-loturi …; check_clip: DA” | la fel | ✓ |
| 9 | Trecerea la simboluri | r. 2209 | ultimul pas pe bucăți **77.139**, ceasul 7.296,4 s; primul pe simboluri 77.140, `inceput[1851336]` = 24 × 77.139 | 77.163 | ✓ (predicția: ~77.100 ± 300) |
| — | Pasul | r. 1402 | media **93,700 ms**, mediana 92,754 ms (pașii 2…77.139) | 93,667 / 92,637 | la fel (același candidat) |
| — | Punctele | r. 2211 | 20 de puncte, 990,8 s scoși din ceas | — | ✓ |
| 11 | Totul finit | r. 2273 | „toate pierderile si normele numere: DA”; niciun „NaN” / „nefinit” în raport | — | ✓ (pentru faza 1) |
| A2-4 | Pierderea la pasul 1 | r. 340, 2272 | **7,3962** („model antrenat”, nu pornire de la zero) | 7,6508 | ✓ (predicția 7,3–7,9) |
| — | Media pașilor 1–500 | r. 2207 | **5,7108** | 5,7704 | **✗ față de predicția mea (5,0–5,6):** mai mică decât la noaptea 1 doar cu 0,06. Ferestrele nevăzute cântăresc mai mult decât credeam. Rezultat negativ, scris ca atare |
| — | Ultimul sfert al fazei | r. 2206 | 4,91799 (pașii 57.856–77.139) | 4,94037 | A2 cu ~0,02 mai jos (alte texte, deci doar orientativ) |
| A2-1 | Capătul nevăzutelor (pasul 52.796) | r. 2207, ferestrele de 500 | 52.501–53.000: 4,9298 → 53.001–53.500: 4,9030; vecinii între 4,90 și 4,94 | — | **nicio treaptă peste zgomot** (sub ~0,03). Trecerea pe ferestre deja văzute nu se vede în pierderea pe bucăți; A2-1 rămâne valabil (calculul: sigur), dar efectul lui e mic aici |
- **Pentru B (`NOAPTEA-B.md`):** reperele lui A2 de folosit sunt cele de mai sus: pasul 1 7,3962 (B-2), media 1–4000 = 5,1902 (B-9), pasul mediu 93,700 ms (B-12).
- **Ce urmează (2b):** faza 2 (pașii totali în banda 111.116–122.812; predicția 116.900 ± 400, deci faza 2 ~39.760), oprirea la buget, rândul 7 (grupele), semnătura
  și `copiaza-pachet` din raportul listei, apoi notele Q-26.

### 2b. Faza 2 (pe simboluri) — raportul `ciclu-auto-20261224-1526.txt` („`1526` r. N”) și raportul listei `ciclu-20261224-1527.txt` („`1527` r. N”), citite 24 dec 15:33–16:10
**A2 s-a oprit la pasul 90.290 cu norma gradientului NaN** (`1526` r. 1407: „pierderea 2.7153902 / norma gradientului NaN nu e un numar (scara S prea mare?); proba oprita, fara reincercare”). Q-25 = `ESUAT 15:27` (`placa/coada-os-stare.md` r. 51). Partea 1 rămâne neschimbată; predicția de pași (116.900 ± 400) nu se mai poate judeca.

| Ce | Rândul | MĂSURAT | Verdict |
|---|---|---|---|
| Reluarea fazei 2 din capătul fazei 1 | `1526` r. 233, 280, 282 | „faza pe SIMBOLURI, din punctul fazei pe bucati”; reia după pasul 77.139, m și v urcate (747 MiB) | ✓ (ca noaptea 1) |
| Pasul în faza 2 | `1526` r. 1403; 77.140…90.289 | 13.150 de pași în 3.663,2 s de ceas = **278,6 ms** (noaptea 1: 39.801 în 10.943,2 s = 275,0 ms) | la fel (sigur, aritmetică) |
| Rata | `1526` r. 1403 | 6e-4 de la 77.140 la 90.289 (vârful; răcirea ar fi început la 13.680 s, ceasul era 10.960 s) | ✓; **NaN-ul nu e în răcire** |
| Normele înainte | rândurile `pas-lung`, câte unul la 100 de pași | media 0,454 (noaptea 1, aceiași 13.150 de pași ai fazei 2: 0,442); cea mai mare 0,674 (88.700); ultima 0,576 (90.289, r. 1398) | **nicio creștere înainte** (sigur): oprire bruscă, nu o antrenare care fuge |
| Pierderea la pasul NaN | r. 1407 | 2,7154, **număr** (media celor 21 de rânduri din 88.300–90.289: ~2,40; cea mai mare 2,59) | înainte totul e finit; stricat e doar drumul înapoi (sigur din cod: pierderea vine din rândurile drumului înainte, `gpu_i14.rs` @801k r. 19389-19433) |
| Punctele de control | `1526` r. 483-485; `1527` r. 2035 | ultimul **după pasul 88.000**, `e01eb2b4…`, „capatul rularii: NU (o rulare a aceluiasi rand o reia de aici)”, ceasul 10.332 s; **niciun punct după NaN** | ✓ punctul e curat (sigur: la NaN funcția iese înainte de orice punct, @801k r. 19462-19465; reluarea refuză oricum un punct cu valori nefinite în w / pierderi / norme, r. 21692) |
| `ultimul-513` | — | Q-26 (`--model ultimul-513`) e **refuzat** de OS: „antrenarea … nu e terminata (pasul 88000)” | ✓ nicio notă pe un model greșit (sigur, citit de două ori: `antrenare_model513.rs` @801k r. 461-473) |
| Rândul „oprirea la buget” | `1526` r. 1402 | scrie „toti cei 170000 pasi ceruti au rulat” | **fals** (sigur): `budget_513_line` (@801k r. 21359-21369) presupune că rularea s-a terminat când bugetul nu e atins; la o oprire NaN înșală. Mic, doar raportul |

**Validitatea (pre-înregistrarea, `cyberspace/docs/preinregistrari/2026-12-24_bratA_noaptea2.md` r. 44):** „oprită la buget, toate numerele finite” → **A2, așa cum a rulat, e nevalidă, fără verdict** (sigur). Dacă o reluare din pasul 88.000 se mai socotește aceeași noapte hotărăște Kronos, nu eu.

#### De unde poate veni NaN-ul (probabil; fără date de pe placă nu se poate spune sigur)
- **Scara fixă S = 16.384** (`train_step.rs:3909`): gradienții trec înmulțiți cu S prin bucăți f16 (cel mai mare număr f16 = 65.504). Pe drumul de 8 biți, capul, atenția și normele rămân pe f16 (`q8_train.rs` r. 20-21); un singur element peste 65.504 devine infinit, iar o scădere infinit − infinit (de ex. media din LayerNorm înapoi) dă NaN. **Nu există pas sărit:** nicio pază care să sară pasul și să micșoreze S (căutat în `gpu_i14.rs` @801k și `train_step.rs`; probabil, nu am citit tot pasul).
- **Nu pare o fugă a antrenării:** normele și pierderea erau obișnuite până la pasul de dinainte (tabelul).
- **Frecvența văzută:** faza 2 la 12 × 768 a mers 39.801 de pași la noaptea 1 și 13.150 la A2: **1 NaN în ~53.000 de pași** (doar orientativ, un singur caz). Pe bucăți (2 × 77.000 de pași) niciunul.
- **Pentru B (16 × 768, 3 × 8):** micro-lotul are 1.536 de rânduri, nu 3.072, deci gradienții cu scară sunt de ~2 ori mai mari la cap (S / n = 10,7 față de 5,3): **riscul de NaN e probabil mai mare la B** (`NOAPTEA-B.md` § „NaN”).
- **Îndreptare la K7 (`CORECTITUDINE.md`):** propunerea de a mări S la 2¹⁶ se retrage: A2 arată că marginea de sus contează mai mult decât cea de jos.

#### Reluarea din 88.000: ce face codul (citit pe `36dee321`)
- **Rândul de antrenare identic** (fără `antrenare punct-nou`) reia din 88.000: `reluare::row_phase` (@801k `reluare.rs` r. 90-104) vede semnătura „… dupa bucati 4”, neterminată → faza pe simboluri; `ckpt_513_find` (`gpu_i14.rs` @801k r. 21651-21695) cere aceeași semnătură și același start (`98c154eb…`, pachetul e pe disc) → reia cu greutățile, m, v, pierderile, normele și ceasul (10.332 s); loturile continuă de unde erau (`1526` r. 280: „cu aceleasi loturi”). Sigur (urmărit de două ori).
- **Capcana (sigur):** dacă lista lui Q-25 se pune din nou întreagă, `antrenare punct-nou` scrie acordul pentru punctul 88.000 (`antrenare_model513.rs` r. 596-599, acordul e legat de pasul și semnătura punctului de acum) → rândul pornește **de la pasul 1** și scrie peste punct la pasul 4.000. Lista de reluare = doar rândul de antrenare + `antrenare punct-513`.
- **Cât ține:** 18.240 − 10.332 = 7.908 s de ceas ≈ **28.400 de pași** la 278,6 ms → total **~116.400** (în banda 111.116–122.812); pe ceas ~2 h 15 min + punctele (~7 × 52 s) + pornirea ≈ **2 h 25 min**.
- **Proba gratuită:** pașii 88.001–90.290 se refac cu aceleași greutăți, aceleași loturi și aceeași rată (6e-4 fixă, deci ceasul nu schimbă nimic). Înmulțirile folosesc numărători atomice doar pe întregi (`q8_wmax.comp` r. 125-126, `grid_barrier.comp`), deci pasul e **probabil același bit cu bit**. Pasul 90.290 din nou NaN, cu pierderea **2,7153902** → cauza e în calcul (S / f16), iar rândul tot cade acolo; trece → o cădere întâmplătoare (placă, copie).
- **Cine poate vedea lotul:** pozițiile lui sunt 24 × 90.289 = **2.166.936 … 2.166.959** din `ferestre.bin` al lui S230 (în partea amestecată). Kronos le poate citi în Windows (de ex. un șir lung din același simbol).

#### Predicția mea pentru reluare (scrisă înainte; nu o schimb)
- **NaN din nou la pasul 90.290** (aceeași pierdere 2,7153902): cred mai mult așa (~60 %), fiindcă normele dinainte erau obișnuite și pasul e determinist; altfel trece și rândul ajunge la buget, ~116.400 de pași.

### 2c. Reluarea din 88.000 — raportul `ciclu-auto-20261224-1624.txt` („`1624` r. N”), citit 24 dec 16:35–16:40
**Predicția s-a adeverit:** NaN din nou la pasul 90.290, pierderea **2,7153902** (`1624` r. 1243), la fel ca `1526` r. 1407.

| Ce | Rândul | MĂSURAT | Verdict |
|---|---|---|---|
| Reluarea | `1624` r. 267, 269 | „REIAU … dupa pasul 88000 … pierderea 2.319762”; m și v urcate (747 MiB) | ✓ lista de reluare a mers (fără `punct-nou`) |
| Pașii refăcuți | r. 1211-1234 față de `1526` r. 1375-1398 | toate cele 913 rânduri `pas-lung` **identice la octet** (inclusiv cele 23 refăcute, 88.100…90.289), la fel rândurile „pasii lungi” și „ferestre de 500” | **determinist** (sigur la cele 6–7 cifre scrise; probabil bit cu bit) |
| Timpul pe pas | r. 278, 282 | 273,86 / 273,57 ms (prima: 273,69 / 273,58) | la fel; doar ceasul variază |
| Punctul de pe disc | r. 1240 | „punctele acestei porniri 0” | ✓ punctul 88.000 rămâne neatins; o nouă reluare pornește tot de acolo |
| Rândul „oprirea la buget” | r. 1238 | iar „toti cei 170000 pasi ceruti au rulat” | fals, ca în 2b (patch-ul Cyber-GPU C-210 (3) îl îndreaptă) |

**Ce înseamnă:** cauza e în calcul, nu o întâmplare; o reluare neschimbată cade mereu la 90.290. Ce se poate face mai departe: `PAZA-NAN.md`
(diagnosticul `--nefinit-unde`, proba S / 2, lotul sărit P0 sau pasul refăcut P3).
