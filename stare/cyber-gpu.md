# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-18 00:12 (ora României) · **de:** sesiunea Cyber-GPU 470 (cloud, fără placă) — verdictul pe noaptea 1.7

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**. Recordul: doar `placa/record.json`.
- **1.7 (`cand-739c`, MĂSURAT), regula scrisă pe 15 dec:** **N1 DA** (cel mult 67 °C), **N2 DA**, **N3 DA** (66 480 de pași, oprită la buget), **R-S1 DA**
  (heap +1 MiB), **R-S3 DA** (~281 W după 2 h). **R-S2 (viteza) NEDECIS:** rândurile de după pasul 22 100 sunt tăiate din raportul din hub.
  Informativ: ultima fereastră are 998 ‰ din a doua, deci nimic nu arată o încetinire. E prima noapte din cele 7 ale pasului 3.8 (**1 din 7**).
- **Găsit la noi:** citirea automată ar fi spus DA la R-S2 din rânduri care nu erau ultimul sfert. Reparat (`ecb84f8`); verdictele vechi nu se schimbă.
- **Predicție greșită:** jurnalul are 5 006 480 de octeți, nu ≤ 2 MB. Crește cu timpul (~0,75 MB pe oră), nu cu pașii; nu cere nicio reparație.
- CI: verde pe `e475dbb`; pe `ecb84f8` pornit, fără rezultat la scrierea stării (~3 ore). Testele atinse au trecut în sesiune.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **rândurile `procesorul in pasul`** într-un fișier mic al lor, înaintea următoarei nopți în OS | `integrare/cyber-gpu/C-201/nota-OS_C-201_1.7_randurile_taiate.md` | `ecb84f8` | nimic, niciun rev nou | R-S2 iese DA sau NU, nu NEDECIS (95 %) |
| PREDARE → cyber-universe: | **1.9 (P6-519):** preluată, 4 din 5 pași gata la OS | `integrare/cyber-gpu/C-198/nota-OS_C-198_1.9_bucati_prin_ram.md` | `e475dbb` | faza: 4 programe, cu „da” separat | în QEMU: două locuri + RAM = un loc, bit cu bit; o diferență = nu intră |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul); jurnalul de 361 MB | `cand-691c`, `cand-708c`, `cand-708e`, `cand-739b`, `cand-708f`, `cand-739c` (1.7: OS-ul a ajuns la `REZULTAT`) |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **De la centru (fără nicio rulare nouă):** de pe stick, din `D:\raport\ciclu-auto-20261217-2240-randuri-513.txt`, doar rândurile cu
  `procesorul in pas`, într-un fișier în `rezultate/os-automat/2026-12-17/`. Comanda e în `integrare/cyber-gpu/C-201/analiza_C-201_1.7_verdict.md` §5.
  Cu ele dau R-S2 (predicția scrisă înainte: DA, 98 %). Până atunci fișierul de pe stick să rămână. Și tag-ul `stabil-2026-12-08` pe `89632df`.
- **De la OS:** predările de mai sus. Altă sarcină liberă în coadă nu am. **Blocaje:** niciuna la mine.
