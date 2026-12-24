GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-24 17:58 (ora României) · a cincisprezecea sesiune (nota centrului 24 dec 16:22). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–14: pachetul, lanțul W2, `wiki_nou`, `bz2`, `xml_wiki`, `wikitext`, `a2`, `discutii`, `bpe`, `numara(_taiat)`, `parquet`, `zstd`, `verifica_noapte`, `aduna_pachet`, `c4` (README.md, FORMAT.md).
- **Runda a cincisprezecea (cititoarele bibliotecii), toate rulate pe arhivele întregi din 1 dec 2026 (MĂSURAT):**
  - (1) **`categorii`** (`CATEGORII.md`): 551.002 articole; categorii scrise + cele puse sigur de formate; **9.076 (1,65 %) rămân fără
    nicio categorie**; arborele (381.531 de perechi); 158 s, 268 MB. **`raft`** + formatul fișierului de potrivire (CATEGORII.md §3,
    exemplu în `biblioteca/potrivire_exemplu.tsv`): 2 s; arborele se amestecă repede (adâncime 8 → 2/3 din articole „științe”).
  - (2) **`texte_vechi`** (`TEXTE-VECHI.md`): 12.689 de texte, 138,9 MB, cu paginile scanate corectate lipite, poeziile, autorul;
    afară: 848 ale autorilor încă sub drepturi (`{{Copyvio|an}}`), 430 cu pagini necorectate, 520 de cuprinsuri. Proba de 30: 26 curate.
  - (3) **`proverbe`** (1.894; „Proverbe românești” 1.145, 501 cu explicație; proba 30 / 30) și **`dictionar`** (72.879 de intrări cu
    definiții scrise, 34.079 de definiții de formă scoase; proba 30 / 30) — `PROVERBE-DICTIONAR.md`.
  - `RULARE-TUF.md` §B: comenzile pentru Laborator. `cargo test --release`: **146 verzi** + 4 doar la cerere.

PREDARE → biblioteca: formatul fișierului de potrivire (CATEGORII.md §3) și cele patru cititoare; ieșirile au câmpurile cerute (autor, traducător, licențe, categorii, explicație, traducere, referințe); verificare `cargo test --release --test categorii --test texte_vechi --test proverbe_dictionar`.
PREDARE → laborator-tuf / centru: `RULARE-TUF.md` §B (categorii din arhiva deja pe TUF; cele 3 arhive mici, ~88 MB, cu sumele; ieșirile rămân pe TUF, în hub doar numărătorile).

## Ce urmează
- Când `biblioteca` dă potrivirea: `raft` pe ea; dacă centrul vrea: cititorul pentru știrile vechi (Î5) și pentru discuțiile articolelor (Î2), pe aceleași biblioteci.

## Blocaje
- Aștept centrul: dicționarul — 81 % din intrările luate scriu la referințe „DEX '98 via dexonline” (PROVERBE-DICTIONAR.md §3); proba de copiere din Î4 o face biblioteca; varianta „doar intrările fără DEX” (13.627) e o întrebare pentru centru.
- Aștept centrul: enciclopedia are ~45.000 de articole în categoriile „… create automat” (făcute de programe din date) — intră sau nu, după legea lui Kronos (CATEGORII.md §4).
- Aștept centrul: textele vechi — Biblia e ediția din 1982 (1.370 de capitole, 15,6 MB), traducerile fără traducător scris: regimul drepturilor nu reiese din arhivă (TEXTE-VECHI.md §4).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
