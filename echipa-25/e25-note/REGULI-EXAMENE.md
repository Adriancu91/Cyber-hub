# Regulile de notare ale celor patru examene noi (RAT-1, PLAN-1, context, COD-1), citite din cod

Scris de `e25-note`, 23 dec 2026 (runda a treia, pasul 8). **Doar citire de cod**, din hub, `examene/<examen>/program/`
(hub la `320d710b6`; sumele SHA-256 ale celor patru `noteaza.py` sunt mai jos, ca oricine să vadă dacă s-au schimbat).
Rândurile („r. 46”) sunt ale acelor fișiere. Fiecare regulă de aici e și în crate-ul `note_examene/` și e probată pe
vectori (§6). „Sigur” = drumul urmărit de două ori și probat pe vectori; „probabil” = doar citit.

| examen | fișier | SHA-256 |
|---|---|---|
| RAT-1 | `examene/rationament/program/noteaza.py` | `8c9dd80ebb3fe4028432355234f6e9a88676e9ee6dab55b7b38cbcb22daecdb8` |
| PLAN-1 | `examene/planificare/program/noteaza.py` | `05638a42553d48ce5d328e9d75c8d98c3026b81c6c2bbd66a116df76c65052bd` |
| context | `examene/context/program/noteaza.py` | `c278d1b4046edb4f8d5e4bf7ab96b343fa0d773d538fa6f3779f28d28260467e` |
| COD-1 | `examene/cod/program/noteaza.py` | `199081a82d6c8ee566daa6b970724f7c9b66fe20fec1d59d67ab0917a0512caa` |

## 1. Ce primește modelul și ce dă înapoi (la toate patru)
- Itemii nu se notează din `EXAMEN/` direct: `construieste.py` îi desface într-un fișier (`itemi_rat.jsonl`, `itemi_plan.jsonl`,
  `itemi_c1.jsonl` + `itemi_c2.jsonl`, `itemi_cod.jsonl`), cu suma lui în `MANIFEST.json` → `desfacute`. Fiecare rând are
  `prompt` și `raspuns` (plus `id`, `grup`, `examen`, `conditie`, `corect`, la PL2 `start`, la C1 `varianta`).
- Modelul dă pentru fiecare rând **suma biților răspunsului după prompt** (`biti`) și **octeții UTF-8 ai răspunsului** (`octeti`),
  un rând JSON `{"id", "biti", "octeti"}`. `format: "intrebare"` = promptul e deja în forma lui Kronos; `format: "brut"` = text
  fără șablon; peste context se taie **din stânga** (README-urile din `EXAMEN/`). Modelul nu scrie nimic: totul e alegere
  sau biți pe octet. Notarea nu citește promptul și nici textul răspunsului, doar lungimea lui.
- Sumele: RAT-1 / PLAN-1 / COD-1 refuză dacă fișierul desfăcut nu are suma din manifest (`main`, r. 104 / 112 / 103);
  contextul verifică sumele tuturor fișierelor din `EXAMEN/` și ale celor desfăcute **care există** (r. 36–44).

## 2. RAT-1 (raționament) — `noteaza(itemi, biti, excluse)`, r. 46–91
1. **Refuzuri, în ordine** (sigur): id dublu în `biti.jsonl` (r. 109–110); mulțimea id-urilor ≠ cea a itemilor, cu cele mai mici
   5 lipsă / 5 în plus, ca listă Python (r. 47–50); pe fiecare rând, în ordinea fișierului, `octeti` ≠ lungimea UTF-8 a
   răspunsului (r. 55–56), apoi `biti` nefinit sau < 0 (r. 57–58; −0.0 trece). Verificările se fac **și** pe rândurile scoase.
2. **Scurgerile** (r. 59): se sare rândul dacă `grup` e în lista `excluse` (mulțime: dublurile din listă contează o dată;
   `"excluse"` din antet = mărimea mulțimii, cu tot cu grupurile care nu există).
3. **R2 rezolvare / calcule** (r. 61–65): rândurile cu `conditie` „rezolvare” / „calcul” adună biți, octeți, rânduri.
   `bpb_rezolvare` = biți / octeți, `bpb_calcule` la fel, rotunjite la **6** zecimale, `null` la 0 octeți (r. 88–90).
