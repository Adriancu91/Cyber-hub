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
