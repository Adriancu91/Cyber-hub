# Coada plăcii de pe workstation

Istoria până la 8 dec 2026 (regulile vechi, coada și tot jurnalul): `arhiva/2026-12-08/COADA.md`.
Ținută de centrul de comandă. **Regulile plăcii stau într-un singur loc: `RESURSE.md`, „Placa”.** Procedura unei probe: `placa/GHID_OPUS.md`. Aici sunt doar coada și ultimele 20 de rânduri de jurnal.

## Coada (prima linie = ce rulează acum)
| Nr. | Cine | Lucrarea | Durată | Stare |
|---|---|---|---|---|
| 0 | — | pauza C-190: nicio probă OS pe placă | până la prima repornire | din 8 dec 12:00 |
| 1 | Kronos | S171: A la 152 min, fără și cu L3 (sămânța 1163) | ~19:00 → ~01:00 | aprobat, noaptea 8→9 dec |

## Rânduri de probă care așteaptă reluarea plăcii (ziua, 07:00–19:00)
| Ce | De ce depinde | Cine dă rândul |
|---|---|---|
| Pachetul F7: proba de cauză, proba lungă (1 000 de pași martor + 1 000 cu F7, lot 6, date reale), lot 12 | `--pasi-513 N` în OS (C-191 nr. 2); regula LL scrisă înainte (C-192 nr. 2) | sesiunea OS, prin `CERERE DE PROBĂ` |
| „adunare-2” cu F7 | după verdictul F7 | sesiunea OS |
| `cpu proba-rezervare 500` (P6-388) | vizita lui Adrian (SG-9) | centrul |
| Formatarea SSD-ului (C-188), proba paznicului (P6-351), proba ecranului la distanță (C-189) | vizita lui Adrian (SG-9) | centrul, cu Adrian de față |

Până e reparat defectul E10: martorul + cel mult 2 variante într-o pornire, rândul important primul (`REGULI.md` §6).

