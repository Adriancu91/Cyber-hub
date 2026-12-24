# SIM-T „tabelul tăiat” — rezultatul (24 dec 2026, ~12:20)

`e25-memoria`. **SIMULARE pe procesorul containerului** (2 nuclee), model mic 4 × 256, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Predicția și pragul: `PREDICTIE.md` (commit `01ebf018d`, înaintea oricărei măsurători). Cifrele brute: `../rezultate/simT/` — `eval.json` (variantele), `timp.json` (ns, două runde), `felii.json` (construirea pe felii), `identic2.json` (oracolul), `B0-v4096-s1-reantrenat.json`. Codul: `../numarari/src/v2.rs`, `../oracol/numarari_ref2.py`, `../cod/simT_eval.py`, `simT_felii.py`, `simT_timp.py`. Formatul: `../FORMAT.md` (secțiunile v2 și „feliile”).

## Verdictul (pragul din PREDICTIE, neschimbat)
- **(e) ales după regula scrisă dinainte** = `a34` + `b` (cele două din familii diferite, cu cei mai puțini octeți, care păstrau ≥ 90 %): **8,53 octeți pe simbol, 96,0 % din câștig.** Pragul cerea **sub 8** → **„NU ÎNCAPE la acest text”, la limită** (0,53 octeți peste).
- **În plus (nu verdict):** `a234 + b` (contextele văzute o dată scoase de la lungimea 2) = **7,29 octeți, 93,3 %**; la textul de 3 ori mai mare (T2, 7,85 M simboluri), `a34 + b` = **7,20 octeți, 97,3 %** din câștigul lui T2 întreg, iar `a234 + b` = 6,55 octeți, 96,2 %. Adică pragul se trece imediat ce textul crește sau tăierea coboară cu o lungime.

## Paza liniei de bază
- B0 reantrenat (containerul e nou): **toate cele 12 note, identice la bit** cu `rezultate/simM1/B0-v4096-s1.json` (ultima 2,036529560530091). Pierderea scade lin, ca la SIM-M1.
- v1 întreg dă −9,56 %, exact ca SIM-M1 sămânța 1 (1,8419 față de 2,0365). Cu λ = 0, nota e exact B0 la toate variantele.
- **v2 fără tăieri = v1 la bit** (0 biți diferiți pe toată proba). Toate variantele v2: **identice cu oracolul Python** — fișierul la octet, p la bit (3 α × 20.000 de poziții), distribuția întreagă (40 × 4.096) — pe 3 texte × 8 tăieri (`identic2.json`, `toate_identice: true`). `cargo test --release`: 9 din 9.

## Tabelul (T1 = numărat pe A, 2,59 M simboluri; α, λ aleși doar pe reglaj)
| Varianta | Tăierea | Octeți / simbol | Câștig | **Păstrat** | ns / căutare (2 runde) | Credeam (octeți / păstrat) |
|---|---|---|---|---|---|---|
| v1 întreg | — | 36,32 | −9,56 % | 100 % | 1.802 / 1.599 | 36 / 100 % |
| **v2 întreg** | arbore, fără tăieri | **30,48** | −9,56 % | 100 % (la bit) | 1.314 / 905 | 28 / 100 % |
| a4 | o dată, la 4 | 19,99 | −9,44 % | 98,8 % | 850 / 824 | 18 / 90 % |
| **a34** | o dată, la 3 și 4 | **12,22** | −9,18 % | **96,0 %** | 984 / 722 | 10,5 / 75 % |
| **b** | 8 biți, trepte | **23,66** | −9,56 % | **100,0 %** | 878 / 878 | 22 / 99 % |
| c4 | primele 4 | 27,57 | −7,15 % | 74,8 % | 858 / 737 | 25 / 95 % |
| c8 | primele 8 | 28,38 | −7,93 % | 83,0 % | 904 / 784 | 26,5 / 98 % |
| c16 | primele 16 | 29,03 | −8,48 % | 88,7 % | 923 / 789 | 27,5 / 99,5 % |
| d2 | din 1/2 din A | 33,77 | −6,74 % | 70,5 % | 994 / 986 | 30 / 80 % |
| d4 | din 1/4 | 37,40 | −4,48 % | 46,8 % | 749 / 587 | 32 / 62 % |
| d8 | din 1/8 | 41,13 | −2,86 % | 30,0 % | 383 / 477 | 34 / 45 % |
| **e = a34 + b** | | **8,53** | −9,18 % | **96,0 %** | 725 / 967 | 12 / 89 % (credeam a4 + b) |

