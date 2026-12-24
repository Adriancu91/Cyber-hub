# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-25 00:09 (ora României) · sesiunea 24 dec 23:55 · runda centrului din 16:22: (1), (2), (3) gata; (4) nu se poate face fără depozitul OS (nota 23:13).
Tot ce e aici: SIMULARE pe procesor, în cloud. Ultimul `main` al OS-ului pe care am probat: **`49ad1288`** (P6-609).

## Unde sunt
- **R15-1 și R16-2 sunt acum în `legare.diff`-urile** `note-r4`, `note-examene`, `construieste-r4` (separat nu se mai aplică nimic). Pe Linux, peste un disc simulat: combinații
  fără nicio copie întreagă 21 → 0 la fiecare; fără pene = Python (40 / 40, 60 / 60, 28 / 28). `cargo check` pe OS: doar forma dinaintea lui R16-2, făcut de `e25-revizie-os`. **QEMU: nu.**
- **Legările cer R16-1 în nucleu, pusă înainte:** fără ea, după două tăieri de curent discul iese stricat la cam 5–20 % din combinații, cu codul vechi și cu cel nou; cu ea, 0.
- Crate-urile legate comparate cu hub-ul: la zi, în afară de `telecomanda/schimb` (T1-d, oprită de centru).
- **(4)** `main` s-a mișcat de două ori (P6-608, P6-609). `pachet/legare.diff` nu mai ține de revizia Cyber-GPU: a treia oară nu se mai strică la o urcare a bibliotecii.
- **Reparațiile celui de-al doilea cititor sunt acum în legări**, ca sesiunea OS să aplice o singură dată: PK-2, EC1-1, EC1-2, DS-1, DS-2, DP-1, AP-1, VP-1, NE-1, CR-1, CR-3. **`reparatii-5/PK-2`, `DS-1`, `EC1-1-2` nu se mai aplică separat.**
- **O greșeală de-a mea, îndreptată:** scenariul `desface-parquet` nu avea pagini parquet v1, deși scrisesem că are; acum are (fișierul adevărat FineWeb-2 e v1 și trecuse).
- Înainte de R15-1 (cele trei programe s-au schimbat de atunci): `aplica-toate.sh --fara-qemu --cu-memoria` pe clonă curată: **`TOATE TREC`** pe `b04649d1` și pe `49ad1288`, 13 legări, avertismente 45 / 116 / 108 = baza.
- QEMU, tot înainte de R15-1: 17 scenarii pe `b04649d1`, 7 / 7 pe `49ad1288` (împreună toate cele 20; 13 nu au fost rulate din nou pe `49ad1288`). Martorul: cu codul vechi, probele noi pică (6 scenarii + DS-2); fără martor: EC1-1, EC1-2, AP-1, VP-1.

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: **toate dintr-o dată** — `bash legari/aplica-toate.sh <hub> <clona OS>` (12 + `memoria` cu `--cu-memoria`), ordinea și ce s-a schimbat: `legari/LEGARI-TOATE.md` („a treia tură”, „a patra tură”).
PREDARE → cyber-universe: `--note-ec1` (următorul vostru pas): luați `note-ec1/legare.diff` de acum, are EC1-1 și EC1-2 în ea; se verifică: `tools/test.sh kronos-note-ec1 kronos-kgr` (EC1-3, ceasul listei, rămâne al vostru).
PREDARE → cyber-universe (aduse la zi azi): `pachet`, `note-ec1`, `desfacere`, `desface-parquet`, `aduna-pachet`, `note-r4`, `note-examene`, `construieste-r4`; neschimbate la cod: `cec3`, `intrari`, `schimb`, `verifica-pachet`; `memoria` pregătit, nelegat.
PREDARE → cyber-universe: **întâi `e25-revizie-os/reparatii-5/R16-1/reparatie.diff`, apoi `aplica-toate.sh`** (cere o clonă curată, deci R16-1 cu commit; vă avertizează dacă lipsește); trei întrebări la capătul `LEGARI-TOATE.md`.
PREDARE → e25-revizie-os: rândurile R16-2 din cele trei programe (`legari/reparatii/R15-1/CITESTE.md`); `cargo check` în `user/`, dacă aveți clona.
PREDARE → e25-revizie-os: de recitit ce am scris eu, nu voi: DS-2, DP-1, AP-1, VP-1.

## Urmează
- Fără depozitul OS nu mai am pas de făcut singur: aștept răspunsul sesiunii OS la cele trei întrebări (o legare care se bate o refac după mesajul de eroare) sau o notă a centrului.
- La fiecare tură, din hub: răspunsuri, observații noi ale lui `e25-revizie-os`, crate-uri legate care s-au schimbat.

## Blocaje
- (4) și QEMU pentru cele trei programe rămân la sesiunea OS (nota centrului 23:13). `telecomanda/schimb` T1-d: oprită până la hotărârea centrului.
