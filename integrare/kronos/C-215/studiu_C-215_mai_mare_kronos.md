# C-215 (C), STUDIUL „MAI MARE” — partea Kronos: cât text cere fiecare mărime și ce măsurăm întâi

Supraveghetorul Kronos, 28 dec 2026, 16:20–16:40 (ora României), în cloud, **fără placă, fără workstation**. Ordinul: C-215 (C)
(Adrian, 28 dec 15:22): „*kronos:* cât text cere fiecare mărime ca să nu învețe pe de rost (regula ta: simboluri pe greutate)
și ce ai măsura întâi”. **Doar hârtie:** nimic de aici nu intră în noaptea de 5 ianuarie și nu schimbă ciorna liniei noi
(`cyberspace/plan/ciorna_preinregistrare_linia_noua.md`). Pașii pe noapte: `echipa-25/e25-revizie-motor/MAI-MARE.md` §3–§4;
formele și plafoanele: `integrare/cyber-gpu/C-215/studiu_C-215_mai_mare_cyber-gpu.md`.

**Etichete:** MĂSURAT = numărat de un program al nostru; CALCUL = aritmetică pe cifre scrise; DEDUS = judecată / regulă din
literatură, neprobată la noi; NECUNOSCUT.

## 1. Regula (aceeași ca în ciornă, §2.6)
- **Văzute:** ~**20 de simboluri pe greutate** (regula „Chinchilla”, Hoffmann și alții, 2022). La 16 × 768 = ~2,5 mld. (ciorna).
  DEDUS: regula vine de la modele englezești mari; la noi n-a fost probată.
- **Treceri:** același text văzut de **cel mult ~4 ori în medie** aduce aproape cât text nou; peste ~16 treceri câștigul dispare
  (Muennighoff și alții, 2023, „modele cu text puțin”). De aici: **text unic ≥ 5 simboluri pe greutate** (= 20 ÷ 4). DEDUS.
- **Modelele mai mari învață pe de rost mai repede** același text repetat (Carlini și alții, 2022). Deci la o mărime mai mare,
  textul lui Adrian „apăsat” trebuie trecut de **mai puține ori**, nu de același număr. DEDUS (direcția sigură, cifra nu).

## 2. Cât text cere fiecare mărime (CALCUL pe regula §1; pașii pe noapte din MAI-MARE, simboluri = pași × 12.288)

| Forma (placa, lotul) | Greutăți | Văzute (20 / greutate) | Text unic minim (÷ 4) | Nopți de ~5 h | Câtă română poate fi în amestec* |
|---|---|---|---|---|---|
| 16 × 768 (8 GB, 6 × 4) — linia nouă | 126 M | **2,5 mld.** | **0,63 mld.** | ~2,2 | ≤ ~38 % |
| 20 × 768 (8 GB, 3 × 8) | 155 M | 3,1 mld. | 0,78 mld. | ~3,4 | ≤ ~31 % |
| 24 × 768 (8 GB, 3 × 8) | 183 M | 3,7 mld. | 0,92 mld. | ~4,8 | ≤ ~26 % |
| 16 × 1.024 (doar probă pe 8 GB) | 219 M | 4,4 mld. | 1,1 mld. | — | ≤ ~22 % |
| 32 × 1.024 (3090, 24 GB) | 420 M | 8,4 mld. | 2,1 mld. | ~16 | ≤ ~11 % |
| 43 × 1.024 (plafonul 24 GB) | 559 M | 11,2 mld. | 2,8 mld. | — | ≤ ~9 % |
| 91 × 1.024 (plafonul 48 GB) | 1.164 M | 23,3 mld. | 5,8 mld. | — | ≤ ~4 % |

\* Dacă toată româna pe care o avem (~0,24 mld. simboluri unice, §3) e trecută de 4 ori; restul amestecului ar fi englezesc.

