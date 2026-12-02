# Analiza proiectului — frâne, erori, plan de reparație (ciorna 1)

**Cerută de Adrian:** 27 nov 2026, 17:57. **Regula:** analiza merge în paralel cu testele în curs; **nicio reparație și nicio schimbare de implementare** până se termină lucrul deja început (v7 în pas, token32_v2c). Apoi reevaluare cu toate datele și reparații în ordinea impactului, cu test înainte / după.
**Starea:** ciorna 1 (27 nov 18:15). Se actualizează la fiecare rezultat nou.

## 1. Unde suntem (măsurat)

| Ce | Azi | Referință |
|---|---|---|
| Antrenare #513, lot 6 | **15 339 simb/s** (pas 200,3 ms; cu paza termică 15 301) | Windows + PyTorch, aceeași placă: ~39 300 → **39 %** |
| Scris (generare) | 351 simb/s față de 129 în Windows (×2,72, 21 nov) | baza Windows nu e cea mai bună posibilă (F32, fără memoria de context) |
| Înmulțirea cea mai bună | v7@64k: 1,15–1,46 ms (≈ 17–18 TFLOP/s) | vârful plăcii la 1 965 MHz ≈ **48 TFLOP/s** (f16 cu sume f32, fără rărire; foaia NVIDIA GA104 scalată la 48 SM) |

Eficiența (cât din vârful plăcii folosim), socotită din ~0,65 GFLOP pe simbol la antrenare:
- noi: ~10 TFLOP/s efectivi ≈ **21 %** din vârf;
- Windows / PyTorch pe aceeași placă: ~25,5 TFLOP/s ≈ **53 %**.
Deci nu placa ne limitează, ci cât de bine o folosesc programele noastre.

## 2. Unde se duce timpul (pasul record, lot 6, 200 ms)

| Bucata | ms | % | Observație |
|---|---|---|---|
| Înmulțiri (147, mm_tc_v5) | 151,1 | 75 % | ~12 TFLOP/s în medie; v7 e gata (×1,35–1,7), încă nelegat în pas |
| Atenția înainte (attn_fwd_tile3, 12) | 15,9 | 8 % | **încă fără circuitele speciale** (tensor) |
| Atenția înapoi (dS + dQKV pe circuite) | 11,7 | 6 % | deja pe circuite |
| Mărunte (Adam, GELU, sume, LayerNorm, pierdere…) | ~21 | 10 % | ~300 de lansări mici, fiecare citește / scrie memoria separat |
| În afara plăcii | ~0 | 0 % | rezolvat (două locuri + lot prin RAM; tabloul ținut în jurnal) |

## 3. Frânele, în ordinea impactului

| # | Frâna | Dovada | Câștig estimat (DEDUS) |
|---|---|---|---|
| F1 | Înmulțirile folosesc ~25–37 % din vârf | v5 în pas 12 TFLOP/s; v7 18; un program bun pe Ampere ajunge la ~70–80 % | v7 în pas: 200 → ~150 ms (**~20 000 simb/s**); la ~30 TFLOP/s: înmulțirile ~60 ms |
| F2 | Înmulțirile încă nu folosesc tehnicile standard Ampere: citiri `ldmatrix` peste tot, memoria comună dublă (încărcarea blocului următor cât se calculează cel curent, `cp.async`) | planurile v5 / v6 le notează ca „tăiate acum, de reluat” | parte din F1; aici e drumul spre 30+ TFLOP/s |
| F3 | Atenția înainte fără circuitele speciale | 15,9 ms, singura bucată mare rămasă pe calcul obișnuit | ~10 ms mai puțin pe pas |
| F4 | ~300 de lansări mărunte, fiecare cu drumul ei prin memorie | 21 ms în total | lipirea lor (ex. GELU în înmulțire, Adam într-o singură trecere) ~8–12 ms |
| F5 | Un singur test pe placă odată, 30–40 min pe ciclu (repornire + lanțul întreg) | jurnalul de azi: 8 cicluri într-o zi | mai multe rânduri într-o pornire (sistemul acceptă până la 4) → de 2–3× mai multe măsurători pe zi |

Calea spre Windows (estimat, nemăsurat): F1 v7 → ~150 ms; F3 → ~140; F4 → ~130; F2 la ~30 TFLOP/s → **~85–90 ms ≈ 34 000–36 000 simb/s (~90 % din Windows)**. Peste Windows: programul care nu se oprește între lansări și lucrurile pe care Windows nu le permite (memorie, limite de timp).

