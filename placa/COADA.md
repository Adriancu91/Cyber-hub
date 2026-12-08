# Dispeceratul plăcii de pe workstation — „placa nu stă”

Ținut de centrul de comandă. Cum se conduce de pe Opus: `placa/GHID_OPUS.md`. Decizia lui Adrian, 30 nov 2026 14:39: „reorganizează-te tu și celelalte sesiuni în așa fel să nu
mai pierdeți timp; văd că de multe ori placa stă degeaba”. Înlocuiește ferestrele pe ore din `RESURSE.md` cu o **coadă**.

## Regulile (scurte; cine le încalcă scrie aici de ce)
1. **Placa are mereu un „următor”.** În tabelul de mai jos stau tot timpul cel puțin două lucrări gata de pornit (una poate fi „umplutură utilă”).
   Rândul plăcii se dă pe **lucrări**, nu pe ore: „după X urmează Y”.
2. **Cine termină (sau se oprește devreme) predă pe loc.** Scrie ora și motivul în jurnalul de jos și lasă placa LIBERĂ. O oprire devreme nu
   așteaptă pe nimeni: următorul din coadă pornește.
3. **Predarea laborator → test OS e automată.** Centrul pregătește dinainte testul următor pe stick (nucleu + `E:\auto\teste.txt`) și pune
   `C:\Kronos\cyber-test\urmatorul-test.txt`. Când executantul Kronos scrie LIBER și nu are altă probă **aprobată** de pornit în 5 minute,
   redenumește `urmatorul-test.txt` în `porneste-test.txt` (paznicul pornește testul). Nu atinge stick-ul.
4. **Predarea test OS → laborator e automată.** După un test OS, Windows repornește singur; dacă rândul următor din coadă e al laboratorului,
   cascada Kronos pornește proba fără să mai aștepte centrul (protocolul ei: fără `porneste-test.txt`, placa sub 1 000 MB și 50 °C).
5. **Placa lucrează zi și noapte, și testele OS, și laboratorul din Windows** (Adrian, 30 nov 14:56: „poți adapta programul pentru cel mai bun timp de lucru”). Noaptea, ca ziua: pazele de temperatură și memorie pornite, oprire devreme = predare pe loc. Lui Adrian nu i se scrie între 23:00 și 07:00.
6. **Cât așteaptă un Release (CI ~50 min), placa rulează umplutura utilă** cu nucleul de pe stick (lista de jos), nu stă.
7. **Până e reparat E10** (pornirea plăcii pică la rândurile 2–4 din aceeași pornire): rândul important e primul; cel mult 3 rânduri pe pornire.
8. **Centrul nu rămâne niciodată fără o trezire programată**: una la sfârșitul estimat al lucrării + una la 10 minute după pornire (a pornit cu adevărat?),
   și una la cel mult 20 de minute cât placa e liberă.
9. Regulile de siguranță nu se schimbă: un singur lucru nou pe test, rândurile prin `tools/verifica-rand.py`, paza termică, cheile doar pe stick.

## Coada (prima linie = ce rulează acum)
| Nr. | Cine | Lucrarea | Durată | Stare |
|---|---|---|---|---|
| 0 | Kronos | S151 comb-45 | ~1 h | din 21:17 |
| 1 | Kronos | S153 (procesor) | ~15 min | după S151 |
| 2 | OS | os-556: q8 lot 2 / v10 / q8+v10 (noaptea) | ~45 min | K2 |
| 2 | Kronos | S151 comb la 45 | ~1–2 h | noaptea |
| 1 | OS | Release cu -v2 / cap / x16 / o16 implicite (după PREDAREA Cyber-GPU) | ~45 min | după CI |
| 2 | Kronos | S151 comb la 45 (C-171) | ~1–2 h | de preferat noaptea 2→3 |

## Umplutura utilă (cu nucleul de pe stick, oricând placa ar sta)
- U1: P3p pe date reale lot 6 + martorul `dw-lat` (încă două citiri; prinde și E10 cu jurnalele).
- U2: proba `--mm-tc … --mm-tc-s8 --mm-tc-s8-v9` cu `--viteza-1800` (a treia citire a porții P-I).
- U3: `test-placa --p8 --p8-s8` + lot 2 pe date reale (oracolul).

