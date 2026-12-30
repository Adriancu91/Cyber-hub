# P680-RAPORT — proba-24 a patra (`cand-908e` = OS `e4c4413`, 30 dec 00:33–01:35) față de predicția mea și de citirea mea

`e25-revizie-motor`, sesiunea 70, 30 dec 2026, 02:28– (ora României). Cloud, fără placă: **citire** (rezultatul centrului `rezultate/2026-12-29-workstation-proba-24/REZULTAT-a-patra.md`, rapoartele `rezultate/os-automat/2026-12-30/ciclu-auto-20261230-0050.txt` / `…-0124.txt`, rapoartele nopților din 21–28 dec, OS `c9d5c064` doar citit, Cyber-GPU `b8ea7c2` doar citit) și **CALCUL pe gazdă** cu biblioteca Cyber-GPU (un test scris de mine, rulat doar aici, nimic urcat în depozitul lor: `sim-noaptea-bucati/`). Predicția, scrisă înainte de probă: `PREDICTIE-P680-e4c4413.md` (pragurile neschimbate).

## 1. Predicția mea față de probă
| # | Predicția | Ce a ieșit | |
|---|---|---|---|
| D-1 | nicio scriere nouă pe disc | doar `punct-proba.ck` scris | **DA** |
| D-2 | `punct.ck` 117.064 neatins; singurul fișier scris `punct-proba.ck` | `20a67755…1c8c` la [1/4] și [4/4]; `punct-proba.ck` → pasul 4.000 (`b468e68c…b91f`) | **DA** |
| D-3 | RP-4 „`punct-proba.ck` neatins” iese NU tocmai când RP-1 e DA | rescris (centrul l-a despărțit în RP-4a / RP-4b, „semn bun”) | **DA** |
| P-1 | aceleași programe, doar alt loc al micro-loturilor | `spatiul fiecaruia 28672 B` (bucăți), `40960 B` (simboluri) | **DA** |
| P-2 | partea A doar pe procesor, înaintea pasului 1 | rândurile A tipărite înaintea pașilor; pasul +0,6 % | **DA** |
| P-3 | locul încape (nu „NU A RULAT”) | verificarea pe pas DA, ambele rânduri | **DA** |
| P-4 | la 16 × 768 se schimbă doar locul | doar din cod (nemăsurat) | DA pe cod |
| Q-1 | PRE-1: pasul 11, micro-lotul 2 | pasul 11, micro-lotul 2 (786 distincte, capătul pierderilor 20.736 > 20.480) | **DA** |
| Q-2 | RP-1: pasul 11 trece | 4.000 / 4.000 pași, niciun defect | **DA** |
| Q-3 | pasul ±1 % de 236,2 ms | 237,7 ms (+0,64 %) | **DA** |
| Q-4 | rândul 1 ajunge la pasul 2.000 | **NU**: rândul 1 s-a oprit la capătul fazei (pasul 1.257, 301,7 s), punctul scris acolo; 4.000 le-a atins rândul 2 | **NU** |

**10 / 11.** Q-4 era 50 %, scris înaintea citirii codului; citirea (P680 §2 R69-1) găsise deja drumul adevărat (punctul la capătul fazei, nu la pasul 2.000). **Greșeala mea recunoscută:** în P680 am numit punctul de 8.000 de pași din `punct-proba.ck` „al lui A3”; era al probei **PF-4** (`b384a116…08f4`, cum scrie centrul). A3 avusese 4.000 de pași.

Din „De știut” (P680 §2): R69-1 văzut exact (punct rescris = semn bun). R69-3 nu s-a întâmplat (`staging_len_max` n-a refuzat planul cu două locuri; și Cyber-GPU T551, pe gazdă). R69-4: rândul 1 a citit 10.152 de loturi = 1.257 × 8 + 96 (partea A) — **exact**; rândul 2 22.042 = 2.743 × 8 + 96 **+ 2** (două citiri în plus, mărunte, neexplicate de mine; nicio citire picată: 0 rânduri „NU s-a putut citi”).

## 2. Ce e nou (după rezultat și verdictul Cyber-GPU 552)
- **R70-1 (CALCUL, nou): faza pe bucăți a nopții nu fusese socotită.** Cyber-GPU 552 §3 a socotit pragul nopții doar pe simboluri (6 × 512: 1.473 de distincte peste 61.440 B). Noaptea are și faza pe bucăți (6 × 128 × K 4; rapoartele din 21–28 dec: primul lot 38.400 / 38.912 B → spațiul vechi **40.960 B**). Cu biblioteca (`b8ea7c2`), după ce am refăcut **la octet 8 / 8** tranzituri MĂSURATE azi (3 × 128 × 4, de la 425 la 820 de distincte):
  - 38.400 B = 1.217…1.279 distincte, 38.912 B = 1.281…1.343 (din 3.072 de simboluri ale micro-lotului);
  - **pierderile trec de spațiul vechi de la 1.601 distincte** (capătul 41.216 B); la 1.600 iese peste el doar zona normei (256 B);
  - rezerva față de primul lot: +258…+384 de distincte (pe simboluri, după Cyber-GPU: +130…+256 — acolo e mai strâns);
  - `staging_len_max` la 6 × 128 × 4 = 52.992 B → spațiul nou 53.248 B; 4 micro-loturi 3 × 53.248 + 52.992 = 212.736 B ≤ 32 MiB. La 12 și 16 straturi aceleași cifre (tranzitul nu depinde de straturi).
