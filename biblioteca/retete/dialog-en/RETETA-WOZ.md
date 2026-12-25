# Rețeta `dialog-en` W1: MultiWOZ 2.0 — dialoguri de turism scrise de doi oameni (engleză)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 06:20. Fișa de verificare: `rafturi/discutii.md` §7 (licența, regulile,
cele trei probe citite). **Aprobarea aducerii e a lui Adrian** (sursă nouă pe TUF, punctul 7; mică): **Î39**.
În hub nu e niciun text din sursă: doar adrese, sume, numărători și numele dialogurilor din probe.

## Sursa și licența
- **Fișierul:** `https://raw.githubusercontent.com/budzianowski/multiwoz/master/data/MultiWOZ_2.0.zip`
  — **13.990.982 o.**, SHA-256 **`6b7c01952f8d0dfa4ac7109c1370e9c6e013ab704bc2f1d63c60bdab070c8506`** (MĂSURAT 25 dec,
  depozitul la `fe0c8e65cfcd8462bd33c86e35f21addc84ca82b`). O singură cerere. Lângă el:
  `https://raw.githubusercontent.com/budzianowski/multiwoz/master/LICENSE` (1.086 o., SHA-256
  `d84d5c0261e1cfc4b4f10f16497feb217800ae6bf89240ee5622a75f659f5124`) — se ține lângă date (cerința MIT).
- **Licența:** MIT (Paweł Budzianowski, Cambridge Dialogue Systems Group). **Regulile site-ului:** fișierul e dat chiar
  de autori, în depozitul lor public, ca descărcare; o singură cerere.
- Din arhivă se folosesc trei fișiere (dosarul `MULTIWOZ2 2/`, cu spațiu în nume):
  `data.json` 280.249.123 o., SHA-256 `bf12963e8fde25efb1abcf0502c5e038d8421689d895242cc4bc8aadf9a7ec87`;
  `valListFile.json` 13.507 o., `8e19240b90576c3ed83a0d44ef5e7ca8916e47356662ed4621e6b39d8c327d80`;
  `testListFile.json` 13.497 o., `56fff5bf8c7b0a64fba8672241a7bdd947c3a58986bf06f46d37f33288f73ce0`.
  Restul arhivei (bazele de date ale orașului, etichetele, fișierele `__MACOSX`) nu se folosește.

## Cum se rulează (pe TUF, prioritate mică; ~2 s, ~280 MB de memorie, MĂSURAT)
```
cd biblioteca/unelte/dialog_woz && cargo build --release && cargo test --release
target/release/dialog_woz "<dosar>/MULTIWOZ2 2/data.json" "<dosar>/MULTIWOZ2 2/valListFile.json" \
    "<dosar>/MULTIWOZ2 2/testListFile.json" <biblioteca-kronos>/dialog-en/multiwoz-2.0/
```
Regulile MW0–MW6 sunt în `rafturi/discutii.md` §7 și în capul `src/lib.rs`. Nicio îndreptare de mână.

## Ce trebuie să iasă (MĂSURAT aici, pe aceleași fișiere; o abatere = oprire și întrebare)
- `numaratori.json`: `{"total": 10438, "MW0": 2000, "MW3": 267, "MW4": 681, "MW6": 11, "MW5": 6, "ramase": 7473,
  "rostiri": 103872, "cuvinte": 1362213}` (130 o., SHA-256 `7f9e717f9dfe4c8ba7d7c6d8e4045c584b00a1a7debbc29c3cee5f9af6b8031e`).
- `dialoguri.jsonl`: 7.473 de rânduri, **10.117.704 o.**, SHA-256
  **`5810689c7e9f3e3a0290471f6e7973314133218d0e292e9ad2780083fda20e43`** — la octet cu martorul Python
  (`martor/woz_martor.py`; verificare: `tests/compara.sh <cele trei fișiere>`).
- `oprite.tsv` (numele și regula, fără text): 52.209 o., SHA-256 `10a03f091e945dc9e3655ccf734151f224dd31546eba96fbf8a7717a5f5ebb82`.
- În hub vine doar `numaratori.json` (în `laborator-tuf/biblioteca/`).

## Citirea (cititorii, `CITITOR.md`)
Ieșirea e mică (~1,36 milioane de cuvinte, ~34 de felii de 40.000): **se poate citi întreagă**. Ordinea: întâi
dialogurile cu poliția și spitalul (MW-ul nu le scoate; Î39 b), apoi restul în ordinea numelor. Coduri de urmărit:
`RUPT` (încheieri pe care MW4 nu le-a prins), `MARCAJ` (rânduri de tabel pe care MW6 nu le-a prins), `GRESIT`
(funcționarul răspunde fără legătură — rămân, sunt ale omului; doar numărate).

## Raftul și seturile
Raftul „dialog scris la comandă (en)” (Î26), treapta 2, felul (d). În niciun set fără hotărârea lui Adrian; propunerea
mea pentru setul „baza”: doză mică, ca QuAC (e engleză, un singur subiect — turismul într-un oraș).
**Examene:** listele de validare și de test ale autorilor nu intră niciodată (MW0); `examene` află prin `PREDARE`.
