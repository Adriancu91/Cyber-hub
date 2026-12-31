# C-216, nota 23:14 — inventarul locului pe stație (S262, doar citire)

Scris de supraveghetorul Kronos, 31 dec 2026 02:15, din raportul executantului
`cyberspace/docs/rapoarte/2026-12-30_2339_S262_inventar_loc.md` (30 dec 23:39). **Nimic șters, mutat sau golit.**
Doar nume de dosare și mărimi.

## Pe scurt pentru Adrian

- Cei „16 GB liberi” sunt pe **D: = stick-ul OS-ului** (TESTGPU, FAT32, 29,98 GiB, 16,22 liberi).
- Pe **C:** (discul principal, NTFS) sunt **99,30 GiB liberi** din 475,48. Nu e criză.
- Fără nicio pierdere: **~1,30 GiB** acum (Temp 0,36 + coșul ~0); arhiva mutării (0,94) doar după ce textul e copiat pe C:
  (vezi mai jos). **0 dubluri la octet** printre fișierele de peste 500 MB (mărime + SHA-256).
- Cel mai mare câștig: **hibernarea Windows (`hiberfil.sys`) 51,09 GiB** — setare Windows, doar Adrian, cu administrator.

## Discurile

| literă | ce e | total GiB | liber GiB |
|---|---|---:|---:|
| C: | discul principal (Windows, Kronos, programe) | 475,48 | 99,30 |
| D: | stick-ul OS-ului (detașabil, FAT32) | 29,98 | 16,22 |

Discul OS-ului (dacă e separat) nu apare ca literă în Windows.

## Cele mai mari pe C: (GiB)

| dosar | GiB | ce e |
|---|---:|---|
| `C:\Kronos\cyberspace` | 177,67 | Kronos: `lucru/` 126,87 (laborator 23,05; a2/s234 21,66; modele 19,23; cache simboluri 11,31; cascada 10,85; școala de cod 9,28; bucăți W2 7,53; os 6,58; pachete OS 5,24), `date/` 45,96 (FineWeb-2 brut 16,27; curat 8,04; amestecuri vechi S119 ~16) |
| `C:\Kronos\cyberspace-cod` | 37,31 | școala de cod (arhive „îngheț” .zip) |
| `hiberfil.sys` + `pagefile.sys` | 59,10 | hibernarea 51,09 + memoria virtuală 8,00 |
| profilul utilizatorului | 40,74 | AppData 15,40, cache HuggingFace 9,14 (Qwen3-4B), `.mini-brain` 6,40 (Qwen 9B), `.vscode-server` 4,36 |
| `C:\Windows` | 32,50 | sistemul — nu se atinge |
| `ProgramData` / `Program Files (x86)` / `Program Files` | 9,60 / 9,00 / 7,83 | driverul NVIDIA 8,25, Edge, Office |

## (a) Se poate fără pierdere (fiecare rând cere „da”-ul lui Adrian)

| ce | GiB | condiția |
|---|---:|---|
| `AppData\Local\Temp` | 0,36 | oricând |
| coșul de gunoi | ~0,00 | gol |
| `mutare-20261230.tar` (Descărcări) | 0,94 | **abia după S260 pasul 0b**: textul desfăcut stă acum doar pe stick; arhiva e singura lui copie pe C: |

## (b) NU se atinge

Punctele și modelele (`punct.ck`, 117064 și copia deoparte, modelul nopții 2; ~26), dovezile (jurnal, amprente,
laborator, cascada, pachete OS; ~39), `lucru/linia_noua` (rezultatele S259), textul liniei noi, tot ce e în git,
Windows / pagefile / `.venv`, cheile.

## (c) De întrebat (Adrian)

| ce | GiB | întrebarea |
|---|---:|---|
| hibernarea Windows | 51,09 | O folosești? Dacă nu: `powercfg /h off` (administrator) eliberează ~51 GiB. |
| FineWeb-2 RO (brut + curat + rest) | ~20,8 | Iese din linia nouă; păstrăm pentru refacerea liniilor vechi? Mutarea pe un disc de arhivă e mai sigură decât ștergerea. |
| amestecuri / bucăți vechi (S119, amestec, bucăți W2) | ~23,7 | se pot reface, dar durează |
| `lucru/a2/s234_lucru` | 21,66 | lucru intermediar S234 (închisă) |
| `lucru/cache` (simboluri `.pt`) | 11,31 | se refac singure, în zeci de minute fiecare |
| arhivele „îngheț” ale școlii de cod | ~20 | păstrăm doar ultimele? |
| cache HuggingFace (Qwen3-4B) / `.mini-brain` (Qwen 9B) | 9,14 / 6,40 | ale altor unelte — le mai folosește cineva? |

Părerea Kronos: cu 99 GiB liberi pe C:, nimic nu e urgent; linia nouă mai ia ~5–10 GiB (copia textului + simboluri + pachet).