## Jurnalul plăcii (cel mai nou sus; un rând: ora, cine, ce, de ce)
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
- 2 dec 22:45 · centru · **S151 comb-45: română 1,5150, examen 0,5183 → candidat R ≈ 1,33** (ținta în 45 min). Kronos a predat K2 la 22:30 (os-556 noaptea), confirmarea (sămânța 1164) după.
- 2 dec 21:27 · centru · os-556 (K2 20:11) gata: v10 implicit 105,30 ms (29 173), q8 implicit 84,15 (36 507), martor fără cap 108,45 → implicitele OK. S151 comb-45 rulează din 21:17 (proba 3 min: 5 990 MB / 62 °C). După: S153 (procesor). Pentru noapte: `urmatorul-test.txt` + `teste.txt` proaspăt (q8 lot 2 pentru Q3 / v10 / q8+v10) pentru K2.
- 2 dec 20:05 · centru · **Greșeala centrului:** la 18:36 K2 a pornit `urmatorul-test.txt`, dar `E:\auto\teste.txt` fusese deja consumat de testul de 17:16 → pornire fără rânduri, calculatorul a rămas în Cyber Universe fără raport până ~19:50, când a revenit singur în Windows (Adrian NU l-a repornit — cauza revenirii de verificat: probabil limita de timp a buclei automate). Placa pierdută ~1 h 20 min. Lecția: `urmatorul-test.txt` se pune DOAR împreună cu un `teste.txt` proaspăt (verificat pe stick). Acum: **S151 rulează din 20:00** (~1 h 15), apoi K2 → **os-556** (v10 cu capul implicit / q8 implicit / martor fără cap), pus pe stick și verificat.
- 2 dec 18:10 · centru · A doua citire gata ~18:05: tot f16 **104,80 ms = 29 312**, q8+v2+v10 83,94 (36 595), opt fără câștig. Supraveghetorul Kronos a copiat sfârșitul pauzei (17:15) → S152 așteptat la executant; `urmatorul-test.txt` rămâne pentru K2.
- 2 dec 17:17 · centru · Executantul Kronos tăcut din 14:29 (S152 nepornit) → a doua citire a combinațiilor pornită de centru (`porneste-test.txt`), gata ~18:05. Adrian rugat să verifice fereastra executantului.
- 2 dec 16:42 · centru · Testul 15:48 gata 16:40: tot f16 105,35 ms (29 160, stabil), q8+v2+v10 **83,86 ms (36 632)**, +opt fără câștig (105,61). Urmează: S152 (Kronos, procesor) apoi K2 → a doua citire a aceluiași test.
- 2 dec 15:48 · centru · S152 nepornit (executantul n-a mai trecut din 14:29), placa liberă din 13:52 → **testul OS pornit** (`porneste-test.txt`: tot f16 / q8+v2+v10 / tot f16+opt), gata ~16:35. `urmatorul-test.txt` rămâne pe loc → după S152, K2 îl rulează încă o dată (a doua citire, utilă).
- 2 dec 14:56 · centru · **PAUZA S-A TERMINAT** (Adrian 14:54: „Am terminat de printat”). Ordinea: **Kronos S152 (C-172, procesor, ~15 min) ACUM**, apoi testul OS de pe stick pornește prin K2 (`urmatorul-test.txt`, pus de centru). S151 la noapte.
- 2 dec 13:57 · centru · Umplutura gata 13:48, Windows revenit: tot f16 105,22 / 105,60 ms (29 197 / 29 089) — record confirmat; q8-v2 84,07 ms (36 541). **PAUZĂ în curs (Adrian printează).**
- 2 dec 13:49 · centru · **PAUZĂ la cererea lui Adrian (13:48): după ce umplutura os-553 se termină și Windows revine (~13:52), NICIUN test OS și nicio probă pe placă** — Adrian printează de pe workstation. Fără `porneste-test.txt` / `urmatorul-test.txt`. Reluăm doar când Adrian spune.
- 2 dec 13:00 · centru · F4e gata 12:44: `--pas-v10-cap-o16` **105,40 ms = 29 147 simb/s** (martori 106,03 / 105,98), aceleași numere → record pe calea corectă. Toate rândurile os-553 citite. Adrian: „Da” la oracolul Q3 cu atenția f16 (C-172, Kronos pe procesor). Umplutură: confirmarea tuturor (cap-x16-o16) + q8-v2 a doua citire.
- 2 dec 11:52 · centru · Capul f16 gata 11:48: martor 108,21 → cap 106,17 → cap+x16 **105,95 ms = 28 994 simb/s**, aceleași pierderi → **record pe calea corectă** (era 28 525). Toate 3 rândurile au trecut. Următorul: F4e `--pas-v10-cap-o16`.
- 2 dec 10:50 · centru · q8-v2 gata 10:48: **84,32 ms = 36 433 simb/s** (martori 87,14 / 86,88), aceleași pierderi; E5 −2,7 ms (prezis −4…−7). Toate 3 rândurile au trecut. Tot record-candidat (Q3). Următorul: F4c/F4d cap.
- 2 dec 09:59 · centru · os-553 gata 09:40: `--pas-v10-opt` aceleași pierderi dar +0,21 ms (fără câștig; 432 lansări, nu 412); raportul are acum verdictele (P6-311 OK); rândul 3 a picat la i7-citit (E10). S151 e „de preferat noaptea 2→3”, ziua prioritatea e a centrului → **pornit `--pas-q8` martor / `--pas-q8-v2` / martor** (E5 −4…−7 ms, E6 aceiași biți), gata ~10:45.
- 2 dec 09:05 · centru · Placa liberă ~08:40–09:05, S151 aprobat dar nepornit (laborator LIBER din 05:45, fără in_lucru) → **os-553 pornit** (`porneste-test.txt`): martor `--pas-v10` / `--pas-v10-opt` (F3d) / martor, lot 6, date reale; verificăm și rândurile de verdict în raport (P6-311). Gata ~09:55; apoi Windows revine și S151 pornește (regula 4). Cyber-GPU 09:10: os-551 verdict NU, caută cauza; următorul rând q8: `--pas-q8-v2` față de `--pas-q8`.
- 2 dec 08:42 · centru · Umplutura os-551 gata 08:38: abaterea Q3 se repetă identic (pierderi 1,0773 / 1,1453) → sistematică; viteza confirmată 86,90 ms (35 350 simb/s); `--pas-q8-v10` −0,32 ms, aceleași pierderi. Placa → **Kronos S151** (comb la 45, aprobat 08:15). Apoi os-553 (CI încă în lucru).
- 2 dec 07:48 · centru · **Verdictul Q3 al os-551 = DIFERĂ** (pasul 1 la 1,5e-3 de oracol, prag 2e-4) → 35 391 nu e record, întrebare la Cyber-GPU. Placa liberă din 06:28, fără in_lucru → umplutură os-551 pornită (`porneste-test.txt`): q8 lot 2 repetat (abaterea identică?), q8-v10 lot 6, q8 lot 6. Gata ~08:35.
- 2 dec 06:42 · centru · **os-551: pasul întreg pe 8 biți rulează — 86,80 ms = 35 391 simb/s (−19,8 % față de v10 108,23, aceeași pornire) = 90 % din Windows.** Verdictul formal Q3 lipsește din jurnal → record-candidat. S150 gata 05:38 (r2-beta2 1,5899, r2-scadere 1,5721: la fel ca a2-6).
- 2 dec 05:27 · centru · S150 (1) r2-beta2 = 1,5899 (mai slabă decât a2-6, „la fel”); (2) r2-scadere rulează (~05:10–05:30). **os-551 (pasul pe 8 biți cu zona de comenzi 128 KiB)** pe stick + `urmatorul-test.txt` → K2 după S150.
- 2 dec 04:17 · Kronos · S150 in_lucru 03:29; (1) r2-beta2 pornită 03:42 (~04:23), apoi (2) r2-scadere (~05:10). Placa liberă 03:09–03:42 (pregătire + teste).
- 2 dec 03:18 · Kronos · S149 gata 03:09: **T-conf scurt-40 (sămânța 1164) 1,5217 / examen 0,5188 → R ≥ 1,2 DOVEDIT.** Urmează S150 (R2 la 40 pe a2-6).
- 2 dec 02:12 · Kronos · S149 (1) comb-40 = 1,5379 (la 0,0036 de țintă la 40 min); (2) T-conf scurt-40 la 50 min (sămânța 1164) pornit 01:59, ~03:05.
- 2 dec 01:22 · Kronos · S149 in_lucru 00:59, comb-40 (scurt-40 + adunare 2) pornită 01:12 (6 004 MB, 61 °C), ~01:55. Placa liberă 00:14–01:12.
- 2 dec 00:58 · centru · **S148 T50 scurt-40: română 1,5198 ≤ 1,5343, examen 0,5201** → candidat R ≥ 1,2 (de confirmat cu sămânța 1164). Kronos: S149 (combinata la 40 min) aprobat, urmează.
- 1 dec 23:42 · Kronos · S148 pornit 23:23: T50 cu scurt-40 (ramura B a supraveghetorului; combinata nu încă), ~50 min + examene. Placa liberă 22:58–23:23.
- 1 dec 23:40 · centru · os-547 gata 22:58: **`--pas-q8` nu a rulat** (bufferul de comenzi nu are loc pentru cele +408 lansări pe pas); martorul v10 108,12 ms. Fără verdict, fără timp → OS mărește bufferul.
- 1 dec 22:42 · centru · S147 gata 22:09: scurt-40 = 1,5649 (cea mai bună), a2-6 1,5714, a1-3 1,5730, a4-6 1,5918, a2-3 1,5932, baza-40 1,6393. C-171 §2 → rularea combinată (scurt + adunare 2). K2 ~22:10: pe stick era os-547 (pasul pe 8 biți) → rulează acum.
- 1 dec 22:06 · centru · S147 (5) a1-3 = 1,5730; (6) scurt-40 rulează 20:59 → ~22:00 + examene. **os-547 = PASUL ÎNTREG PE 8 BIȚI (`--pas-q8`)** pe stick + `urmatorul-test.txt` (înlocuiește umplutura os-545): q8 lot 2 (verdict Q3) / martor v10 lot 6 / q8 lot 6.
- 1 dec 20:48 · centru · S147 (4) a2-3 = 1,5932 (−0,046 față de baza-40); (5) a1-3 rulează din ~20:04, apoi (6) scurt-40 → ~21:50. S3 încă nepredat (CI 547 = reparația CI 546) → `urmatorul-test.txt` = umplutura os-545 (v10 / martor / v10) pentru după blocul B. Kronos: S148 în coadă (pasul de după T40).
- 1 dec 19:32 · centru · S147 blocul B pornit 18:58 ((4) a2-3, 5 939 MB, 58 °C), sfârșit ~21:30. Placa nu a stat (os-545 gata 18:48 → B 18:58).
- 1 dec 18:58 · centru · os-545 gata 18:48: v10 107,70 / martor 108,98 / v10 108,29 → **record 28 525 simb/s**; fără oprire termică (32–51 °C). Kronos: blocul B urmează (încă nepornit la 18:58).
- 1 dec 18:05 · centru · **S147 blocul A gata:** baza-40 1,6393 (ghicit 1,64), a2-6 1,5714 (−0,068), a4-6 1,5918 (−0,048) → pașii mai mulți ajută; ținta 1,5343 neatinsă la 40 min. După C-171: blocul B, apoi T50 + R2. K2: os-545 predat la ~18:00.
- 1 dec 17:35 · centru · S147: (2) a4-6 = 1,5918 la 40 min (validă); (3) baza-40 rulează 16:59 → ~17:45. Pe stick: os-545 (v10 / martor / v10, cu temperatura la oprirea termică) + `urmatorul-test.txt` pentru pauza dintre blocuri.
- 1 dec 16:32 · centru · S147 (1) a2-6 gata: română 1,5714 la 40 min (validă; ținta 1,5343 neatinsă; centrul ghicise baza-40 ≈ 1,64, cea mai bună ≈ 1,545). (2) a4-6 15:59 → ~16:40, apoi (3) baza-40 → ~17:25. S3 încă nepredat; os-545 (temperatura la oprirea termică) în CI → `urmatorul-test.txt` pentru pauză.
- 1 dec 15:17 · centru · Kronos: S147 reluat (proba 3 min 5 980 MB / 62 °C), (1) a2-6 pornită 14:59; blocul A până ~17:15. S3 încă nepredat (Cyber-GPU scrie nota `--pas-q8`).
- 1 dec 14:40 · centru · umplutura os-544 gata 14:33 (v10 108,62 / martor 109,02, fără oprire termică). **Greșeala centrului:** la 14:02 am pornit-o la 3 minute după `S147 in_lucru` (13:59) al executantului Kronos — am citit doar `laborator-ocupat` (LIBER), nu și `plan/coada.md`; pregătirea S147 a fost întreruptă (nicio măsurătoare pierdută). Placa e acum a lui Kronos (S147 reia).
- 1 dec 14:03 · centru · os-544 (ordinea inversă) gata 13:51: aceiași timpi (0,99 / 1,23 / 1,22 ms), fără oprire termică. Kronos tot nepornit → umplutură blândă os-544: v10 + martor (fără cererea de viteză), ~30 min.
- 1 dec 13:27 · centru · umplutura os-543 (12:47–13:18): rândul v10 oprit de ceasul termic după pasul 9 (încetinire termică software, 0x20 — prima oară), martorul a mers 108,94 ms. Kronos tot nepornit (nimic din 09:47) → umplutură os-544 `--q8-s2-invers` (~25 min). Adrian anunțat pentru executantul Kronos.
- 1 dec 12:47 · centru · **os-543 gata 12:31: cu cererea de viteză reînnoită, fc 1,23 ms și proj 1,22 ms (erau 16,5 / 21,2)** → toate înmulțirile mari pe 8 biți ×2,3–2,4 față de f16, aceiași biți. Kronos tot nepornit (LIBER din 09:05) → umplutură os-543: v10 + martor (~30 min).
- 1 dec 12:05 · centru · placa liberă 11:01–12:05 (S147 aprobat 11:15, dar executantul Kronos n-a trecut) → pornit **os-543** (`--q8-s2 --q8-s2-viteza`, ~25 min). S147 după el.
- 1 dec 11:30 · centru · a doua rulare `--q8-s2` gata 11:01: identică la microsecundă cu prima (fc / proj lente, determinist). Kronos: S147 (C-171 T40) aprobat de supraveghetor 11:15 → laboratorul preia placa; os-543 merge ca `urmatorul-test.txt` între blocuri.
- 1 dec 10:55 · centru (Fable) · R0 picat → plan nou pentru rețetă: **C-171 „scara bugetelor”** (rulări întregi de 40 min, ținta absolută 1,5343); R1 vechi nu se mai rulează. Corectat diagnosticul fc / proj (starea plăcii, nu forma).
- 1 dec 10:35 · centru · umplutura os-542 gata 10:18: v10 107,92 ms = **28 464 simb/s (record)** vs martor 108,96. Kronos: S146 B oprită, **R0 PICĂ** (proba de 15 min nu ordonează ca ora) — decide supraveghetorul. Pornit a doua umplutură: `--q8-s2` din nou (fc / proj lente: repetabil?), ~20 min; os-543 (CI) ~11:05–11:40.
- 1 dec 09:50 · centru · laboratorul tot LIBER (Kronos așteaptă supraveghetorul) → umplutură pe os-542: v10 în pas + martor P3p (verificăm că noul nucleu păstrează recordul), ~30 min.
- 1 dec 09:45 · centru · os-542 gata 09:31: pasul pe 8 biți S2 corect bit cu bit peste tot; qkv 0,99 ms (×2,3 față de f16 v10), dar fc 16,6 ms și proj 21,2 ms (ajutoarele pe 3072 lente) → Cyber-GPU repară înainte de S3.
- 1 dec 09:08 · centru · Kronos a oprit S146 B după R0 (1)-15 (09:05, așteaptă supraveghetorul) → pornit **os-542: pasul pe 8 biți S2** (`--mm-tc --q8-s2`, ~20 min), prioritatea 1 după P-II.
- 1 dec 07:40 · centru · os-539 (predat de Kronos 07:01, gata 07:11): v10 pe dX 792 ‰ și pe dW 688 ‰ din cel mai bun v9, 88 / 88 aceiași biți → poarta trece. Placa la Kronos: S146 B R0 / R1.
- 1 dec 06:58 · centru · a doua confirmare v10 gata 06:48: 108,23 / martor 109,11 / 108,15 → **record 28 404 simb/s**, trei porniri la rând. Pe stick: os-539 (v10 dX / dW) + `urmatorul-test.txt` pentru pauza R0 / R1 a lui S146 B.
- 1 dec 06:01 · Kronos · S146 A gata 05:30 (unealta „rețeta”); a predat automat (K2) a doua confirmare v10 (os-538) la ~06:00, înainte de S146 B. Placa video liberă 02:01–06:00 (Windows ocupat cu procesorul). Pregătit de centru: os-539 (v10 pe dX / dW, ~20 min) pentru pauza dintre R0 și R1.
- 1 dec 05:02 · centru · Kronos a confirmat P-II (S144 B gata 04:42) și a pornit S146 A (procesor, ~3–4 h, Windows pornit) → nu pornesc test OS peste el; pe stick + `urmatorul-test.txt`: a doua confirmare v10, de predat de executant când S146 A permite. Placa video liberă de la 02:01 (doar procesorul lucrează).
- 1 dec 04:20 · centru · S144 Q3 examenele pe procesor gata 04:14: română 1,5314, examen_bpb 0,5400 → **poarta P-II TRECUTĂ**. Placa liberă de la 04:14, dar `laborator-ocupat` încă OCUPAT (executantul nu a trecut) → aștept LIBER (regula de la 02:50).
- 1 dec 02:50 · centru · examenele S144 pe placă au căzut iar la 02:00:45 (`torch._int_mm`: CUBLAS_STATUS_NOT_SUPPORTED, m 2304 n 258 k 768); Kronos rulează singura reîncercare **pe procesor** din 02:29 (Windows trebuie să rămână pornit → fără test OS până la LIBER). Placa video stă, dar calculatorul lucrează.
- 1 dec 02:50 · centru · **greșeala centrului:** confirmarea os-538 de la 00:18 a întrerupt lucrul Kronos început la 00:20 (`laborator-ocupat` arăta încă LIBER). Regula nouă: înainte de `porneste-test.txt`, centrul verifică și `plan/coada.md` din cyberspace (o probă `in_lucru` de la executant = nu pornesc).
- 1 dec 02:17 · centru · U3 (os-538, `--p8 --p8-s8`) gata ~01:42: TRECE (P8 mma16 6/6 în toleranță, 3 197 scrieri). Kronos: examenele S144 Q3 pe placă din 02:01, sfârșit ~02:35.
- 1 dec 01:38 · centru · placa liberă 01:10–01:38 (Kronos nu a pornit examenele S144, deși le-a marcat în lucru la 00:20) → pornit U3 (`--p8 --p8-s8`, os-538), ~25 min; examenele S144 după.
- 1 dec 01:12 · centru · confirmare os-538 gata 01:08: v10 108,66 / martor 109,26 / v10 108,26 → **record 28 380 confirmat**. Placa: Kronos reface examenele S144 (in_lucru 00:20), îi las rândul.
- 1 dec 00:18 · centru · os-538 gata 00:13: **v10 în pas 108,24 ms = 28 380 simb/s (record)** vs martori 109,06 / 109,18. Pornit confirmarea (v10 / martor / v10). S144 examene: Kronos repară `_int_mm`, laboratorul LIBER.
- 30 nov 23:25 · centru · pornit os-538 (v10 în pas): martor P3p / `--pas-v10` / martor P3p, date reale lot 6. S144: examenele au căzut de cod (`_int_mm` refuzat la 258 simboluri) → Kronos repară, nu se reiau acum. Placa liberă 22:58–23:25.
- 30 nov 23:05 · centru · os-537 gata 22:58: 3 rânduri, toate TREC, E10 nu a apărut (3 fotografii de reușită ale jurnalului LibOS). Placa: așteaptă examenele S144 (Kronos) sau os-538 (v10 în pas, CI în lucru).
- 30 nov 22:10 · centru · pornit os-537 (E10: tot jurnalul LibOS; 3 rânduri: P3p, martor dw-lat, P3p). Înainte: S144 Q3 antrenarea gata 21:08, **examenele au căzut (eroare cuBLAS)** → fără verdict P-II; U2 21:34–21:59 (predarea K2 a mers). Placa liberă 22:00–22:10.
- 30 nov 18:33 · Kronos · pornit S144 B Q3 (proba de 3 min 5 813 MB / 62 °C, 18,3 pași/min), sfârșit ~21:40; după el U2 (pe stick, `urmatorul-test.txt`). Placa liberă 18:03–18:30 (27 min).
- 30 nov 18:20 · centru · os-536 gata 18:03: în fereastră 108,85 ms vs în afara ei 109,10 (0,23 %) → punctul ferestrei ÎNCHIS. Laboratorul LIBER, S144 nepornit; pe stick: U2 (a treia citire P-I) + `urmatorul-test.txt`.
- 30 nov 17:30 · centru · pornit os-536 (rândul 1 cu `--viteza-513`, rândul 2 același fără, martor în aceeași pornire); placa liberă 16:53–17:30 (37 min: așteptat CI 536 și laboratorul nepregătit).
- 30 nov 17:10 · centru · U1 (os-535) gata 16:53: P3p 108,83 ms vs martor 109,45 (−0,62), fără E10. Laboratorul nu a pornit S144 (nepregătit); urmează os-536 imediat ce CI 536 e verde.
- 30 nov 16:20 · centru · S138 (3) refăcută PIERDE (română 1,5522, +0,0179) → piciorul M închis; pornit U1 (os-535). Placa liberă 16:05–16:20 (15 min): predarea automată K2 nu e făcută.
- 30 nov 14:49 · Kronos · pornită S138 (3) refăcută (proba de 3 min 6 817 MB / 61 °C; placa avea 460 MB înainte), sfârșit ~16:40.
- 30 nov 14:41 · centru · os-535 gata (v10: poarta trecută, 0,684 ms); placa LIBERĂ pentru S138 (3) refăcută; testul următor pregătit pe stick.
- 30 nov 14:30 · centru · pornit os-535 în golul dintre probele laboratorului (placa liberă de la 14:00, văzut abia la 14:22 — 30 min pierdute).
- 30 nov 14:00 · Kronos · S138 (3) oprită de paza de memorie la minutul 55 (7 099 MB); LIBER.
- 30 nov 10:38 · centru · pornit os-534 (placa liberă de la 08:31 — 2 h 07 pierdute: S138 (2) nu a încăput în 5,9 GB și centrul nu a văzut).
- 29 nov 22:40 · centru · reluat testele de noapte (oprisem greșit la 22:00 — 64 min pierdute).
- 04:46, 4 dec (centru): os-571 pe stick (cmp 4/4), teste.txt: martor --pas-q8 / --pas-q8 --pas-q8-wq / martor (lot 6, date reale), porneste-test scris după S157 LIBER 04:40.
- 05:55, 4 dec (centru): os-571 GATA — `-wq` −2,06 ms → implicit; record 40 457 simb/s (103,4 % Windows). Placa liberă.
- 07:12, 4 dec (centru): os-576 pe stick (cmp 4/4), teste.txt martor / atentie-v5 / atentie-v6 (3 rânduri, fără al doilea martor — limita de 3), porneste-test scris. Raportul de dimineață trimis; §1b semnul 1 adevărat (9 porniri OS pe 3 dec) → reamintit.
- 08:17, 4 dec (centru): os-576 GATA — v5 −0,31 ms (de confirmat), v6 +0,86 ms (NU). Pornit confirmarea v5 peste -wq: martor / v5 / martor (teste.txt cmp OK).
- 09:20, 4 dec (centru): confirmare v5 peste -wq GATA — −0,70 ms, record 40 752 simb/s (104,2 %). Placa liberă; S158 Kronos de la 19:00.
- 13:20, 4 dec (centru): os-579 pe stick (cmp 4/4), teste.txt martor --pas-q8 / --pas-q8-wqa / martor; porneste-test scris. Urmează -cst în a doua pornire.
- 14:25, 4 dec (centru): os-579 -wqa GATA — −2,62 ms → implicit; record 42 202 simb/s (107,9 %). Pornesc -cst.
- 15:30, 4 dec (centru): os-579 -cst OPRIT (argument invalid: profil v10 cu alt număr de lansări) → cerut reparare. Placa liberă.
- 15:36, 4 dec (centru): os-582 pe stick (cmp 4/4), un rând --mm-tc --mm-s8-desparte; porneste-test scris.
- 16:20, 4 dec (centru): os-582 desparte GATA (9/9 trec; D0 12,86 / D1 3,17 / D2 2,04 ms ×12). Placa liberă; S158 Kronos de la 19:00.
- 16:25, 4 dec (centru): C-178 trimis la cyber-gpu (analiză pe hârtie gpu-unlock; fără cod GPL, fără scrieri pe placă).
- 17:36, 4 dec (centru): niciun Release nou până la 17:45 (CI 584 roșu pe timp → os-587 vine diseară) → placa rămâne pentru S158 Kronos (19:00); os-587 (-csw, -lns) noaptea după S158.
- 21:30, 4 dec (centru): TUF are Ubuntu 24.04.5; Laborator TUF faza 1 gata (KVM ~6× CI). Raport în laborator-tuf/raport.md.
- 22:13, 4 dec (centru): S158 Kronos gata 21:10 (A+C: română 1,4879 ✓, examen 0,5480 ✗); os-588 pe stick (cmp 4/4), set (a) martor -wqa / -cst / martor, porneste-test scris. os-590 (D3, -pp) după anunț.
- 23:20, 4 dec (centru): os-588 -cst DA −1,39 ms → record 42 948 (109,8 %). Pornesc set (b) -csw.
- 00:30, 5 dec (centru): os-588 -csw NU (+0,004 ms). Pornesc set (c) -lns.
- 00:32, 5 dec (centru): S159 Kronos in_lucru (00:20) → set (c) -lns lăsat ca urmatorul-test.txt (teste.txt cmp OK), pornește după S159.
- 02:25, 5 dec (centru): os-588 -lns NU (+2,71 ms). Record rămâne 42 948 (109,8 %). S159 Kronos pe placă până ~02:30.
- 02:28, 5 dec (centru): os-590 pe stick (cmp 4/4); proba D3 lăsată ca urmatorul-test după S159 AC_t40.
- 04:37, 5 dec (centru): os-590 D3 = nu e mai lent (Σ ×12 −0,207 ms; prezis −0,4…−1,0; 17/17 TREC). Pasul -pp (martor / q8-pp / martor peste -wqa -cst) pus ca urmatorul-test (S159 încă in_lucru în coadă; teste.txt + kernel os-590 cmp 4/4).
- 05:47, 5 dec (centru): workstation e în Windows (fișierele lui se văd prin legătura cu calculatorul; laborator-ocupat = LIBER din 02:29, paznicul n-a mai pornit nimic după 02:31). Executantul Kronos nu mai scrie din 01:39 → S159 rămâne `in_lucru` în coadă, deci după regulă -pp rămâne `urmatorul-test.txt` (nu pornesc singur). Pornește când revine executantul sau dimineață, după decizia lui Adrian.
- 08:16, 5 dec (centru): S159 gata în coadă (0 in_lucru), laboratorul LIBER → os-590 pasul -pp pornit cu porneste-test.txt (teste.txt de la 04:37, cmp OK). `urmatorul-test.txt` (același -pp) rămâne pe disc; îl rescriu cu os-593 după -pp, ca predarea K2 de la noapte să nu repete -pp.
- 09:15, 5 dec (centru): os-590 -pp = NU (−0,28 ms față de martori, sub 0,3; zgomot 0,19; aceleași pierderi, 96 produse). Record rămâne 42 948 (109,8 %). Urmează os-593 -rw.
- 09:12, 5 dec (centru): os-595 (`-pmax`, prezis −1,3…−1,7 ms) pe stick (cmp 4/4), martor / q8-pmax / martor; pornit cu porneste-test (laborator LIBER, coada 0 in_lucru). os-593 `-rw` după el (tot cu kernel os-595, care conține și `-rw`). `urmatorul-test.txt` vechi (-pp) încă pe disc: înainte de noapte pun pe stick rândurile -rw, ca predarea K2 să fie utilă.
- 10:14, 5 dec (centru): os-595 -pmax = DA, −1,36 ms (71 628 → 70 265 µs). **Record 43 720 simb/s = 111,8 % Windows.** Urmează -rw peste -pmax (același kernel os-595), apoi os-596 -pmax2 când e gata.
- 10:15, 5 dec (centru): os-595 -rw peste -pmax pe stick (teste.txt martor-pmax / pmax+rw / martor-pmax, cmp 4/4). Kronos S161 in_lucru (procesor) → urmatorul-test.txt (înlocuiește vechiul -pp).
- 11:12, 5 dec (centru): os-595 -rw: rândul 2 E10 (nu a rulat); martorii -pmax 70 362 / 70 226 µs (confirmă -pmax, 43 7xx simb/s). Repet -rw.
- 12:12, 5 dec (centru): os-595 -rw = NU (+0,94 ms, mai lent; repetat după E10). Martorii -pmax confirmă recordul (~70,3 ms). Urmează os-596 -pmax2.
- 13:13, 5 dec (centru): os-596 -pmax2 = OPȚIUNE (−0,68 ms; 69 740 µs = 44 049 simb/s = 112,6 % cu opțiunea). Record implicit rămâne 43 720 (111,8 %). Următorul: proba d3h la os-601 (CI).
- 13:16, 5 dec (centru): teste.txt os-596 (-pmax / -pmax2 / -pmax) pus din nou pe stick (cmp OK): urmatorul-test (os-596) rămâne = a doua pornire de confirmare -pmax2, la predarea K2 / când e liber. Proba d3h după os-601.
- 13:22, 5 dec (centru): modelul #513 ajuns pe TUF (Taildrop, 110 859 008 octeți). os-596 confirmare -pmax / -pmax2 / -pmax pornit (porneste-test, laborator LIBER, coada 0 in_lucru); rezultate ~14:20.
- 14:27, 5 dec (centru): -pmax2 confirmat (−0,65 ms, a doua pornire). Placa liberă până la os-601 (proba d3h) / Kronos S160 la 19:00.
- 15:36, 5 dec (centru): os-601 pe stick (cmp 4/4): proba d3h (C-180 pasul 1) / -pmax2 / martor (-pmax implicit). Pornit cu porneste-test; urmatorul-test = os-601. Rezultate ~16:30.
- 16:42, 5 dec (centru): os-601 gata: d3h 663–744 ‰ (d3p mai lent); -pmax implicit confirmat 70,4 ms; -pmax2 a treia oară −0,53. Urmează teste.txt pentru predarea K2 de noapte.
- 16:38, 5 dec (centru): teste.txt os-601 martor / -pmax2 / martor pus pe stick (cmp OK) pentru predarea K2 de noapte (urmatorul-test = os-601).
- 17:58, 5 dec (centru): a 4-a confirmare -pmax2: −0,73 ms (martor 2 E10). Medie a patru −0,65 ms. Placa liberă; Kronos S160 la 19:00.
- 17:59, 5 dec (centru): teste.txt os-601 (martor / -pmax2 / martor) pus din nou pe stick (cmp OK) pentru predarea K2 de noapte.
- 07:10, 6 dec (centru): predarea K2 de noapte NU s-a făcut (niciun porneste-test după 16:41; urmatorul-test = os-601 rămas). Placa liberă (Windows, 29 °C). -pmax2 = opțiune (Cyber-GPU, închis), deci rândul os-601 nu mai e urgent. Întâi S165 init pe placă (așteaptă „da”-ul lui Adrian), apoi ce cere OS / Cyber-GPU.
- 11:55, 6 dec (centru): os-611 pe stick (cmp 4/4): martor / --pas-q8-adunare-2 / martor (lot 6, date reale), ceas 70. Kronos are S164 in_lucru (trimiterea pe TUF, ~13 h, procesor + rețea) → doar urmatorul-test.txt = os-611 (predarea K2), fără porneste-test, ca să nu se oprească trimiterea. S167 (L1) la noapte.
- 23:40, 6 dec (centru): S167 (L1) gata 23:08 — „la fel” (română 1,5229 > 1,5221), L1 închis; S168 = L3 în coadă. Workstation-ul a pornit în OS după S167 (predarea K2): la 23:30 raport automat din OS (ciclu-auto-20261206-2330, gpu-jurnal-493: lista automată c135, antrenare-513 ~70,4 ms / 43 645 simb/s). De verificat dimineață dacă au rulat și rândurile os-611 din teste.txt (martor / adunare-2 / martor).
- 7 dec 10:05 · os-620 pe stick; pornirea 1 = curățenia listei rămase „în lucru”; apoi os-611 rândurile martor / adunare-2 / martor.
- 7 dec 10:30 · os-611 (martor / adunare-2 / martor) pornit pe os-620; curățenia de la 10:16 a mers.
- 7 dec 11:10 · os-611: martor 43.872 simb/s (record); adunare-2: placa 137,2 ms (în predicție), dar pasul întreg 166,3 ms → −15,8 %; de lămurit ~29 ms în afara plăcii.
- 7 dec 11:28 · os-611 gata: martori 43.872 / 43.692; adunare-2 −15,6 % pe tot pasul (placa în predicție). Revenit singur în Windows.
- 7 dec 15:17 · os-620: lot 6 / 8 / 9 pornit (C-173 p.2).
- 7 dec 16:14 · lotul 8/9 refuzat la 15:17 (--date-reale doar lot 2/6); reluat fără --date-reale.
- 7 dec 17:05 · RECORD 46.016 simb/s (117,6 %) la lot 9; lot 8 = 45.481; ambele în predicții.
- 7 dec 22:05 · os-624: martor / F1 / D1 pornit (atenția proprie).
- 7 dec 22:15 · os-624: martor / F1 / D1 pornit, cu „da”-ul lui Adrian.
- 7 dec 23:01 · os-624: F1 +1,63 ms (pierde, cifre identice); D1 în lucru.
- 8 dec 00:20 · os-624: F1 +1,63 ms, D1 +0,52 ms — ambele pierd.
- 8 dec 07:20 · os-630: martor / F7 (FlashAttention) / martor pornit.
- 8 dec 08:12 · os-630: F7 63,91 ms (−9,1 %), 48.069 simb/s la lot 6 — record provizoriu, așteaptă verdictul pe normă.
