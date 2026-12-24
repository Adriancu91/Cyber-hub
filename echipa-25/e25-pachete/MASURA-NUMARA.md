# `numara_pachet` pe o bucată adevărată: timpul, discul, memoria și socoteala pentru pachetul întreg

24 dec 2026, runda a douăsprezecea. SIMULARE pe procesor (mașina din cloud a sesiunii, un fir). Predicția: `PREDICTIE.md`.

**Bucata:** 9.271 de articole Wikipedia RO (primele 111 fluxuri din arhiva de 1 dec 2026, `PROVENIENTA.md`), desfăcute cu
`desface`, lipite cu „\n\n”, simbolizate cu tokenizerul W2 (16.384): **14.150.711 simboluri**. Ferestre de 516 (512 + 4) trase
uniform (`tragere::trage`, sămânța 1): 29.467 de ferestre = **15.204.972 de vederi = 1,0745 vederi pe simbol** (ca S225:
1,45 / 1,35 miliarde). Pregătirea: `cargo run --release --example masura_numara -- articole.jsonl mic_f32.kgr <dosar>`.

## Numărarea (`numara_pachet`, toate cele 4 niveluri)
| felii de | felii | secunde | µs / poziție | felii pe disc | octeți / poziție | RAM vârf |
|---|---|---|---|---|---|---|
| 16.777.216 | 1 | 8,06 | 0,57 | 275,2 MB | 19,4 | 595 MB |
| 4.194.304 | 4 | 6,77 | 0,48 | 322,3 MB | 22,8 | 245 MB |
| 1.048.576 | 14 | 7,17 | 0,51 | 366,9 MB | 25,9 | 58 MB |

Înregistrări (o felie): k = 1: 967.159 · k = 2: 3.540.381 · k = 3: 5.694.367 · k = 4: 6.991.447. Cu felii mai mici, mai multe
perechi se repetă în felii diferite (deci mai mult disc), dar memoria scade în proporție.

## Unirea (crate-ul `numarari` al lui e25-memoria, `unealta uneste`, neschimbat)
Cele trei împărțiri în felii dau **același tabel la octet** (SHA-256 `64c4551e…fc709`, 223.362.704 octeți = 14,7 octeți pe vedere,
netăiat; 2,4–3,6 s, RAM vârf ~850 MB). Cu tăierile `s3,p8,t`: 102.461.496 octeți (6,74 pe vedere), tot același din 1 sau 14 felii.

## Socoteala pentru pachetul întreg (1,35 miliarde de simboluri, 1,45 miliarde de vederi)
- **Numărarea:** 0,48–0,57 µs pe poziție → **11–13 minute pe un fir** (plus citirea bucăților de pe disc, ~2,7 GB). Feliile se
  pot număra și în paralel (sunt independente; doar `a` din antet cere suma de dinainte — se poate scrie la sfârșit).
- **Discul feliilor:** 19,4–25,9 octeți pe poziție → **26–35 GB** (felii de 16 M … 1 M poziții). Cu felii de 16 M: ~81 de felii,
  ~0,6 GB RAM.
- **Unirea** ține tabelul întreg în RAM (așa e scrisă `uneste`); pe bucata de aici 14,7 octeți pe vedere netăiat, 6,74 tăiat
  `s3,p8,t`. Pe tot pachetul ar fi **cel mult** ~21 GB netăiat și ~10 GB tăiat (la scară mai mare textul se repetă mai mult,
  deci probabil mai puțin) — socoteala de mărime e a lui e25-memoria (SIM-T), nu a mea.

## Ce a ieșit față de predicție
Timpul: ~0,5 µs pe poziție, de două ori mai repede decât ghicisem (1 µs). Discul: 19–26 octeți pe poziție, puțin sub
intervalul meu (25–30) la felii mari, în el la felii mici; socoteala 26–35 GB e în intervalul prezis (25–50 GB). Memoria: la
prima variantă 59 de octeți pe poziție (conținutul feliei era copiat o dată în plus); după ce l-am scris direct, 42.

---

# Runda a treisprezecea: `numara_pachet --taiat` — tabelul tăiat direct din pachet, fără felii

24 dec 2026, aceeași bucată (14.150.711 simboluri, 29.467 de ferestre de 516, 15.204.972 de vederi), aceeași mașină din cloud,
un fir. SIMULARE pe procesor. Predicția: `PREDICTIE.md` (runda a treisprezecea). Cum lucrează: FORMAT.md §33.