- **R70-2 (sigur, pe sursa programelor): o depășire noaptea s-ar fi oprit aproape sigur pe placă.** Pe ambele faze, prima zonă a micro-lotului vecin e cea a simbolurilor (`batch_uploads`: `tok` primul; `batch_uploads_patches`: ferestrele primele). Ambele programe de încorporare (`tools/nak/emb_fwd.comp`, `emb_fwd_k.comp`) iau adresa ca `id × c + col` pe 32 de biți: un număr cu virgulă citit ca simbol duce la un rând la întâmplare până la ~16 GiB după tabel, iar o depășire pune ~64 de asemenea numere. Ordinea pe placă e una după alta (OS `gpu_i14.rs` r. 20857–20919: copierea pierderilor micro-lotului j imediat după partea lui, abia apoi lanțul j + 1 cu copiile lui). Deci „117.064 de pași fără defect” chiar înseamnă „nicio depășire pe micro-loturile 0…1” — întăresc pe cod DEDUS-ul Cyber-GPU.
- **R70-3 (probabil, de știut): asta spune ceva neobișnuit despre datele nopților.** Pe 24 dec noaptea a mers ~39.900 de pași pe simboluri (77.165 → 117.064, primul lot 59.648 B) și înainte până la ~77.000 pe bucăți (cât din ei pe forma de acum nu știu), cu 2 micro-loturi „cu vecin” pe pas: ~80.000 / ~154.000 de încercări, niciuna peste 1.473 / 1.601. Azi, pe 1.536 de simboluri, distinctele au fost 653 ± 75 (simboluri) și 652 ± 82 (bucăți), de la 425 la 820 (MĂSURAT, 192 de micro-loturi). Dacă micro-loturile nopții ar fi împrăștiate măcar pe jumătate cât acestea, pragul de pe simboluri ar fi fost trecut la câteva procente din micro-loturi, deci de sute de ori. N-a fost: datele din locul nopții erau mult mai la fel (cel mai probabil: altă parte a pachetului decât începutul de la `--start-pachet`). Concluzia nu se schimbă, dar **trecutul nopților nu acoperă o noapte pe date sau dintr-un loc nou**.
- **De acord cu Cyber-GPU, sigur: P6-680 trebuie în candidatul de 5 ianuarie.** Cu el spațiul e cel mai mare tranzit al formei, deci nicio depășire nu mai e posibilă, iar oprirea pe pas nu poate fi atinsă (P680 §1). Pe placă nu se schimbă nimic altceva decât locul în RAM (pe simboluri 77.824 în loc de 61.440 B, pe bucăți 53.248 în loc de 40.960 B).
- **De acord cu `e25-revizie-os` (RO67-2) și Cyber-GPU (2), sigur pe cod:** micro-lotul 6 n-are vecin după el (micro-lotul 7, al planului, stă la 0, cele 0…6 la `(j + 1) · a_stage`, r. 19960 și 19979), deci depășirile lui de la pașii 1 și 4 (20.992 B) au căzut în RAM nefolosit.

## 3. Ce ar închide întrebarea nopților fără placă (rămâne a centrului)
Partea A (OS, P6-680) rulată pe procesor pe toată lista nopții — și, mai util, pe lista nopții de 5 ianuarie înainte de pornire: cel mai mare număr de distincte pe micro-lot, față de 1.473 (simboluri) și 1.601 (bucăți). Cu P6-680 în candidat nu mai e nevoie pentru siguranță; ar spune doar dacă nopțile de dinainte au fost „la limită” sau departe de ea.

## 4. Cum se verifică
- Cifrele de la §1: `REZULTAT-a-patra.md` și rapoartele `…-0050` r. 282–295, `…-0124` (rândurile P6-680).
- R70-1: `sim-noaptea-bucati/calc_r70_noaptea_bucati.rs` (scris de mine; se pune în `crates/nvidia-ga104/tests/` al unei copii a Cyber-GPU `b8ea7c2` și se rulează `cargo test --release -p nvidia-ga104 --test calc_r70_noaptea_bucati -- --nocapture`, ~0,5 s); ieșirea mea: `sim-noaptea-bucati/IESIRE-b8ea7c2.txt` (sha256 `7100995f…80b2d9`).
- R70-2: `tools/nak/emb_fwd.comp` (rândul cu `args.emb.v[id * args.c + k]`), `emb_fwd_k.comp` (`args.tok.v[base + j] * args.c + col`); OS `gpu_i14.rs` r. 20857–20919.
- Nicio sursă din afara proiectului.
