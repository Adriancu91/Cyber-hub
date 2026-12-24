# Vânătoarea de risipă — citirea independentă a reviziei de motor (nota centrului de la 21:18)

**e25-revizie-motor, sesiunea 17, 2026-12-24, 21:38–21:45.** Am citit doar cod și rapoarte, în cloud, fără placă. Nu propun nicio schimbare de numere, doar ce se ține sau se face de două ori.
**Forma:** forma nopții, 12 × 768, lot 6 × 512, adunare pe 4 micro-loturi, rândul A2 (`--pas-q8 … --adunare-loturi-4 --rata-kronos --faza-bucati`).
**Citit:**
- raportul `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-2102.txt`, r. 217-261;
- Cyber-GPU `bed4c46`: `train_step.rs` (`build_cap` r. 1695-1850, pasul r. 3030-3145), `grad_accum.rs` (antetul, r. 139-140, 286-340), `q8_train.rs` (antetul), `v10_head.rs` r. 90-100, `xent_o16.rs`, `v10_xent_o16.rs`, `emb_back.rs`, `kronos_layer.rs`, `kronos_model.rs`;
- OS `be9219b`: `gpu_i14.rs` r. 15240-15320 (`ChainZones`), r. 17900-17950;
- Kronos (`cyberspace`, `main`): `unelte/inferenta_bruta.py` r. 192-218, `module/model_gpt.py` r. 560-584 și 638-657;
- lucrările noastre de dinainte: `HARTA-PAS.md`, `MEMORIA.md`, `VITEZA.md`.

**Etichetele:** **MĂSURAT** = cifră dintr-un raport. **CALCUL** = aritmetică pe forma modelului. **sigur** = drum urmărit de două ori în cod. **probabil** = citit o dată sau dedus.

## Pe scurt
1. Tabelul centrului e bun, cu două mici îndreptări. Lipsesc ~13 MiB între arenă și zona pe 8 biți. „Liberul ≈ 907” conține și rezerva de 256 MiB, pe care OS-ul n-o dă. Vezi §1.
2. **R-1:** de la un micro-lot la altul nu trebuie să trăiască **nimic** din cele 7 zone ale lanțului. Doar `acc` (în arenă) trece de la unul la altul. Copiile s-au făcut din prudență și pentru că micro-lotul 0 scria în `acc`, nu din nevoie. `--zone-comune` (P6-600) e răspunsul corect. Vezi §2.
3. **Găsit nou (R-3): `dlogits` f32, 192 MiB în arenă, nu e scris și nu e citit de nimeni pe drumul nopții** (probabil). Are loc rezervat, dar a rămas gol de când eroarea a trecut pe `xent_o16`. În plus, ~180 MiB din „ciornele” drumului înapoi pot sta în activările stratului de deasupra, care nu mai sunt vii atunci. Împreună: **~370 MiB, fără niciun număr schimbat**. Vezi §3.
4. **De două ori într-un pas:** copiile int8 și f16 ale greutăților se refac la fiecare micro-lot (4 × pe pas, ~5,4 ms risipiți, ~2 % din pas). Asta e deja `--greutati-o-data`, încă neprobat. Copiile W și Wᵀ pe 8 biți **par** dublură, dar nu sunt: au alte scări, iar unirea lor ar schimba numerele. Vezi §4.
5. **R-5:** pe placă, OS-ul **nu** reface contextul. Ține cheile și valorile fiecărui strat (sigur, din bibliotecă). La Kronos, motorul `inferenta_bruta` le ține și el, dar **după 512 simboluri reface tot contextul la fiecare simbol**. `ModelGPT.genereaza` (PyTorch) reface tot contextul mereu. Vezi §5.
6. **Matricea de vocabular e comună** intrării și ieșirii (sigur). Gradientul ei: capul scrie, apoi `emb_back` adună peste. Vezi §6.

## 1. Tabelul de memorie al centrului (`ECONOMIA-MOTORULUI.md` §1), verificat pe rândurile raportului `-2102`

