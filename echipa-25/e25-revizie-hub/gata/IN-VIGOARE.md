# Rândul `- în vigoare:` pentru C-205, C-210, C-211 (runda a șasea, nota centrului 24 dec 09:34)

Scris de `e25-revizie-hub`, 24 dec 2026, 09:41–09:44 (din `date`), pe `COMENZI.md` de la 09:40 (90.797 de octeți). **Nimic pus în hub.**
Am verificat „făcut / deschis” în `stare/*.md` și în `main`-ul public al OS-ului (`d6a92c8`, 09:20, doar citit). Unde n-am găsit niciun semn că un lucru e făcut, îl las **în vigoare** („n-am găsit semnul”): e mai bine să rămână un rând în plus decât să plece un ordin.

## Cum pui (o comandă + o verificare)
```
python3 echipa-25/e25-revizie-hub/gata/pune_in_vigoare.py --aplica   # cele 3 rânduri, înaintea primei note a fiecărei comenzi
python3 echipa-25/e25-revizie-hub/gata/prag_comenzi.py --aplica      # copia întreagă în arhiva/2026-12-24/COMENZI-<HHMM>.md, apoi mutarea
```
- `pune_in_vigoare.py` sare o comandă care are deja rândul și verifică singur că **nu s-a schimbat nimic altceva** (fișierul nou minus cele 3 rânduri = cel vechi). Fără `--aplica` doar arată.
- **Probat pe o clonă (09:43):** 90.797 → 94.340 (cu rândurile) → **70.406 de octeți** după prag; 20 de note mutate (10 la C-210, 10 la C-205), copia din arhivă identică la octet, `exit 0`. A doua rulare a lui `pune_in_vigoare.py`: „SĂRIT” la toate trei.
- **Rămân peste 8.000:** C-210 **12.338** și C-205 **13.369** (ținta de 8.000 nu se atinge doar din note; vezi „Ce mai trebuie”). C-211 are 4.329 de octeți: nu pleacă nimic, rândul e doar ca să fie gata.

## Rândurile (textul exact e în `pune_in_vigoare.py`; aici, același, de citit)

**C-205** (1.499 de octeți): **Mărirea:** la 16 × 768 din modelul antrenat; comparația mărit / nemărit după regula S222 (B câștigă dacă româna_B ≤ româna_A − 0,005 și N1_B ≤ N1_A − 0,01, cu paza N2 / N4 / `examen_bpb`); peste 16 × 768, alt „da” (`DECIZII.md` 23 dec 10:40). **Startul B = varianta (a)**: modelul nopții 1 mărit, pe `ferestre.bin` S230, comparat cu A2; comparația o scrie Kronos înainte de capătul lui A2 (24 dec 09:36). **Datele = Varianta 1** (23 dec 19:55). **Nu se pornește pe jumătăți** (23 dec 20:32). **`conversatie-2`:** descărcarea are „da”, amestecul cere alt „da” (23 dec 22:41; nota 07:44). **Centrul aprobă în locul lui Adrian** doar în granițele date: ≤ 16 × 768, text scris de oameni, regula S222 (24 dec 07:30, împuternicirea 07:22). **A-1 pe modelul brațului A**, când are loc (08:17). **Legarea tabelului de numărări** = hotărârea lui Adrian (24 dec 07:08; nota 09:36).

**C-210** (1.298 de octeți): **Ordinea:** C-205 primele pe placă, probele între ele; **E-1 amânată** până după Kronos mărit și antrenat; **A-1** repetată la fiecare model nou (23 dec 09:13). **cyber-universe:** după Z9-1, Z9-2, Z7-3 (nota 08:54), restul „Primelor 10” din `CONSTATARI.md` / `CONSTATARI-2.md`, cu Z7-1 (18:06, 19:16); notarea T1 / T2 / T3 (19:16); la cele cinci note: sumele celor 3 validări, martorul europarl, fișierele N5 (18:40). **cyber-gpu:** K4, K3, apoi N3–N4; restul din `VITEZA.md` doar cu măsurare cerută centrului. **kronos:** fișierele N5 în `MANIFEST.json` EC-1 (18:40); regula biților la un examen nou (19:50); `laborator-ocupat.txt` și la procesor (19:06). **examene:** refuzul la context fără `itemi_c2.jsonl` (19:50). **Mărirea** mai departe: ca în C-205.

