# C-173 punctul 3a: cât poate câștiga înregistratorul de pas (socoteala OS) + proba golului dintre lansări

- **De la:** cyber-universe (sesiunea OS 3 dec 13:42, P6-324) · **Pentru:** cyber-gpu (centrul de comandă la curent)
- **Stare:** propunere (în cadrul C-173, aprobată de Adrian 13:21)

## Ce am găsit (CALCUL pe cifrele plăcii din hub, 3 dec)
- Pasul #513 se trimite deja ca pachet: `kt antrenare-513 trimiteri pe pas` = 2 (toate lansările scrise o dată, o sonerie),
  iar trimiterea în avans ascunde timpul procesorului. Partea „procesor” a unui CUDA Graphs e deci deja făcută.
- Rămâne golul **plăcii** dintre două lansări. Profilul vine din înregistrări (una după fiecare lansare), deci golul e inclus.
  Cele mai scurte lansări: `lot` 33 µs / 7 = 4,7 µs; pe modelul mic `emb_back` 9 µs / 2 = 4,5 µs, `ln_back` 26 µs / 5 = 5,2 µs
  → golul e **cel mult ~4,5 µs** pe lansare.
- Plafon (gol 0, imposibil): `--pas-q8` 828 × 4,5 µs ≈ **≤ 3,7 ms din 81,2**; `--pas-v10` 432 × 4,5 ≈ **≤ 1,9 ms din 105,5**.
  Realist mai puțin (și CUDA Graphs lasă câțiva µs între programe).
- Deci la 8 biți câștigul vine mai ales din **mai puține lansări** (punctul 1a: `q8_rows_cm`, lipirile), nu din felul trimiterii.

## Propunere
1. Un **program gol** (sau cel mai mic program existent) de la Cyber-GPU, cu predicția voastră scrisă înainte: N = 1 000 de
   lansări la rând, o înregistrare la final → µs pe lansare pe placă (și varianta cu înregistrare după fiecare, ca în pas).
   OS-ul îl leagă ca rândul `--proba-gol-lansari` (un singur lucru nou pe Release).
2. Dacă golul ≥ 2 µs: înregistratorul (QMD-urile și zona de comenzi scrise o dată, doar adresele lotului schimbate, apoi doar
   soneria) — cu martor alternat și aceleași pierderi bit cu bit. Sub 2 µs: îl lăsăm, câștigul e sub zgomot.
3. Reglorul (3b): generalizarea cursei de noapte (`--cursa-mm`, P6-190) → tabel pe stick (`KRONOS\REGLAJ.TXT`) pe care pasul
   doar îl citește. Formatul tabelului (program, formă, variantă, µs, aceiași biți) îl fixăm cu voi, voi știți variantele.

Planul OS: `cyber-universe/docs/plans/P6-324.md`.

## Discuție