| Rândul centrului | MiB | Ce scrie raportul | Verdict |
|---|---|---|---|
| liber la pornire | 7.474 | r. 222: `VRAM liber 7474 MiB` | bine (MĂSURAT) |
| arena | −5.064 | r. 222: `arena aleasa 5064 MiB`; r. 217: arena fără `acc` = 4.689 | bine. 4.689 + 373 (`acc`) = 5.062, plus aliniere |
| *(lipsește)* | **−13** | r. 222: zona lansărilor 2.956 KiB; colsum împărțit: zona de lucru 1.320 KiB după arenă (r. 223); restul ~9 MiB necunoscut. **r. 254: `VRAM liber inainte 2397 MiB`**, deci nu 2.410 | **îndreptare:** 7.474 − 5.064 = 2.410, dar raportul are 2.397 |
| zona pe 8 biți | −181 | r. 254 | bine |
| copiile pe 16 biți | −124 | r. 255: 29.884.416 B = 28,5 MiB; r. 256: 96 MiB | bine. Cei 28,5 MiB sunt exact tabelul simbolurilor în f16 (16.384 × 768 × 2) + ieșirea LayerNorm-ului final în f16 (3.072 × 768 × 2), CALCUL |
| tabelele wq / wqa / cst / pmax | −67 | r. 257-260: 7.780 + 19.544 + 26.100 + 14.984 KiB = 66,8 MiB | bine |
| adunarea: 3 copii × 372 | −1.117 | r. 261: `3 copii ale zonelor lantului, 381392 KiB fiecare`; `VRAM liber inainte 2024 MiB` | bine: 3 × 372,45 = 1.117,4 |
| rămâne liber | ≈ 907 | 2.024 − 1.117 = 907 | cifra e bună, dar socoteala centrului dă 921 (îi lipsesc cei 13 MiB de mai sus). **Din cei 907, 256 sunt rezerva ținută de OS** (r. 222: `rezerva pastrata >= 256 MiB`). Pentru planuri noi rămân **~651 MiB** |

**De știut, tot din rânduri:** zonele lanțului (prima copie) = 181 + 28,5 + 96 + 7,6 + 19,1 + 25,5 + 14,6 = **372,4 MiB**, adică exact cele 381.392 KiB ale unei copii (CALCUL). Deci rândurile 181 / 124 / 67 din tabelul centrului **sunt** prima copie a zonelor. În total sunt 4 copii, nu 3 + „altceva”. Sigur.

**Arena de 4.689 MiB, bucată cu bucată** (CALCUL din `build_cap`, r. 1735-1830; lot 6 × 512 = 3.072 de rânduri; f32):

| Bucata | MiB | Câte |
|---|---|---|
| w, g, m, v (98.032.128 × 4 B fiecare) | 4 × 374 = 1.496 | o dată |
| șirul rezidual x (x0 + x_mid, x_out pe strat) | 25 × 9 = 225 | — |
| pe strat: h1 9 · qkv 27 · **P 72** · att 9 · h2 9 · u 36 · act 36 | 198 × 12 = 2.376 | 12 straturi |
| ieșirea LayerNorm-ului final `hf` | 9 | o dată |
| **logits 192 · dlogits 192** | 384 | o dată |
| ciornele drumului înapoi: dx 2 × 9 · dtmp 9 · dwide 36 · dwide2 36 · dqkv 27 · **dS 72** | 198 | o dată |
| restul (lotul, listele de segmente, mediile LN, pierderile, `part`, `res`) | < 1 | — |
| **Suma** | **4.688** | raportul: 4.689 (r. 217) |

Socoteala mea se potrivește cu raportul la 1 MiB. Sigur, pentru forma planului. Cu `acc` arena ajunge la 5.064.

