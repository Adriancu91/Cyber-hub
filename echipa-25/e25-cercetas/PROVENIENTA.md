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
| 2026-12-23 | C | Du, Luo, Qiu, Huang, Shen, Cheng, Guo, Fu — Stacking Your Transformers (NeurIPS 2024) | https://arxiv.org/abs/2405.15319v2, https://ar5iv.labs.arxiv.org/html/2405.15319 | regula „stivă” (G_stack), g și momentul măririi (§4.2), păstrarea răspunsurilor și zgomotul (§5.2), cifrele de viteză (§3.2, §4.1), limitele (§7) |
| 2026-12-23 | C | Yao, Zhang, Li, Wang — Masked Structural Growth (arXiv 2023, v2 2024) | https://arxiv.org/html/2305.02869v2, https://arxiv.org/pdf/2305.02869v2 | masca de la 0 la 1 (§3.1), φ (§3.2.1), AdamW la mărire (§3.2.2), Tabelele 3–5, proba „fără mască” (§4.4); mărimea GPT-2 doar din anexă necitită (marcat nesigur) |
| 2026-12-23 | C | Samragh, Mirzadeh, Alizadeh, Faghri, Cho, Nabi, Naik, Farajtabar — Scaling Smart / HyperCloning (2024) | https://arxiv.org/html/2409.12903v1 | clonarea pe lățime (Anexa A), familiile și mărimile (Tabelul 1), 2,2–4× (§3.1.1), uitarea de la început, simetria, sursa (§3.2–3.6) |
| 2026-12-23 | C | hub-ul nostru, citit | `integrare/cyber-gpu/C-210/C-210_G1_MARIREA.md`, `echipa-25/e25-sim-a/sim2/` (REZULTAT, PREDICTIE, `rezultate/viteza.json`), `idei/2026-11-10_kronos-mare-pe-ce-avem.md` | regula de mărire de azi, rezultatul SIM-2, vitezele pentru bugete, S89/S95 |