## 4. Erori și cauze care ne-au încetinit (nu de viteză)

| # | Problema | Ce a costat | Starea |
|---|---|---|---|
| E1 | Antrenarea din OS merge pe **loturi sintetice** (nu există datele reale pe stick: `index.json` lipsește) | nu avem încă o antrenare reală în OS; lot 6 nu are verificare (oracol) | **deschis — cel mai mare gol funcțional** |
| E2 | Măsurători făcute după ce placa ieșea din viteza maximă (fereastra de 600 s) | concluzia greșită „dW = frâna” (corectată) | rezolvat: paza ferestrei + 1 800 s aprobat |
| E3 | Citirile tabloului scrise pe stick la fiecare pas (+71 ms) | un record ratat | rezolvat (os-487) |
| E4 | Rânduri de test refuzate (ordinea opțiunilor) — de 2 ori azi, greșeala centrului | ~1 h de placă | rezolvat ca regulă: fiecare rând verificat întâi în testele din `ciclu.rs` |
| E5 | CI picat din cauze externe (oglinda apt 404) | ~1 h de așteptare de 3 ori | deschis — soluție: oglindă / cache pentru pachete |
| E6 | Predicțiile dau ~jumătate din câștig (dS, înmulțiri în pas) și uneori greșesc direcția (v6 la dX) | timp pe căi slabe | parțial: multe greșeli veneau din E2; de remăsurat |
| E7 | Oprirea termică 0x20 din noapte, neexplicată | un test pierdut | nu s-a repetat (max 58 °C); de urmărit |
| E8 | Comparația la scris față de Windows nu e pe cea mai bună rețetă Windows | afirmația ×2,7 e atacabilă | de remăsurat cinstit (Windows cu memoria de context) |

## 5. Comparații cu alții (ce putem lua)

- **Aceeași placă, Windows / PyTorch:** ~53 % din vârf → arată ce e posibil pe 3070 Ti.
- **Programele de înmulțire de top pe Ampere (CUTLASS / cuBLAS):** ~70–80 % din vârf, prin `ldmatrix`, `cp.async` cu memoria comună în 2–3 trepte, blocuri mari 128×128 (sau 128×256) și „swizzle” contra conflictelor. Ideile sunt publice (documentația NVIDIA PTX, articole); noi le scriem singuri (clean-room).
- **llm.c / nanoGPT speedrun:** câștigurile mari au venit din atenția „flash” (o singură trecere pe circuitele speciale), din lipirea lansărilor mărunte și din precizie mixtă — exact F3 și F4.
- **tinygrad (fără CUDA, ca noi):** a ajuns la viteze bune tot prin lipirea automată a operațiilor mărunte → confirmă F4.

## 6. Planul de reparație (după ce se termină lucrul în curs)

1. **v7 în pas** (deja în lucru: PREDARE Cyber-GPU P2zzr) — lot 2 cu oracolul, apoi lot 6 cu paza termică. Prag de reușită: lot 6 ≥ 18 000 simb/s.
2. **Date reale pe stick + oracol la lot 6** (E1) — fără asta viteza nu antrenează nimic util. Mic ca muncă, mare ca valoare.
3. **Înmulțirea „v8” cu tehnicile Ampere** (F2): `ldmatrix` peste tot, memoria comună dublă / triplă cu `cp.async`, bloc 128×128. Țintă: ≥ 28 TFLOP/s pe qkv-513, aceiași biți.
4. **Atenția înainte pe circuitele speciale** (F3), stil „flash”: o trecere, fără matricea întreagă în memorie.
5. **Lipirea lansărilor mărunte** (F4): GELU + bias în înmulțire, Adam + norma într-o singură trecere, sumele pe coloane lipite.
6. **Mai multe rânduri într-o pornire** (F5) și **oglindă de pachete pentru CI** (E5) — mai multe măsurători pe zi.
7. **Comparația la scris, cinstită** (E8): Windows cu memoria de context și bf16, apoi noi cu aceeași rețetă.

Fiecare pas: măsurătoare înainte, schimbare, aceeași măsurătoare după, notă în hub; dacă o dată nouă schimbă diagnosticul, planul se rescrie.

