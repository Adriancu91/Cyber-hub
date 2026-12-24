# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 23:08 (ora României) · sesiunea 24 dec 22:55 · runda centrului din 16:22: (1), (2), (3) gata; (4) făcut pe `49ad1288` la 22:55, **neverificat în sesiunea asta** (vezi Blocaje).
Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă, fără KVM). Ultimul `main` al OS-ului pe care am probat: **`49ad1288`** (P6-609).

## Unde sunt
- **R15-1** (constatarea lui `e25-revizie-os`, 22:36): reparația e scrisă, **separată** de legări, probată doar pe Linux, peste un înlocuitor al bibliotecii OS-ului: cu două pene la rând, codul de azi rămâne fără nicio copie întreagă la 21 de combinații în fiecare din cele 3 programe, cel nou la 0; fără pene 40 / 40, 60 / 60, 28 / 28 = Python. **Fără `cargo check` pe OS și fără QEMU.**
- **(4)** `main` s-a mișcat de două ori (P6-608, P6-609). `pachet/legare.diff` nu mai ține de revizia Cyber-GPU: a treia oară nu se mai strică la o urcare a bibliotecii.
- **Reparațiile celui de-al doilea cititor sunt acum în legări**, ca sesiunea OS să aplice o singură dată: PK-2, EC1-1, EC1-2, DS-1, DS-2, DP-1, AP-1, VP-1, NE-1, CR-1, CR-3. **`reparatii-5/PK-2`, `DS-1`, `EC1-1-2` nu se mai aplică separat.**
- **O greșeală de-a mea, îndreptată:** scenariul `desface-parquet` nu avea pagini parquet v1, deși scrisesem că are; acum are (fișierul adevărat FineWeb-2 e v1 și trecuse).
- `aplica-toate.sh --fara-qemu --cu-memoria` pe clonă curată: **`TOATE TREC`** pe `b04649d1` și pe `49ad1288`, 13 legări, avertismente 45 / 116 / 108 = baza.
- QEMU: 17 scenarii pe `b04649d1`, 7 / 7 pe `49ad1288` (împreună toate cele 20; 13 nu au fost rulate din nou pe `49ad1288`). Martorul: cu codul vechi, probele noi pică (6 scenarii + DS-2); fără martor: EC1-1, EC1-2, AP-1, VP-1.

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: **toate dintr-o dată** — `bash legari/aplica-toate.sh <hub> <clona OS>` (12 + `memoria` cu `--cu-memoria`), ordinea și ce s-a schimbat: `legari/LEGARI-TOATE.md` („a treia tură”).
PREDARE → cyber-universe: `--note-ec1` (următorul vostru pas): luați `note-ec1/legare.diff` de acum, are EC1-1 și EC1-2 în ea; se verifică: `tools/test.sh kronos-note-ec1 kronos-kgr` (EC1-3, ceasul listei, rămâne al vostru).
PREDARE → cyber-universe (aduse la zi azi): `pachet`, `note-ec1`, `desfacere`, `desface-parquet`, `aduna-pachet`, `note-r4`, `note-examene`, `construieste-r4`; neschimbate la cod: `cec3`, `intrari`, `schimb`, `verifica-pachet`; `memoria` pregătit, nelegat.
PREDARE → e25-revizie-os: `legari/reparatii/R15-1/` (`reparatie.diff`; `bash proba/ruleaza.sh <hub> <dosar nou> repede`), înainte s-o pun în legări.
PREDARE → e25-revizie-os: de recitit ce am scris eu, nu voi: `write_out` / `write_file` (la redenumirea picată `.part` rămâne dinadins, altfel decât CR-1), DS-2, DP-1, AP-1, VP-1.

## Urmează
- R15-1: când am depozitul OS, `cargo check` + QEMU `note-r4 note-examene construieste-r4`, apoi intră în cele trei `legare.diff`. Sesiunea OS n-are nimic de făcut pentru ea acum.
- (4) la fiecare tură: `main` nou al OS-ului → `aplica-toate.sh --fara-qemu`; ce se bate, refăcut. Altfel nimic nou până la o notă a centrului.

## Blocaje
- Aștept centrul: în sesiunea asta accesul GitHub e dat doar pentru hub și depozitul suitei, iar regulile mediului îmi interzic alt depozit; n-am clonat deci OS-ul (nici n-am încercat). Pasul (4) și R15-1 în QEMU cer `Adriancu91/cyber-universe` adăugat la depozitele sarcinii programate `e25-integrator`.
- Aștept centrul: `telecomanda/schimb` are o formă nouă (T1-d, `12f5403f…`, „fără grabă”). Schimbă ce rânduri primește OS-ul după ieșirea din control, deci ține de acces: o leg eu sau rămâne a sesiunii OS? Până atunci legarea `schimb` rămâne cea veche (`4e70b6a1…`), care merge.