## 2. R-1: de ce are fiecare micro-lot copia lui de zone, și ce trebuie să trăiască între ele
- **De ce există copiile.** Sunt 9 câmpuri, din care 7 zone folosite la noapte (`csw` și `wsf` lipsesc). Comentariul din OS spune motivul (`gpu_i14.rs` r. 15242-15244): „each on its own copy (Cyber-GPU did not verify sharing them between chains)”. Al doilea motiv: micro-lotul 0 rula pe alt plan (`pa.g = acc.acc`, r. 19415), deci cu alte tabele, iar tabelele țin adresele zonelor lor (`ChainTables`, r. 15258-15261). Deci copiile au venit din **prudență** și din **planul diferit al micro-lotului 0**, nu dintr-o nevoie a calculului. Sigur.
- **Ce e în zone și cât trăiește** (din `q8_train.rs` antet, r. 14-17, `v10_head.rs` r. 94, rândurile raportului):

| Zona | MiB | Ce ține | Trăiește peste micro-lot? |
|---|---|---|---|
| zona pe 8 biți (`q8`) | 181 | copiile int8 W și Wᵀ ale greutăților (162) + ciorna produselor (`qa`/`sa`/`qb`/`sb`/`part`) | **nu**. Copiile greutăților au **același conținut** la toate 4 micro-lotul, pentru că greutățile se schimbă abia la optimizator. Ciorna e refolosită „by every product in order” chiar în interiorul unui lanț |
| copiile f16 v10 | 28,5 | tabelul simbolurilor în f16 (același la toți 4) + `hf` în f16 (al micro-lotului) | nu |
| dY f16 al capului | 96 | copia f16 a gradientului eroarii, citită de cap-dW și cap-dX ale aceluiași micro-lot | nu |
| `-wq` | 7,6 | tabelul + maximele parțiale ale copiilor greutăților | nu (refăcute) |
| `-wqa` | 19,1 | perechile dX / dW: copiile int8 ale lui dY și X, strat cu strat | nu (ciornă) |
| `-cst` | 25,5 | sumele parțiale pe coloane | nu (ciornă) |
| `-pmax` | 14,6 | maximele parțiale ale producătorilor | nu (ciornă) |

- **Ce trebuie să treacă de la un micro-lot la altul:** doar `acc` (în arenă, 373 MiB) și pierderile pe rând ale fiecărui micro-lot. Pierderile se copiază afară imediat după partea lui (r. 19454). Nimic din cele 7 zone. Probabil (o singură citire a fiecărei zone; drumul `acc` l-am urmărit de două ori, deci acolo sigur).
- **De ce împărțirea zonelor e sigură în ordinea de azi:** lanțul **deja** refolosește aceeași ciornă la toate produsele lui, unul după altul. Bazează-se deci pe faptul că o lansare termină înainte să înceapă următoarea care scrie același loc. Zonele comune cer exact aceeași regulă, doar peste granița dintre micro-loturi. Probabil.
- **Câștigul:** 3 × 372,4 = **1.117 MiB**. Costul: o copie `acc = g` de 374 MiB (~1,3 ms, ~0,5 % din pas; DEDUS la ~560 GB/s citit + scris). E deja scris (P6-600 / C-205) și e pe placă de la 21:26. **Proba care îl dovedește:** pierderile celor 200 de pași la bit cu martorul fără zone comune, plus rândul `copii ale zonelor NU se mai fac (… KiB VRAM ramasi liberi)` (r. 17907).

## 3. R-3: zonele arenei, cât trăiesc, și perechile care nu se întâlnesc
**Ordinea lansărilor într-un micro-lot** (`train_step.rs` r. 3030-3145):
1. intrarea;
2. straturile 0…11 înainte;
3. LayerNorm-ul final;
4. **logit** (capul);
5. **eroarea** (`xent_o16`);
6. **cap-dW**, apoi **cap-dX**;
7. LayerNorm-ul final înapoi;
8. straturile 11…0 înapoi;
9. `emb_back`;
10. adunarea (`acc = acc + g` sau `g = acc + g`);
11. la ultimul micro-lot: norma și optimizatorul.

