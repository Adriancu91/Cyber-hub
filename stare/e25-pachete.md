# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 10:10 (ora României) · a treizecea sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 01:04 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v7, `fraze_noi` v2, formulele, `PENTRU-KRONOS-PLIN.md`.
- **Nota 08:40 (1) — `plin v8`, regresia habitatelor** (`SEMNE.md` §9): cele 344 de habitate pierdute din 340 de liste erau
  copii literă cu literă identice în sursă (două habitate diferite, același nume românesc); le scoteau regula 2 (269) și
  regula 3 (75). Regula 3 scoasă, regula 2 nu mai trece peste „, ”. MĂSURAT: liste mai scurte decât în v5 **0** (toate 19.086
  identice cu v5); 531 de articole schimbate, doar text adăugat (în 19 regula 2 scotea și bucăți diferite, din liste de păsări).
  `desface --plin` → `eb942e37…` (v7 `9e32259c…` refăcut).
- **Nota 07:07 (1–2) — `plin v9`** (`SEMNE.md` §10): `{{dbio}}` din categoriile paginii 41.426 puse / 29.770 scoase (24.843 cu
  paranteza); `{{este}}` 31.582 (7.740 „a fost”); toate categoriile ascunse scoase (3.300; 49.446 de legături în 48.824 de
  articole); `[…]` 846.625 → 743.855; 88.132 de articole schimbate; `desface --plin` → `84892f80…`.
- `cargo test --release --offline`: **275 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §Q — v8 (`eb942e37…`), măsura celor 12 felii (cele 25 PĂSTREZ → GAURA ar trebui să revină); verificare `cargo test --release --offline --test plin` (60 la v8).
PREDARE → laborator-tuf: `RULARE-TUF.md` §R — v9 (`84892f80…`), aceeași măsură; verificare `--test plin` (64).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândurile v8 și v9 (de măsurat; după socoteală nu trec încă).

## Ce urmează
- Nota 07:07 (4), Î50 (i) de la bibliotecă: pas separat, cu numărătoarea înainte / după (nefăcut azi).
- Cele 13 rânduri „altele” (descrierile au sosit, `stricat-esantion-v4.md`): de citit sursa lor în arhivă.
- Probabil: `proba/plin_date.py` (v5) nu prinde redirecționările scrise `#REDIRECTEAZA` (așa am pierdut 6 categorii ascunse la v9) — de verificat la „Country data …”.

## Blocaje
- Aștept centrul: pentru pasul (2) din nota 08:40 — lista celor 47 de texte cu STRICAT neatinse de v7 (titlul, felul și descrierea scurtă a cititorului, fără text, ca la M-68); fără ea nu știu care sunt.
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
