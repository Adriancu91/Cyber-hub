# os-547 — pasul întreg pe 8 biți (`--pas-q8`, P6-301, PREDAREA Cyber-GPU C-169 S4d + S2b)

Predat de Kronos prin K2 la ~22:10 (centrul înlocuise `urmatorul-test.txt` la 22:05), gata 22:58. Jurnale `rezultate/os-automat/2026-12-01/ciclu-auto-20261201-2228 / -2243 / -2258.txt`.

| Rând | Ce | Rezultat |
|---|---|---|
| 1 | `--pas-q8` lot 2 (verdictul față de oracolul Q3) | **pasul #513 NU a rulat**: „antrenare-513: bufferul de comenzi nu are loc pentru o parte a pasului” (planul pe 8 biți adaugă 408 lansări pe pas) |
| 2 | martor `--pas-v10` lot 6 | 108,12 ms = 28 412 simb/s (normal) |
| 3 | `--pas-q8` lot 6 | aceeași oprire: bufferul de comenzi prea mic |

- Planul pe 8 biți s-a construit (144 produse pe int8, 24 ln_fwd_q8, copiile int8 ale greutăților 162 MiB în VRAM, VRAM liber 2,8–4,9 GB), dar **nu încape în bufferul de comenzi al unui pas**. Fără verdict Q3, fără timp. Nu e o problemă de calcul, e de mărimea cozii de comenzi.
- Restul rândurilor: lanțul a trecut, textul generat corect, fără oprire termică (31–46 °C), fără E10.
- **Cerere OS / Cyber-GPU:** buffer de comenzi mai mare pentru `--pas-q8` (sau pasul împărțit în două trimiteri), apoi aceleași 3 rânduri.
