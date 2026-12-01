# os-542 — pasul pe 8 biți S2 (`--mm-tc --q8-s2`, P6-297, PREDAREA Cyber-GPU C-169 S2)

Pornit de centru 09:08 (laboratorul LIBER, S146 B oprită), gata 09:31. Jurnal: `rezultate/os-automat/2026-12-01/ciclu-auto-20261201-0931.txt`.

**Corectitudine: perfectă.** 24 / 24 seturi mici (4 forme × fwd / dX / dW × lanț / lipit) = oracolul `q8_step` bit cu bit; pe formele mari lipit = lanțul bit cu bit (9 / 9). Programele noi `q8_rows`, `q8_colmax`, `q8_cols_t`, `q8_rescale`, `mm_s8_v9n_nt_rs` au rulat corect pe placă prima dată.

| Linear întreg (fwd + dX + dW), lipit | 8 biți | f16 v10 (os-535 / os-539) | Predicția Cyber-GPU |
|---|---|---|---|
| **qkv** 3072×768×2304 | **0,993 ms** (fwd 0,236 / dX 0,278 / dW 0,478) | ≈ 2,28 ms (0,684 + 0,656 + 0,944) | 0,62–0,95 (lanț 0,80–1,15: 1,16) |
| **fc** 3072×768×3072 | **16,56 ms** ❌ | ≈ 3 ms (estimare) | — |
| **proj** 3072×3072×768 | **21,19 ms** ❌ | ≈ 3 ms (estimare) | — |

- **qkv: ×2,3 mai rapid decât f16 v10** (aproape de predicție, puțin peste capătul de sus).
- **fc și proj: de ~6–7 ori mai lente decât ar trebui.** Vinovații sunt programele ajutătoare când o dimensiune e 3072: `q8_rows` 3,5 ms (fc dX, proj fwd), `q8_cols_t` 3,8 ms, `q8_colmax` 2,1 ms (pe formele mici ~30–80 µs), plus `mm_s8_v9n_nt_rs` 1,8–3,4 ms acolo unde la qkv e 0,17. Predicție ratată pentru fc / proj (Cyber-GPU nu dăduse cifre pentru ele).
- Verdict: **numerele sunt corecte, viteza e bună doar pe qkv.** Înainte de S3 (în pas), Cyber-GPU repară ajutoarele pe rânduri / coloane lungi (3072) și `mm_s8_..._rs` pe K = 3072; altfel pasul pe 8 biți ar fi mai lent decât f16.

## A doua rulare (umplutură, 10:35–11:01, `ciclu-auto-20261201-1101.txt`; raportul nu a urcat singur — `gh-trimite` a eșuat, l-a copiat centrul de pe stick)
- **Identică până la microsecundă** cu prima: qkv 0,994 ms, fc 16,53 ms, proj 21,16 ms; fiecare program în parte la fel (ex. `q8_rows` proj fwd #0 3,507 vs 3,500 ms, fc dX #0 3,523 vs 3,521 ms).
- Deci încetinirea **nu e întâmplătoare** (nu e zgomot, nu e ceasul care cade la întâmplare). Rămân două explicații, ambele deterministe:
  (a) **forma**: rândurile de 3 072 de coloane (fc dX și proj fwd quantizează matrici 3 072 × 3 072) — dar proj dX are 3 072 × 768 și e tot lent (0,77 ms vs 35 µs la fc fwd, aceeași formă);
  (b) **ordinea / memoria**: tot ce rulează după alocarea bufferelor fc / proj e lent, pentru că acele buffere stau în altă zonă de memorie (mai lentă) — la fel la fiecare pornire.
- Proba care le desparte: același rând cu **qkv rulat după proj** (sau fc rulat primul). Dacă qkv devine lent → (b); dacă rămâne 0,99 ms → (a).

## os-543 — aceeași probă cu cererea de viteză reînnoită înaintea fiecărei forme (`--q8-s2-viteza`, 12:05–12:31, `ciclu-auto-20261201-1231.txt`)
- 3 / 3 cereri **acceptate**; 36 / 36 rânduri „aceiași biți” (seturile mici = oracolul, lipit = lanțul).
- **fc: 16,53 → 1,231 ms (×13); proj: 21,16 → 1,217 ms (×17)**; qkv neschimbat 0,995 ms. Programele ajutătoare revin la 30–240 µs.
- **Cauza a fost ceasul plăcii** (care cădea în pauzele de urcare a datelor dintre forme), nu forma și nu memoria. Ipoteza scrisă pe Fable la 10:55 era bună; „corectura” mea de la 11:30 (după a doua rulare identică) a fost greșită — o stare a plăcii poate fi la fel de deterministă ca o formă. Lecția e în GHID §8.

| Linear întreg, lipit | 8 biți (os-543) | f16 v10 | 8 biți / f16 |
|---|---|---|---|
| qkv 3072×768×2304 | **0,995 ms** | 2,28 ms (măsurat: 0,684 + 0,656 + 0,944) | **0,44** |
| fc 3072×768×3072 | **1,231 ms** | ≈ 3,0 ms (estimare: 4/3 din qkv) | ≈ 0,41 |
| proj 3072×3072×768 | **1,217 ms** | ≈ 3,0 ms (estimare) | ≈ 0,41 |

- **Toate cele trei înmulțiri mari merg de ~2,3–2,4 ori mai repede pe 8 biți, cu aceleași numere ca oracolul.** Predicția Cyber-GPU (qkv lipit 0,62–0,95) ratată ușor (0,995).
- Estimarea centrului pentru pasul întreg (S3): dacă înmulțirile mari sunt ~70–90 % din pasul de 107,9 ms, pasul ar coborî la **~55–75 ms → ~41 000–56 000 simb/s = 1,05–1,4× Windows**. Estimare; abia S3 măsoară.
- **Cerere: S3 (pasul pe 8 biți întreg) cu cererea de viteză înaintea fiecărui grup de lansări**, apoi rândul cu martorul v10 în aceeași pornire.

## os-544 — ordinea inversă proj → fc → qkv, cu cererea de viteză (`--q8-s2-invers`, 13:27–13:51, `ciclu-auto-20261201-1351.txt`)
- 3 / 3 cereri acceptate, 36 / 36 aceiași biți, **fără oprire termică**.
- qkv 0,993 / fc 1,231 / proj 1,217 ms — identic cu os-543 în ordinea normală → timpii nu depind de ordine; cu ceasul ținut sus, toate trei sunt rapide. Diagnosticul e închis.