În plus (nu verdict): a234 10,76 o. / 93,3 %; a4 + b 15,13 / 98,8 %; **a234 + b 7,29 / 93,3 %**; a34 + b + c8 7,48 / 77,8 %; a4 + b + c8 14,08 / 81,8 %; d2 + a34 + b 9,47 / 67,3 % (față de T1 întreg).
T2 (A + 16 MB necitit de model, 7,85 M simboluri; „păstrat” față de T2 întreg, care dă −14,25 %): v2 25,21 o.; a4 + b 12,02 / 99,1 %; a34 10,54 / 97,3 %; **a34 + b 7,20 / 97,3 %**; a234 + b 6,55 / 96,2 %.

- `b` (numărătorile pe 8 biți) nu pierde nimic măsurabil (−9,56 % la 4 cifre) și taie ~22 % din octeți. `a34` pierde 4 % din câștig și taie 60 %. Împreună: 72 % mai puțin decât v2 întreg, 77 % mai puțin decât v1.
- ns: zgomotul între runde e ±30 %; citiți „~1,6–1,8 µs pentru v1, ~0,6–1,0 µs pentru variantele tăiate”. Arborele (căutare printre copiii unui singur părinte) e de ~1,5–2,5 ori mai repede decât căutarea în toate cheile din v1 (mai mult la tabelele tăiate). Distribuția întreagă: 20–35 µs la toate.

## (f) Construirea pe felii, cu memorie mărginită (`felii.json`, MĂSURATE)
| Text | Tăierea | Dintr-o bucată: vârf RAM | Felii: vârf RAM la numărare (8 / 32 felii) | Unirea: vârf RAM | Fișierul | Felii pe disc | Același fișier |
|---|---|---|---|---|---|---|---|
| A (2,59 M) | — | 137,5 MB | 36,9 / 11,8 MB | 91,6 / 93,1 MB | 79,1 MB | 116 / 128 MB | da / da |
| A | a34 + b | 75,5 MB | 36,9 / 11,8 MB | **29,5 / 31,0 MB** | 22,1 MB | 116 / 128 MB | da / da |
| T2 (7,85 M) | — | 364,5 MB | 97,3 / 29,0 MB | 220,7 / 222,2 MB | 197,8 MB | 315 / 357 MB | da / da |
| T2 | a34 + b | 212,8 MB | 97,3 / 29,0 MB | **69,0 / 70,5 MB** | 56,5 MB | 315 / 357 MB | da / da |

- **Unirea ține ≈ tabelul final + ~7–23 MB**, oricât de mare e textul: scrie direct în fișierul de mărime exactă (două treceri peste felii: prima numără ce rămâne, a doua scrie), citește feliile câte 64 KB, iar contextele egale din felii diferite se adună printr-o grămadă (heap). Numărarea unei felii ține ~100–115 octeți pe simbol al feliei (citește din fișier doar bucata ei).
- Timpul: unirea 1,1–1,5 s la A, 3–5 s la T2 (două treceri); feliile 1–1,4 s la A, 3,3–4,9 s la T2.
- Prima variantă a unirii ținea ~2,7 × tabelul (tablouri crescute prin dublare, apoi copiate); am refăcut-o în două treceri înainte de cifrele de mai sus. Fișierele au ieșit aceleași la octet înainte și după (SHA-256 verificat pe 5 tabele), iar compararea cu oracolul s-a refăcut după schimbare.