## MĂSURAT
| Regula | `--ram-mb` | Intervale (treceri) | Tabelul | Octeți / vedere | RAM vârf | Disc vârf | Secunde (2 rulări) |
|---|---|---|---|---|---|---|---|
| `s3,t` (a34 + b) | 4.096 | 1 | 111.913.184 | **7,360** | 604 MB | 123,9 MB | 3,2 / 2,9 |
| `s3,t` | 256 | 3 | același | 7,360 | 316 MB | 123,9 MB | 3,6 |
| `s3,t` | 64 | 9 | același | 7,360 | **122 MB** | 123,9 MB | 3,9 / 4,8 |
| `s3,t` | 16 | 39 | același | 7,360 | 75 MB | 123,9 MB | 7,6 |
| `s2,t` (a234 + b) | 4.096 / 64 | 1 / 9 | 107.067.464 | **7,042** | 604 / 122 MB | 119,0 MB | 2,8–3,4 / 3,7 |
| `-` (netăiat) | 4.096 / 16 | 1 / 39 | 223.362.704 | 14,690 | 604 / 75 MB | — | 3,4 / 8,3 |

- **Același fișier la octet** în toate rândurile cu aceeași regulă (oricâte intervale) și **identic cu drumul vechi**: felii de
  4 M poziții (`numara_pachet`, runda 12) + `unealta uneste <regula>` a lui e25-memoria: `s3,t` `941b1d5c…`, `s2,t` `ce422acb…`,
  `-` `64c4551e…` (același SHA-256 ca în runda 12).
- Intrările: ~9,3 M pe nivel (pozițiile cuprinse de cel puțin o fereastră: 66 % din șir, cum dau ferestrele trase uniform cu
  1,07 vederi pe simbol), 37,3 M pe toate 4. RAM-ul = 16 octeți × intrările celui mai mare interval + ~60 MB (tampoane de
  citire și scriere). **Cel mai des simbol, singur, are 3,9 % din intrări** (1,45 M aici): sub atât bugetul nu mai scade.
- Discul: tabelul + tablourile lui temporare, șterse unul câte unul la lipire → vârful = 1,107 × tabelul. Fără felii.
- Contexte / perechi păstrate (`s3,t`): k = 1: 13.306 / 967.159 · k = 2: 966.597 / 3.540.381 · k = 3: 2.080.438 / 4.237.206 ·
  k = 4: 2.989.354 / 4.291.622. La `s2,t` se mai scot 285.042 de contexte de lungime 2 (cele de 3–4 văzute o dată le scotea deja `s3`).
- Drumul vechi, pe aceeași bucată: felii 6,5–8 s + unire 2,9–3,9 s, 275–367 MB de felii pe disc, unirea cu RAM ~ tabelul.
  Drumul nou: 2,9–4,8 s, fără felii, RAM cât vrei (de la ~75 MB în sus).

## SOCOTIT pentru pachetul întreg (1,35 miliarde de simboluri, 1,45 miliarde de vederi) — nemăsurat
- **Intrările:** 4 × pozițiile cuprinse de ferestre: 3,6 miliarde (dacă ferestrele sunt trase ca aici, 66 % din șir) … 5,4
  miliarde (tot șirul) → 57–86 GB „de sortat”, pe bucăți. Cu `--ram-mb 4096`: **15–22 de intervale**; cel mai des simbol singur
  ar avea ~140–210 M intrări (2,2–3,4 GB), deci **bugetul trebuie să fie de cel puțin ~3,5 GB** (altfel acel interval îl depășește
  oricum). RAM de vârf ≈ bugetul + ~60 MB.
- **Timpul, pe un fir:** sortarea ~0,065 µs pe intrare (măsurat la 1 interval) → 4–6 min; trecerile peste șir: 8,5 ns pe
  simbol (măsurat, din memorie) → ~11,5 s pe trecere × 16–23 = 3–5 min, mai mult dacă șirul (2,7 GB) nu stă în memoria
  sistemului de fișiere. **Total: ~8–20 de minute.** (Felii + unire: 11–13 min numai feliile, plus unirea.)
- **Discul:** tabelul `s3,t` ≤ 7,36 octeți pe vedere → **≤ 10,7 GB** (la text mai mare octeții pe vedere scad, după SIM-T, deci
  probabil mai puțin), vârful ~1,11 × tabelul. **Fără cele 26–35 GB de felii.** `s2,t`: ≤ 10,2 GB.
- **Ce n-am măsurat:** pachetul adevărat (nu e aici), discul TUF, mai multe fire (intervalele sunt independente: s-ar putea
  face în paralel, cu memoria înmulțită).
