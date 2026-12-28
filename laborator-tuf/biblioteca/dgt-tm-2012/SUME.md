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