## Jurnalul plăcii (cel mai nou sus; un rând: ora, cine, ce, de ce)
- 8 dec 11:50 · centru · pauza C-190: nicio probă OS; la noapte Kronos S171. Biletele verificate la 11:40: niciun `porneste-test.txt` sau `urmatorul-test.txt` rămas; `laborator-ocupat.txt` = LIBER.
- 8 dec dimineața · centrul vechi · `os-630`, martor / F7 / martor: F7 63,9 ms pe pas (48 069 simb/s), oprit — abaterea pierderii la pasul 8 e 1,31e-3, peste pragul 1e-3. Martorul: 70,2 ms (43 753 simb/s).
- 7 dec 16:41 · centrul vechi · `os-620`, lot 9, date sintetice: 46 016 simb/s = recordul din `placa/record.json`.
- 7 dec 11:28 · centrul vechi · `os-620`, martor / adunare-2 / martor: martorii în medie 43 782 simb/s; adunare-2 nu intră în rețetă (pasul întreg iese mai lent, ~29 ms în afara plăcii).
- 4–6 dec · rândurile nu au fost scrise aici; rezultatele sunt în `rezultate/` și în `arhiva/2026-12-08/COMENZI.md`.
- 3 dec 21:31 · centru · os-568 pf: 77,72 vs martori 78,19 / 77,90 → −0,32 ms (prezis −1…−3), aceleași numere → opțiune; aproape de zgomot. Windows lăsat liber pentru Kronos S155 (procesor).
- 3 dec 20:36 · centru · os-567: rcm+dy +2,94 ms (mai lent, cum s-a prezis), martori 78,13 / 78,00. Urmează os-568 (`--pas-q8-pf`).
- 3 dec 19:36 · centru · xent_r3: 104,37 ms vs martori 105,06 / 104,90 → −0,61 ms, aceleași numere; f16 record 29 434. Urmează: os-567 (`-rcm -dy`, o singură citire, ca informație — Cyber-GPU așteaptă să piardă), apoi os-568 (`--pas-q8-pf`, CI în coadă). Kronos nu cere placa la noapte (C-175 D0 e pe procesor).
- 3 dec 18:40 · centru · os-566: rcm +1,96 ms (mai lent; copie-greutati 5,61 ms în loc de ~2,4). Martori 77,91 / **77,79 ms = 39 492** (v3 implicit, cel mai bun). Pornit: xent_r3 (v10 martor / cap-r3 / martor).
- 3 dec 11:25 · centru · os-562 gata: q8 implicit 81,27, **q8-v3 77,92 (39 427, a treia citire > Windows)**, f16 cu toate 104,69 (29 342). Placa liberă până la os-563 (CI în lucru) — nimic util de repetat între timp.
- 3 dec 10:18 · centru · opt2 −0,36 ms (DA), cap-r −0,55 ms (a doua citire). Pornit **os-562**: `--pas-q8` implicit (cu cap) / `--pas-q8 --pas-q8-v3` (record) / v10 + cap-r + opt2.
- 3 dec 09:13 · centru · cap-r: 105,22 vs martor 105,51 (−0,29 ms, sub prezis). Pornit: v10 martor / opt2 / cap-r (martorul din nou la mijloc ar fi mai curat; aici câștigăm o citire în plus pentru cap-r).
- 3 dec 09:02 · centru · **Depășirea Windows confirmată**: q8-v3 a doua pornire 78,08 ms = 39 345 simb/s (100,6 %). v10 martor 105,51; cap-r în lucru.
- 3 dec 08:11 · centru · **os-561 q8-v3: 77,85 ms = 39 461 simb/s > Windows 39 115** (martori 81,55 / 81,23), aceleași pierderi. Pornit acum: confirmarea v3 (a doua pornire) / v10 martor / v10 cap-r.
- 3 dec 07:09 · centru · S154 confirmat R ≈ 1,43 (05:39). Placa liberă 05:39–07:08 (centrul nu a umplut noaptea — de reținut). **os-561 pornit** (`porneste-test.txt`): q8-cap martor / q8-v3 (+cap) / martor, gata ~07:55. Urmează: os-557 cap-r (v10) și os-561 opt2 (v10).
- 3 dec 04:47 · centru · os-558 gata 04:20: **`--pas-q8-cap` 81,13 ms = 37 865 simb/s (96,8 % din Windows)**, aceleași pierderi; martori 83,99 / 83,94. S154 comb-42: 1,5297 → candidat R ≈ 1,43; confirmarea rulează din 04:28.
- 3 dec 03:05 · centru · Kronos S154 (comb-42) rulează din 02:42. **os-558** pus pe stick (verificat cmp) + `teste.txt` proaspăt + `urmatorul-test.txt` → K2 după S154: martor q8 (+v2+v10) / `--pas-q8-cap` (prezis ~81,2 ms, ~37 800 simb/s) / martor.
- 3 dec 01:30 · centru · **S151 confirmat: R ≈ 1,33** (1,5157 / 0,5191, sămânța 1164). Placa liberă din 00:49; nicio versiune OS nouă de testat → liberă până la următorul pas Kronos (supraveghetorul) / Release nou.
- 3 dec 00:46 · centru · **Verdictul Q3 = DA** (Cyber-GPU după S152) → record 36 632 simb/s recunoscut. Confirmarea S151 rulează (din 23:29). S153 anulat de supraveghetor.
- 2 dec 23:42 · centru · Testul OS de noapte gata (q8 lot 2 identic cu os-551; v10 105,59; q8+v10 83,95). Kronos: confirmarea S151 (sămânța 1164) rulează din 23:29.
| 2026-12-08 17:12–18:08 | vizita lui Adrian: `cpu proba-rezervare 500` +0,0 % TRECE (P6-388); formatarea Kingston GATA la a treia încercare (17:54); `paznic proba` a înghețat sistemul, fără repornire (C-179) |
| 2026-12-10 07:14 | proba F7 pornită de centru („da” permanent 9 dec 15:09): `os-647` (kernel-gpu-scrie, SHA verificate), lista `ceas 70` / martor / F7 / F7 lot 12 (CERERE `fcd0e80` pe os-647), stick verificat octet cu octet; `telecomanda 30` amânat până citim rândul SMI al paznicului din raportul ăstuia |
| 2026-12-10 08:01–08:46 | proba F7 pe `os-647`, a doua pornire (prima, 07:14: toate 3 rândurile REFUZATE — lipsea „ciclu-test activat” din DECIZII după curățenia din 8 dec; repus cu „Da”-ul lui Adrian 07:59). Martor lot 6: **70,369 ms/pas, 43.655 simb/s**, finit, norma față de S141 2,9e-2. **F7** lot 6: **63,899 ms/pas, 48.075 simb/s (+10,1 %)**, finit, dar norma față de S141 **1,3e-1** (de 4,5× mai mare). **F7 lot 12** (sintetic) față de oracolul pasului mixt: **DIFERA** (norma 2,4e-3 > 2e-3) → **RECE**. Paznicul: `SMI_EN 0x80002073: TCO_EN da, GBL_SMI_LOCK da; TCO_LOCK da` → **„TCO_EN pus și BLOCAT”: ceasul de pază nu se poate folosi pe acest Dell; OS-ul nu-l mai armează** (cauza înghețului din 8 dec, confirmată). Rapoarte: `D:\raport\ciclu-auto-20261210-0821/0839/0843.txt`, `gpu-jurnal-517/518`. |
| 2026-12-10 12:55 | **pregătită** proba C191-7 treapta 1 pe `os-654` (SHA verificate, stick verificat octet cu octet): `ceas 60` / `antrenare copiaza-date` / `test-placa --baza --date-reale --lot-513 6 --pasi-513 4000`; pornire la 18:30 (fereastra de probe), după ce Kronos termină S175. `telecomanda 30` mâine 07–09, cu treapta 2. |

