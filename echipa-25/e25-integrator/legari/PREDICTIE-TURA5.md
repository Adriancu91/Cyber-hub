# Predicția turei a cincea (25 dec 2026, 01:00, scrisă înaintea oricărei comenzi pe OS)

Noutatea turei: depozitul OS (public) se poate clona din nou de aici, iar în mediu se poate instala QEMU. Deci încerc eu răspunsul la întrebarea 3
din `LEGARI-TOATE.md` (`tools/test.sh note-r4 note-examene construieste-r4` cu forma R15-1 + R16-2), pe `main` `49ad1288`, după ordinea lui
`e25-revizie-os` (cele 8 reparații ale nucleului, cu commit local, apoi `aplica-toate.sh`).

| Ce | Ce cred că iese |
|---|---|
| cele 8 reparații ale revizorului pe `49ad1288` | se aplică toate cu `git apply` (90 %; revizorul le-a probat exact așa) |
| `aplica-toate.sh --fara-qemu --cu-memoria` | `TOATE TREC`, avertismente 45 / 116 / 108 (90 %) |
| QEMU `note-r4`, `note-examene`, `construieste-r4` | trec toate trei, cu aceleași numărători ca înainte (40 / 40, 60 / 60, 28 / 28) (70 %); dacă pică, cel mai probabil la `construieste-r4` (scrie cele mai multe fișiere: ordinea redenumirilor) |
| restul celor 20 de scenarii | trec (80 %); `telecomanda-intrari` poate pica o dată din întârziere (a mai făcut) |
| imaginea se poate construi aici | da, dacă scripturile nu cer altceva decât Rust + QEMU (60 %); altfel scriu „doar compilare” |

Nu ating: criptarea, salutul, cheile, lista albă, `telecomanda/schimb` T1-d.
