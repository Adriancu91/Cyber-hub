# DGT-TM ediția 2013 (actele UE din 2012) — aducerea și prelucrarea pe TUF (28 dec 2026, 19:25–19:41; rețeta dgt-tm-2012 v1, hub a9bcdfee1)
| arhiva | octeți (MĂSURAT; = rețeta §1) | SHA-256 (MĂSURAT) |
|---|---|---|
| Vol_2012_1.zip | 100.018.025 | 379009d04c19d7df0de575a739399fa5c67e23452b6640560ca91fc4270301ef (= rețeta) |
| Vol_2012_2.zip | 99.175.999 | f1a4265ee8f7c80face484c007ef8ae3f2d6e5672571b13df77c724863d419a7 |
| Vol_2012_3.zip | 99.983.263 | 19d4734424cfd08d21b3eafd1ab550f42998f32a550a7b3f98770c852a795519 |
| Vol_2012_4.zip | 99.935.633 | 8ec64ee18ec8a8b2e098f860671c1211cb5243161e235c49b2e6e1b35b0de744 |
| Vol_2012_5.zip | 100.011.124 | 530d9b0d2565815bc83886700852870969205654139254661c8613d9582f0d8f |
| Vol_2012_6.zip | 92.919.456 | 9b965d93e99fc61700935e8da115ecd226952e05b243df710ab375fda4fd29e8 |

dgt_tm 0.1.0: 2 teste verzi; rulat cu `--ferit legi-ue-dgt-20261227/ue/docs.jsonl` (TM7) în 11 s; martorul Python în 33 s;
`cmp` la fel pentru texte.jsonl și numaratori.json.
| ieșirea | SHA-256 (MĂSURAT) |
|---|---|
| tm/texte.jsonl (37.563.356 o.) | 30d8f9cd98e602eac520058abff627d3d2f3120481efa699700c195c808535c6 |
| tm/numaratori.json (306 o.) | 2a1de702496d2f63ca7562b63251e69fa6ec3393e0bfd72e7ac14be2543423a2 |

Segmente RO 393.398 (= numărătoarea DG Traducere). **Raftul: 2.526 de acte, 5.139.859 de cuvinte**, după TM7 (81.920 de
segmente, 717.357 de cuvinte, deja în DGT-Acquis). Peste socoteala rețetei (~3,7 mil. înainte de TM7): în ediția întreagă
rămâne 77 % din cuvinte, în proba pe Vol_2012_1 rămăsese 53 %.

## v2 — rerularea §4 cu dgt_tm 0.2.0 (TM8), 28 dec 2026 20:55–20:57 (hub c2cade908)
3 teste verzi. Verificările §4c: Vol_2012_1 singur → 6225bc70…a945056 / 4f0a15a7…f59c (= rețeta); Vol_2012_1 + 4 →
6e32429f…a702 / 5bcc6a97…0f06 (= rețeta). Toate 6 cu `--ferit` (TM7): Rust = martorul, `cmp` la fel.
| ieșirea | SHA-256 (MĂSURAT) |
|---|---|
| tm2/texte.jsonl (35.802.611 o.) | 24b664fd6d77d2d05be3c67a2e7db1655a5befffe4848a517e6c4c974754e9a7 |
| tm2/numaratori.json (351 o.) | aff5613552bd5182fb01c4479f3ddd8628ea928925d36b7a093af942d8fa94ae |

**Raftul: 2.362 de acte, 4.902.779 de cuvinte**; TM8 scoate 180 de acte (332.559 de cuvinte) — în plaja 50–250.
Cuvintele: puțin **peste** plaja 4,4–4,8 mil. (cu ~0,1 mil.).

## v3 — `dgt_tm` 0.3.0 (rețeta §4d–§4f, unealta din hub 618947950), 29 dec 2026 02:43–02:45, MĂSURAT pe TUF
- `cargo test --release --offline`: **5 teste verzi**.
- Fără `--ferit`, cele 3 rânduri din §4f: **toate 6 sumele = tabelul** (v3-1 `9dd1306f…0e59` / `67b14f6b…453d`; v3-14 `98a62ab4…97fe2` / `6b63ce95…71ec`; v3-6 `4b0c53b1…a485` / `1ca00f3b…6a31`).
- Raftul `tm3` cu `--ferit` (docs.jsonl DGT-Acquis, 163.399.044 o.): 16 s; martorul Python 57 s; **`cmp` Rust = martor, la octet** (ambele fișiere).
- `tm3/texte.jsonl` `dc81975c22c1a120e134f515ec798be63a7292ee7bf2ed14b113347ad4e6cd7e`
- `tm3/numaratori.json` `b09ca44c00e4b5620a239e1d4ca18c81723c7798906ed212e3e07e4a302e7f49` (în hub: `tm3.numaratori.json`)
- **Pe raft: 1.779 de acte, 4.508.787 de cuvinte** — în plaja scrisă înainte (1.700–1.900 de acte; 4,2–4,7 mil.).
- TM8 204 / 393.641, TM4 9.581, TM10 108.105 / 351.450, TM11 329 / 2.562, TM12 420 = **exact** ca rândul fără `--ferit`, cum spunea predicția. TM7 40.889 de segmente (593.399 de cuv.), TM5 17.600, TM9 1.039 de acte, TM6 0.

## dgt_tm 0.3.1 (TM8c, rețeta §4g; hub edcfb61d9; 30 dec 02:14–02:15)
- 6 teste verzi. Fără `--ferit`, cele 3 rânduri din §4g: **toate 6 sumele = tabelul** (v31-1 `9dd1306f…0e59` / `cb8b2e66…ce06`; v31-14 `e4e51560…a630` / `314b3a6b…fd51`; v31-6 `63260a70…59de` / `3e2c7513…02a2`).
- Raftul `tm31` cu `--ferit` (docs.jsonl DGT-Acquis): 21 s; martorul Python 33 s; **`cmp` Rust = martor, la octet** (ambele fișiere).
- `tm31/texte.jsonl` `e907109d3b34d3522bb462e29dc396c5b9d90770734aa036ff1b93675644c115`
- `tm31/numaratori.json` `d49f1252f6b2d0e23dd24542fd0bad0c905eacb41ab907c729f5daae1260aeb8` (în hub: `tm31.numaratori.json`)
- TM3 118 / 253.075, TM8 204 / 393.641, **TM8c 21 / 47.341** = exact predicția.
- **Pe raft: 1.761 de acte** (în plaja 1.755–1.762) și **4.472.103 cuvinte — cu 2.103 PESTE plaja scrisă înainte (4.465.000–4.470.000)**. Nu am schimbat nimic; e al bibliotecii să spună de ce.
- Față de `tm3`: −18 acte, −36.684 de cuvinte. TM7 40.360 seg. / 587.235 cuv., TM5 17.465 / 375.190, TM9 1.036 / 178.688, TM10 107.630 / 349.779, TM6 0.
