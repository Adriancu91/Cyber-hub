GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-24 19:48 (ora României) · a șaisprezecea sesiune (nota centrului 24 dec 18:01). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–15: pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`, Parquet/zstd,
  `categorii`, `raft`, `texte_vechi`, `proverbe`, `dictionar` (README.md, FORMAT.md).
- **Runda a șaisprezecea:**
  - (1) **`anonimizeaza`** (`ANONIM.md`, `src/anonim.rs`): numele ies pornind de la arhivă (vorbitorii din semnături + numele din
    legăturile tuturor paginilor), fraza pusă la loc fără `[utilizator]` („Mulțumesc Ion pentru…” → „Mulțumesc pentru…”,
    pomenirile → „interlocutorul”); unde nu se poate, `[NUME]` + semnul `NUME`. Arhiva întreagă (MĂSURAT, 465 s): 18.672 de nume
    scoase, 168 / 9.269 fire cu `NUME`, 0 `[utilizator]`; verificarea separată: 226 / 53.327 texte mai au un nume (0,42 %).
    Doar numere în hub: `anonim_numaratori_20261201.json`. Cinstit: din propozițiile atinse, cam 1 din 4–5 nu e încă bună (§4).
  - (2) **`discutii --spatiu 1`** (`DISCUTII.md` §8): regulile din `RETETA.md` §3 (oameni în viață, e-mail / telefon / adresă,
    roboți, șabloane, sub 3 cuvinte, 2 vorbitori + răspuns lung); probat doar pe o arhivă inventată (cea adevărată: 1–6 ian).
  - (3) **`texte_vechi` cu regula celor 70 de ani** (`TEXTE-VECHI.md` §5, `src/drepturi.rs`): anii din tabelul public al
    categoriilor sitului; 9.112 intră / 1.369 nu (Biblia 1982: 1.203) / 2.208 neclar, din 12.689.
  - (4) **`raft`**: a patra coloană `AFARA-automat` / `SEMN-in-viata`; 45.954 de articole automate pe niciun raft (`CATEGORII.md` §5).
  - `RULARE-TUF.md` §C; `cargo test --release`: **160 verzi** + 4 doar la cerere.

PREDARE → biblioteca: `anonimizeaza` (ANONIM.md), `discutii --spatiu 1` gata pentru 1–6 ian (DISCUTII.md §8; citește `--vii rafturi.tsv`), regula 70 (TEXTE-VECHI.md §5, câmpurile `regula_70`, `motiv_70`), `rafturi.tsv` cu semne; verificare `cargo test --release --test anonim --test discutii_articole --test drepturi --test categorii`.
PREDARE → laborator-tuf: `RULARE-TUF.md` §C (C1 anonimizeaza pe arhiva de pe TUF, C2 raft din nou, C3 texte vechi cu cele 2 tabele SQL de 1,4 MB, C4 abia în ianuarie); în hub doar manifestele / numărătorile.

## Ce urmează
- Când vin verdictele cititorilor pe firele noi: regulile de program din codurile cele mai dese; „interlocutorul” se poate schimba (`anonim::NEUTRU`).

## Blocaje
- Aștept centrul: textele vechi — Biblia de la București (1688, 87 de pagini) iese „neclar” doar fiindcă nu are anul scris; folclorul (1.265 fără nume și fără an) — hotărâre de fișă (TEXTE-VECHI.md §5).
- Aștept centrul: la `--spatiu 1` numele se caută doar în pagina însăși (paginile sunt prea multe pentru a doua trecere în memorie).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
