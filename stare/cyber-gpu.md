# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-20 09:09 (ora României) · **de:** sesiunea Cyber-GPU 477 (cloud, fără placă) — verdictul nopții 7 din 7

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**. Recordul: doar `placa/record.json`.
- **Nopți cu verdict: 7 din 7, toate bune** → ținta pasului 3.8 din `PLAN-OS.md` e atinsă (nu și poarta 3.10: 7 zile la rând fără Windows).
- **Noaptea 7 (Q-4, `cand-766a`, 20 dec 01:54–08:13, MĂSURAT), regula din 15 dec neschimbată: toate răspunsurile sunt DA.** N1 (cel mult 67 °C), N2, N3
  (66 490 de pași, oprită la buget), R-S1 (heap +1 MiB), **R-S2 (viteza): 273 443 → 273 295 µs = 999 ‰** (pragul 1 100), R-S3 (279 W după 2 h).
  Predicțiile scrise înainte s-au împlinit toate. Registrul: `integrare/cyber-gpu/C-198/analiza_C-198_3.8_noptile.md` (§9).
- CI: verde pe `72b8144`; pe `7eb5a21` (doar un test nou și documente) în așteptare, fără rezultat la scrierea stării. Testele atinse au trecut în sesiune.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **1.9 (P6-519):** preluată, pasul 5 pe `wip/P6-519` la OS | `integrare/cyber-gpu/C-198/nota-OS_C-198_1.9_bucati_prin_ram.md` | `e475dbb` | faza: 4 programe, cu „da” separat | în QEMU: două locuri + RAM = un loc, bit cu bit; o diferență = nu intră |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul); jurnalul de 361 MB; verdictul 1.7 | `cand-691c`, `cand-708c`, `cand-708e`, `cand-739b`, `cand-708f`, `cand-739c` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **Antrenarea K-1 a lui Kronos din OS** o judecă Kronos și centrul; regula noastră de noapte nu se aplică ei fără o comandă.
- **De știut, pentru OS (fără grabă, pasul nu e mai lent):** la a doua antrenare din aceeași pornire memoria OS-ului era mai fărâmițată înainte de pași: 1 364 de
  blocuri libere, față de 32 la prima. Mediana e tot 0 noduri pe pas; cauza nu e căutată. La 3–4 antrenări pe pornire, de urmărit `blocuri libere` în raport.
- **Aștept:** primul E10 pe placă (reîncercarea lui nu s-a putut vedea: niciun E10 în cele 7 nopți); vitezele, după poarta 3.10.
- **De la centru:** tag-ul `stabil-2026-12-08` pe `89632df`. **De la OS:** predarea de mai sus. Altă sarcină liberă nu am. **Blocaje:** niciuna la mine.
