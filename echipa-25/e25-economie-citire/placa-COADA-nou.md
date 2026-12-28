# Coada plăcii de pe workstation

Istoria până la 8 dec: `arhiva/2026-12-08/COADA.md`. **Istoria 8–22 dec (întreagă, 205 rânduri): `arhiva/2026-12-22/COADA.md`.** **Jurnalul 22–23 dec (41 de rânduri) și „Acum” de la 07:50: întregi în `arhiva/2026-12-24/COADA-1718.md`.**
Ținută de centrul de comandă. Regulile plăcii stau într-un singur loc: `RESURSE.md`, „Placa”. Procedura unei probe: `placa/GHID_OPUS.md`. Limită: 80 de rânduri (`REGULI.md` §3); la depășire, centrul arhivează (§9).

## Acum (24 dec, 16:46 — după rândurile de jos 15:49–16:31 și `centru/PREDARE.md` 16:46; scris de e25-revizie-hub, de verificat de centru)
| Cine | Lucrarea | Stare |
|---|---|---|
| Kronos (Windows) | pe procesor: S236 (lotul căderii), apoi S231 / S234 / S235 (`plan/coada.md` al lui Kronos) | „WINDOWS LIBER PENTRU KRONOS” la 16:31 (C-205) |
| OS + Cyber-GPU | A2: NaN la pasul 90.290, de două ori la fel (15:27, 16:24) → **nevalidă, fără verdict** (regula Kronos, 16:20); unde apare numărul nefinit + paza (C-210, 16:27) | coada din hub `OPRITA`; punctul 88.000 neatins și de lăsat așa |
| OS | seara: DP (r), (b), (m), (a) pe `cand-801p`, apoi M-1 / M-2 cu rânduri „pe parcurs” (`ceas 120`, fără Telecomandă legată); V4 în `placa/coada-os-amanate.md` | doar după ce `e25-revizie-os` și `e25-revizie-motor` spun că rândurile nu ating punctul 88.000 (PREDARE 16:46) |
| Kronos + Cyber-GPU | **brațul B** (16 × 768, regula A / B) | după lămurirea NaN-ului lui A2 (C-205, C-210) |
| OS + telecomanda | ecranul viu merge pe workstation (10:30, C-189 / C-211); controlul de departe | nimic pe workstation cât rulează o antrenare |

Pe stick: `cand-801k` (`36dee32`; verificat 15:56). Pe Kingston: OS 1.9 (`cand-795b`) + firmware + Kronos (neschimbat din 22 dec). Coada OS: următorul rând **Q-27**. Urgența: următorul rând **15** (14 făcut la 15:54). Pornirile pe placă din 24 dec și din noaptea 24 → 25: aprobate dinainte, cu marginile lor (Adrian 16:30, `DECIZII.md`).

