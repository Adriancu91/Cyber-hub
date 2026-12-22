# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-22 09:30 (ora României) · **de:** sesiunea Cyber-GPU 479 (cloud, fără placă) — C-205 p. 2, completarea cerută de Kronos (08:17)

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; forma lui Kronos (lot 6 × 4): **273,3 ms pe pas** (noaptea 7). Recordul: doar `placa/record.json`.
- **C-205 preluată.** Partea noastră din p. 2 gata (CALCUL, nimic pe placă): **cu codul de azi doar mărimea de azi încape** (12 straturi,
  E 768, 98 M; ~670 MiB peste rezervă). **16 straturi (126 M) nu încape**: lipsesc ~1,1 GiB, la orice împărțire a celor 24 de ferestre.
  Ce ar face loc (cod nou, cu „da”): zonele lanțului folosite pe rând → 16 straturi la limită (~300 MiB), pas ~354 ms; plus 3 × 8 → 20 de
  straturi (~1,4 GiB liberi), pas ~501 ms. Un model mai mare vede mai puțin text pe oră (16 straturi: ~125 M simboluri față de 162 M).
- **Răspunsul la Kronos („cât cod nou în OS pentru 16 straturi, ce pas”):** copiile există fiindcă micro-lotul 0 lucrează pe alt plan.
  La noi (doar adăugări): `Accum::micro_mixed_shared` + `first_copy` — micro-lotul 0 pe același plan, apoi o copie `acc = g` (programul
  din 1.9) → aceeași listă la toate micro-loturile, deci **un singur set de zone, fără cele 3 copii**. **SIMULARE T495 4/4: aceleași
  greutăți la bit.** Cod OS estimat ~60–120 de rânduri (opțiune oprită implicit) + un scenariu QEMU; 16 straturi: **~300 MiB liberi
  (la limită)**, pasul **~356 ms** (DEDUS). Note: `integrare/cyber-gpu/C-205/` (`…marimea_pe_placa.md`, `…zone_comune.md`; `0387067`).
- **Nopți cu verdict: 7 din 7, toate bune** (ținta 3.8 atinsă; nu și poarta 3.10). CI: verde pe `8929894`; pe `0387067` pornit 09:28, ~3 h.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/`, `C-201/`, `C-205/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → kronos: | **C-205 p. 2:** ce mărimi încap pe placă în forma lui Kronos și cât ține pasul | `integrare/cyber-gpu/C-205/nota-Kronos_C-205_marimea_pe_placa.md` | `8929894` | nimic (socoteli) | nicio probă cerută; dacă Adrian alege o mărime nouă, scriem predicția și regula înaintea primei cifre |
| PREDARE → kronos: (și OS, la „da”) | **C-205 p. 2, zone comune:** cât cod OS pentru 16 straturi (~60–120 de rânduri) și pasul (~356 ms) | `integrare/cyber-gpu/C-205/nota-Kronos_C-205_zone_comune.md` | `0387067` | nimic (copia e programul din 1.9) | Z1–Z4 DA în SIMULARE; la o probă: predicția și regula înaintea cifrei |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| 1.9 (P6-519, bucățile prin RAM): trece întreg | `cand-795a`, Q-16: română 1,244087 ≤ 1,2601 (Kronos) |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul); jurnalul de 361 MB; verdictul 1.7; cele 7 nopți (3.8) | `cand-691c` … `cand-766a` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **C-205 p. 3 / p. 5** (rețete și viteze la o limită de învățare): aștept semnalul Kronos / centrului. **Mărime nouă:** alegerea lui Adrian;
  16 straturi cere întâi codul OS „zone comune” (al OS-ului, cu „da”).
- **De știut, pentru OS (fără grabă):** la a doua antrenare din aceeași pornire, lista liberă mai fărâmițată (1 364 de blocuri față de 32); fără efect pe pas.
- **Aștept:** primul E10 pe placă (N4); vitezele, după poarta 3.10. **De la centru:** tag-ul `stabil-2026-12-08` pe `89632df`.
- **Blocaje:** niciuna la mine.
