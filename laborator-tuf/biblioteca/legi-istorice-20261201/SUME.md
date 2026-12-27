# Legi istorice — rularea pe TUF, 27 dec 2026 (M-72 (1), Î58)

Rețeta: `biblioteca/retete/legi-istorice/RETETA.md` v0.3; uneltele luate din hub la `6f2d28964`; intrarea este
`wikisource-ro-20261201/tv/texte.jsonl`, de pe TUF. Nu s-a descărcat nimic. MĂSURAT pe TUF.

| fișier | SHA-256 | = rețeta |
|---|---|---|
| `tv/texte.jsonl` | `c2590b586d7cee96489c928d478f8fee711016ba8af681c57578a8acefa6f368` | da |
| `ales/ro.jsonl` (29 de acte) | `d3ab298b4756b9dca256bf9dbe833ca2617be48a139729c4f4cc55d47ad58f3a` | da |
| `ales/md.jsonl` (17 acte) | `2fcaebc1bd6aef829c974818d197e269e38851487841afb9bea9c322a14ed91f` | da |
| `p_ro/curat.jsonl` (27 de texte) | `9546869922401b83c5ab68b6ef2c6c38624c724828971672766a485b424e5248` | da |
| `p_ro/afara.tsv` | `7f054ff1a4765bbd8fb1910a68c6460b108581ba37785fa9ace6dcaf421a7618` | da |
| `p_ro/numaratori.json` | `e192957350d4e8022c06d3bd346dbda41e615b22e454db2244575397172fc339` | da |
| `p_ro/jurnal.jsonl` | `5fb5f3eeae3bafa4689f0bf693043b2c219956173fd9822d2febe1c60a6e566e` | da |
| `p_md/curat.jsonl` (7 texte) | `64a4d9569dab9217e3abea915aa83caad07a0aa507fac263a33c3d75df288b56` | da |
| `p_md/numaratori.json` | `362418e5531793e28fb845b07e22c8f0a2abf294808e4bea537ecc2a51a6eb3b` | da |

- Teste: `alege_legi` 4 verzi; `curata_texte` 7 verzi și „proba trece”.
- Dublurile: `d.dubluri.jsonl` e gol la `ro` și la `md` (27 / 27 și 7 / 7 păstrate).
- `md` e rulat după rețeta v0.3, cu toate cele 7 acte. Î58 (2) scoate Codul silvic, dar rețeta încă nu are lista nouă.
  `md` rămâne oricum în afara oricărui set.

## `md` v0.4 (M-73), 27 dec 16:18
Am rulat cu `md_4.jsonl` din commitul `9df37456d`, cu suma `e32b62ce…c7ee`, la fel cu rețeta.
- `p_md_v04/curat.jsonl`: `ab0288822bf7b05df0ba20191e977d9efc18a7adef13bfcfdb0297a1722e7d27`, 4 texte.
- `numaratori.json`: `6c62f2bffbc25fb1ffb53b0acf805153ffd36ede73c060fbda3195dc1a5ebb0b`.
- Amândouă sumele sunt la fel cu rețeta v0.4. `afara.tsv` și `d.dubluri.jsonl` sunt goale.
- Ieșirea v0.3 (`p_md/`, 7 acte) rămâne pe TUF ca istorie.
