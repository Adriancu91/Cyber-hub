# Z7-3 · Tampoanele mari refuză cu eroarea obișnuită în loc de panică

**Constatarea:** `../../CONSTATARI-2.md` Z7-3 (blocaj: o listă întreagă pierdută; sigur pentru drum). Baza `6a08c8b1`.
Diferențele: `reparatie.diff`.

## Ce schimbă
- `drivers/gpu_i14.rs`: o funcție nouă `zeroed(n) -> GpuResult<Vec<u8>>`: `try_reserve_exact`, apoi zerouri; la refuzul
  alocatorului (`heap.rs:330` dă `null`) răspunde `GpuError::OutOfMemory { requested: n }` în loc ca Rust să transforme
  `null` în panică.
- Cele patru tampoane de mărimea arenei / a lui m, v din constatare folosesc `zeroed(…)?`: imaginea arenei în
  `adam_ram_probe` (`upload`), zerourile lui m, v (`ram_write(&mv, …)`), imaginea arenei la proba sgd / adamw_513, imaginea
  de referință a SIMULĂRII lângă rularea #513.

## Ce NU schimbă
- Celelalte alocări mari (de exemplu `Vec::with_capacity(plan0.n_params)` la copia punctului de control,
  `bytes` din `punct_control::save_inner`, `read_all` la `load`) pot tot să dea panică; n-am făcut un `alloc_error_handler`
  propriu (ar cere `#![feature]` și tot n-ar putea întoarce o eroare). Dacă e nevoie, aceleași `try_reserve` acolo.
- Ce face lista cu eroarea `OutOfMemory` e drumul obișnuit al erorilor de rând (n-am urmărit de două ori că ajunge în
  rândul „NU A RULAT”: **probabil**).

## Testul pe procesor
`../IESIRE-TESTE.txt`, „Z7-3”: un alocator care refuză peste 64 MiB și un tampon de 128 MiB. Azi (`vec![0u8; n]`)
programul se oprește brusc (SIGABRT, echivalentul panicii); reparat: `Err(OutOfMemory { requested: 134217728 })`, iar un
tampon mic merge.

## Proba în QEMU care mai trebuie (sesiunea OS)
Scenariul `--stare-ram` / sgd-adamw cu `-m 512M` (sau o formă a cărei arenă trece de memoria liberă): azi panică și
INTRERUPT la pornirea următoare; reparat: rândul de eroare „memorie insuficienta: N octeti” și lista merge la rândul următor.
