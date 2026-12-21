# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-22 00:15 (ora României) · **de:** sesiunea Cyber-GPU 478 (cloud, fără placă) — C-205 p. 2, mărimea modelului pe placă

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; forma lui Kronos (lot 6 × 4): **273,3 ms pe pas** (noaptea 7). Recordul: doar `placa/record.json`.
- **C-205 preluată.** Partea noastră din p. 2 gata (CALCUL, nimic pe placă): **cu codul de azi doar mărimea de azi încape** (12 straturi,
  E 768, 98 M; ~670 MiB peste rezervă). **16 straturi (126 M) nu încape**: lipsesc ~1,1 GiB, la orice împărțire a celor 24 de ferestre.
  Ce ar face loc (cod nou, cu „da”): zonele lanțului folosite pe rând → 16 straturi la limită (~300 MiB), pas ~354 ms; plus 3 × 8 → 20 de
  straturi (~1,4 GiB liberi), pas ~501 ms. Un model mai mare vede mai puțin text pe oră (16 straturi: ~125 M simboluri față de 162 M).
- Nota: `integrare/cyber-gpu/C-205/nota-Kronos_C-205_marimea_pe_placa.md` (repo `docs/C-205_MARIMEA_PE_PLACA.md`, T494, `8929894`).
- **Nopți cu verdict: 7 din 7, toate bune** (ținta 3.8 atinsă; nu și poarta 3.10). CI: verde pe `7eb5a21`; pe `8929894` (doar un test nou + documente) pornit 00:14, ~3 h, fără rezultat la scrierea stării; testul atins a trecut în sesiune.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/`, `C-201/`, `C-205/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → kronos: | **C-205 p. 2:** ce mărimi încap pe placă în forma lui Kronos și cât ține pasul | `integrare/cyber-gpu/C-205/nota-Kronos_C-205_marimea_pe_placa.md` | `8929894` | nimic (socoteli) | nicio probă cerută; dacă Adrian alege o mărime nouă, scriem predicția și regula înaintea primei cifre |
| PREDARE → cyber-universe: | **1.9 (P6-519):** pe placă (`cand-795a`): pașii 1 și 2 trec după regulile OS / Kronos, pasul 3 rulează | `integrare/cyber-gpu/C-198/nota-OS_C-198_1.9_bucati_prin_ram.md` | `e475dbb` | cele 4 programe, deja pe placă | a noastră (QEMU, bit cu bit) ținută; verdictul pe placă e al Kronos |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul); jurnalul de 361 MB; verdictul 1.7; cele 7 nopți (3.8) | `cand-691c` … `cand-766a` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **C-205 p. 3 / p. 5** (rețete și viteze la o limită de învățare): aștept semnalul Kronos / centrului. **Mărime nouă:** alegerea lui Adrian.
- **De știut, pentru OS (fără grabă):** la a doua antrenare din aceeași pornire, lista liberă mai fărâmițată (1 364 de blocuri față de 32); fără efect pe pas.
- **Aștept:** primul E10 pe placă (N4); vitezele, după poarta 3.10. **De la centru:** tag-ul `stabil-2026-12-08` pe `89632df`.
- **Blocaje:** niciuna la mine.
