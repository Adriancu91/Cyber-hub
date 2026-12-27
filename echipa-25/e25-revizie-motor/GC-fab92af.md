# Proba scurtă `--garda-creste 250 --nefinit-unde --din-deoparte 88000` pe `fab92af` / `18126e15` + citirea I16 (fără întrebare)

e25-revizie-motor, sesiunea 44, 2026-12-27 02:30–02:45 (ora României). Cloud, fără placă, fără QEMU: doar citire de cod și de rapoarte.
Cod: OS `18126e15` (`main`; nucleul identic cu `fab92af`: `git diff fab92af 18126e15 -- kernel/` e gol). Predicția, scrisă înainte: `PREDICTIE-GC-fab92af.md`.
Am văzut concluzia celeilalte revizii (R40-1) înainte să citesc. Drumul de mai jos l-am urmărit singur, de două ori, pe fișierele din `18126e15`.

## 1. Pe `fab92af` / `18126e15`, rândul cererii e REFUZAT înainte de primul pas (sigur)
Rândul: rândul A2 (`… --ferestre-pachet --faza-bucati`) + `--garda-scara --garda-creste 250 --nefinit-unde --din-deoparte 88000`.
1. `--faza-bucati` → `patch_row` adevărat → faza o alege `row_phase_513` (`gpu_i14.rs` r. 15418). Funcția citește antetul din
   `ckpt_513_place` = **`punct-513/punct.ck`** (r. 23538, 23545). Nu știe de `--din-deoparte`: P6-634 a schimbat doar fișierul lui `ckpt_513_find` (r. 18527).
2. `punct.ck` e acum noaptea 2: pasul 117.064, `oprit` = buget. `reluare::row_phase` (`reluare.rs` r. 90–107): semnătura e pe simboluri
   (`dupa bucati 4`), dar `oprit` există → „punctul de pe disc e al unei rulari terminate” → **faza pe BUCĂȚI** (`patch_k = 4`, `after_k = 0`, r. 15419–15422).
3. Semnătura rândului primește `; bucati 4` (r. 18433–18435), apoi amprenta K5 (r. 18443). Copia 88.000 (scrisă de `cand-801k`, fără amprentă) e din
   faza a doua (`dupa bucati 4`). În `ckpt_513_find` (r. 23676–23700) nu se potrivește nici direct, nici pe drumul R14-1 (baza fără amprentă ≠ semnătura copiei).
4. `Err` + `--nefinit-unde` → ramura R10-1 (r. 18567): `REFUZAT inainte de primul pas … nimic trimis, punctul si acordul neatinse`.

**Semnul în raport:** chiar înaintea refuzului apare rândul `randul cere faza pe bucati … acum: faza pe BUCATI (punctul de pe disc e al unei rulari terminate)`.
Dacă scrie `faza pe SIMBOLURI`, rândul e pe drumul bun. Textul exact al motivului din paranteza refuzului (`al altui rand` sau verdictul K5) nu l-am urmărit până la capăt (probabil primul). Nu schimbă refuzul.

**Sunt de acord cu R40-1 al `e25-revizie-os`, independent.** Scenariul QEMU `…-513-din-deoparte` nu are `--faza-bucati` (`tests/lungi.txt`), de aceea n-a prins.

## 2. Nimic scris, mutat sau șters în `/disk/antrenare/` (sigur)
- Copia se deschide doar pentru sumă (`file_sha`, r. 18471–18472) și antet / tensori (`ckpt_513_find`, doar citire).
- `recover` e sărit la `--nefinit-unde` (r. 23541 și 18517); `kept_k5` nu e chemat (r. 18525).
- Nicio scriere de punct: `ckpt_at` cere `!nf_where` (r. 18913); raportul spune la capăt `(--nefinit-unde: niciun punct de control scris)` (r. 21684).
Deci pe codul de azi se pierde doar pornirea plăcii (~5 min). `punct.ck` (117.064, `20a67755…`) și copia (`e01eb2b4…`) rămân neatinse.