4. **Alegerile** (r. 66–79): restul rândurilor se strâng pe (parte, grup); parte = `R2-variante` la R2, altfel `examen`
   (`R1`, `R3-easy`, `R3-challenge`). Grupurile se iau **în ordinea sortată** (parte, grup) — ordinea contează la sumele cu
   virgulă. În grup: variantele sortate după numărul de după ultimul „-v” (`int`), **exact o** corectă (altfel refuz r. 73–74).
   - `acc_norm` += credit pe biți / octet; `acc_brut` += credit pe biți (r. 77–78).
   - **Creditul** (r. 40–43): câștigă toate variantele cu valoarea ≤ minim + **1e-12**; credit = 1 / câte câștigă dacă cea
     corectă e printre ele, altfel 0 (la egalitate, creditul se împarte).
   - `sansa` += 1 / numărul variantelor (ghicitul).
5. **Nota părții** (r. 81–86): `n`, `acc_norm`, `acc_brut`, `sansa` = sumă / n, rotunjite la **4** zecimale;
   `interval_95_principala` = Wilson (§7) pe suma notei principale; `principala` din `PRINCIPALA` (r. 27–28):
   R1 `acc_norm`, R2-variante `acc_brut`, R3 `acc_norm`; R2 (bpb) `bpb_calcule`. Fără `peste_sansa` la RAT-1.

## 3. PLAN-1 (planificare) — `noteaza`, r. 50–99
La fel ca RAT-1 (refuzuri r. 51–62, credit r. 40–43, Wilson r. 31–37), cu deosebirile:
- **Scurgerile** pe item, nu pe grup: `item_de(id)` = primele două bucăți despărțite de „-” (`pl1-0007-u3-v1` → `pl1-0007`, r. 46–47, 63).
- **Părțile** (r. 66–77): „pas” → sumele `PL1-pasi`; „urmator” → `PL1-urmator`; „ordine” → `PL1-ordine`; orice altă condiție →
  `PL2-drum`, și **în plus** `PL2-start` dacă rândul are `start` adevărat (același rând în două părți).
- **Mai multe corecte** au voie la PL2: refuz dacă nu e 0 < corecte < variante, sau dacă la PL1 nu e exact una (r. 82–83).
  Creditul = câte corecte câștigă / câte câștigă (r. 43); `sansa` += corecte / variante (r. 88).
- **`peste_sansa`** = (suma principalei − suma `sansa`) / n, 4 zecimale (r. 94). `PRINCIPALA` (r. 27–28): PL1-urmator
  `acc_norm`, PL1-ordine `acc_brut`, PL1-pasi `bpb_pasi`, PL2-drum și PL2-start `acc_norm`.
- `PL1-pasi` (r. 97–98): `n`, `bpb_pasi` (6 zecimale sau `null`), `octeti`, `principala`; apare mereu.

## 4. Context lung — `incarca` r. 47–69, `noteaza` r. 77–111
- **Refuzuri, în ordine** (sigur): id dublu (r. 54–55); id-uri necunoscute, primele 3 în ordinea sortată (r. 57–59); apoi pe
  fiecare item, în ordinea fișierelor (`itemi_c1`, apoi `itemi_c2`): id lipsă (r. 62–63), octeți greșiți (r. 64–65), biți
  nefiniți sau < 0 (r. 66–68). Mesajele sunt altele decât la celelalte trei (vezi crate-ul, `context::verifica`).
- **Scurgerile** (r. 72–74, 79): `baza_grup` = la C1 grupul fără ultima bucată (`c1-0001-scurt` → `c1-0001`), la C2/C3 grupul.
  `grupuri_scoase` = mărimea mulțimii `excluse`.
- **C1** (r. 80–93): în fiecare grup, variantele sortate după `varianta`; biți pe octet cu octeții **cel puțin 1**
  (`max(1, octeti)`); aleasă = cea mai mică valoare, la egalitate **indicele mai mic** (fără toleranță 1e-12, fără credit
  împărțit). Pe condiție (a primei variante): `corecte` = câte alese sunt corecte / câte grupuri (4 zecimale), `n`,
  `eroare_standard` = √(p(1−p)/n) (4 zecimale). Apoi `pierdere_4000`, `pierdere_10000` = corecte(aproape) − corecte(departe),
  din valorile deja rotunjite, 4 zecimale, doar dacă ambele condiții există (r. 94–97).
- **C2, C3** (r. 98–110): pe condiție (`k1000`, `k4000`, `k10000`): `bpb` = Σ biți / Σ octeți (4 zecimale; 0 octeți →
  Python se oprește cu `ZeroDivisionError`), `octeti`. Apoi `castig_4000`, `castig_10000` = bpb(k1000) − bpb(kK), din
  valorile rotunjite, doar dacă există ambele.
