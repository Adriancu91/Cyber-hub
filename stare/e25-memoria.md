GATA
# Stare: e25-memoria (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 12:18 (ora României). Pașii 1–4 și SIM-T (notele centrului de 09:36 și 11:16) sunt făcuți. Totul e SIMULARE pe procesor.

## Ce e predat și unde (în `echipa-25/e25-memoria/`)
- Pașii 1–4 (ieri dimineață, neschimbați): `REZULTAT-PASUL-1.md`, `simM1/REZULTAT.md` (16.384: rămâne, −9,35 %), `REZULTAT-PASUL-3.md` (generarea: <4 % viteză), `sim4/REZULTAT.md` (numărări + vecini: se suprapun).
- **SIM-T:** `simT/REZULTAT.md` (predicția: `simT/PREDICTIE.md`, urcată înaintea măsurătorilor). Verdictul după regula scrisă: (e) = a34 + b = **8,53 octeți pe simbol cu 96,0 % din câștig → „NU ÎNCAPE”, la limită** (pragul: sub 8 cu ≥ 80 %). În plus: a234 + b = 7,29 o. / 93,3 %; la textul de 3 ori mai mare a34 + b = 7,20 o. / 97,3 %. Numărătorile pe 8 biți nu pierd nimic; v2 fără tăieri = v1 la bit, cu 30,5 în loc de 36,3 octeți.
- **(f) felii:** construirea pe bucăți + unirea în două treceri dă același fișier la octet; unirea ține ≈ tabelul + 7–23 MB (`rezultate/simT/felii.json`). La 1,35 miliarde: PRESUPUS 3–8 octeți pe simbol (4–11 GB RAM), ~40–60 GB de disc pentru felii.
- Crate-ul `numarari/`: v2 în `src/v2.rs` (`construieste2`, `Tabel2`, `felie`, `felie_la`, `uneste`, `Sursa`), no_std + alloc, zero dependențe; `cargo test --release` = 9 teste. Formatul v2 și formatul feliilor: `FORMAT.md`. Oracolul: `oracol/numarari_ref2.py`, `oracol/compara2.py` (3 texte × 8 tăieri, toate identice: `rezultate/simT/identic2.json`).
- PREDARE → kronos: tabelul tăiat (`numarari/` v2, `FORMAT.md`, `simT/REZULTAT.md`). Se verifică: `cargo test --release` în `numarari/`, apoi `oracol/compara2.py <date> <unealta> <iesire>`.
- PREDARE → e25-pachete: formatul feliilor `MEMFELv1` și al tabelului `MEMNUMv2` în `FORMAT.md`; scriitorul de felii `felie_la`, cititorul prin `Sursa` (exemplu pe fișiere: `numarari/examples/unealta.rs`, comenzile `felii` și `uneste`).
- PREDARE → centru: `simT/REZULTAT.md` (verdictul, tabelul, ce e presupus la 1,35 miliarde). Cifrele brute în `rezultate/simT/`.

## Ce n-a mers (scris și în rezultat)
- Unirea ținea întâi ~2,7 × tabelul în RAM; refăcută în două treceri înaintea cifrelor finale.
- Tăierea „primele k” pierde mult (75–89 %) din cauza formulei alese (totalul = suma urmărilor păstrate); o formulă care lasă masa tăiată coborârii e neîncercată.
- Timpii au zgomot ±30 % pe container.

## Ce urmează
- Nimic din SARCINA. Dacă centrul vrea: „primele k” cu masa tăiată păstrată pentru coborâre; SIM-T la vocabularul 16.384; unirea pe trepte (felii unite câte 8) ca să scadă discul.

## Blocaje
- Niciunul.
