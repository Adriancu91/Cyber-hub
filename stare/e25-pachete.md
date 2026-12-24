GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 01:41 (ora României) · a optsprezecea sesiune (nota centrului 25 dec 00:56). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–17: pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`, Parquet/zstd,
  cititoarele bibliotecii, `anonimizeaza`, regula celor 70 de ani, desfacerea plină `--plin` (README.md, TABELE-SABLOANE.md).
- **Runda 18** (`RAMASE.md`, `PENTRU-KRONOS-PLIN.md`; numerele în `ramase_20261201.json`, `pricini_goluri_20261201.json`):
  - (1) `verdicte_ramase`: textele citite față de `--plin`, după id, doar cu amprente. Toată arhiva: 236.225 la octet aceleași
    (42,9 %), 314.608 schimbate; **la articolele care nu sunt în W2 doar 8,9 % rămân**, 91,1 % se recitesc.
  - (2) Natura 2000: 25.925 de cioturi cu „suprafață de ,” (pricina: `{{dim|…|ha}}`); după `--plin` **toate** ies cu valoarea
    („15.904,8 ha”) și cu coordonatele; rămân 88 cu „()” (legătura `[[Cod:SCI:…]]`, pasul comun cu W2, neatins) + 4 cu `[…]`.
  - (3) Primele 10 pricini = 64,1 % din golurile din fraze; 59,4 % sunt valori din Wikidata (nu se pot fără a doua sursă);
    sigur se mai pot: `#if:`, `Plural`, și — cu un desfăcător de șabloane mic — ~94.000 în fraze și ~429.000 în tabele.
    Goluri nemarcate: 48.890 de formule `<math>` din fraze (3.575 de articole).
  - (4) `goluri_tipare`: texte cu gol nemarcat 118.135 → 3.178 (−97,3 %); cu `[…]` după `--plin`: 156.282 (28,4 %).
  - `cargo test --release`: **177 verzi** + 4 doar la cerere; `RULARE-TUF.md` §E.

PREDARE → laborator-tuf: `RULARE-TUF.md` §E — E1 `verdicte_ramase` (cele două numere cerute de centru: `verdict_ramane` și `de_recitit` în `ramase.json`), E2 `goluri_tipare --tipare tipare.txt`; verificare `cargo test --release --offline --test ramase --test plin` (4 + 13).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` — comanda, +14,97 % simboluri la bucata nouă (62,58 M → 71,95 M), același număr de ferestre pe noapte, A/B cu validările comune.
PREDARE → biblioteca: `RAMASE.md` §4 — cu regula „`[…]` = GAURA”, ~28 % din articole rămân semnate (mai ales Wikidata); regula e a voastră.

## Ce urmează (propunere)
- Desfăcătorul de șabloane mic (parametri, `#if` / `#ifeq` / `#switch`, „country data”) ca `--plin` v2, fără să schimbe v1.
- `<math>` din fraze: o literă / cifră pusă, restul `[…]` (tot în v2).

## Blocaje
- `tipare.txt` al Laboratorului nu e în hub: numărătorul l-am rulat cu tiparele mele; pe TUF se rulează cu ale lor (E2).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
