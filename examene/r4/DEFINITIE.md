# R4 — subiectele oficiale de Evaluare Națională și Bacalaureat: ce măsoară (pasul 7, agentul `examene`)

Scris 23 dec 2026. Pus în coadă de centru (23 dec 18:25), cu „da”-ul lui Adrian din 23 dec 10:48 (`DECIZII.md`):
subiectele și baremele oficiale **doar ca examen, niciodată ca text de învățare**, și **textele nu intră în hub** —
în hub stau doar programele care le aduc de pe pagina ministerului (`subiecte.edu.ro`), regulile și lista cu sumele.

## De ce
Toate celelalte examene ale lui Kronos sunt făcute din seturi publice (multe traduse sau în engleză) ori din
șabloane ale proiectului. R4 e **singurul examen scris în română de oameni, pentru oameni, cu răspunsul corect dat
de corectorul oficial**: întrebări pe care un elev de clasa a VIII-a sau de clasa a XII-a le rezolvă pe hârtie.
Nimic din el nu e scris de mine sau de un model: itemii și răspunsurile corecte vin întocmai din subiect și din barem.

## Ce înseamnă, măsurabil (totul automat, fără alt AI: biții pe care modelul îi dă fiecărei variante)

| parte | ce e | cifra | „mai bun” |
|---|---|---|---|
| **R4-EN** (principală) | toți itemii cu variante a)–d) din EN VIII (matematică + română) | `acc_norm`, ghicit 0,25 | crește |
| R4-EN-MAT | EN VIII matematică, Subiectele I și II: „Încercuiește litera corespunzătoare răspunsului corect” — enunțul + cele 4 variante din subiect; litera corectă din barem | `acc_norm`, ghicit 0,25 | crește: modelul alege rezultatul bun al unui calcul de clasa a VIII-a |
| R4-EN-RO | EN VIII română: doar itemii cu variante a)–d) și o singură literă în barem; în fața lor, textul (textele) de citit | `acc_norm`, ghicit 0,25 | crește: înțelegerea unui text românesc |
| R4-BAC-MAT (informativ) | Bac E.c, Subiectul I: biți pe octet pe rezolvarea din barem (fără punctaje), cu enunțul în față | `bpb` | scade |
| R4-BAC-RO (informativ) | Bac E.a, Subiectul I: biți pe octet pe textul dat spre citire | `bpb` | scade |

Ce documente: sesiunile oficiale (examenul din iunie, varianta de rezervă, sesiunea de toamnă la Bac), simulările
naționale și modelele publicate de minister, **doar cele publicate după cea mai nouă sursă din antrenarea lui
Kronos** (azi aprilie 2024; regula în `PREINREGISTRARE.md` §2) și doar dacă scurgerile pe textul lor sunt zero.
Itemii se taie de program, după reguli fixe (`program/construieste.py`); un item a cărui tăiere nu e curată (formulă
sau desen necitit, variante lipsă, mai multe litere în barem) **nu intră** și se scrie de ce.

## Ce NU măsoară
- **Nu notează rezolvările scrise** (Subiectul al III-lea la EN, Subiectele II și III la Bac, eseul, compunerile):
  baremul lor cere un corector om. Nici întrebările deschise de la română. Doar itemii cu literă.
- Bac română nu are itemi cu literă: intră doar ca biți pe text (informativ). Bac matematică are rezultate numerice,
  dar baremul le scrie printre pași și punctaje; o potrivire sigură, fără ghicit, nu se poate face → tot biți.
- Nu măsoară geometria din desene (itemii cu figură intră doar dacă enunțul are tot ce trebuie în text; altfel
  tăierea pică la variante goale sau la enunț prea scurt).
- Nu e un examen de context lung: la EN română textul + itemul pot trece de 512 simboluri; promptul se taie din
  stânga (ca la COD-1), deci azi modelul vede doar sfârșitul textului. Partea arată mai mult pe măsură ce contextul
  crește (CTX-1 măsoară asta separat).
- Câți itemi vor fi nu se știe încă (subiectele nu se pot citi din cloud — `RISCURI.md` §1). Ghicitul meu: 60–140
  de itemi la R4-EN pe 2024–2026 → intervalele sunt late (±0,08); de aceea R4 e **paza „de om”**, nu poarta.
  **Cifra adevărată (TUF, 24 dec 05:58, versiunea 1.9):** doar 2026 există pe site → **57 de grupuri R4-EN** (45
  matematică + 12 română), înainte de scurgeri; plus 3 documente de biți la Bac matematică și 5 la Bac română.
- Nu înlocuiește `examen_bpb`, româna (K1), EC-1, CTX-1, RAT-1, PLAN-1, COD-1: le stă alături.

## Unde e restul
`EXAMEN/README.md` (cum se rulează: TUF, apoi workstation), `EXAMEN/PORNIRE.json` (paginile oficiale de unde pornește
programul), `program/` (aducere, cititorul PDF, tăierea, scurgerile, notarea, 52 de teste), `PREINREGISTRARE.md` (regula,
scrisă înaintea oricărei cifre), `SURSE.md`, `PRAGURI_PROPUSE.md`, `RISCURI.md`.
