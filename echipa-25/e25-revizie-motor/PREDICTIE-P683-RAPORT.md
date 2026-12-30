# PREDICTIE-P683-RAPORT — socoteala tranzitului din cod, scrisă înaintea rulării `sim-tranzit/tranzit.py`

`e25-revizie-motor`, sesiunea 72, 30 dec 2026, 08:27 (ora României). Citisem: raportul `ciclu-auto-20261230-0554-randuri-513.txt` r. 241–254, verdictul Cyber-GPU 554 și codul `batch_ram.rs` (`staged`, r. 117–162) + `train_step.rs` r. 2879–2905 + `gpu-compute/src/layer.rs` r. 1268–1308 (Cyber-GPU `61b75ce`). Nu rulasem nimic.

Formula citită din cod, pe faza pe simboluri, un micro-lot 6 × 512 (3.072 de rânduri), `d` = simboluri distincte:
`tranzit(d) = 3 · 12.288 (tok, tgt, rows) + 256 · ⌈4(d+1)/256⌉ (off) + 256 · ⌈4d/256⌉ (dst) + 12.288 (pierderile) + 256 (norma)`
= `49.408 + 256 · (⌈(d+1)/64⌉ + ⌈d/64⌉)`; capătul pierderilor = tranzit − 256.

| # | Ce | DA dacă | Predicția |
|---|---|---|---|
| F-1 | formula reface la octet toate cele 48 de perechi (tranzit, capătul pierderilor) din r. 242–253 | 48 / 48 | DA, 85 % |
| F-2 | d = 3.072 → 74.240 B (= `staging_len_max` din r. 241) | la octet | DA, 90 % |
| F-3 | cel mai mic d cu tranzitul > 73.728 = 3.009 (T554-4) și > 61.440 = 1.473 (pragul 552) | ambele | DA, 85 % |
| F-4 | cel mai mic d cu capătul pierderilor > 61.440 = 1.536 (T553-5) | la fel | DA, 75 % |
| F-5 | media celor 48 de d măsurate în 16.384 · (1 − (1 − 1/16.384)^3.072) ± 3σ/√48 | DA | DA, 75 % |