| Zona | MiB | Vie de la … până la … |
|---|---|---|
| w | 374 | tot pasul |
| g | 374 | de la cap-dW (primul care scrie) până la adunare / optimizator; **moartă cât merge drumul înainte** al fiecărui micro-lot |
| m, v | 748 | doar la optimizator (sunt starea între pași) |
| `acc` | 374 | de la micro-lotul 0 până la ultimul |
| x, h1, qkv, P, att, h2, u, act ale stratului l | 216 pe strat | de la drumul înainte al stratului l **până la drumul înapoi al aceluiași strat**; după el, moarte |
| `hf` | 9 | de la LN final înainte până la cap-dW |
| **logits** | 192 | **de la logit până la eroare**; după eroare, moartă |
| **dlogits f32** | 192 | **niciodată** pe drumul nopții, probabil: vezi P-1 |
| ciornele înapoi (dx, dtmp, dwide, dwide2, dqkv, dS) | 198 | de la cap-dX (dtmp) până la stratul 0 înapoi; moarte pe drumul înainte |

**Perechile care nu se întâlnesc în timp** (fiecare: cât aduce, pe ce mă bazez, proba):
- **P-1. `dlogits` f32 nu mai are niciun cititor și niciun scriitor: −192 MiB, niciun număr schimbat.**
  - Pe ce mă bazez:
    - `xent_o16.rs` antet: „the f32 `dlogits` is not written … nothing reads `dlogits` f32 (inventory T347), so the 4·n bytes … (lot 6: 201 MB) are dropped”;
    - `v10_xent_o16.rs` r. 5-7: capul citește copia f16 la ambele produse;
    - rândul nopții are `--pas-q8-cap`, care pune `v10_xent16` + `v10_xent_o16` (raportul `-0007`, explicația lui `--pas-q8-cap`);
    - dar `build_cap` încă rezervă `dlogits` (r. 1810), iar arena de 4.689 MiB îl conține (§1).
  - **Rezervat: sigur. Nefolosit: probabil.** Inventarul T347 e în SIMULARE, pe lot 2 / 6. Faza pe bucăți trece prin `v10_xent_ko16`, care spune la fel (antet r. 6-8), dar acolo am citit doar antetul.
  - Mai mult: copia dY f16 (96 MiB) stă azi în zonele lanțului. Ar încăpea **în** locul lui `dlogits` (192 ≥ 96). Fără zonele comune ar aduce 4 × 96 = 384 MiB în loc de 192.
  - **Proba (fără cod nou pentru calcul):** la urcarea arenei, locul lui `dlogits` se umple cu NaN (0x7FC00000) în loc de zero. Apoi se rulează 200 de pași.
    - Predicția: pierderile ies la bit cu martorul, iar la sfârșit locul are tot NaN.
    - Dacă vreo lansare l-ar citi, pierderea s-ar strica de la primul pas. Dacă vreuna l-ar scrie, NaN-ul ar dispărea.
    - Se face întâi în SIMULARE, apoi o probă scurtă pe placă.
- **P-2. Ciornele drumului înapoi pot sta în activările stratului de deasupra: −~180 MiB, niciun număr schimbat.** Probabil.
  - La drumul înapoi al stratului l, activările straturilor l+1…11 sunt deja moarte. Fiecare are 198 MiB, iar ciornele au 198 MiB.
  - Pentru stratul 11 (și pentru cap-dX / LN final), ciornele ar sta în locul lui `logits`, mort după eroare (192 MiB) sau în `dlogits` (P-1).
  - Ce trebuie să rămână pe loc: `dx` (2 × 9 MiB). Gradientul trece prin el de la un strat la altul. Restul (dtmp 9, dwide 36, dwide2 36, dqkv 27, dS 72 = **180 MiB**) se poate muta.
  - Pe ce mă bazez: ordinea din `train_step.rs` r. 3131-3145 (ciornele sunt aceleași adrese la toate straturile) și `build_cap` (fiecare strat are locul lui).
  - Riscul: mediu în cod, nu în numere. Adresele ciornelor ar fi altele pe fiecare strat. `q8_train` și celelalte „finish” rescriu QMD-urile pe loc și au inventare de adrese, care ar trebui refăcute.
  - **Proba:** în SIMULARE, aceleași pierderi la bit pe 200 de pași. Plus o santinelă (NaN) în ciornele vechi, ca la P-1. Apoi `kt` pe placă.
