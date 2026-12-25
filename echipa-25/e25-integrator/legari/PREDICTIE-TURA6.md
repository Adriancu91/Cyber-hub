# Predicția turei a șasea (25 dec 2026, 01:58, scrisă înaintea oricărei construiri sau rulări)

Baza: `main` al OS-ului `49ad1288` (neschimbat) + cele 8 reparații ale lui `e25-revizie-os` + 13 legări (cu `memoria`), pe o clonă a mea.
Rulez cele 15 scenarii care nu au mai fost rulate după R15-1 / R16-2 (tura a cincea a rulat doar 5 din 20):
`antrenare-pachet-refa`, `antrenare-pachet`, `verifica-pachet`, `aduna-pachet`, `telecomanda-cec3`, `telecomanda-intrari`, `telecomanda-schimb`,
`telecomanda`, `telecomanda-fereastra`, `telecomanda-releu`, `telecomanda-reporneste`, `kronos-note-ec1`, `kronos-kgr`, `desface-parquet`, `kronos-memoria`.

| Ce | Ce cred că iese |
|---|---|
| `aplica-toate.sh --fara-qemu --cu-memoria` | `TOATE TREC`, avertismente 45 / 116 / 108 (95 %; aceeași bază ca tura a cincea) |
| cele 15 scenarii, la prima rulare | trec 14 sau 15 (75 %) |
| dacă pică unul | `telecomanda-intrari` sau `kronos-note-ec1`, din întârziere (fără KVM), nu din cod; se vede rulându-l singur (70 %) |
| cele scrise pe disc (`aduna-pachet`, `telecomanda-schimb`), cu R16-1 și golirile din P6-609 | trec, cu aceleași numărători ca înainte (85 %) |
| timpul celor 15 | 60–80 de minute (60 %) |

Un scenariu picat îl rulez din nou singur o dată; amândouă rezultatele se scriu.

## Ce a ieșit (scris după)
`aplica-toate.sh`: cum am prezis. 15 / 15 la prima rulare; niciunul din întârziere. Timpul: 54 de minute (am prezis 60–80: nu). `kronos-note-ec1`, `kronos-kgr`, `kronos-memoria`
și cele cinci de după au rulat pe forma cu EC1-3, scrisă în aceeași tură.