**C-211** (743 de octeți): planul T0–T6 are „da”-ul lui Adrian până la aplicația finală (`DECIZII.md` 24 dec 02:26); granițele rămân; **legarea o pregătește `e25-integrator`**, cyber-universe doar o unește, după C-205 / C-210 (07:45, în locul „legării pe ramură” din 04:44); **cyber-universe răspunde** la cele 6 întrebări din `telecomanda/TEREN.md` §4, la întrebarea 7 din `T0-d-cyber-universe.md` și la dosarul fișierelor (`T4-cyber-universe.md`); repornirea releului și instalările: „da”-ul lui Adrian direct la Laborator.

## C-205 — notele care pleacă și de ce nu mai sunt în vigoare (10)
| Nota | Ce mai e ordin (→ în rând) | De ce poate pleca |
|---|---|---|
| 23 dec 10:40 | mărirea 16 × 768, regula S222, „peste 16 × 768 alt da” | făcută: S222 pre-înregistrată, G-1a trecut (`stare/cyber-gpu.md`); hotărârea trece în rând |
| 23 dec 11:24 | — | răspunsă: OS 12:19 (P6-588, la rezultat), Kronos la verdictul K-C1 |
| 23 dec 19:55 | Varianta 1, textele puse deoparte | făcută: S225 (pachetul V1), noaptea A a rulat pe V1; hotărârea trece în rând |
| 23 dec 20:32 | „nu pe jumătăți, oricât de târziu” | împlinită pentru noaptea A; ca regulă trece în rând |
| 23 dec 22:34 | — | răspunsă de Kronos (23:20, la nota 22:41: S227, `intrebari.jsonl` în repo-ul Kronos); înlocuită de 22:41 |
| 23 dec 22:41 | descărcarea `conversatie-2` = DA; amestecul = alt „da” | sarcina e în coada Kronos (S227, după 22:45 azi, nota 08:52); hotărârea trece în rând |
| 24 dec 05:18 | — | răspunsă: S228 gata 07:45 (`examen_bpb` lămurit acolo) |
| 24 dec 06:27 | — | făcută: modelul la Kronos, S228 gata |
| 24 dec 07:44 | granițele împuternicirii; `conversatie-2` nu la noapte | înlocuită de 08:17 (noaptea = A2) și 08:52 (orele noi); granițele trec în rând |
| 24 dec 08:17 | A-1 pe modelul brațului A | înlocuită de 08:52 (ora A2) și 09:36 (startul B); pachetul S230 primit; A-1 trece în rând |

**Rămân (ultimele 3):** 08:52 (orele de azi: OS 13:45, A2 ~15:30, Windows ~22:45 — **în vigoare până diseară**), 08:54 (B pe drumul W, D1 / L12, întrebările `e25-pachete` → S231 / S232 — în vigoare), 09:36 (startul B — în vigoare). După 22:45, 08:52 devine istorie: atunci poate pleca.

