# T93 — tăieri în mijlocul lui `heal` (P6-765), proba pe procesor

**Ce e:** `copy`, `heal`, `record` din `kernel/src/shell/antrenare_pe_stick.rs` la `62f547b7`, rescrise peste stick-ul din
memorie al lui T92. Întrebarea: dacă o a doua tăiere de curent cade chiar în reparația RO92-1, se strică ceva?
**Cum se rulează:** `sh ruleaza.sh` (Rust stabil, fără dependențe). Ieșirea: `rezultat_t93.txt`. Predicția: `../../PREDICTIE-90.md`.
**Rezultat:** 0 / 6 greșite la capăt. H1 (tăiere între ștergerea numelui și redenumire) costă o copiere nouă a modelului
(lent o dată, nimic pierdut); celelalte se vindecă la rularea următoare. H6: un `.part` al unui model care nu e pe disc
rămâne pe stick (comanda șterge doar `.part`-urile ei) — de știut la criteriul „niciun `.part` rămas”.
**Nu e nevoie de reparație.** **QEMU:** nimic nou de cerut; scenariul `antrenare-model-pe-stick-taiat` al sesiunii OS acoperă
treptele 1 și 2.
