# Predicție înaintea rulării mele pe `pb1_verdict` la `ef6a72f` (sesiunea 95, 2 ian 2027, scrisă înainte)

Citit diff-ul `3d59586` → `ef6a72f` (`pb1_verdict.rs` r. 229–298, `docs/C-221_PB1_R94_1.md`) o dată. Rulez testele lor
și cazuri scrise de mine (`sim-r94/`, CALCUL pe procesor, nimic despre placă). Ce cred că iese:

| Caz | Ce dau | Cred că iese |
|---|---|---|
| H1 | T570–T578 ale lor (8 fișiere) | toate trec |
| H2 | G6 (B tăiat de ceas la 3.000, `nefinite 1`, M curat) și același cu `lista` | NU (PB-1c); în 577 NEDECIS |
| H3 | G7 (B tăiat de listă la 3.000, doar pierderea NaN) | NEDECIS (incomplet), ca în 577 |
| H4 | grila mea de 90.699.264 de combinații, regula nouă față de 577 | 147.744 de schimbări, toate „incomplet” → NU, toate în clasa R94-1; TRECE 8 = 8 |
| H5 | aceeași grilă: regula nouă față de propunerea mea din `sim-r93` (funcția `propunere`) | 0 deosebiri |
| H6 | grila fără motivul de oprire (`judge`) | 0 schimbări |
| H7 | rândul `pb1 brat B pasi 0 oprit ceas pierdere500 NaN …` și același cu `lipsa` la `pierdere500` | `NaN` citit ca număr; `lipsa` = eroare (cum scrie Cyber-GPU) |
| H8 | la un braț tăiat (ceas / listă), schimb doar `pierdere500` (2,0 / NaN / 0 / inf) pe toată grila | verdictul nu se schimbă niciodată (regula nu citește pierderea la un braț tăiat) |

**După rulare:** 8 din 8 la fel. H1 28 / 28; H2 NU la ceas și la listă, la B și la B′, și la 0 pași; H3 NEDECIS; H4 147.744 de
schimbări, toate „incomplet” → NU în clasa R94-1, TRECE 8 = 8; H5 0 deosebiri; H6 0; H7 `NaN` citit, `lipsa` eroare;
H8 241.864.704 de încercări, 0 verdicte mutate. Ce a ieșit: `R94-578.md` §1–§2.