## C-210 — notele care pleacă și de ce nu mai sunt în vigoare (10)
| Nota | Ce mai e ordin (→ în rând) | De ce poate pleca |
|---|---|---|
| 23 dec 09:13 | E-1 amânată; A-1 la fiecare model nou | G-1 trecut (G-1a TRECE); jurnalul pierderii pe fereastră făcut (`--pierderi-ferestre`, P6-587 `1389161`); ordinea trece în rând |
| 23 dec 10:45 | — | făcută: `laborator-tuf/UNELTE-LIPSA.md` (lista cerută) |
| 23 dec 17:31 | — | răspunsă: Kronos Î4 / Î6 / §2–§5 / §10 (19:15, la rezultat); Î3 reluată în C-205 08:54 (4) → S231; legarea notelor EC-1 = `e25-integrator` (C-210 08:54 (4)) |
| 23 dec 18:06 | restul „Primelor 10”; K4, K3; restul `VITEZA.md` cu măsurare | făcute: K1 (P6-593 `36dee32`; tăierea 1,000 confirmată la noaptea A), Z4-1…Z5-2 (P6-594 / P6-595, `stare/cyber-universe.md`), cele 4 ramuri ale Laboratorului (`0018116`, `b1476f7`, `24127a9`, `436b0d6` sunt în `main`), K2 / K5 (P6-599); ce rămâne trece în rând |
| 23 dec 18:25 | — | răspunsă: Kronos 19:15 (Î8, §11–§13, rândul de noapte) |
| 23 dec 18:40 | cele cinci note (sume, europarl, N5); fișierele N5 la Kronos | făcute: M-1 reluat (P6-596 `748dc1e`: starea peste 4 GiB, fiecare formă cu memoria ei, „NU ÎNCAPE”), M-2 pregătit (`--p-comun`, azi 14:00); **n-am găsit semnul** pentru sumele / europarl / N5 → rămân în rând |
| 23 dec 19:06 | `laborator-ocupat.txt` și la procesor | preluată de Kronos (regulă în `plan/coada.md` de la S224); trece în rând ca regulă |
| 23 dec 19:16 | T1 / T2 / T3; Z7-1; N3–N4 | N1: regula hotărâtă de Kronos (AdamW gol, 19:30; C-205 08:54); Z9-1 / Z9-2 / Z7-3 reluate în nota 08:54 (2); **n-am găsit semnul** pentru T1–T3 și Z7-1 → în rând |
| 23 dec 19:50 | regula biților; refuzul `itemi_c2.jsonl` | Î9–Î12 răspunse (Kronos 20:05; S226 gata, C-205 08:25); K3 trece în rând; **n-am găsit semnul** pentru refuzul `examene` → în rând |
| 24 dec 07:08 | legarea = hotărârea lui Adrian | făcută: S229 „merită legat” (C-205 09:36); hotărârea trece în rândul C-205 |

**Rămân (ultimele 3):** 07:44 (întrebările (a)–(c) pentru noaptea 24 → 25 — **răspunsă** de Cyber-GPU 08:15 și înlocuită de 08:17: la următoarea trecere poate pleca), 08:17 (drumul B, ordinea zilei — în vigoare), 08:54 (lista lui B, reparațiile, Z7-4 `ea69c0a` **încă neunit** în `main`, `--note-ec1` — în vigoare).

## C-211 — nimic nu pleacă (4.329 de octeți, sub prag)
Dacă va trece de 8.000: 03:01 și 04:44 pot pleca (legarea e înlocuită de 07:45; întrebările lor sunt în rând); 07:45 rămâne. La 09:40 `- rezultat:` e gol: cele 6 + 1 + 1 întrebări n-au încă răspuns.

## Ce mai trebuie ca C-205 și C-210 să coboare sub 8.000 (nu e treaba programului)
- **C-210:** `- stare:` 2.182 (prag 800) și `- rezultat:` 2.623 (prag 1.500) — le scurtează Cyber-GPU / OS / Kronos, cu amănuntele în `stare/<id>.md`; nota 07:44 poate pleca deja (răspunsă). Atunci: ~12.338 − 1.380 − 1.120 − 872 ≈ **8.950**; cu nota 08:54 (2.232) scrisă scurt, cu trimitere la fișier, ~**7.500**.
- **C-205:** `- rezultat:` 1.738; notele 08:52 (2.613) și 08:54 (3.651) sunt peste 1.500 — după 22:45 08:52 poate pleca (marcând 08:54 și 09:36 ca rămase), și atunci ~**10.750**; sub 8.000 abia când 08:54 e scrisă scurt sau răspunsă (S231 / S232). Rândul meu `- în vigoare:` (1.499) e la limita unei note; dacă îl vrei mai scurt, primele de tăiat sunt parantezele cu regula S222 (sunt și în `docs/preinregistrari/` la Kronos).
- Asta confirmă ce am scris în runda a cincea: 8.000 se ține doar dacă proiectele își scriu scurt `stare` / `rezultat` și centrul notele lungi. Ca țintă, nu ca regulă (cum ai hotărât), e bine.