- **P-3. `logits` (192) și `g` (374) nu se întâlnesc într-un micro-lot**, dar împărțirea lor **nu e sigură**.
  - `g` e moartă pe tot drumul înainte. `logits` e vie doar de la logit până la eroare, înainte de primul scriitor al lui `g` (cap-dW).
  - **Capcana, care ar strica învățarea fără nicio eroare:** în faza pe bucăți, rândurile lui `emb_pozitie` de dincolo de lungimea lotului nu sunt scrise de nimeni. Ele trebuie să rămână zero, în `acc` și în `g` (`grad_accum.rs` r. 139-140; `emb_back.rs` r. 6-7: „g's rows ≥ T are left to the driver (zeroed)”).
  - Dacă `logits` ar sta în `g`, rândurile acelea ar primi resturi. AdamW ar mișca apoi poziții pe care nimeni nu le folosește, ceea ce schimbă modelul în tăcere.
  - Deci P-3 se face doar dacă și rândurile acelea se pun la zero la fiecare pas. Cum P-1 + P-2 aduc aproape același lucru fără capcana aceasta, **nu o propun**. Probabil.
- **P-4 (de la R-4, ca legătură; nu e risipă curată).** Unele mărimi țin doar o funcție a altora: act = GELU(u), 36 MiB × 12 = 432; h1 / h2 = LN(x) cu media și abaterea deja ținute, 18 MiB × 12 = 216.
  - Refăcute în drumul înapoi cu **același program**, ar da aceiași biți (GELU și LN sunt deterministe aici).
  - Costă însă timp: o trecere în plus pe element, pe strat (DEDUS +1…+3 % din pas). Asta e alegerea „memorie contra timp” a lui R-4, nu o dublură. Se decide cu tabelul R-3 al lui Cyber-GPU.
- **Mic:** `hf` f32 (9 MiB) pare fără cititor după ce capul citește copia f16 (`yh`). LN înapoi cere x, media și abaterea, nu ieșirea. Probabil; se verifică cu aceeași probă cu NaN.

**Suma, fără nicio schimbare de numere:** P-1 + P-2 ≈ **370 MiB** din arenă. Peste cei 1.117 MiB ai zonelor comune, asta face **~1.490 MiB**, deci trece ținta de 1.000 MiB din `ECONOMIA-MOTORULUI.md` §4 (CALCUL). Ce rămâne nedovedit: P-1 pe placă (inventarul e din SIMULARE) și efortul de cod la P-2.

## 4. Ce se calculează sau se ține de două ori într-un pas
| # | Ce | De câte ori | Cât costă | Sigur / probabil | Stare |
|---|---|---|---|---|---|
| D-1 | Copiile int8 W↔ / W↕ᵀ ale greutăților (`q8_wmax` + `q8_wscale` + `q8_wq`) și `f16_copy` a tabelului de simboluri, refăcute la **fiecare** micro-lot, deși greutățile nu se schimbă în pas | 4 × pe pas, 1 ajunge | ~5,4 ms din ~273 = **~2,0 %** (CALCUL din `HARTA-PAS.md` §3: 4 × 1,80 ms, 3 de prisos) | sigur (lanțul A al fiecărui micro-lot e lanțul întreg până la tăietură, `gpu_i14.rs` r. 19400-19460) | **deja scris:** `--greutati-o-data` (P6-600), oprit implicit, încă neprobat pe placă. Proba: aceleași pierderi la bit, −9 QMD pe pas (QEMU), ~−5 ms pe pas pe placă |
| D-2 | `g` ca loc separat + 3 adunări (`acc = acc + g` × 2, `g = acc + g`) | 3 treceri peste 374 MiB | ~6,3 ms, ~2,3 % (DEDUS, `HARTA-PAS.md` §3) și 374 MiB | probabil | ideea „adunarea în coada produselor” (`VITEZA.md` locul 5, `MEMORIA.md` (d)); cere ordinea adunării ca la Kronos, deci întâi oracolul |
| D-3 | Copia W↔ (scări pe rând) **și** W↕ᵀ (scări pe coloană) a fiecărui Linear: 2 × 81 MiB | 2 copii | 162 MiB | sigur că sunt două (`q8_train.rs` r. 14-15) | **nu e dublură:** cele două au alte scări (Kronos Q3 rotunjește înainte pe rând, la dX pe coloană). O singură copie ar schimba numerele. Nu se atinge fără A / B |
| D-4 | X rotunjit la int8 de două ori: înainte (`ln_fwd_q8` → `qa`) și înapoi, pentru dW (`-wqa`, din f32) | 2 × pe strat | parte din ~10 ms (`HARTA-PAS.md` C) | probabil | **nu e dublură curată:** pentru dW suma e pe rânduri, deci scara e pe coloană; înainte e pe rând. Altă rotunjire, la fel ca D-3 |
| D-5 | `dlogits` f32 | 0 × (P-1) | 192 MiB ținuți degeaba | probabil | §3 P-1 |
| D-6 | `logits` f32 și dY f16 | 1 × fiecare | — | — | nu e dublură: dY e altă mărime |

Ce **nu** am găsit (căutat):
- maxime sau sume refăcute într-un pas: norma o dată pe pas; maximele perechilor o dată pe pereche, deja mutate în producători (`-pmax`);
- softmax-ul atenției ținut **și** refăcut: P e ținut, `attn_p` nu se lansează la noapte (planul nu e `new_p_only`), deci se face o dată.
Probabil.

## 5. R-5: la răspuns, se reface tot contextul la fiecare simbol nou?
- **OS, pe placă: nu.** Fiecare strat ține cheile și valorile pozițiilor de dinainte. Simbolul nou rulează o singură poziție: 88 de lansări pe simbol la #513, rândul `kt lista … 88 lansari pe simbol` din `-2102` r. 138.
  - În bibliotecă: `kronos_layer.rs` antet r. 1-3 („one new position (a decoding step) … `copy_b128` … the new key/value into the caches”) și `kronos_model.rs` r. 4 („each layer has its own weights and caches”). **Sigur.**
  - Ce n-am citit: ce face OS-ul după 512 simboluri (contextul plin) și cum trece textul dat (o poziție pe rând sau tot odată). La un text dat lung, trecerea lui tot odată ar fi un câștig la pornirea răspunsului. N-ar fi o refacere de context.
- **Kronos, motorul `unelte/inferenta_bruta.py` (`completeaza_simboluri`, r. 192-218): ține cheile și valorile cât încape contextul. Peste 512 simboluri reface tot contextul la fiecare simbol nou** (r. 206-209: „nu mai încape: de la capăt, pe ultimele context simboluri”). **Sigur** (urmărit de două ori).
  - Deci un răspuns care trece de 512 simboluri (text dat + răspuns) costă de la acel punct o trecere întreagă de 512 poziții pe simbol, în loc de una.
  - Tot acolo, cheile se lipesc cu `np.concatenate` la fiecare simbol (r. 108-111). Asta înseamnă o copie a întregului cache pe simbol: mică la 512, dar crește cu pătratul lungimii.
- **Kronos, `module/model_gpt.py` `genereaza` și `_genereaza_simboluri`** (r. 560-584, 638-657): **reface tot contextul la fiecare simbol** (`self.retea(idx[:, -ctx:], m)[:, -1, :]`), fără memorie de chei. **Sigur.**
  - Unde se folosește (examene sau mostre față de răspunsurile de conversație) n-am urmărit: **probabil** mostrele și examenele care cer text.
  - Aici e câștigul R-5 cel mai mare: la 200 de simboluri după un text de 100, ~300 de poziții refăcute pe simbol în loc de 1 (CALCUL: ~×100 operații pentru partea de straturi; în timp de ceas mai puțin, pentru că pe placa lui Kronos lotul mic nu umple placa).
  - Unealta cu memorie există deja (`unelte/viteza_scris_kv.py`, S142, cu testul „cu memorie = fără memorie”).
- **Proba (SIM-K, la e25-sim-a):** pe modelul mic, aceleași simboluri cu și fără memorie, plus timpul la 200 de simboluri. Peste context, de măsurat și varianta „fereastră care alunecă” față de „de la capăt”. Atenție: aceea **schimbă** simbolurile, deci intră doar prin regula lui Kronos.

## 6. Intrarea și ieșirea pe aceeași matrice de vocabular?
- **Da, sigur.**
  - Numărătoarea: 12 × 7.087.872 (strat) + 12.582.912 (16.384 × 768, `emb_token`) + 393.216 (512 × 768, poziții) + 1.536 (LN final) = **98.032.128**, exact rândul `98032128 greutati` din `-2102` r. 223. Nu rămâne loc pentru o a doua matrice de 12,6 M și nici pentru un bias al capului.
  - Codul: `train_step.rs` r. 3047, „The tied head: logits = hf · embᵀ (no bias)”, cu `self.t(w, 0)` = `emb_token`.
- **Cum se adună gradientul ei** (`train_step.rs` r. 3098-3106, `emb_back.rs` r. 4-9; sigur):
  1. **cap-dW scrie** (nu adună) dlogitsᵀ · hf, adică 16.384 × 768, direct în partea `emb_token` a lui `g`;
  2. la capătul drumului înapoi, `emb_back` (mod `Add`) **adună peste**, pentru fiecare simbol distinct din lot, suma rândurilor lui dx. Suma se face fără operații atomice, cu un singur fir pe sumă, în ordinea fixă a segmentelor, deci aceiași biți la fiecare rulare.
  - Fiecare element e deci (dW-ul capului) + (suma intrării): două numere adunate o dată.
  - La adunarea pe 4 micro-loturi, fiecare micro-lot face asta în `g`, apoi `acc` adună ce iese.
  - Pe drumul pe 8 biți, cap-dW e pe f16 cu sume f32 (`mm_tc_v10_tn`, scara S). Raportul `1/(S·n)` se aplică o singură dată, la optimizator (`grad_accum.rs` r. 17-20).
- **Risipă aici:** nu am găsit. Singura copie în plus e tabelul în f16 (24 MiB), refăcut la fiecare micro-lot (D-1).

## Ce propun să intre în tabelul centrului (§3 din `ECONOMIA-MOTORULUI.md`), fără să schimbe numere
| | Ce | Câștig | Proba care îl dovedește | Predicția mea, scrisă înainte |
|---|---|---|---|---|
| **R-3a** | `dlogits` f32 scos din arenă (P-1) | −192 MiB | NaN în locul lui `dlogits`, 200 de pași: aceleași pierderi la bit, NaN-ul intact la capăt | trece (70 %): inventarul T347 e din SIMULARE pe aceeași listă |
| **R-3b** | Ciornele înapoi în activările moarte ale stratului de deasupra (P-2) | −~180 MiB | SIMULARE la bit pe 200 de pași, apoi placa | trece la bit (80 %); efortul de cod e partea grea |
| **R-3c** | dY f16 (96) în locul lui `dlogits` | −96 MiB din zone (dacă nu se face R-3a) | ca la R-3a | — |
| D-1 | `--greutati-o-data` pe placă | ~−5 ms pe pas (~2 %) | pierderile la bit, timpul pe pas din `kt` | trece la bit; câștigul de timp 3-6 ms |

Nicio pază din `ECONOMIA-MOTORULUI.md` nu e atinsă: niciuna dintre acestea nu schimbă un număr, nu atinge punctul 88.000 și nu atinge o sarcină Kronos.
