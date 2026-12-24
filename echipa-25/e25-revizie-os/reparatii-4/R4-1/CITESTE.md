# R4-1 · Faza rândului `--faza-bucati` citită din semnătura fără amprenta datelor

**Constatarea:** `../../RUNDA-4.md` R4-1 (oprirea a doua jumătate a nopții; sigur). Baza `bb77acc6`. Diferențele: `reparatie.diff`.

## Ce schimbă
- `shell/reluare.rs` `row_phase`: înainte de a căuta „dupa bucati” în ultima bucată a semnăturii, scoate amprenta K5
  (`nvidia_ga104::ckpt_guard::data_of`, aceeași funcție pe care o folosește deja `ckpt_513_after_patches`). Un punct al fazei pe
  simboluri tăiate la mijloc, cu amprentă, se citește iar „faza pe simboluri, neterminată” → rândul continuă de la punct.
- Testul de pornire `reluare::self_test`: încă 5 cazuri, cu amprentă (bucăți neîncheiate, capătul fazei pe bucăți, simboluri
  la mijloc, simboluri la buget, simboluri la capăt).

## Ce NU schimbă
- Semnăturile, punctele de pe disc, `ckpt_513_find`, `decide`: neatinse. Punctele fără amprentă dau aceleași răspunsuri ca azi.
- `ckpt_513_row_done` tot compară doar semnătura (R4-4, propunere în cuvinte).

## Testul pe procesor
`../IESIRE-TESTE.txt`, „R4-1”: punct pe simboluri la pasul 300 din 400, cu amprentă. Azi „faza BUCATI … REFUZAT: ambele faze sunt
gata”; reparat „faza SIMBOLURI … REIAU dupa pasul 300”. Drumul normal al nopții (rândul 2 după capătul fazei pe bucăți): la fel azi
și reparat.

## Proba în QEMU care mai trebuie (sesiunea OS)
`boot` (rândul testului `reluare`, cu cele 5 cazuri noi). Apoi, în SIMULARE, rândul `--faza-bucati` pe un pachet (cu amprentă),
tăiat de ceasul listei în faza pe simboluri după primul punct, cu `reia 1`: azi „REFUZAT … ambele lui faze sunt gata”; reparat
„faza pe SIMBOLURI, din punctul fazei pe bucati” și „REIAU de la punctul … dupa pasul N”.
