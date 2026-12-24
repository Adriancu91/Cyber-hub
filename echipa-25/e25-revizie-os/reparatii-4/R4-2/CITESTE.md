# R4-2 · Fiecare rulare lungă începe cu propriul fișier „pe parcurs”

**Constatarea:** `../../RUNDA-4.md` R4-2 (pierdere de date mică; sigur ca mecanism). Baza `bb77acc6`. Diferențele: `reparatie.diff`.
Greșeala era și în diff-ul meu Z5-1 din runda a treia.

## Ce schimbă
- `shell/randuri.rs`: `pub fn new_run()` — uită fișierul pe parcurs al unei rulări de dinainte din aceeași pornire (oprită cu o
  eroare înainte de `save`). Fișierul rămâne pe discul propriu; nemaifiind numit de `DRAFT`, `copy_pending` îl duce pe stick la
  lista următoare.
- `drivers/gpu_i14.rs` `train_513_resident`: imediat după `let long = steps_ask != 0;`, `if long { randuri::new_run(); }`.

## Ce NU schimbă
- Rândurile rulării oprite rămân doar cele scrise până la ultimul ei punct de control; nu se scrie nimic în plus pe drumul erorii.
- Completarea la capăt (P6-595), ștergerea după fișierul întreg, `copy_pending`: la fel.

## Testul pe procesor
`../IESIRE-TESTE.txt`, „R4-2”: rularea 1 (2 puncte, apoi eroare), rularea 2 (3 puncte, terminată), în aceeași pornire. Azi:
rândurile rulării 1 pe disc 0 din 2 000, fișierul pe parcurs al rulării 2 cu 1 000 din 3 000. Reparat: 2 000 și 3 000.

## Proba în QEMU care mai trebuie (sesiunea OS)
`test-gpu-sim` + `test-disc-propriu` (+ `test-auto`): două rânduri lungi #513 în aceeași listă; primul oprit cu o eroare după al
doilea punct (de exemplu un lot care nu se poate citi); al doilea terminat. Azi: în `/disk/raport` nu mai e fișierul pe parcurs
al primului; reparat: e acolo, cu rândurile până la al doilea punct, iar la lista următoare e copiat pe stick.
