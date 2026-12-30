# T69 — RO69-1 și RO69-2 (trecerea 69, față de `main` `47bc1dd6`)

**Ce schimbă (`RO69-1-2.diff`, doar `user/src/bin/kronos.rs`):**
- RO69-1: în `cut_at_sentence`, un număr urmat de `.` la începutul unui rând (sau după `:` ori după sfârșitul unei propoziții) e numărul unui punct dintr-o listă („1.”), nu sfârșit de propoziție. „în 2026. Apoi” rămâne sfârșit.
- RO69-2: în `answer_one`, un răspuns care se încheie singur (`answer_ended`) chiar pe ultimul simbol al bugetului nu mai e tăiat înapoi.

**Ce NU schimbă:** celelalte 12 cazuri ale lui `--test-taiere` dau la fel; Esc, oprirea la rândul gol și la `ANSWER_LINES`, istoricul, nucleul, drumul antrenării: neatinse.

**Proba pe procesor:** `sh proba.sh <dosarul OS>` (ia funcția din `kronos.rs`, n-o copiază în hub). Pe `main` `47bc1dd6`: 3 din 16 greșite (`IESIRE-main.txt`); cu diff-ul aplicat: 0 din 16 (`IESIRE-reparat.txt`).

**De făcut de sesiunea OS în QEMU:** cele 4 cazuri noi din `cazuri.rs` (13–16) adăugate în `cut_self_test` și scenariul `kronos-fereastra` rulat (tabelul ajunge la 16 cazuri). RO69-2 nu se poate proba fără model; e urmărit pe cod.
