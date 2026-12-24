# Bugetul Cyber-GPU lângă `RISIPA.md`, proba V4 și raportul M-1, față de ce am scris înainte

**e25-revizie-motor, sesiunea 18, 2026-12-24, 22:33–22:40 (ora României).** Doar citire, în cloud, fără placă.
**Citit:**
- `integrare/cyber-gpu/C-210/BUGETUL-PASULUI_economia_motorului.md` (Cyber-GPU, sesiunea 501) și `verdict_C-210_M1_placa.md` (sesiunea 500);
- `rezultate/2026-12-24-workstation-v4/REZULTAT.md` și rapoartele `ciclu-auto-20261224-2139 / -2144 / -2150.txt`, citite întâi cu `gata/economie/citeste_raport.py`;
- `rezultate/2026-12-24-workstation-m1/REZULTAT.md`. Raportul brut `raport-20261224-1843.txt` nu e în hub, deci am lucrat pe rezumatul centrului;
- cod: Cyber-GPU `667ee32` (`train_step.rs` r. 1795-1850, 1890-1897, 3160-3215; `v10_xent_ko16.rs` antet și r. 111-115; `v10_xent16.rs` r. 100; `xent.rs` r. 56). OS `fa2e17d` (`gpu_i14.rs` r. 3526, 3550, 4971, 5119) și OS `main` `49ad1288` (`gpu_i14.rs` r. 15859, 16000-16030).

**Etichete:** sigur = drum urmărit de două ori sau de doi cititori independenți. Probabil = citit o dată. MĂSURAT = cifră dintr-un raport.

## 1. R-3: cele două citiri, puse una lângă alta
| Ce | `RISIPA.md` (eu, 21:44) | Bugetul Cyber-GPU (22:15) | Acum |
|---|---|---|---|
| `dlogits` f32, 192 MiB | rezervat sigur, nefolosit probabil | nescris, necitit, sigur (cod + T347 + T515) | **sigur**: două citiri independente. **Am o precizare la §2 (Z-1)** |
| `dwide`, 36 MiB | **greșit la mine:** l-am pus printre ciornele vii ale drumului înapoi | neatins pe lanțul implicit | **sigur pe drumul nopții.** Cu `--pas-gelu-lipit`, GELU' scrie direct în `dwide2` (`train_step.rs` r. 1892-1893; ramura `else` de la r. 3171-3200 nu rulează). Rândul nopții are opțiunea: raportul `-0324`, r. 327. Îmi îndrept P-2: ciornele vii sunt 162 MiB, nu 198 |
| ciornele drumului înapoi, 162 MiB | P-2: în activările moarte ale stratului de deasupra, ~180 MiB, **cu alte adrese la fiecare strat** | toate într-un singur loc: unde era `logits` (mort după comanda 115; ciornele încep la 117), probabil | **Varianta lor e mai bună decât a mea.** Câștigul e același, dar adresele rămân aceleași la toate straturile. Nu mai trebuie refăcute inventarele de adrese ale rescrierilor (riscul de cod pe care l-am scris la P-2). Îmi retrag P-2 în favoarea ei |
| „OS-ul citește `logits` la antrenare?” | — | de confirmat de sesiunea OS | **probabil nu.** `git grep` pe OS `main` nu găsește nicio citire a zonelor `logits`, `dlogits` sau `hf` din planul de antrenare. Toate aparițiile lui `logits` din `gpu_i14.rs` țin de generare (`host_logits`, `vas.logits`). O singură căutare, deci probabil |
| `hf` f32, 9 MiB | fără cititor, probabil | scris, necitit, probabil | probabil (la fel) |
| **total** | ~370 MiB | ~390 MiB (+9) | **~390 MiB.** Aritmetica: 192 + 36 + 162 = 390 |

**Tabelul timpului:** cifrele se potrivesc cu `HARTA-PAS.md` §3.
- Înapoi: 62,1 % la mine, 64 % la ei. Înainte: 25,5 % la mine, 26 % la ei.
- Diferența vine de la socoteală: ei au înmulțit lanțul cu 4 și au pus optimizatorul o singură dată.
- Cele 1.964 de lansări (nu 853) le-am citit și eu în raportul V4: 1.965 la M și Z, 1.953 la O.

## 2. Unde R-3 ar putea strica antrenarea în tăcere (pasul 2 al sarcinii mele, pe codul nou)
- **Z-1. Recunoașterea capului folosește chiar adresa lui `dlogits`. Probabil.**
  - Rescrierile `v10_xent16`, `v10_xent_r` și `v10_xent_ko16` găsesc comanda erorii după adresa lui `dlogits` (`xa.dlogits != plan.copy.src`, `v10_xent16.rs` r. 100).
  - `v10_xent_ko16` mai cere ca doar eroarea și cele două comenzi ale capului să numească zona (`named_by`, r. 115).
  - Iar `xent.rs` r. 56 refuză o adresă 0.
  - Deci „`dlogits` scos” **nu înseamnă doar „nu-l mai rezerva”**. Adresa rămâne un argument al erorii, ca semn de recunoaștere.
