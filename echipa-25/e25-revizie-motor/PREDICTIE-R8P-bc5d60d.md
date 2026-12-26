# PREDICTIE-R8P-bc5d60d — ce cred că iese la proba R8P (scrisă înaintea raportului)

**Data:** 2026-12-26 05:29 (ora României) · sesiunea 37 · doar citire de cod (OS `bc5d60d5`), în cloud, fără placă.
Predicțiile de mai jos sunt ale mele, separate de R8P-1…R8P-3 ale Cyber-GPU (pe care nu le schimb și nu le judec).

| # | Ce cred | Cât de sigur |
|---|---|---|
| PR-1 | `antrenare punct-513` la ambele capete: pasul 88000 din 170000, sha256 `e01eb2b4…` **la fel** | 97 % |
| PR-2 | Niciun rând `punctele de control (--punct-513`, `REIAU`, `modelul de la capatul rularii` la niciunul din cele două rânduri | 95 % |
| PR-3 | Ambele rânduri rulează 200 de pași (niciun „NU A RULAT”, niciun `R-8 REFUZAT`) | 75 % |
| PR-4 | Al doilea rând are cele 3 rânduri noi: `R-8 (--p-impaturit …): 12 zone P impaturite … 42467328 B in loc de 75497472 B … = -378,0 MiB`, `SHA-256 verificate (b12b875d…, 4f5eb6b8…, 924589fc…)`, `p-impaturit: DA, -396361728 octeti, rescrise 12/12/12 (… 800 liste finale …)` | 80 % (dacă PR-3 ține) |
| PR-5 | Martorul dă aceleași sume RP-1 ca rândul O din 25 dec (`49ac83a913f43a5e` / `33b6bf2d358577d0`) | 60 % (informativ; între `3c7a01a` și `bc5d60d` au intrat P6-614…P6-622) |
| PR-6 | Liberul după arenă: martorul ~2.024 MiB (ca O din 25 dec), rândul R8P ~2.402 MiB | 70 % |

Dacă PR-3 pică, cel mai probabil e la `finish_folded` pe forma mare (T = 512, B = 6, H = 12), pe care QEMU n-a văzut-o (QEMU: T = 128, 2 straturi). Atunci raportul scrie `R-8 REFUZAT: attn_fold::finish_folded: …` și nu se trimite nimic din acel pas.