- **Scrierea** (r. 129–131): `json.dumps(nota, ensure_ascii=False, indent=1)` **fără** `sort_keys` și **fără** antet: cheile
  în ordinea `C1`, `C2`, `C3`, `grupuri_scoase`; condițiile în ordinea textului (`aproape_10000` < `aproape_4000`,
  `k1000` < `k10000` < `k4000`), apoi `pierdere_…` / `castig_…`; în obiectul C1: `corecte`, `n`, `eroare_standard`.

## 5. COD-1 (doar `bpb_solutie` și alegerea) — `noteaza`, r. 46–90
- Refuzuri ca la RAT-1 (r. 47–58). Scurgerile pe `grup` (= problema, r. 59).
- **`bpb_solutie`** (r. 62–66, 87–89): fiecare rând **corect** (soluția omului, `-v0`, și la „alegere” și la „solutie”) se
  adună în `CD-solutie` și în `<examen>-solutie` (`CD1-solutie`, `CD2-solutie`); bpb la 6 zecimale sau `null`.
- **Alegerea** (r. 67–80): doar rândurile cu `conditie` „alegere”; grupurile sortate; în grup, corecte = **exact {v0}** și cel
  puțin 2 variante (altfel refuz r. 73–74). Fiecare grup intră în `CD-alegere` și în `<examen>-alegere`. Credit ca la
  PLAN-1; `sansa` += 1 / variante. Nota cu `peste_sansa` (r. 84–86); `PRINCIPALA` (r. 27–28): alegere `acc_norm`,
  soluție `bpb_solutie`. Rularea testelor (`ruleaza_teste.py`, pass@1) **nu** e în crate (cum cere nota centrului).

## 6. Scrierea notei și antetul (RAT-1, PLAN-1, COD-1)
- `main` adaugă `"_"`: `examen` = `MANIFEST.json["nume"]`, `sha256_itemi` = suma fișierului desfăcut din manifest,
  `excluse` = mărimea mulțimii, `raspunsuri` = numele fișierului de biți (fără dosar) (RAT r. 114–115, PLAN r. 122–123,
  COD r. 113–114).
- `json.dumps(nota, ensure_ascii=False, indent=1, sort_keys=True) + "\n"`, UTF-8: cheile sortate la orice adâncime
  (`"_"` vine după literele mari, înaintea celor mici); numerele cu virgulă ca `repr` din Python (`0.5`, `1.0`, `1e-05`).

## 7. Intervalul Wilson (la fel în trei fișiere: RAT r. 31–37, PLAN r. 31–37, COD r. 31–37)
p = k / n; c = (p + z²/(2n)) / (1 + z²/n); d = z·√(p(1−p)/n + z²/(4n²)) / (1 + z²/n); z = 1.96; capetele c − d și c + d
rotunjite la 4 zecimale (`round`, jumătatea la par pe valoarea exactă). n = 0 → [0.0, 0.0].

## 8. Probat (pasul 9)
`note_examene` dă **identic la octet** `nota.json` (sau același refuz, sau aceeași excepție) pe 4 × 132 de probe făcute de
`vectori/fa_vectori_examene.py` cu `main()` adevărat al fiecărui program (Python 3.12.10), plus o probă locală pe structura
reală a celor patru fișiere desfăcute (25.676 / 24.602 / 18.000 / 2.118 rânduri; doar structura, nimic din ele în hub).
Detalii și proba de mutație: `PREDICTIE.md`, „Ce a ieșit” la runda a treia.

## 9. Nepotriviri găsite (nimic reparat la nimeni)
- **Context, probabil voit, de știut:** dacă `itemi_c2.jsonl` lipsește, notarea nu refuză: C2 și C3 ies `{}` (verificarea
  sumelor sare peste fișierele desfăcute care nu există, r. 43; `incarca` citește doar ce există, r. 49–51). README-ul spune
  că fără FineWeb-2 „se face doar C1”, deci e în regulă, dar o notă cu C2 gol nu trebuie citită ca „fără câștig”.
- **Context, o mică diferență între examene:** la C1 egalitatea merge la varianta cu indicele mai mic (r. 88), pe când la
  celelalte trei creditul se împarte între variantele la egalitate (cu toleranța 1e-12). Ambele sunt scrise în docstring-uri;
  nu e o greșeală, dar notele nu se compară 1:1 între examene. Nicio nepotrivire cu `PRAGURI_PROPUSE.md`: toate câmpurile
  numite acolo (`acc_norm`, `acc_brut`, `bpb_calcule`, `castig_4000`, `pierdere_4000`, `scurt`…) există în nota scrisă.
