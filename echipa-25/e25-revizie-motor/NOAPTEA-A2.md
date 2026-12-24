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
*(de scris de sesiunea care vede raportul lui Q-25 (antrenarea) și al lui Q-26 (notarea))*
