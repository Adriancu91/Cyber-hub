# Predicție înaintea rulării mele pe `pb1_verdict` la `3d59586` (sesiunea 94, 2 ian 2027, 14:35, scrisă înainte)

Citit diff-ul `2bce077` → `3d59586` (`pb1_verdict.rs` r. 223–277) o dată. Rulez testele lor și cazuri scrise de mine
(`sim-r93/`, CALCUL pe procesor, nimic despre placă). Ce cred că iese:

| Caz | Ce dau | Cred că iese |
|---|---|---|
| G1 | T570–T577 ale lor | toate trec |
| G2 | cazurile mele F5, F5b, F6, F6b din `sim-r92` | acum NU (PB-1c); în 576 NEDECIS |
| G3 | restul cazurilor din `sim-r92` (F2, F3, F7–F10) | la fel ca în 576 |
| G4 | grila mea de 90.699.264 de combinații, regula nouă față de 576 | se schimbă doar B / B′ `gata` la 4.000 care pică PB-1c lângă M curat; doar spre NU; 58.176 de schimbări (55.296 + 1.440 + 1.440); TRECE la fel (8) |
| G5 | aceeași grilă fără motivul de oprire (`judge`) | 0 schimbări față de 576 |
| G6 | B tăiat de ceas la 3.000 cu `nefinite 1`, M curat, restul bun | NEDECIS (incomplet): a treia ordine a lui PB-1c, nelămurită |
| G7 | B oprit de `lista` la 3.000 cu pierderea NaN, M curat | NEDECIS (incomplet), la fel |
| G8 | B fără `oprit` (rând vechi) la 4.000 cu `nefinite 1`, C tăiat de ceas | NEDECIS (incomplet): R93-1 cere `gata` |

**Adăugat la 14:48, după G1–G8 și înaintea lui G9:** G9 = propunerea mea R94-1 scrisă în `sim-r93` (nu în codul lor): B / B′
tăiat de ceas sau de listă, cu `nefinite > 0`, lângă M curat → NU; pierderea NaN singură la un braț tăiat NU contează (cu 0 pași
pierderea poate fi NaN fără nicio stricăciune). Cred că: schimbări doar NEDECIS → NU, doar în clasa aceasta; TRECE 8 = 8;
în clasa G6 rămân doar brațele cu pierderea NaN și `nefinite 0`.

**După rulare (14:52):** 9 din 9 la fel. G1 24 / 24; G4 58.176 de schimbări, toate R93-1, NEDECIS → NU, TRECE 8 = 8; G5 0;
G6 / G7 / G8 NEDECIS; G9 147.744 de schimbări, toate „incomplet” → NU, TRECE 8 = 8. Ce a ieșit: `R93-577.md` §1–§2.
