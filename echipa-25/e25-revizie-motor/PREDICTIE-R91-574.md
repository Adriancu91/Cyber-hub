# Predicție înaintea rulării mele pe `pb1_verdict` la `6eb8e34` (sesiunea 92, 2 ian 2027, 08:28, scrisă înainte)

Citit codul o dată (`crates/nvidia-ga104/src/pb1_verdict.rs` r. 217–267, 281–366). Rulez cazuri de margine scrise de mine
(`sim-r91/`, CALCUL pe procesor, nimic despre placă). Ce cred că iese:

| Caz | Ce dau | Cred că iese |
|---|---|---|
| E1 | B oprit de `paza` la 2.100, B′ tăiat de `ceas` la 3.000 | NEDECIS (incomplet) — un B stricat ascuns |
| E2 | B oprit de `nefinit`, C oprit de `nefinit` (martorul stricat diverge) | NEDECIS (incomplet) |
| E3 | B oprit de `paza`, M are `refaceri 3`, B `refaceri 40` | NU (PB-1c) |
| E4 | rândul cu `B′` (semnul prim U+2032, cum scrie hub-ul) | eroare „brat necunoscut” |
| E5 | `pierdere500 2,0010` (virgulă) | eroare |
| E6 | `pasi 4.000` (punct de mii, cum scrie hub-ul) | eroare |
| E7 | `pierdere500 -nan` / `nan` / `inf` / `-inf` | `nan`, `inf`, `-inf` citite; `-nan` eroare |
| E8 | B `gata` 4.000 cu 40 de refaceri, M 0, pierderile aproape egale | NEDECIS (paza a refăcut diferit), nu NU |
| E9 | B oprit de `paza` la pasul 0 | NU (PB-1c) |
| E10 | T571–T574 ale lor | toate trec |

**După rulare (08:30):** 9 din 10 la fel; E7 greșit la mine (`-nan` e citit ca NaN, nu dă eroare). Ce a ieșit: `R91-574.md` §1–§2.