- 2026-12-10 18:46 (ora RO) — **C191-7 treapta 1 PORNITĂ** pe os-654 (VERSIUNE 03c5c41, listă `ceas 60` / `antrenare copiaza-date` / `test-placa --baza --date-reale --lot-513 6 --pasi-513 4000`, verificată byte cu byte). Placa LIBERĂ, S175 R4 gata în cyberspace (420754c, validă, 1,3165). Temei: direcția lui Adrian 9 dec 19:04 + „da” permanent 9 dec 15:09. Paznicul repornește în OS la următoarea verificare (:x1/:x6). Citire rezultat ~19:35.
- 2026-12-10 19:40 — **C191-7 treapta 1: a rulat până la capăt** (raport `D:\raport\ciclu-auto-20261210-1910.txt`, `gpu-jurnal-519/520`): 4000/4000 de pași pe datele reale din `CYBERDATE`, ~70,7 ms/pas, fără NaN, fără oprire termică, placa înapoi în Windows singură; Kronos a pornit apoi noaptea S178. Lipsă: verdictul final al rulării lungi („lantul nu a dat un rezultat”) și pierderea medie / validarea — cerute OS-ului în C-197 (nota 19:40).
- 2026-12-11 07:01 — **C191-7 treapta 2 PORNITĂ** pe **os-658** (VERSIUNE b91c514, P6-431; kernel / initrd / listă verificate byte cu byte la 06:42). Lista: `ceas 60` / `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 26000` / `telecomanda 30`. Placa LIBERĂ (S178 gata, validă: română 1,2538 / 1,2536). Temei: direcția lui Adrian 9 dec 19:04 + „da” permanent 9 dec 15:09. Citire rezultat ~08:15.
- 2026-12-11 08:20 — **treapta 2 TRECE** pe os-658: 26000/26000 de pași, numere finite, ~68–71 ms/pas, 37 min lista; telecomanda 30 pornită; înapoi în Windows 07:42. Pierderea aproape nemișcată (1,6468 → 1,6331, lr 5e-5 al oracolului) — treapta 3 cu rețeta reală a lui Kronos (C-197 nota 08:20).
- 2026-12-11 08:40 — **proba de zi a paznicului pe nucleu** (P6-429, cererea 739ba45) pe os-658: cheia `D:\hub\permite-paznic-nucleu` pusă, lista `paznic` / `paznic proba-nucleu`. Temei: „da” Adrian 10 dec 22:08 + 11 dec 08:29. Placa liberă (S179 e pe procesor; S180 de la 09:00 așteaptă ~15 min). După probă: cheia se scoate (rămâne fișierul, golit) — de fapt: centrul o mută în D:\hub\vechi\ (fără ștergere).
- 2026-12-11 09:00 — proba paznicului pe nucleu (pornită 08:31 după ceasul workstation-ului): placa înapoi în Windows, dar **nu există încă raport** (repornirea intenționată taie lista; partea `== INTRERUPT ==` se scrie la următoarea pornire a OS-ului). Pornesc o listă scurtă `paznic` (doar citire de stare) ca să iasă raportul. Cheia `D:\hub\permite-paznic-nucleu` e încă pe stick — **OS:** spune clar dacă, cât timp există, paznicul se armează la fiecare pornire și cum se scoate fără ștergere (bridge-ul nu poate șterge; Adrian poate, la nevoie).
- 2026-12-11 09:25 — paznicul pe nucleu: **REFUZAT de os-658** (`paznic proba-nucleu` nu e permis în lista automată; `739ba45` nu e în os-658). Nimic armat, nicio repornire. Așteaptă Release nou (C-197 nota 09:25). D:\auto\teste.txt = `paznic` (sigur). Placa → Kronos (S180).
- 2026-12-11 13:02 — **C191-7 treapta 3A PORNITĂ** pe os-658 (stabilitate 2 h): `ceas 60` / `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000` (listă verificată byte cu byte). Placa LIBERĂ după S180 R1. Temei: C-197 nota 10:55 + direcția lui Adrian 9 dec 19:04 / 11 dec 08:29. Așteptat ~2 h; citire ~15:25. S180 R2 după.
- 2026-12-11 15:30 — **treapta 3A: NU A TERMINAT** — 53 289 / 100 000 de pași, oprită de ceasul termic pe motivul 0x20 („încetinire termică software”) la 60 °C (max 68 °C), probabil alarmă falsă; 70,7 ms/pas, numere finite, 5 puncte de control OK (scriere ~98 s fiecare). Cerere OS / Cyber-GPU în C-197 nota 15:30. Placa → Kronos S180 R2 (rulează).
- 2026-12-11 15:50 — **proba paznicului pe nucleu PORNITĂ pe os-665** (a729d7f; kernel / initrd / listă `paznic` + `paznic proba-nucleu` verificate byte cu byte la 15:28; cheia `D:\hub\permite-paznic-nucleu` pe stick). Placa LIBERĂ după S180 R2. Temei: „da” Adrian 10 dec 22:08 + 11 dec 08:29.
- 2026-12-11 16:30 — **PAZNICUL PE NUCLEU MERGE** (os-665): nucleul 0 înghețat → repornire singură prin 0xCF9; pașii 1–2 fără reporniri false. Cheia rămâne pe stick. D:\auto\teste.txt = `paznic`. Placa → Kronos.
- 2026-12-11 17:58 — **proba de memorie lot 12 + `--adunare-loturi` PORNITĂ pe `cand-665a`** (d731519; kernel / initrd / listă verificate byte cu byte): `paznic` / `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 12 --pasi-513 200 --adunare-loturi`. Placa LIBERĂ până la Kronos 19:00 (S181). Cererea OS 11 dec 17:31; temei „da” permanent 9 dec 15:09 + Adrian 11 dec 08:29.
- 2026-12-11 18:20 — cand-665a: **lot 12 NU ÎNCAPE** (7883 MiB + rezerva > 7474 MiB liberi; lipsesc ~665 MiB) → a rulat pe lot 2: `--adunare-loturi` 200/200, toți pașii trec, ~62 ms/pas. Cerere OS: lot 6 × adunare 4 (C-197 nota 18:20). teste.txt = `paznic`. Placa → Kronos 19:00.