## Ce ar fi la 1,35 miliarde de simboluri — PRESUPUS, nemăsurat
- Octeții pe simbol scad cu textul: a34 + b dă 9,47 (1,3 M) → 8,53 (2,6 M) → 7,20 (7,85 M), adică ~−10 % la fiecare dublare; v2 întreg la fel (41,1 → 37,4 → 33,8 → 30,5 → 25,2). **Dacă** panta s-ar păstra până la 1,35 miliarde (încă ~7,4 dublări), a34 + b ar fi ~3,3 octeți pe simbol (~4,5 GB), iar v2 întreg ~11,5 (~15 GB). Panta n-are de ce să țină la nesfârșit, iar textul lui Kronos e altul (și alt vocabular): de citit ca „probabil între 3 și 8 octeți pe simbol, adică 4–11 GB”, nu ca o cifră.
- Câștigul păstrat crește cu textul (a34 + b: 96,0 % la A, 97,3 % la T2): mai multe contexte se repetă, deci se taie mai puțin din ce contează.
- Construirea: cu felii de ~10 M simboluri, numărarea ar ține ~1,2 GB; unirea ≈ tabelul (4–11 GB) + puțin; pe disc, feliile ar lua ~30–45 de octeți pe simbol (40–45 măsurat la felii de 0,3–1 M simboluri; feliile mai mari se repetă mai mult), adică **~40–60 GB de disc** (nu de RAM); timpul unirii, de la ~0,5 µs pe simbol, ~10–20 de minute plus cât ține discul. Toate PRESUPUSE, prin înmulțire.

## Ce am crezut față de ce a ieșit
- v2 întreg: credeam 28, a ieșit 30,5 octeți (contextele de lungime 4 sunt aproape câte simboluri, iar fiecare costă 10 octeți).
- **a34 a ținut mult mai bine decât credeam** (96 %, nu 75 %): contextele văzute o dată aduc puțin, chiar la text mic.
- **c (primele k) a ținut mult mai prost** (75–89 %, nu 95–99,5 %). Motivul probabil: am pus totalul = suma urmărilor păstrate, deci tabelul devine prea sigur pe urmările rămase (tabelul singur urcă de la 2,41 la 4,52 biți pe octet la c4). O formulă care păstrează masa tăiată pentru coborâre ar ține probabil mai bine — **neîncercată**.
- d (mai puțin text numărat) pierde mult: e mai bine să numeri tot și să tai după.
- Verdictul așteptat („NU ÎNCAPE”, a34 + b ~7,5 o. cu ~74 %) a ieșit „NU ÎNCAPE” cu 8,53 o. și 96 %: mai mulți octeți decât credeam, dar mult mai mult câștig.

## Ce n-a mers
- Unirea a avut întâi vârful de memorie ~2,7 × tabelul; refăcută (vezi (f)).
- Măsurătorile de timp au zgomot mare pe container (v1: 1.008 ns ieri, 1.600–1.800 azi, pe altă mașină).
- O singură sămânță la SIM-T (zgomotul B0 măsurat la SIM-M1: 0,09 %, mult sub diferențele de aici).

## Ce nu spune proba
- Model slab (2,04 biți pe octet), text mic (2,59 M simboluri), vocabular 4.096, un singur text (Wikipedia RO). La Kronos (12 × 768, 1,35 miliarde de simboluri) câștigul întreg e mai mic (−3,05 % la proba lui), iar partea păstrată după tăiere poate fi alta.
- Nimic despre placă, despre RAM-ul lui Kronos sau despre viteza lui. Cifrele de la 1,35 miliarde sunt PRESUPUSE.
- Treptele pe 8 biți ajung până la ~3,1 · 10⁷; la text mare, numărătorile mai mari se opresc acolo (atinge doar contextele scurte foarte dese) — nemăsurat la acea mărime.
