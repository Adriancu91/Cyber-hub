# T71 / RO71-1 — „Antrenare Kronos” pornește un shell nou la fiecare `r`

**Față de:** OS `main` `7cfb89da` (P6-695). `git apply --check` trece. SHA-256 al diff-ului: `94bfeb4f…db8e` (`sha256sum RO71-1.diff`).
**Fișierul atins:** doar `user/src/bin/kronos-antrenare.rs` (+41 / −19). Construit pe procesor: `cargo build --release --bin kronos-antrenare` (în `user/`) trece.

## Ce schimbă
- Fereastra ține **un singur shell** (`Shell { id, pending }`), deschis la prima citire și folosit din nou la fiecare `r`. Azi fiecare `r` face `term::open` → un fir de shell nou, care stă și așteaptă taste până se închide fereastra (`term.rs` `close_owned`).
- Dacă așteptarea de 180 s s-a tăiat, `pending` rămâne: `r` așteaptă **același** răspuns, nu mai scrie comanda a doua oară. Azi, după o tăiere, `r` pornește o a doua citire SHA-256 a punctului (1,1 GB) lângă prima, care încă merge.
- Dacă shell-ul s-a terminat (`read` < 0), citirea următoare deschide altul.

## Ce NU schimbă
Comanda (`antrenare punct-513`, doar citire), textul ferestrei, rezumatul, tastele, nucleul. Rândurile din scenariul `kronos-fereastra` rămân aceleași.

## Proba pe procesor
`t71.py` (model al lui `run()` față de terminalele din `term.rs`): azi 5 citiri = 5 shell-uri; cu o citire de 250 s, 2 citiri deodată. Cu reparația: 1 shell, cel mult 1 citire. Ieșirea: `rezultat_t71.txt` („TOATE TREC”).

## Proba în QEMU (a sesiunii OS)
În `test_kronos_window`, după `r`: încă o dată `r`, apoi numărul de terminale deschise de `kronos-antrenare` (de ex. un rând `kronos-antrenare: shell <id>` tipărit la fiecare citire: același id de două ori). `kronos-fereastra` întreg trebuie să treacă.
