# Predicția pentru `memoria` (scrisă 24 dec 2026, 15:33, înainte de tabelele de probă și de QEMU)

Ținta (nota centrului, 13:32, (4)): `numarari` ca bibliotecă a OS-ului + `--memoria <tabel>` la `run kronos`, **oprit implicit**,
identic la bit fără steag; PREGĂTIT, NELEGAT (legarea o hotărăște Adrian).
- **Fișiere atinse:** `user/numarari/` (crate-ul lui e25-memoria, neschimbat, commit `a3d09e1ed`), `user/src/kronos_memoria.rs` (nou),
  `user/src/bin/kronos.rs` (steagurile, deschiderea tabelului, alegerea), `user/Cargo.toml`; proba (scenariul `kronos-memoria`,
  tabelele mici, `after-…` nu e nevoie). Nucleul: doar rânduri de probă.
- **Cred că iese:** fără steag, scenariile `kronos-kgr` / `kronos-note-ec1` neschimbate (95 %); cu `--memoria-lambda 0` aceleași
  simboluri ca fără steag (90 %: softmax-ul e monoton; risc: `mate::exp` la doi logiți foarte apropiați); cu `--memoria-lambda 1`
  simbolurile = argmax-ul tabelului singur, calculat pe Linux cu același crate (90 %); cu 0,4 ceva între ele, același la două rulări.
- **Refuzuri așteptate:** tabel stricat (suma), alt vocabular, `--memoria` cu `--note-ec1`, `--memoria-lambda` fără `--memoria`,
  λ în afara [0, 1]. Ce cred că pică întâi: vocabularul modelului mic (16.384) față de un tabel construit greșit (10 %).
