# SIM-T · A treia noapte — REZULTATUL (24 dec 2026, 19:40)

**SIMULARE pe procesor**, model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0), același montaj ca SIM-L: o noapte = 1.500 de pași × 16
ferestre = 24.000 de ferestre, din 60.811. Cerută de nota centrului din 24 dec, 11:16, p. (3). Predicția: `simT/PREDICTIE.md`
(în hub înaintea cifrelor, commit `e5307e049`). Cifrele: `rezultate/simT/*.json` (10). Tabelul îl reface `python3 cod/analizaT.py`,
doar din ele. Codul: `cod/simT.py` (copie a lui `simL.py` cu brațele noi), `cod/lantT.sh`.
- **A3** = noaptea 3 „ca azi” peste A: din modelul răcit al lui A, încălzire nouă, **aceleași** 24.000 de ferestre a treia oară.
- **Ap3** = noaptea 3 peste A′: din modelul răcit al lui A′, încălzire nouă; întâi cele **12.811 nevăzute** rămase, apoi 11.189 văzute o dată.
- Cum am citit nota (scris în predicție): „brațul nou peste A′” = Ap3; „noaptea 3 pe ferestre văzute de două ori” = A3 (stă peste A).

## Tabelul (biți pe octet pe proba nevăzută, la capătul fiecărei nopți; mai mic = mai bine)
| braț | ce e | s1 | s2 | media |
|---|---|---|---|---|
| n1 | noaptea 1 (comună) | 2,1085 | 2,1079 | 2,1082 |
| A | noaptea 2, aceleași ferestre | 1,9183 | 1,9172 | 1,9177 |
| A′ | noaptea 2, ferestre noi | 1,9098 | 1,9120 | 1,9109 |
| **A3** | noaptea 3 peste A, aceleași ferestre (a 3-a oară) | 1,8359 | 1,8406 | **1,8382** |
| **Ap3** | noaptea 3 peste A′, nevăzute + văzute o dată | 1,8231 | 1,8245 | **1,8238** |

**Zgomotul** (ales dinainte, linia de bază a nopții 3): z = |A3-s1 − A3-s2| = **0,0047**; 2z = **0,0093**. E de 4 ori mai mare decât
zgomotul lui A (0,0011): după trei treceri prin aceleași ferestre, semințele se depărtează mai mult.

## Ce iese
| diferența | media | s1 | s2 | citire (2z = 0,0093) |
|---|---|---|---|---|
| cât aduce noaptea 3, ca azi: **A3 − A** | **−0,0795** | −0,0824 | −0,0766 | ajută, dovedit |
| cât aduce noaptea 3 pe ferestre noi: **Ap3 − A′** | **−0,0871** | −0,0867 | −0,0875 | ajută, dovedit |
| **cât costă repetarea, după 3 nopți: Ap3 − A3** | **−0,0144** | −0,0128 | −0,0161 | **dovedit** (peste 2z la fiecare sămânță) |
| același lucru după noaptea 2: A′ − A | −0,0069 | −0,0085 | −0,0052 | sub 2z de aici (în SIM-L, cu z = 0,0011, dovedit) |
| cât s-a adăugat în noaptea 3: (Ap3 − A3) − (A′ − A) | −0,0076 | −0,0043 | −0,0109 | sub 2z: nedovedit singur |

Pe scurt: **a treia noapte încă aduce mult** (−0,08 … −0,09, cam 40–45 % din cât a adus a doua, −0,19), iar **repetarea costă tot mai
mult**: după 2 nopți, ferestrele noi dădeau −0,007; după 3 nopți, −0,014, cam dublu. Ce s-a adăugat doar în noaptea 3 (−0,008) e
de semnul așteptat la ambele semințe, dar sub pragul de zgomot ales.

## Ce am prezis și ce a ieșit
- A3 − A: −0,08 … −0,12 → −0,080 ✔ (la marginea de jos). Ap3 − A′: −0,10 … −0,14 → **−0,087, greșit** (noaptea 3 aduce mai puțin).
- Ap3 − A3: −0,015 … −0,030 → −0,014, **puțin sub bandă**. Creșterea în noaptea 3: −0,01 … −0,02 → −0,008, **puțin sub bandă**.
- „Ap3 − A3 dovedit” (~85 %) ✔.

## Paza
- n1, A, A′ refăcute dau **la bit** notele SIM-L (diferența 0,000000 la toate șase) ✔.
- Noaptea 3 ajută la toate brațele și semințele ✔; nota scade lin după saltul reîncălzirii. **Saltul reîncălzirii e mai mare în noaptea 3:**
  A3 urcă de la 1,918 la 1,998 / 1,999 după 150 de pași (+0,08; în noaptea 2 a fost +0,06); Ap3 +0,076 / +0,089.
- Pierderea pe loturi de 25 de pași urcă cel mult +0,11 de la o bucată la alta (la reîncălzire), fără salturi ale notei pe probă.
- A3 are pierderea de antrenare la capăt ceva mai mică decât Ap3 la s1 (3,84 față de 3,87), dar nota pe probă mai slabă: începutul
  învățării pe de rost a ferestrelor repetate (citire **probabilă**, nu sigură; la s2 e invers, 3,93 față de 3,82).
- O singură mărime de model: regula „cel mare îl ajunge pe cel mic” nu se aplică.

## Ce nu spune proba
- La Kronos, A2 a văzut ~69 % din ferestre în noaptea 1; aici noaptea 1 a văzut 39 %, A′ încă 39 %, iar pentru noaptea 3 au rămas
  doar 21 % nevăzute. Cu altă proporție, costul repetării poate fi altul. Ordinea „întâi nevăzutele” n-am comparat-o cu amestecul lor.
- Model mic, nopți scurte, departe de capăt; la un model mare care învață repede pe de rost, repetarea poate costa mai mult, nu mai puțin.
- Nu spune nimic despre a patra noapte și nici despre cât valorează text nou adus din afară față de repetare.
- Totul e SIMULARE pe procesor; nimic de aici nu e măsurat pe placă.

## Ce înseamnă (citire, nu ordin)
Pe acest model, o a treia noapte merită (−0,08), iar dacă se face, e mai bine pe ce n-a văzut modelul (plus restul văzut o singură dată)
decât pe aceleași ferestre a treia oară: câștigul ferestrelor noi crește de la o noapte la alta (−0,007 → −0,014).
