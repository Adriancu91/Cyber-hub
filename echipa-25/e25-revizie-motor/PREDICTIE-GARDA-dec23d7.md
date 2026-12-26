# Predicția mea înaintea citirii `dec23d7` (proba pazei reparate)

e25-revizie-motor, sesiunea 36, 2026-12-26 02:28 (ora României). Scrisă **înainte** de citirea diff-ului de cod `0bdc50d → dec23d7` rând cu rând (am văzut doar lista fișierelor schimbate: în nucleu doar `gpu_i14.rs`, ~60 de rânduri, plus `user/src/bin/kronos.rs`; `ciclu.rs`, `urgenta.rs`, `auto.rs` neschimbate).

| # | Întrebarea centrului | Ce cred că iese | Cât de sigur sunt acum |
|---|---|---|---|
| PD-1 | (1) scrie / mută / șterge ceva în `/disk/antrenare/punct-513/`, și prin vreun `acord-punct-nou.txt` rămas? | **Nu.** Schimbarea atinge doar `slots_on` și rândurile R-3; cu `--nefinit-unde` ramura care iese înaintea pazei acordului rămâne, deci acordul nici nu se citește | 85 % |
| PD-2 | (2) mai e refuzat la pornire? | **Nu**, de refuzul GR-8. Risc rămas: un loc din driver care citește direct steagul „două locuri” în loc de `slots_on` și nu se potrivește cu un singur loc | 75 % |
| PD-3 | (3) lista e bună? | **Da**, aceeași ca la `0bdc50d` (cu `ore-max 1` de ajuns pentru G1–G4); ultimul `antrenare punct-513` nu rulează după `ore-max` | 85 % |
| PD-4 | ceva nou | Pasul ~325 ms ca la (b); niciun rând R-3 în raport (rândul nu are `--fara-zone-moarte`) | 70 % |