## Jurnalul plăcii (cel mai nou JOS; un rând: ora, cine, ce, de ce)
- **Istoria mutată pe 28 dec 2026 (57 rânduri, 32083 octeți):** întreagă în `arhiva/2026-12-28/placa-COADA-mutat.md` (nimic șters, niciun rând schimbat).
- 2026-12-27 00:15 · centru · PORNITĂ proba I16 (încăperea 16 × 768, cererea 2e57096; cand-857e pe stick, la octet; lista e25-revizie-os PROBA-2e57096-I16.txt, 275 octeți, sha f1c09294…: ceas 30, ore-max 1, antrenare punct-513, rândul I16 fără --ferestre-pachet, antrenare punct-513): porneste-test.txt scris la 00:15. ~15 minute în OS.
- 2026-12-27 00:39 · centru · TERMINATĂ proba I16 (00:19–00:27): 3 rulate, 0 refuzate; 16 × 768 ÎNCAPE, 1.280 MiB liberi, 349,5 ms pe pas; stick curat (cand-857e), Windows, LIBER.
- 2026-12-27 07:07 · centru · PORNITĂ lista „modelul nopții 2 pe stick” (cand-857e): ceas 20 · antrenare model-pe-stick 117064; porneste-test.txt scris la 07:07. ~10–20 de minute în OS.
- 2026-12-27 08:42 · centru · TERMINATĂ lista „modelul nopții 2 pe stick” (07:14–07:52): 1 rulate, 0 refuzate; D:\kgr-din-os\model_513_pas_117064.kgr, sha 2e4ee35e…6f82; stick cand-857e, Windows, LIBER.
- 2026-12-27 11:39 · centru · PORNITĂ proba GC (urcarea pazei --garda-creste 250, cererea a9819f2; cand-857g pe stick, la octet; lista e25-revizie-os PROBA-a9819f2.txt, 304 octeți, sha 4325c7b4…: ceas 30, ore-max 1, antrenare punct-513, rândul A2 cu --garda-scara --garda-creste 250 --nefinit-unde --din-deoparte 88000, antrenare punct-513): ~1 h, nimic scris în /disk/antrenare/.
- 2026-12-27 12:55 · centru · TERMINATĂ proba GC (11:44–12:44, cand-857g): 2 rulate, 0 refuzate (oprită de ore-max după pasul 97.119); GC-1 … GC-5 DA → TRECE; 0 puncte scrise; stick cand-857g, Windows.
- 2026-12-27 18:46 · centru · PORNITĂ proba A3 (rândul nopții la 16 × 768 ca probă, cererea 2ea6c31; cand-857h pe stick, la octet; lista 344 octeți, sha c575006d…: ceas 30, ore-max 1, antrenare punct-513, rândul cu --faza-bucati --mareste-16 --garda-scara --garda-creste 250, antrenare punct-513): ~20–25 min, scrie doar punct-proba.ck.
- 2026-12-27 19:25 · centru · TERMINATĂ proba A3 (18:53–19:11, cand-857h): 3 rulate, 0 refuzate, 1.057 s; A3-1 … A3-6 DA → TRECE; 114,7 ms pe pas, 4.020 MiB liberi; punct.ck 117.064 același la ambele capete; stick cand-857h, Windows.
- 2026-12-27 22:49 · centru · PORNITĂ proba ZERO-ACC (A2, cererea 7ebab60; cand-857i pe stick, la octet; lista GC 304 octeți, sha 4325c7b4…): ~1 h, nimic scris în /disk/antrenare/; martor = proba GC.
- 2026-12-28 00:06 · centru · TERMINATĂ proba ZERO-ACC (27 dec 22:53–23:54, cand-857i): 2 rulate, 0 refuzate (oprită de ore-max după pasul 97.325); ZQ-1 91 / 91 la bit, ZQ-2 0,046 s în loc de 65,9 s → TRECE; 0 puncte scrise; punct.ck 117.064 același; stick cand-857i, Windows.
- 2026-12-28 02:43 · centru · PORNITĂ proba A4, pornirea 1 din 2 (oprire și reluare la 16 × 768; cand-857j = bdca408 pe stick, la octet; lista 345 octeți, sha 9e808dd8…: rândul A3 cu 26.000 de pași, tăiat de ore-max 1): ~1 h 05; scrie doar punct-proba.ck. Pornirea 2 = aceeași listă, același candidat.
- 2026-12-28 04:02 · centru · proba A4: pornirea 1 gata (02:49–03:50; 22.036 de pași, tăiată de ore-max, 12 puncte); PORNITĂ pornirea 2 (aceeași listă 345 octeți, același cand-857j): reia de la 22.036, ~15–20 min.
- 2026-12-28 04:37 · centru · TERMINATĂ proba A4 (pornirea 2: 04:08–04:26, 3 rulate, 0 refuzate): REIAU de la 22.036, 26.000 / 26.000 toți numere, 0 refaceri; poarta pe bucăți ÎNCAPE (3.631 MiB) → TRECE; punct.ck 117.064 același; stick cand-857j, Windows.
- 2026-12-28 15:00 · centru · centru · porniri pe loc la 15:00 (Adrian 28 dec 14:57 „Profită de el la maxim până la ora 20”): sesiunea OS, supraveghetorul Kronos, Cyber-GPU — pornite; biblioteca și examene — pornirea refuzată de paza automată a aplicației (nu am ocolit-o): își citesc notele la ora lor programată.
- 2026-12-28 18:20 · centru · PF-4 pornită 18:20: cand-857q (73e5bd8), lista LISTA-PF4-73e5bd8.txt (sha 0d1ba7a8…8798), ~50 min + pornire; raportul brut D:\auto\raport-20261228-<ora pornirii OS>.txt; așteptat: PT-1…PT-4 din predicția Cyber-GPU 535
- 2026-12-28 19:15 · centru · PF-4 GATA 19:10 (citit 19:15): toate cifrele prezise ținute — trecerea după pasul 5175, simboluri INCAPE marja 1035, liber 1280, 8000/8000 pași, 0 refaceri; punct.ck 117064 la fel la ambele capete. rezultate/2026-12-28-workstation-pf4/REZULTAT.md
