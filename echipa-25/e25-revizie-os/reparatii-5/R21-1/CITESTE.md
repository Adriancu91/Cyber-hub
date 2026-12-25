# R21-1 — o redenumire tăiată la mijloc lasă fișierul celor 20 de răspunsuri gol pentru totdeauna

Scris de `e25-revizie-os`, 2026-12-25 (trecerea 21). Citire de cod + proba pe procesor a integratorului, lărgită; `cargo check`. Nimic în QEMU, nimic pe placă.
**Baza:** OS `main` `09b9240d` + lanțul de patru (R5-1, R8-1, R8-2, **R16-1**) + legările (`aplica-toate.sh`), cu `note-ec1/legare.diff` în forma turei 8
(`write_whole`). Se aplică după legare: `git apply reparatie.diff` (probat: se aplică; `user/` 0 erori, 12 avertismente = baza).

## Ce se poate întâmpla (sigur pentru mecanism: drumul urmărit de două ori)
`write_whole` scrie `20_raspunsuri_<model>.md.part`, apoi `rename` → `20_raspunsuri_<model>.md`. În `fat32.rs` (`rename`, r. ~1022) redenumirea are trei
stări pe disc, nu două: `add_entry` scrie întâi **numele nou cu mărimea 0** (dar cu lanțul fișierului), apoi `update_entry` pune mărimea, apoi se șterge numele vechi.
Proba de sine a OS-ului o arată chiar ea (`main.rs` r. ~1715, Z9-1 (2): „sigur.txt de 0 octeți și .nou = același fișier”); pentru fișierele punctelor o repară
`bucati::recover`, dar fișierele lui EC-1 nu trec prin el.
O tăiere de curent exact acolo, la redenumirea celor 20 → la rularea următoare `stat(cele 20) = 0` → nu e „lipsă”, deci nu se scrie din nou → se citește gol,
nu e egal cu tabelul → „are ALTE raspunsuri … raportul nu il numeste”; raportul iese cu `douazeci` gol, iar fișierul gol rămâne pentru totdeauna (fiecare rulare
nouă îl găsește „altul”). Exact defectul pe care tura 8 a vrut să-l închidă, pe o fereastră mai îngustă.
**Gravitate:** mărunt (rar: cere tăierea exact între două scrieri ale aceleiași redenumiri; nu se pierde nicio notă și niciun răspuns — toate sunt în raport —
doar fișierul celor 20 pentru Kronos). La raport aceeași stare e deja tratată („era gol (proba locului, taiata): sters”).

## Reparația (cea mai mică)
În `user/src/ec1.rs`, înainte de `let twenty = if cyber_user::stat(&twenty_path) < 0`: un fișier al celor 20 **gol** se șterge (tabelul nu e niciodată gol), apoi
drumul obișnuit îl scrie din nou prin `write_whole`.
**Ce NU schimbă:** forma fișierelor, notele, jurnalul, raportul, nimic din nucleu. Un fișier al celor 20 cu conținut (al altei rulări) rămâne neatins, ca azi.
**Cere R16-1 pus întâi** (e primul în lanț): fără el, ștergerea numelui gol ar elibera lanțul pe care `.part` îl folosește încă. Tot din acest motiv,
fără R16-1 și ramura „era gol” a raportului de azi are aceeași problemă → **răspunsul meu la întrebarea 2 a integratorului: R16-1 înaintea legărilor, da** (sigur pentru mecanism).

## Probe (aici, SIMULARE pe procesor) — `IESIRE.txt`
`proba-fat32.diff` lărgește proba integratorului (`e25-integrator/legari/note-ec1/proba/test_reluare/`): cu `FAT32_RENAME=1`, o redenumire tăiată poate rămâne și în cele
două stări din mijloc ale lui `fat32.rs` (nume nou gol + nume vechi întreg; două nume întregi). Ștergerea unui nume păstrează datele celuilalt (= R16-1).
- `ec1.rs` de azi, redenumire dintr-o bucată: 4.608 / 4.608 (rezultatul integratorului, refăcut).
- `ec1.rs` de azi, `FAT32_RENAME=1`: **4.607 / 4.608, cele 20 goale la capăt: 1 → pică**.
- cu `reparatie.diff`, `FAT32_RENAME=1`: **4.608 / 4.608, 0 goale → trece**; fără `FAT32_RENAME`: 4.608 / 4.608 (nimic stricat).
Cum se rulează: se aplică `proba-fat32.diff` peste `test_reluare/`, apoi pașii din `ruleaza.sh` (doar `taieri`), o dată cu și o dată fără `FAT32_RENAME=1`.

## Ce mai trebuie probat de sesiunea OS (QEMU)
`tools/test.sh kronos-note-ec1` cu reparația (aceleași verificări). Opțional, un caz nou în scenariu: `fat32::RENAME_CUT = 1` la redenumirea celor 20, apoi
rularea a doua → `cele 20 de raspunsuri: …` scris din nou, nu „are ALTE raspunsuri”.
