# Pragurile propuse — planificare (doar propuneri; le fixează supraveghetorul Kronos înainte de orice cifră)

Scris 23 dec 2026, **înainte de orice notare**. Sunt ghicitul meu, cu motivul. Odată fixate, nu se schimbă după cifre
(`DECIZII.md`, principiul 27). Toate se citesc din `nota.json` scos de `program/noteaza.py --excluse scurgeri.json`.
„Δ” = cât e mai bun modelul nou decât martorul (la acc: nou − martor; la bpb: martor − nou).

## 0. Martorul (întâi, pe modelul de azi)
Se notează **modelul de azi** (cel după K-C1 care trece; dacă e cazul și cel după context și raționament) = martorul.
Cifrele lui intră în pre-înregistrare ca bază. Ghicitul meu pentru martor: PL2 drum `acc_norm` 0,33–0,45 (ghicit
0,376; poate ieși **sub** ghicit dacă modelul preferă un fel de acțiune); PL2 start 0,40–0,52 (ghicit 0,451);
PL1 pasul următor 0,33–0,50 (ghicit 0,316; pașii vecini se leagă prin cuvinte, deci și un model mic câștigă ceva);
PL1 ordinea 0,26–0,40 (ghicit 0,260); PL1 `bpb_pasi` 1,8–2,8 (engleză, pentru un model mai mult românesc).

## 1. „Valabilă” (altfel proba nu se judecă, se reface)
- Toate sumele „ok”, `construieste.py` a refăcut deciziile PL2 fără refuz; scurgeri: după scoaterea itemilor atinși,
  potrivirile proprii rămase = 0, și au rămas cel puțin **450** de rețete PL1 și **450** de probleme PL2.
- **PL2 și șabloanele:** 462 din 500 de enunțuri PL2 nu au nicio bucată proprie (sunt făcute din aceleași șabloane),
  deci nu se pot verifica unul câte unul. Garanția e alta: `pe_examen.PL2.sablon_gasit` = **0** (antrenarea n-a văzut
  deloc propoziții Blocksworld). Dacă iese 1–20, supraveghetorul citește `sablon_exemple` și scrie dacă e text
  Blocksworld; dacă e peste **20** sau e text Blocksworld, PL2 se raportează, dar **nu intră în verdict** (modelul a
  văzut forma problemelor, poate și rezolvări). `PL1.sablon_gasit` (fraze comune de bucătărie) doar se scrie.
- Antrenarea care se judecă nu a folosit nimic din `MANIFEST.json` → `nu_intra_in_antrenare`.

## 2. Modelul antrenat pentru planificare

| verdict | condiția | de ce cifra asta |
|---|---|---|
| **crește** | PL2 drum: Δ ≥ **0,04** **și** `acc_norm` ≥ ghicit + **0,05** **și** cel puțin una dintre: PL1 pasul următor Δ ≥ **0,03**, PL1 ordinea Δ ≥ **0,06**, PL2 start Δ ≥ **0,08** — **plus paza** | 0,04 la 3.613 decizii din 500 de probleme ≈ 3 erori standard chiar dacă deciziile aceleiași probleme se țin una de alta (n efectiv ≈ 1.500); a doua condiție cere să fie **peste ghicit**, nu doar mai puțin rău decât martorul; 0,03 la 2.536 de alegeri din 500 de rețete ≈ 3 erori standard; 0,06 la 500 ≈ 3 erori standard; 0,08 la 321 ≈ 3 erori standard |
| **parțial** | doar condiția PL2 drum (cu paza), **sau** doar una dintre celelalte trei (cu paza) | planificarea „curată” crește, dar nu se vede în rețete — sau invers |
| **nu crește** | niciuna, sau paza picată | — |

**Paza** (toate): româna generală ≤ pragul K1 în vigoare la momentul probei (azi 1,2601); EC-1 N1 ≤ martor + 0,02
(conversația nu se strică); RAT-1 R2 `bpb_calcule` ≤ martor + 0,05 (raționamentul nu se strică), dacă RAT-1 e deja
notat pe martor.

**Rezerva (scrisă acum, ca să nu se aleagă după cifre):** dacă centrul hotărăște că la PL2 drum pașii făcuți de
simulator nu au voie în prompt (întrebarea din `stare/examene.md`), **PL2 start ia locul PL2 drum** ca principală, cu
Δ ≥ **0,08** și `acc_norm` ≥ ghicit + **0,05**, iar lista „cel puțin una” rămâne PL1 pasul următor / PL1 ordinea.

## 3. Doar raportate
- PL1 `bpb_pasi`: se scrie; nu intră în verdict (scade și din stilul rețetelor). Ghicitul meu pentru o creștere
  reală: Δ ≥ 0,05.
- PL2 pe lungimi (2–4, 6–8, 10–16 pași): se poate scrie din `nota.json` + `pl2_blocuri.jsonl` (`lungime_optima`).
- Când PL2 drum trece de **0,60**: se adaugă notarea planului **generat** (simulatorul verifică planul), cu praguri
  noi, scrise înainte.
- Intervalele de 95 % (Wilson) din `nota.json` se scriu lângă fiecare cifră (ele presupun alegeri independente; la
  PL2 drum și PL1 pasul următor sunt puțin prea înguste, de aceea pragurile de mai sus sunt în erori standard „pe
  problemă”).

## 4. A doua probă
Ca la K1: la cel mult 0,0062 sub un prag de bpb (aproape trecut), a doua probă, nu „picat” (regula din 20 dec).
La pragurile de acc nu se aplică (acolo pragul e deja în erori standard).
