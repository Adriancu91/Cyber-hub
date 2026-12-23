# Proveniența — e25-cercetas
Toate sursele de mai jos au fost deschise de sesiune (pagina arXiv sau PDF-ul); ideile sunt redate cu vorbele noastre, fără cod preluat.
Codul din `probe/` e scris de la zero de noi (doar socoteli în Python, fără biblioteci).

| Data | Tema | Sursa | Adresa | Ce am luat |
|---|---|---|---|---|
| 2026-12-23 | V | Osama, Merrill, Cecka, Garland, Owens — Stream-K (2023) | https://arxiv.org/abs/2301.03598 | ideea împărțirii egale a iterațiilor + varianta hibridă; cifrele raportate |
| 2026-12-23 | V | Xi, Chen, Zhao, Zheng, Chen, Zhu — Jetfire (2024, CC BY 4.0) | https://arxiv.org/abs/2403.12422 | ideea curgerii pe 8 biți cu scară pe pătrățel; cifrele raportate (unele din tabel doar din rezumat, marcate) |
| 2026-12-23 | V | Xi, Li, Chen, Zhu — Training Transformers with 4-bit Integers (2023) | https://arxiv.org/abs/2306.11987 | metoda pe scurt; cifrele raportate (unele din tabel doar din rezumat, marcate) |
| 2026-12-23 | M | Korthikanti, Casper, Lym, McAfee, Andersch, Shoeybi, Catanzaro — Reducing Activation Recomputation in Large Transformer Models (2022) | https://ar5iv.labs.arxiv.org/html/2205.05198 | formula activărilor pe strat, refacerea selectivă a atenției, cifrele din rezumat și §1 (cele din §5–6 doar din rezumatul paginii, marcate „nesigur”) |
| 2026-12-23 | M | Zhang, Chen, Li, Ding, Wu, Kingma, Ye, Luo, Sun — Adam-mini (2024) | https://arxiv.org/html/2406.16793 | împărțirea pe blocuri, un v pe bloc, Tabelul 1 (memoria), viteza, rezultatele de antrenare de la zero |
| 2026-12-23 | M | Pan, Chen, He, Liu, Cai, Zhuang — Mesa (2021) | https://arxiv.org/abs/2111.11124 | activările pe 8 biți doar pentru întoarcere, scara pe cap, rotunjirea la întâmplare; Tabelul 1 (memorie, precizie, ore) |
| 2026-12-23 | M | depozitul nostru `Adriancu91/cyber-gpu` (ramura `g0-g2-fundatie`), citit doar | `crates/nvidia-ga104/src/train_step.rs`, `docs/C-160_P9_RECALCULARE.md`, `docs/C-173_*` | mărimile buferelor din `Plan::build_cap`; ce există în SIMULARE (P comun, stratul refăcut, F7) |
