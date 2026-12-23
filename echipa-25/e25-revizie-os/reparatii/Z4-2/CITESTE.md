# Z4-2 · O rulare lungă verifică locul pentru punctele ei de control înainte de primul pas

**Constatarea:** `../../CONSTATARI.md` Z4-2 (pierdere de date, sigur că lipsește verificarea). Baza `6a08c8b1`.
Diferențele: `reparatie.diff`.

## Ce schimbă
- `drivers/gpu_i14.rs` `train_513_resident`, imediat după alegerea / găsirea punctului (înainte de `let start = …`): când
  punctele de control sunt pornite, se cere loc liber pe discul punctului (`fs::space(ckpt_dir)`) ≥
  `2 × punct − punctul deja acolo + model + 256 MiB`, unde punct = `12 × n_params + 1 MiB`, model = `4 × n_params + 1 MiB`
  (0 la o probă, care nu scrie model). Altfel rândul „punctele de control (Z4-2): REFUZAT inainte de primul pas: pe disc
  sunt X MiB liberi, … cer Y MiB; nimic trimis la placa” și `Ok(false)`, ca celelalte refuzuri din acel loc.
- Fără mărime cunoscută a discului (`/tmp` în SIMULARE: `space` = `None`) nu se verifică nimic.

## Ce NU schimbă
- A doua parte din constatare (la primul punct de control nereușit, oprirea la un loc sigur în loc de ore fără punct) **nu
  e făcută**. Modelele vechi adunate în dosar nu sunt numărate separat (ele sunt deja în „loc liber”).
- La forma în bucăți (punct peste 4 GiB) punctul deja acolo nu e scăzut (se citește mărimea indexului): cere puțin mai mult.
- Formula e a mea: mărimea exactă a punctului e `punct_control::encoded_len`; 1 MiB acoperă antetul și metadatele.

## Testul pe procesor
`../IESIRE-TESTE.txt`, „Z4-2”: 92 M parametri (~1,1 GB pe punct), 2 GiB liberi, 6 puncte. Azi rularea pornește și 5 din 6
puncte de control dau eroare; reparat: refuzată înainte de primul pas; cu 4 GiB liberi pornește și toate reușesc.
(Test subțire: verifică formula și decizia, nu drumul din `gpu_i14.rs`.)

## Proba în QEMU care mai trebuie (sesiunea OS)
Disc propriu de test mic (sau umplut cu un fișier mare până aproape de capăt) și o rulare #513 lungă de SIMULARE care își
pune punctul pe `/disk` (în SIMULARE punctul stă în `/tmp`, deci proba cere fie drumul de placă al lui
`ckpt_513_place`, fie un comutator de test): rândul „REFUZAT inainte de primul pas” și nimic trimis.
