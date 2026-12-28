# Gutenberg T11, felia pentru copii — aducerea și rularea pe TUF (28 dec 2026, 09:16–19:59; RETETA-T11-COPII §2–§4)
- Aducerea: lista 3.133 (f6b5f508…), **3.116 fișiere aduse, 17 fără text** (`fara_text.txt`), 932 MB; `sume.txt` aici.
- §4.2 oglinda: cele 30 de fișiere ale probei au exact sumele din `t11copii/proba-30-sha256.txt` (30 / 30).
- §4.3 G18: la cele 30, coloana a treia = `proba-30-alese.tsv` (23263 → 10, 37357 → 2, restul 0).
- §4.4 proba28: `texte.jsonl` 521bb089…a1669, `numaratori.json` 2e430837…7ad11 = rețeta (27 de cărți, 1.246.356 de cuvinte).
- §4.5 rularea întreagă (gutenberg_text la 51cfcf9fa, 10 teste verzi; 221 s, 2,1 GB memorie):
  `raft/texte.jsonl` 18dafc45e6ea4d9b2a5b186604d8540ef95a7103b53032cdcc6439be211eabcf,
  `raft/numaratori.json` 61bac14e4ff5a237f6b4603aa9e0f5f0e0a5e18ab6e6c6b7f4672433a0fe84fa.
  **Pe raft: 2.340 de cărți, 117.370.921 de cuvinte.** Afară la program: 70 prea scurte, 69 dubluri G9b, 35 dubluri, 1 fără semne.

| predicția rețetei (SOCOTIT) | MĂSURAT | în plajă? |
|---|---|---|
| G18 deoparte 3–12 % (~90–380 de cărți) | **601 / 3.116 = 19,3 %** (3.196 de semne; 231 de cărți cu un singur semn, 78 cu 10 sau mai multe) | **NU** |
| pe raft 2.700–3.000 de cărți | **2.340** | **NU** (din cauza G18) |
| 100–160 mil. de cuvinte | 117,4 mil. | da |