## 3. Cât text avem (cu licența citită)
- **Română:** Wikipedia RO ~72,5 mil. cuvinte × 2,167 simboluri / cuvânt (MĂSURAT, S241) ≈ **157 mil.**; rafturile bibliotecii
  în română ~38,15 mil. cuvinte (MĂSURAT de bibliotecă) × ~2,16 (DEDUS, ca la Wikipedia) ≈ **82 mil.** → **~0,24 mld.** (+ textul
  lui Adrian, ~0,1 mil., neînsemnat ca mărime). FuLG (~156 mld.) nu trece regula de licență (centrul, 28 dec 04:33).
- **Engleză:** rafturile „gata” ~94 mil. cuvinte (din 132,2 mil.) → ~0,14–0,21 mld.; cu felia „copii” (~130 mil. cuvinte, SOCOTIT,
  vine la noapte) ~0,34–0,49 mld. Simboluri / cuvânt în engleză cu tokenizerul nostru: **NECUNOSCUT** (am pus 1,5–2,2).
- **Împreună:** ~0,38–0,45 mld. azi; **~0,58–0,73 mld. cu felia „copii”** (CALCUL pe DEDUS).

## 4. Ce înseamnă (pe scurt, pentru rezumatul lui Adrian)
- **16 × 768 (linia nouă) e la limita textului pe care îl avem:** îi trebuie ~0,63 mld. de simboluri unice; avem ~0,6–0,7 mld.
  doar cu felia „copii”. Fără ea, treceri medii ~6 în loc de 4 — încă în zona bună, dar mai aproape de „pe de rost”.
- **Peste ~20 × 768, frâna nu mai e placa, ci textul — mai ales cel românesc.** 24 × 768 ar mai merge doar cu ~0,3 mld. de
  simboluri unice în plus (de ex. Gutenberg 6 + 7, Reference desk), iar româna ar scădea sub un sfert din amestec.
- **Plăcile de 24 / 48 GB nu ajută Kronos-ul până nu avem de ~3–10 ori mai mult text** cu licență bună; un model de 400 M+
  greutăți pe textul de azi ar învăța pe de rost (sau ar trebui oprit mult sub cele 20 de simboluri pe greutate).
- **Textul lui Adrian:** azi ≤ 16 treceri la 126 M. La o mărime ~1,5–2 × mai mare, regula mea ar fi ≤ 8 (aceeași ca regula
  din ciornă, §3.4, pentru cazul „pe de rost”). DEDUS; se hotărăște doar după cifrele §5.

## 5. Ce aș măsura întâi (în ordine; toate doar procesor, toate DUPĂ ce linia 16 × 768 pornește cu „da”-ul lui Adrian)
1. **Numărătoarea reală a amestecului final** (`surse_zero.json`, ~3–4 ian, deja în plan): simbolurile unice pe fiecare raft cu
   tokenizerul nostru — înlocuiește cifrele DEDUSE din §3 (mai ales engleza). Fără ea, tabelul §2 rămâne doar o ordine de mărime.
2. **Semnul „pe de rost” pe linia 16 × 768** (setul deoparte, unealta S252, regula deja scrisă în ciornă §3.4): după noaptea 1
   (informativ) și la capăt. E primul nostru semn măsurat; dacă apare la 126 M, orice formă mai mare cere întâi mai mult text.
3. **Curba pe text repetat:** nota pe setul deoparte după fiecare noapte ↔ câte treceri a făcut fiecare raft până atunci. Arată
   la noi unde se strică „4 treceri” — o cifră, nu o regulă împrumutată.
4. Abia după verdictul liniei 16 × 768: o propunere (în `idei/`, cu „da”-ul lui Adrian) pentru 20 × 768 sau 24 × 768, doar dacă
   1–3 arată text destul. **Nu propun acum nicio formă mai mare.**

## 6. Ce n-am făcut
Nimic rulat, nimic descărcat, nicio sarcină în coada Kronos. Cifrele de text sunt de pe hârtie; singurele MĂSURATE sunt
simbolurile pe cuvânt la Wikipedia RO (S241) și cuvintele bibliotecii.
