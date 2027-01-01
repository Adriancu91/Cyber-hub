# T87 — RO87-1: `ultimul` socotește capătul fazei pe bucăți drept „rulare terminată”

**Pe ce:** `main` `0f38acb4` (P6-737 `a938bad2`), `kernel/src/shell/antrenare_model513.rs`, `last_model` (r. 461–474).
**Cât de grav:** mărunt (arată greșit / trimite pe un drum rău), **sigur** (urmărit pe cod de două ori + proba de mai jos). Nimic nu se pierde singur.

**Ce se întâmplă azi:** `last_model` (folosit de `antrenare model-pe-stick ultimul`, nou în P6-737, și de `run kronos … ultimul-513`, P6-549)
ia orice `oprit` drept capăt al rulării, și pe `oprit faza pe bucati incheiata`. Regula lui `punct-nou` (`run_end`, T47-3) spune
dimpotrivă: capătul fazei pe bucăți nu e capătul rulării. La capătul fazei nu se scrie model (`gpu_i14.rs` r. 22364), deci rândul
`ultimul` se oprește cu „lângă punct nu e modelul pasului N (`antrenare model-513` îl scrie)” în loc de „nu e terminată”. Cine
urmează sfatul și pune `antrenare model-513` în listă scoate modelul fazei întâi, iar de acum punctul fazei (cu m și v) poate fi scris
peste de alt rând (`ckpt_513_guard`, r. 24564: „punctul vechi e scos ca model”), adică exact ce P6-519 pasul 3 voia să oprească; iar
`ultimul` copiază apoi modelul fazei întâi pe stick cu „al ultimei rulari terminate” și „GATA: 1 modele bune”.
Când ajunge `punct.ck` la capătul fazei la scoaterea modelului: când al doilea rând al nopții (faza a doua) e refuzat la pornire sau
lista e tăiată înainte de primul lui punct (probabil rar; noaptea 2 are două rânduri la fel, tocmai pentru trecerea între faze).

**Ce schimbă reparația (`RO87-1.diff`, pe `0f38acb4`, `git apply --check` și `cargo check` trec):** `last_model` întreabă `run_end(&h) == Some(true)`,
ca `punct-nou`. Capătul fazei = „nu e terminata (…; oprit: faza pe bucati incheiata)”.
**Ce NU schimbă:** celelalte cazuri (ultimul pas, buget, `ore-max`, hub) iau modelul ca azi; nimic pe disc, pe stick sau pe placă; `antrenare model-513` neatins.

**Proba pe procesor:** `./ruleaza.sh` (taie `last_model` și `run_end` din fișierul OS-ului, azi și reparat; capul punctului imitat,
`exported_model` găsește mereu modelul, ca să se vadă doar hotărârea). Ieșirea: `rezultat_t87.txt` — azi 1 greșit din 6 (cazul 5), reparat 0.
**QEMU (sesiunea OS):** în `antrenare-model-pe-stick-ultimul`, încă un punct cu `oprit faza pe bucati incheiata` și un model al pasului
lui lângă: `ultimul` trebuie să spună `REFUZAT: … nu e terminata` și să nu scrie nimic pe stick.
