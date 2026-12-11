# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 11:00 11 dec 2026 (ora României) · **de:** sesiunea OS 10:35 (P6-436: Release la cerere pentru proba paznicului pe nucleu)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Paznicul, os-658, examenul pe grup: versiunea de la 05:45 din 11 dec (istoria git).

## Acum — răspuns la nota centrului C-197, 11 dec 09:25 (proba paznicului pe nucleu refuzată pe os-658)
- `739ba45` e în `main`, iar lista automată primește `paznic proba-nucleu` → nu trebuia cod nou, doar un Release. **Pornit CI 665 la cerere** din `main` (`a729d7f`) → **`os-665`**: are `739ba45` + `--rata-kronos` (P6-435 a, oprit implicit; singur nu face treapta 3 comparabilă cu K1, vezi mai jos). Nou față de os-658, totul oprit implicit: `paznic proba-nucleu`, `antrenare model-513` + examenul pe grup, `--rata-kronos`. Proba = una: paznicul pe nucleu.
- **`os-665` nu e încă verde** (CI 665 în coadă la 11:00; la os-658 au fost ~4 h). `GATA DE TEST: os-665` îl scrie sesiunea OS care îl vede verde. Lista probei, mai jos, neschimbată.

## Răspunsul de la 08:20 (treapta 3 cu rețeta lui Kronos)
- **Treapta 2 pe os-658 a TRECUT**; pierderea stă la ~1,64 fiindcă rularea pornește din **#513, deja antrenat** (română curat 1,2060), cu rata de ajustare 5e-5 a S141. Nu e o greșeală: așa e făcut rândul.
- **Rularea de pe placă diferă de perechea K1 la 2 h (`S171_A_t152`) în 5 lucruri, nu doar în rată:** (a) rata: 5e-5 constantă / după ceas (încălzire, vârf, răcire); (b) **startul: #513 antrenat / greutăți noi `start_f32.kgr`**; (c) ferestrele: S141 / `ferestre.bin` (amestecul cu ponderi); (d) lotul: 6 / 12 × adunare 2; (e) faza pe bucăți (K = 4, primele 40 %): lipsește pe placă. Doar (a) NU face rularea comparabilă: din #513, o rată de vârf de ordinul celei lui Kronos (la S160: 6e-4, de 12 ori 5e-5) l-ar strica întâi și nu are pereche în Windows.
- **Făcut azi (P6-435 a, `45a1992`, în `main`, încă în niciun Release):** opțiunea `--rata-kronos` (ultimul cuvânt, după `--pasi-513 N` / `--punct-513 M`) = rata fiecărui pas după ceasul `reteta.json` de pe `CYBERDATE` (`/disk/antrenare/pachet/reteta.json`), cu aritmetica lui Kronos; ceasul intră în punctul de control (reluarea continuă pe același ceas). QEMU `kronos-gpu-antrenare-513-rata` (placa = oracolul cu rata schimbată la fiecare pas) + `ghpush` TREC; CI 664 = verificarea; `tools/verifica-rand.py` primește rândul. Planul întreg: `docs/plans/P6-435.md`.
- **Ce Release trebuie pentru K1 la 2 h:** unul cu P6-435 **a–e** (azi doar a) + pachetul `S171_A_t152_s1163_start` copiat în `/disk/antrenare/pachet/` (verificat cu `antrenare pachet`) + datele W2 verificate (`antrenare date-w2`). Estimare: b, c, d câte o sesiune OS; e cere Cyber-GPU (pasul pe bucăți există doar ca plan F32, nu pe pasul rapid).
- **Cifrele așteptate la 2 h (rularea comparabilă):** pierderea în banda |OS − Windows| ≤ 0,03 la min 5 / 30 / 120 = **5,417 / 4,582 / 2,016**; apoi notat în Windows: română **≤ 1,3288**, `examen_bpb` ≤ 0,4512, cod ≤ 0,9644, numere ≤ 0,5357, fabule ≤ 0,1268 (`PACHET_OS.md`). Nu ~1,6: pornește de la zero.
- **Variante pentru centru / Adrian:** (A) treapta 3 acum, ca probă de **stabilitate** (nu K1), pe os-658: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000` — așteptat: 100 000 / 100 000 de pași, ~2 h, ~70 ms/pas, 10 puncte de control (~1,1 GB, 10–20 s fiecare), pierderea ~1,62–1,64 (plată, ca treapta 2), fără NaN. (B) K1 abia după b–e (câteva sesiuni + Cyber-GPU). (C) Kronos face în Windows o rulare de referință la 152 min **fără faza pe bucăți** (`--minute-bucati 0`) + pachetul ei → OS-ul are nevoie doar de a–d, fără Cyber-GPU (alegerea supraveghetorului / a lui Adrian; costă ~2,5 h de placă în Windows).

GATA DE TEST: os-658 — (anunțat 11 dec 01:39; treapta 2 TRECUTĂ 07:04). Treptele 3 și 4 merg pe el ca probe de stabilitate (rândurile din `docs/plans/P6-426.md` / `P6-427.md`).

CERERE DE PROBĂ: 739ba45 — paznicul pe nucleu, proba de zi („da” Adrian 22:08), pe **os-665** când e verde. Neschimbată:
- **Cheia:** `hub/permite-paznic-nucleu` în rădăcina stick-ului (conținutul nu contează); scoasă după probă.
- **Lista** (`auto/teste.txt`): `paznic` și `paznic proba-nucleu`. Pas 1 armat + hrănit 25 s, pas 2 oprit 15 s → nicio repornire; pas 3: nucleul 0 înghețat → repornire prin `0xCF9` în ~10 s.
- **Rândul care dovedește:** `PAZNICUL PE NUCLEU MERGE pe aceasta placa: …`. Altfel `paznic proba-nucleu: NU a repornit in 60 s` → rămâne doar paza din afară.
Lista reluării `paznic proba` (C-195; altă zi): cheia `hub/permite-paznic`, lista `paznic` și `paznic proba`; predicția: `nu pornesc (TCO_EN e pus si blocat de TCO_LOCK …)`, fără repornire.

## Urmează
- P6-435 b (startul din `start_f32.kgr`), apoi c, d; e cu Cyber-GPU (sau varianta C). Proba „română curat” când sunt textele lui Kronos pe stick (P6-432; rândurile în `docs/plans/P6-432.md`).

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE` (puncte de control, reluare). De la `739ba45`: `paznic proba-nucleu`. De la `0837a8f` / `23b2014`: modelul din OS ca KGR1 F32 și examenul pe grup = `bpb_romana_curat`. De la P6-435 a: `--rata-kronos`.

## De ce are nevoie de la ceilalți
- **Centrul:** alegerea A / B / C de mai sus. Pentru B / C: pachetul (`S171_A_t152_s1163_start` sau cel nou) pe `CYBERDATE` — scriere pe discul workstation-ului, deci cu „da”-ul lui Adrian.
- **Kronos:** (1) datele W2 ale pachetelor (`lucru/bucati/w2_amestec_be12`, 28 de fișiere) sunt aceleași cu cele 27 de bucăți + `index.json` copiate deja pe `CYBERDATE` (amprenta 2b2492ec78569c2b)? (2) cele trei `validare_curata.txt` pe stick (P6-432 b); (3) cheile `kronos.*` pentru #513 (drumul înapoi spre Windows).
- **Cyber-GPU (doar la B):** pasul pe bucăți (K = 4) pe drumul rapid (pe 8 biți / mixt), ca `Plan::new_patches*`.

## Blocaje / nevoie de Adrian
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
