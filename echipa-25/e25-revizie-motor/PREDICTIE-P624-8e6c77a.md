# PREDICTIE-P624-8e6c77a — ce cred că iese la proba P624 (scrisă înaintea raportului)

**Data:** 2026-12-26 08:30 (ora României) · sesiunea 38 · doar citire de cod (OS `8e6c77a2`, Cyber-GPU `b6f38fa`), în cloud, fără placă.
Predicțiile sunt ale mele, separate de regula sesiunii OS (P624-1, P624-2), pe care nu o schimb și nu o judec.

| # | Ce cred | Cât de sigur |
|---|---|---|
| PP-1 | `antrenare punct-513` la ambele capete: pasul 88000 din 170000, sha256 `e01eb2b4…` **la fel**; rândul nou `antrenare punct-513: acordul: …` la fel la ambele capete | 97 % |
| PP-2 | La niciun rând: `punctele de control (--punct-513`, `REIAU`, `modelul de la capatul rularii`; ambele spun `(fara --punct-513: niciun punct de control)` | 95 % |
| PP-3 | Ambele rânduri rulează 1.000 de pași (niciun „NU A RULAT”, niciun refuz `--garda-scara`) | 85 % |
| PP-4 | Rândul cu paza are `--garda-scara (P6-624, forma pentru noapte): doua locuri de lot pastrate …` și `comenzile unui pas (paza pe doua locuri, P6-624): …` **fără** „(bucata pasului urmator asteapta locul)” | 75 % |
| PP-5 | `paza scarii: inaintea pasului 1 (scrierea 1, locul 1): … 0x37800000 … celalalt loc: 0x37800000`; la capăt `de 1 ori la locul 1 si de 1 ori la locul 2`, `0 pregatiri aruncate`, `0 refaceri`; numărul de părți trimise după verdict = 999 × (părțile de până la tăietură) | 85 % |
| PP-6 | P624-1: aceleași două sume RP-1 ca martorul (pierderi + norme; greutățile de la capăt) | 90 % |
| PP-7 | P624-2: pasul întreg median = martorul + 2–6 ms (+1 … +2,5 %), deci sub +5 % | 75 % |
| PP-8 | Liberul după arenă: la fel ca martorul, până la câțiva KiB (o pagină de înregistrări în plus pe loc) | 90 % |
| PP-9 | Rândul `NU TRECE (vezi randurile de mai sus)` apare la amândouă (loturi sintetice cu `--rata-pe-pas`, pragurile vechi ale probei lungi, RP-7); nu ține de pază | 80 % |

Dacă PP-7 pică, cel mai probabil e din citirea pierderilor ultimului micro-lot prin fereastra VRAM la verdict (3.072 de citiri, cu placa oprită), vezi `PROBA-P624-8e6c77a.md` §2.