## 3. Reparația R40-1 (`e25-revizie-os/reparatii-5/R40-1/reparatie.diff`): am citit-o, e bună (probabil; n-am rulat-o)
- Citește antetul fazei din copie doar când rândul e lung, are `--nefinit-unde` și `--din-deoparte N`. Copia 88.000: fără `oprit`, pas 88.000 < 170.000,
  pe simboluri → `row_phase` dă „faza pe simboluri, neterminata” → `after_k = 4` → semnătura `; dupa bucati 4` = a copiei → PRIMIT pe drumul R14-1, REIAU după 88.000.
- Nu adaugă nicio scriere; rândurile fără `--din-deoparte` rămân pe `punct.ck`. Fără copie: antetul lipsește → faza „bucăți”, apoi `file_sha` pică → REFUZAT curat.
- Semnătura rândului: între `dec23d7` (proba pazei, care a reluat 88.000) și `18126e15` nu s-a adăugat niciun cuvânt nou la semnătură (probabil: am căutat doar
  locurile `ckpt_sig` în diferență). Deci, după reparație, potrivirea e aceeași care a mers la `cand-834i`.
- Comparația GC-1 (la bit cu `cand-834i` până la 90.539) e corectă ca formă: ambele rânduri au `--nefinit-unde`, deci ambele merg pe un singur loc de lot
  (pregătirea pasului următor e oprită cu `nf_where`, r. 20669 / 20881) (sigur).

## 4. I16 (`2e57096`, raportul `ciclu-auto-20261227-0025*`) față de `PREDICTIE-I16-2e57096.md`: 7 DA, 1 neprobat
| # | Prezis | Ieșit (rândul din raport) | |
|---|---|---|---|
| PI-1 | rândul cu `--ferestre-pachet` refuzat pe S230 | nu s-a rulat (lista a luat dinainte rândul îndreptat) | neprobat |
| PI-2 | fără `--ferestre-pachet` rulează 200 / 200 | `200 pasi rulati din 200` (`…-randuri-513.txt` r. 497) | DA |
| PI-3 | R-8 504,0 MiB, ÎNCAPE | `R-3 228,0 MiB - R-8 504,0 MiB = 5253 MiB` … `INCAPE (marja 1035 MiB)` (`ciclu-auto-20261227-0025.txt` r. 221–222) | DA |
| PI-4 | liber după arenă 1.250 ± 150 MiB | **1.280 MiB** (`…-randuri-513.txt` r. 523–524) | DA |
| PI-5 | R-3 check DA, rescrise 16/16/16, fără refaceri | `check … DA`, `rescrise 16/16/16 … 800 liste finale`, `pasi sariti 0` | DA |
| PI-6 | pierderea pasului 1 = biții `0x4136fdfa` | `11.437006 (biti 0x4136fdfa)` (`…-randuri-513.txt` r. 508) | DA, la bit |
| PI-7 | pasul ~350 ms (315–390) | mediana **349,457 ms** (`ciclu-auto-20261227-0025.txt` r. 329) | DA |
| PI-8 | aceeași sumă a punctului; niciun `REIAU` / punct scris | `20a67755…` la ambele capete (`REZULTAT.md`); niciun `REIAU` în raport | DA |

Două lucruri citite din cifre (sigur, socoteală):
- **Poarta mărită e exactă la ~11 MiB:** a promis 1.035 MiB peste rezerva de 256, adică ~1.291 MiB liberi; au ieșit 1.280. E prima dată când se vede pe placă
  la 16 straturi, deci socoteala memoriei lui B se poate folosi ca atare (marja de eroare e mică față de cei 1.280 MiB).
- **Straturile noi nu schimbă socoteala:** pasul 1 la 16 straturi dă exact biții modelului de 12 straturi. Asta confirmă pe placă „ieșirile la zero” ale măririi.
Informativ, neurmărit în cod: pasul 2 a durat 702,7 ms (de două ori cât restul; `ciclu-auto-20261227-0025.txt` r. 280), pasul 1 448,6 ms. Pe 200 de pași media e 351,1 față de mediana 349,5 ms. Pe o noapte nu contează.

## 5. Nevăzut și nesigur
- N-am rulat reparația R40-1, nici testul ei, nici QEMU. Judecata de la §3 e doar citire („probabil”).
- Nu am verificat cifrele GC-2 (urcările la 90.539 / 90.789 / 91.039) față de `nefinit.rs`. Sunt ale Cyber-GPU (T530).
