# Drept UE (DGT-Acquis, seria L) — aducerea pe TUF, 27 dec 2026 (M-72 (1), Î57)

Rețeta: `biblioteca/retete/legi-ue/RETETA.md` v1; uneltele luate din hub la `6f2d28964`. Datele stau pe TUF, în dosarul
bibliotecii (`legi-ue-dgt-20261227/`); aici doar numerele. MĂSURAT pe TUF.

| fișier | octeți | SHA-256 | = rețeta |
|---|---|---|---|
| `data.ro.txt.zip` | 96.284.001 | `211957b9da82ff65e04d3f406750ea38233f8cb45370b5fb9a2ca2df379aecd0` | da |
| `data.a1.txt.zip` | 840.278 | `f3f26c396d5ed0d75ef19c88bc9d50e6294cdf7c8914d5c2b909486d04a02c70` | da |
| `data.ro.txt` | 427.121.092 | `20317a333f542de8329296189342e0edf99c501a382902c225c66cfa468686bb` | da |
| `a1.txt` | 99.415.146 | `7fadb8b98960cb593f917275432f26a8f25aa91f4c1acfd6bcd18902f3b6b8c7` | da |
| `ue/docs.jsonl` | 163.399.044 | `b7ed29742a919a824a6bcf31f09e0185b0907e4d91922d95f1d1d0daefd23bf9` | da |
| `ue/afara.tsv` | 2.787.834 | `562892c0d9326d656fcd2b5bcae1afc8c32f0e8b4a8e134dfab58195becbbaf7` | da |
| `ue/numaratori.json` | 594 | `57ff8234df966d521c6f72646209e02e919281a56de209f204dd51293de8af4c` | da |

- Aducerea: 12:04–12:05, cele două adrese din rețetă, o dată fiecare, cu 10 s între ele.
- `dgt_acquis` 0.2.0: 12 teste verzi; rularea 22,6 s, 34 MB de memorie.
- Raftul: **15.436 de acte, 22.340.464 de cuvinte** (`numaratori.json`, lângă fișierul acesta).
- Martorul Python (`martor/dgt_martor.py`, rulat cu `-I`, cam 12 min cu bancul pornit): `docs.jsonl`, `afara.tsv` și
  `numaratori.json` sunt identice la octet cu ieșirea uneltei (`cmp`).
