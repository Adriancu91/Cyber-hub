# Z5-1 · Rândurile unei rulări lungi ajung pe discul propriu la fiecare punct de control

**Constatarea:** `../../CONSTATARI.md` Z5-1 (pierdere de date, sigur). Baza `6a08c8b1`. Diferențele: `reparatie.diff`.

## Ce schimbă
- `shell/randuri.rs`: o funcție nouă `draft(board, lines)`: scrie toate rândurile de până acum ca întregul conținut al
  fișierului `/disk/raport/ciclu-auto-<data>-randuri-513-pe-parcurs.txt` (același nume toată rularea, ținut în `DRAFT`),
  cu ascunderea cheilor ca la `save`. Doar cu `board` și disc propriu marcat `cyber.rw`; întoarce un rând doar la eșec.
- `save` (capătul rulării): după ce fișierul întreg e pe disc, îl șterge pe cel „pe parcurs”; dacă fișierul întreg nu se
  poate scrie, cel „pe parcurs” rămâne.
- `copy_pending`: îl sare pe cel „pe parcurs” al rulării de acum; după o oprire bruscă el are `-randuri-513` în nume, deci
  la lista următoare e copiat pe stick ca orice fișier rămas.
- `drivers/gpu_i14.rs`, în blocul `if long` de la fiecare punct de control: `randuri::draft(board, lines)`.

## Ce NU schimbă
- Fișierul mic al procesorului (P6-534) și fișierul de semne nu au variantă „pe parcurs”; rândurile de după ultimul punct
  de control se pierd tot (cel mult un interval de punct); simularea `--sim-randuri` din `auto.rs` (care cheamă direct
  `save`) nu trece prin `draft`.
- Costul: la fiecare punct de control se rescrie fișierul întreg (~1 MiB pe noapte, P6-534), pe discul propriu, nu pe stick.

## Testul pe procesor
`../IESIRE-TESTE.txt`, „Z5-1”: rulare de 300 de pași cu puncte la 100, tăiată după al doilea. Azi pe disc **nimic**;
reparat: fișierul „pe parcurs” cu **200** de rânduri. (Test subțire: modelează doar momentul scrierii, nu `put`.)

## Proba în QEMU care mai trebuie (sesiunea OS)
O rulare #513 de SIMULARE lungă pe discul propriu (`test-gpu-sim` + `test-disc-propriu`, `--pasi-513 N --punct-513 M`),
tăiată de ceasul listei după al doilea punct (`ceas-test-secunde`): la pornirea următoare fișierul `…-pe-parcurs.txt`
există și are rândurile până la al doilea punct, iar `copy_pending` îl copiază pe stick. O rulare lăsată să termine: pe
disc doar fișierul întreg (cel „pe parcurs” șters). Atenție: drumul cere `board` adevărat; în SIMULARE trebuie văzut dacă
`board` e fals acolo — dacă da, proba cere un comutator de test care să-l lase pe `draft` să scrie.
