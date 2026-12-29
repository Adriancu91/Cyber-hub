# Cântarul rafturilor — testul 4, treapta 1 (C-217 (B)), rularea A. Laboratorul, pe TUF, 29 dec 2026 06:24–06:40, MĂSURAT

Rețeta: `biblioteca/retete/cantar-rafturi/RETETA.md` v0 (commitul 28779fedf). Doar numere; niciun text.

## 1. Feliile (§2) — `felii_cantar` 0.1.0, 7 teste verzi; Rust = martorul Python, `cmp` la fel pe toate fișierele
- `eltec.jsonl` `be98ccec…e9a9` și `eltec.numaratori.json` `43129fa0…4be7` = **exact sumele bibliotecii** (ELTeC v1 `texte.jsonl` `ca95e9f0…5ef3e`, la fel).
- Celelalte sume: `sume-felii.txt`; numărătorile: `felie-*.numaratori.json`. Toate feliile între 9.999.995 și 9.999.999 o.; busola 1.999.997 o. (3.102 texte trec B1–B5 din 103.364; 179 în felie). `fara_camp` 0 peste tot.
- Intrările au sumele din rețetă (wikisource `edc0bdea…`, dgt-acquis `b7ed2974…`, europarl `b5546d97…`, dgt-tm-2012 tm3 `dc81975c…`, wiki_nou `fbae3522…`).

## 2. Scurgerile (§3) — `scurgeri_raft.py` (examene), R4 `9fb6a110…66f5`, `caractere50`
**0 itemi atinși din 69, 0 înregistrări atinse** în toate cele 7 felii (wikisource cu martorul, dgt-acquis, europarl, dgt-tm-2012, eltec, busola). Nimic scos. CM-1 nu e pe TUF (ca la M-83).

## 3. Antrenarea (§4) — scrisă de Laborator de la zero (`laborator-tuf/simulari/cantar/`)
- Pe placa RTX 3060 a laptopului, cu `cantar_gpu.py` (PyTorch din `venv`-ul laboratorului), paza 80 / 85 / 70 °C: 3 și 11 pauze, nicio oprire. Bancul OS-ului neatins.
- Model **4 × 256**, fereastră 128, 4 capete, MLP 1.024, ~3,3 mil. de greutăți; Adam 1e-3 (50 de pași de încălzire, apoi cosinus până la 1e-4), tăiere a normei la 1,0.
- **2.000 de pași**, lot 24 de ferestre; fiecare fereastră își alege raftul la întâmplare, cu probabilitate egală (6 rafturi). În `martor-amestecat`, octeții fiecărei ferestre se amestecă (sămânța rulării + numărul ferestrei).
- Busola: 16 ferestre fixe pe un bloc de 50 de pași (aceleași la ambele semințe); pierderea înainte și după fiecare pas.
- **Semințele 1 și 2** (aceleași felii; alt model, alte ferestre). Jurnalele: `jurnal-s1.csv` `16e3902d…a2`, `jurnal-s2.csv` `68d27dd6…54`.
- **Abatere de la rețetă, spusă:** simbolurile sunt **octeții** (256), nu tokenizerul lui Kronos (rețeta zicea „de preferat”; un tokenizer BPE ar fi cerut încă o unealtă). Există și o variantă Rust pe procesor (`src/main.rs`, gradientul verificat prin diferențe finite: 174 de coordonate, 0 greșite), nefolosită la rulare: procesorul era la 91–93 °C cu bancul pornit.

## 4. `cantar_analiza.py` din pachet (`4b689d37…8d`), primii 150 de pași săriți, 1.850 de pași măsurați
| raft | sămânța 1: valoare ± eroare (abateri) | sămânța 2 |
|---|---|---|
| **martor-amestecat** | **−0,873 ± 0,104 (−9,7) STRICA** | **−0,816 ± 0,114 (−8,5) STRICA** |
| eltec | −0,025 ± 0,103 (−1,6) | −0,013 ± 0,112 (−1,5) |
| dgt-acquis | +0,084 ± 0,104 (−0,5) | +0,388 ± 0,115 (+2,1) |
| europarl | +0,199 ± 0,103 (+0,6) | +0,140 ± 0,119 (−0,1) |
| dgt-tm-2012 | +0,404 ± 0,102 (+2,6) | +0,326 ± 0,112 (+1,5) |
| wikisource | +0,441 ± 0,105 (+2,9) | +0,164 ± 0,110 (+0,1) |

## 5. Pragurile și predicția bibliotecii (§5)
- **D1: TRECE** — martorul iese „STRICA” la ambele semințe, cu mult sub −4.
- **D2: niciun raft adevărat bănuit** (niciunul „STRICA” nici măcar la o sămânță).
- P1 da; P2 da; P3 da (`eltec` cel mai jos dintre cele adevărate, −1,6 / −1,5, peste −4); **P4 doar la sămânța 2**: la sămânța 1, dgt-tm-2012 − dgt-acquis = 0,32 (~3 erori), la sămânța 2 −0,06 (sub 1 eroare). Cum spunea pachetul, rafturile bune nu se deosebesc între ele (ordinea lor se schimbă de la o sămânță la alta).