## 7. Jurnalul analizei
- 2 dec 06:42: os-551 — pasul întreg de antrenare pe 8 biți rulează pe placă: 35 391 simb/s (90 % din Windows, −20 % timp pe pas față de f16 v10); verdictul de corectitudine față de oracol încă de scris. **Actualizare 07:48: verdictul Q3 = DIFERĂ (pasul 1 la 1,5e-3 de oracol) → nu e record până la reparație.**
- 2 dec 03:18: **R ≥ 1,2 dovedit** — cu rețeta nouă Kronos ajunge la nivelul de o oră în 50 de minute, confirmat cu două semințe și examene.
- 2 dec 00:58: S148 — cu rețeta „bucăți scurte la început”, Kronos ajunge la nota de o oră în 50 de minute (1,5198 față de 1,5343, examen 0,5201) → R ≥ 1,2, de confirmat cu a doua sămânță.
- 1 dec 22:42: rețeta (T40) — bucățile scurte la început și pașii mai mulți ajută fiecare (~0,07 față de bază la 40 min); următorul: ambele împreună, apoi proba de 50 min.
- 1 dec 18:05: S147 blocul A — cu pași mai mulți și mai mici, Kronos ajunge mai departe în același timp (40 min: 1,5714 față de 1,6393 la rețeta de bază); estimare: aceeași notă în ~3/4 din timp (R ≈ 1,3), de confirmat cu T50.
- 1 dec 12:47: os-543 — pe 8 biți toate trei înmulțirile mari ale lui Kronos merg de ~2,3–2,4 ori mai repede decât f16, aceleași numere; încetineala de dimineață era ceasul plăcii. Urmează pasul întreg (S3).
- 1 dec 09:45: os-542 — calculul pe 8 biți pe placă e corect bit cu bit; pe qkv e de 2,3 ori mai rapid decât f16, dar pe fc / proj e lent (programele ajutătoare pe 3072) → de reparat înainte de pasul întreg.
- 1 dec 07:40: os-539 — v10 mai rapid și la dX (−21 %) și la dW (−31 %), aceiași biți; urmează v10 pe dX / dW în pasul întreg.
- 1 dec 04:20: S144 Q3 — antrenarea cu înmulțirile pe 8 biți învață la fel ca baza (română 1,5314 vs 1,5343) → poarta P-II trecută; urmează pasul pe 8 biți pe placă.
- 1 dec 00:18: os-538 — v10 în pasul întreg: 28 380 simb/s, record (−0,8 % pe pas față de martori, aceleași numere ca oracolul).
- 30 nov 23:05: os-537 — 3 rânduri pe aceeași pornire fără E10; jurnalul LibOS de reușită salvat pentru comparație.
- 30 nov 18:20: os-536 — pașii în fereastra de viteză maximă nu sunt mai rapizi (0,23 %); placa merge deja la ceas maxim. Punct închis.
- 30 nov 17:10: U1 os-535 pe date reale: P3p 108,83 ms față de martor 109,45 în aceeași pornire; E10 nu a apărut.
- 30 nov 16:20: S138 (3) pierde (1,5522, +0,0179) → Kronos v2 (piciorul M) închis; laboratorul trece la S144 Q3 (8 biți la învățare).
- 30 nov 15:00 — os-535: v10 (f16 în memorie) −18 % pe qkv, poarta trecută. C-170 emis (ținta ×5 = V × R × D, dispeceratul plăcii, memoria pe trepte, viteza de croazieră, rețeta); analiza erorilor: ~5 h 35 de placă pierdute în 17 h 30. Ghidul pentru Opus: `placa/GHID_OPUS.md`.
- 30 nov 03:45 — **os-531: înmulțirea pe 8 biți pe scheletul v9 = 68–90 TOPS, ×2,6–5,1 față de cel mai bun f16, bit cu bit. Poarta P-I trecută.** F2 are acum drumul cel mai mare de până acum; rămân P-II (calitatea, S144) și costul rotunjirii în pas. Cifra arată prima dată un drum realist peste Windows (DEDUS ×1,1–1,4 la pas).
- 30 nov 00:50 — pe datele reale, P3p lot 6 108,99 ms = 28 187 simb/s, verdict S141 trecut (lot 2 și lot 6): recordul e de acum pe date reale, nu doar pe loturi sintetice.
- 30 nov 00:05 — os-530: P3p 109,04 / 109,10 ms, −0,57 ms față de martorul din aceeași pornire (zgomotul dintre porniri ~0,5 ms → comparațiile se fac în aceeași pornire, cu martor). Platou ~109 ms; următorul pas mare e v10 (f16 în memorie) sau `mm_s8` pe scheletul v9.
- 29 nov 21:55 — os-529 (C-169 I2): `mm_s8` bit cu bit pe toate formele #513, dar 5,6 ms pe qkv (3,9 TOPS) — tiparul vechi; predicția centrului (0,6–1,0) ratată. Calculul pe 8 biți e dovedit corect; viteza depinde de I3 (scheletul v9).
- 29 nov 18:20 — os-526: v9 „plin” 109,89 ms (nu bate recordul 109,03 cu cap lat); **primul program int8 pe placă (`mma16_s8`) trece 11/11 bit cu bit** → C-169 I1 închis, I2 deblocat. E10 nu s-a repetat (toate 4 rânduri au mers).
- 29 nov 17:10 — Adrian a aprobat C-169 „calcul propriu” (`idei/2026-11-29-centru-calcul-propriu.md`): scara octeților 4 → 2 → 1 (int8) → ~0,5 (2 din 4). Socoteală: înmulțirile ~70 % din pas → viteza brută realistă ×1,2–2 față de Windows; ×3 doar la timpul până la aceeași notă, cu Kronos v2. Pus în coadă, în spatele lui C-168.
- 29 nov 16:40 — os-525: dW pe v9 cu capul lat → lot 6 109,0 ms / 28 175 simb/s (record, ~72 % din Windows). Toate trei formele lotului 6 sunt acum pe v9. E10 nou: al doilea rând de antrenare dintr-o pornire pică la pornirea plăcii (de două ori la rând).
- 29 nov 15:20 — os-524: treapta pe lansare → lot 6 111,8 ms / 27 478 simb/s (record, ~70 % din Windows). Câștigul lui v9 se vede acum întreg. Rămân: dW pe v9 (os-525) și alimentarea din memorie (diag P3l).
- 29 nov 13:05 — os-523: dW în fereastră, v9_tn @100k −6 % față de v8n → v9 câștigă pe toate trei formele. Diagnosticul P3l: fără încărcări globale −40 % → frâna F2 rămasă e latența memoriei (alimentarea), nu instrucțiunile de calcul. Direcție: mai multe trepte de preîncărcare / cp.async mai adânc.
- 29 nov 10:45 — os-522: v9 în pas la 100 KiB → 114,9 ms / 26 726 simb/s (record, ~68 % din Windows), dar câștig doar −1,15 ms (prezis −5…−13). Câștigul lui v9 e mâncat de restul programelor, mai lente la 100 KiB → treapta trebuie aleasă pe fiecare lansare.
- 29 nov 08:30 — os-521: la 100 KiB memorie comună v9 bate în sfârșit v8r/v8n (qkv −15 %, dX −10 %), aceiași biți. Diagnosticul se schimbă: frâna lui v9 era treapta de memorie (ocupare), nu designul. F2 are acum o cale; dW încă nemăsurat (în afara ferestrei). Fable nu mai e urgent.
- 29 nov 04:10 — os-517 complet: toate șase variante v9 corecte, toate mai lente decât v8n/v8r (cel mai aproape: v9n_nn dX 0,997 vs 0,948). os-519 (`--pas-v9`) nu merge pe placă. F2 rămâne frâna principală; pasul următor = măsurătoare de diagnostic, nu încă un program.
- 29 nov 02:40 — os-517: `mm_tc_v9` corect, dar mai lent (dX 1,166 vs 0,934 ms) → ipoteza „instrucțiunile întregi sunt frâna” nu se confirmă pe placă. F2 rămâne deschisă cu diagnostic neclar; e locul unde un model mai puternic (Fable) poate ajuta la proiectare — de propus lui Adrian dimineață.
- 29 nov 00:00 — os-516: citirile cozii înainte −1,1 ms → 26 516 simb/s (67 % din Windows).
- 28 nov 21:28 — os-515: 26 172 simb/s (67 % din Windows). F4 practic epuizată (lipirile dau < 1 ms). Cyber-GPU a numărat pe listări: v8n/v8r fac ~16 `hmma` și ~230–240 de instrucțiuni întregi/copii pe felie K → cauza plafonului F2; propunerea `mm_tc_v9` le taie.
- 28 nov 18:36 — os-514: 26 085 simb/s; dW măsurat corect în fereastră (v7 1,455 ≈ v8n 1,459). Toate variantele v7–v8r plafonate la ~18–22 TFLOP/s → F2 cere o înmulțire de altă construcție (nu încă o variantă a lui v8).
- 28 nov 16:30 — **Platou ~119 ms (25 900–26 000 simb/s, 66 % din Windows).** os-512: v8r nu e ales la lot 6, GELU lipit ~0. Profil: înmulțiri 72 % (v8n ~19 TFLOP/s medie). Diagnostic actualizat: F2 (înmulțirea la formele lotului 6) e acum singura frână mare; F4 rămasă ~10 ms. Planul se reordonează: F2 înainte de restul lipirilor.
- 28 nov 13:30 — os-508: reziduurile lipite −1 ms → 25 865 simb/s (66 % din Windows). F4 abia începută; mărunte rămase ~20 ms.
- 28 nov 12:00 — **E1 ÎNCHISĂ: antrenarea pe datele reale în OS = oracolul PyTorch (lot 2 și 6). F3 ÎNCHISĂ: atenția înainte în pas → 25 635 simb/s la lot 6 (119,8 ms, 65 % din Windows)**, mai bine decât estimarea (127). Profil nou de luat din ciclul 11:52; rămân F2 (înmulțirile, ~58 %), F4 (mărunte ~21 ms).
- 28 nov 11:10 — os-505: v8r@64k 22,2 TFLOP/s la qkv (46 % din vârf), dX 0,933 ms; dW de la v8 în sus măsurat în afara ferestrei (proba prea lungă: 2 429 s) → F2 progresează încet (+9–11 % pe treaptă); probele lungi trebuie împărțite.
- 28 nov 08:48 — E9 (nouă): os-505 oprit de ceasul de siguranță (40 min) fără raport — greșeala centrului la `ceas`. Repornit cu `ceas 70`. Remediu: regulă `ceas` ≥ 60 la probele lungi; propus OS-ului un avertisment automat în `verifica-rand`.
- 28 nov 07:46 — **F3 confirmată pe placă: attn_fwd_tc ×5,45 la #513 (1,003 → 0,184 ms), 5/5 seturi în margine.** În pas → estimat ~127 ms (~24 000 simb/s). Recordul 21 837 confirmat la repetare (21 859).
- 28 nov 07:10 — **os-503: alegerea pe formă (v8n/v8/v7) în pas → 21 837 simb/s la lot 6 (140,7 ms, 56 % din Windows)**, lot 2 = oracolul. E8 închisă de Kronos S142: cea mai bună rețetă Windows la scris (bf16, memoria de context) = 160,05 simb/s → noi ×2,19 (nu ×2,72). E1: oracolul pe datele reale e gata (S141), bucățile #651 pe stick; OS-ul așteaptă greutățile #513 pe stick (P6-261). F3: proba atenției înainte pe circuite (os-504) pornită.
- 28 nov 00:55 — os-500: v8 corect, dar doar ×1,11–1,13 față de v7 (qkv 20,4 TFLOP/s ≈ 42 % din vârf), dW mai lent; predicția (×1,25–1,6) ratată. F2 rămâne deschisă: fără `cp.async` în compilatorul nostru, câștigul din „trepte prin registre” e mic → de investigat ce limitează (ocupare / registre / conflicte).
- 27 nov 22:40 — os-498: scrisul dintr-o lansare cu 25 LayerNorm lipite (63 operații în loc de 88): 1 453 µs pe placă, cu driverul 2 091 ≈ lista (2 079). F4 (lipirea) confirmată ca direcție și la scris; predicția a fost prea optimistă (încă o dată ~jumătate din câștigul prezis).
- 27 nov 21:03 — C-168 preluat de toate echipele: Kronos (date reale + oracol, S141; Windows cea mai bună rețetă la scris, S142), Cyber-GPU (planul v8 cu predicții G1–G7: **`cp.async` nu există în compilatorul nostru** (Mesa) → același efect prin registre + 2 trepte), OS (os-497: CI-ul verifică acum fiecare rând `test-placa` din liste — E4 rezolvat la sursă).
- 27 nov 20:05 — **os-496: v7 în pas → 20 795 simb/s la lot 6 (147,7 ms, 53 % din Windows), oracolul la lot 2 = aceleași numere, max 64 °C.** F1 pasul „v7” confirmat (prezis ~150 ms). Două rânduri într-o pornire merg (F5 parțial rezolvat). **Lucrul în curs e terminat → începe planul de reparație.**
- 27 nov 18:32 — os-495: scrisul dintr-o lansare (token32_v2c) 1 676 µs pe placă față de 1 067 la listă; 88 de operații măsurate cu ceasul (cost 0,6 %). Scrisul rămâne mai bun pe listă; F-scris = barierele dintre operații (de confirmat din zona ceasului).
- 27 nov 18:15 — ciorna 1 (date: profilul pasului record 08:24, os-485/486/489/490, stările din hub, foaia NVIDIA GA104).
