# Predicție înaintea rulării mele pe `pb1_verdict` la `2bce077` (sesiunea 93, 2 ian 2027, 11:28, scrisă înainte)

Citit diff-ul `6eb8e34` → `2bce077` (`pb1_verdict.rs` r. 217–253) o dată. Rulez testele lor și cazuri scrise de mine
(`sim-r92/`, CALCUL pe procesor, nimic despre placă). Ce cred că iese:

| Caz | Ce dau | Cred că iese |
|---|---|---|
| F1 | T570–T576 ale lor | toate trec |
| F2 | cazurile mele E1 / E2 din `sim-r91` | acum NU (PB-1c), înainte NEDECIS |
| F3 | restul cazurilor mele din `sim-r91` (E3, E8, E9 …) | la fel ca în sesiunea 92 |
| F4 | toate combinațiile (motiv × pași × nefinite × pierdere × v), regula nouă față de cea din 574 | se schimbă doar B / B′ stricat + M curat; doar spre NU; niciun TRECE atins |
| F5 | B `gata` la 4.000 cu `nefinite 1`, C tăiat de ceas (cazul semnalat de ei) | NEDECIS (incomplet) |
| F6 | B `gata` la 4.000 cu `nefinite 1`, B′ tăiat de ceas | NEDECIS (incomplet) |
| F7 | B oprit de pază, M curat dar cu `refaceri 5` (M a prins și el ceva) | NU (regula nu citește refacerile lui M) |
| F8 | toate rândurile fără `oprit` (citirea veche) + B scurt | NEDECIS, ca înainte (R92-1 nu pornește fără motiv) |

**După rulare (11:30):** 8 din 8 la fel. F4: 90.699.264 de combinații, schimbări doar B / B′ stricat + M curat, spre NU;
TRECE 8 = 8. F5 / F6 ies NEDECIS, cum am crezut, și duc la R93-1. Ce a ieșit: `R92-576.md` §1–§2.