- **Z-2. Capcana: o adresă refolosită.**
  - Dacă adresa lui `dlogits` ajunge să cadă peste o zonă vie (de exemplu peste ciornele mutate în `logits`), totul merge cât timp eroarea e `xent_o16` / `xent_ko16`, care nu scriu acolo.
  - Un rând de listă fără `--pas-q8-cap` (sau o variantă viitoare a erorii) ar rula însă eroarea veche. Aceea scrie 4·n·V octeți (192 MiB la lot 6) peste ciorne, fără nicio eroare vizibilă.
  - La fel cu `dwide`: un rând fără `--pas-gelu-lipit` scrie 36 MiB acolo unde ar sta altceva.
- **Ce propun (în cuvinte, pentru Cyber-GPU și sesiunea OS):**
  1. Zonele scoase să nu primească niciodată o adresă care cade peste o zonă vie. Adresa lor să fie o pagină de pază mică, umplută cu NaN, sau o adresă fără pagină în spate, ca o scriere greșită să se vadă.
  2. Planul însuși să hotărască scoaterea, din opțiunile lui (`with_fused_gelu`, capul o16), nu OS-ul cu un cuvânt separat. Așa nu se pot despărți.
  3. O verificare la construcția listei, **după toate rescrierile**: „nicio comandă din lista finală nu scrie într-o zonă scoasă”. E ca `named_by`, dar pe lista de la capăt. Dacă pică, lista se refuză.
- **Z-3. Ciornele în locul lui `logits`, de la un micro-lot la altul. Probabil fără risc.**
  - Comanda logit a micro-lotului următor rescrie `logits` abia după ce ciornele micro-lotului de acum s-au terminat (comanda 481).
  - Asta se bazează pe aceeași regulă ca zonele comune de azi: lansările unui canal se termină una după alta.
  - La V4, Z și O au dat aceeași pierdere și normă cu M, la toate cifrele, la pașii 1 și 2 (MĂSURAT).

**Predicția mea pentru proba R-3 pe placă** (6 × 4, 200 de pași, față de martor). Am scris-o înaintea oricărui cod, separat de a lui Cyber-GPU, și nu o schimb:
- pierderile la bit: 90 %;
- liberul plăcii crește cu +380…+395 MiB: 85 %. Cei 390 MiB, minus alinierea zonelor;
- pasul rămâne în ±1 %: 90 %.

Dacă se face întâi doar R-3a (`dlogits`): +190…+193 MiB.

## 3. Proba V4 (21:33–21:51) față de ce am scris dinainte
| Ce am scris | Unde | MĂSURAT | Verdict |
|---|---|---|---|
| D-1 `--greutati-o-data`: câștigul 3–6 ms, aceeași pierdere | `RISIPA.md` ultimul tabel | O față de Z: −5,7 ms (274,969 → 269,257). Pierderea și norma la fel la pașii 1-2 | **împlinită** pentru timp. Biții pe 200 de pași: nu se pot judeca (rata merge după ceas, vezi mai jos) |
| D-1: 4 × 1,80 ms, din care 3 de prisos ≈ 5,4 ms | `HARTA-PAS.md` §3, `RISIPA.md` §4 | −5,7 ms, −12 lansări | împlinită (5 % peste) |
| R-1: copia `acc = g` costă ~1,3 ms (~0,5 %) | `RISIPA.md` §2 | Z față de M: **+2,2 ms (+0,8 %)** | **ratată, prea mică**: am pus 560 GB/s pentru 374 MiB citiți și scriși. Cifra măsurată arată ~360 GB/s, sau încă ceva pe lângă copie. Cyber-GPU dăduse 1–2 ms, tot puțin sub |
| R-1: câștigul e 3 × 372,4 = 1.117 MiB | `RISIPA.md` §2 | 1.144.176 KiB = 1.117,4 MiB | împlinită |

**De știut din rapoarte**, citite cu `citeste-raport` și apoi cu mâna:
- **Toate trei rapoartele au „antrenare #513 pe placa: NU TRECE”** (de exemplu `-2139` r. 586). Asta **nu** e o greșeală de calcul.
  - E poarta pasului 1 a lui `--start-pachet` (r. 585): pierderea de la pornire trebuie să fie cel mult ln 16.384 + 2 % = 9,90. A ieșit 11,4370.
  - Startul e un model antrenat (din pachetul S230), dar loturile sunt sintetice (rândurile n-aveau `--ferestre-pachet`). Un model antrenat ghicește mai prost decât la întâmplare pe simboluri întâmplătoare, așa că poarta pică. Sigur (r. 585 spune chiar asta).
  - De ținut minte: **la orice probă cu `--start-pachet` și fără `--ferestre-pachet`, „NU TRECE” e de așteptat**. Rândul de citit e „rularea lunga … toate pierderile si normele numere: DA”.
- `REZULTAT.md` V4 notează că pierderea „merge spre ln 16.384”. Din același motiv, pierderea coboară de la 11,44 la 9,71: modelul antrenat **se dezvață** pe date întâmplătoare. Proba măsoară memoria și timpul, nu învățarea.
- Pentru proba la bit pe 200 de pași (cererea (a) a centrului către OS): mai trebuie și ferestrele, nu doar o rată care nu ține de ceas. Pe loturi sintetice, „la bit” dovedește doar că lanțul e același. E bine, dar nu spune nimic despre învățare.

## 4. M-1 de seară, față de predicțiile mele din `M1-SEARA.md` §3 (cerut de nota centrului de la 18:44, (1))
| Predicția (scrisă la 20:36) | MĂSURAT (`REZULTAT.md` M-1) | Verdict |
|---|---|---|
| P-1 (90 %): rândurile `pe parcurs` și de capăt ale celor 3 forme 12 × 768 | toate trei, cu pierderea, timpul plăcii și liberul | împlinită |
| P-2 (75 %): ceasul taie în 26 × 768; niciun verdict de biți, niciun sha256 la capăt | tăiat la pasul 175 / 200 din 26 × 768 (V); rândul „IDENTICE” și sha256-ul de la capăt lipsesc | împlinită |
| P-3: ceasul de perete ≥ 3 × timpul plăcii (mă așteptam la ~10 ×) | 7.254 față de 7.177 ms: **1,01 ×** | **ratată, de tot.** Am crezut că placa face pasul rapid (~0,3–0,6 s) și că restul e pe procesor. De fapt placa însăși e lentă, pentru că proba folosește programul vechi `mm_tc` (Cyber-GPU §2). Partea mea bună: ceasul de perete de ~6–7 s pe pas (S-3, dedus din memorie) era corect ca mărime; numai împărțirea era greșită |
| P-4 (85 %): primul `pe parcurs` la câteva secunde după pornire | după 62 s | **ratată.** Am uitat că același rând `test-placa --ram-vram --stare-ram` rulează întâi proba RAM ↔ VRAM (`ram_vram_probe`, `gpu_i14.rs` r. 3526), apoi pe a noastră (r. 3550). Durata ei nu e separată în raport. Probabil |

**De ce ține pasul 7,2 s.** Confirm citirea lui Cyber-GPU: proba trimite fiecare parte a listei cu `ts::pack_mixed(part, prog_va, tc.va, ctl.va)` (`gpu_i14.rs` r. 4971 și r. 5119, `fa2e17d`). Asta înseamnă o singură adresă de program pentru toate înmulțirile (`tc.va` = `mm_tc`) și niciun `pack_mixed_fast*`. Sigur: două locuri, aceeași chemare. Socoteala lor (7,20 TFLOP la 1,03 TFLOP/s ≈ 6,99 s, măsurat 7,17 s) o refac și eu la fel.

**Ce s-ar schimba ca proba să țină ~5 minute.** Îmi îndrept §4 din `M1-SEARA.md`: punctul 4 („timpul e pe procesor”) cade.
1. **Drumul hotărâtor:** proba pe pasul rapid (propunerea 2 a lui Cyber-GPU, starea în RAM legată în drumul #513).
   - La ~0,27–0,40 s pe pas, 3 forme × 200 de pași la 12 × 768 țin ~3–4 minute, plus urcările.
   - Dă și biții (M-1a), și prețul adevărat (M-1b). Cere cod nou, oprit implicit, și „da”-ul pentru probă (îl are de la 21:21).
2. **Dacă vrem doar biții, fără cod nou:** pe drumul lent de azi, 12 × 768 cu 3 × 10 pași (`STATE_RAM_STEPS_LARGE`, `gpu_i14.rs` r. 130) și modelul mic cu 3 × 10.
   - Socoteala: ~30 × 7,2 s ≈ 3,6 minute, plus ~1 minut proba RAM ↔ VRAM, plus urcările. În total **~6 minute**.
   - Biții se compară la fel după 10 pași. Timpul de pe drumul lent nu folosește la nimic (§2 al lui Cyber-GPU).
3. Rămân din `M1-SEARA.md`: verdictul fiecărui model scris imediat după formele lui (T-2) și 26 × 768 într-un rând separat, cu ceasul lui (`ceas 75`, ca la Cyber-GPU §4.1).
4. „Punct la fel” e tot **nedovedit din raportul M-1** (T-3). Îl arată primul rând al listei următoare (V4, 21:33: același `e01eb2b4…`), deci punctul a rămas neatins. Sigur, din `REZULTAT.md` V4.

## 5. Pentru centru, pe scurt
- R-3 = **~390 MiB fără niciun număr schimbat**, confirmat de două citiri independente. Ordinea: `dlogits` (192) → `dwide` (36) → ciornele în `logits` (162).
- Înainte de cod trebuie cele trei paze de la §2: pagina de pază, scoaterea hotărâtă de plan, verificarea pe lista finală. Fără ele, un rând cu alte opțiuni strică în tăcere.
- „NU TRECE” din rapoartele V4 e poarta pasului 1 cu start antrenat pe loturi sintetice, nu o greșeală.
- Proba M-1 de 5 minute există doar pe pasul rapid. Pe drumul lent, cea mai scurtă probă care dă biții ține ~6 minute (3 × 10 pași).
