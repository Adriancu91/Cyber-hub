# Predicția turei a șaptea (25 dec 2026, 04:05, scrisă înaintea oricărei aplicări sau construiri)

Baza nouă: `main` al OS-ului `09b9240d` (după `432463b0`: P6-611 `39556887` pune R14-1 + R10-1 + R10-3 în `kernel/src/drivers/gpu_i14.rs`
și schimbă un rând din `tests/scenarios.txt`; restul doar documente). Legările mele nu ating `gpu_i14.rs`; adaugă rânduri în `tests/scenarios.txt`.

| Ce | Ce cred că iese |
|---|---|
| R10-1, R10-3, R14-1 ale revizorului pe `09b9240d` | sunt deja în `main`: `git apply --check -R` trece pentru toate trei (75 %); dacă nu, P6-611 le-a pus cu mici schimbări |
| restul lanțului (R5-1, R8-1, R8-2, R16-1) pe `09b9240d` | se aplică toate patru (80 %; R5-1 și R8-1 ating tot `gpu_i14.rs`, deci pot avea rânduri de context mutate) |
| cele 13 legări (`git apply --check`) pe lanțul nou | se aplică toate (90 %; rândul schimbat din `scenarios.txt` nu e lângă rândurile adăugate de ele) |
| `aplica-toate.sh --fara-qemu --cu-memoria` | `TOATE TREC`, avertismente 45 / 116 / 108 = baza (85 %) |
| QEMU | P6-611 schimbă doar drumul de antrenare pe placă, pe care nicio legare nu-l atinge: dacă rulez, `kronos-note-ec1` și `lansator` trec (85 %) |

## Ce a ieșit (scris după)
- R10-1, R10-3, R14-1: **deja în `main`**. Mai mult decât am prezis: `432463b0` + cele trei ale revizorului dă `gpu_i14.rs` **identic la octet** cu `09b9240d` (`git diff` gol); `git apply --check -R` trece pentru fiecare.
- R5-1, R8-1, R8-2, R16-1 pe `09b9240d`: se aplică toate patru (commit local `cbdb2c3f`).
- Cele 13 legări: se aplică toate, una după alta (luate separat, fără cele dinaintea lor și fără crate-ul adus de `aduce.sh`, unele nu se aplică: sunt făcute una peste alta, cum le pune scriptul).
- `aplica-toate.sh --fara-qemu --cu-memoria` pe `cbdb2c3f`: **TOATE TREC**, 45 / 116 / 108 = baza, `user/` 0 erori, testele crate-urilor 0 pică, 184 s.
- QEMU (instalat aici cu `tools/env-check.sh --install`): `lansator`, `desface`, `kronos-note-ec1` — **3 / 3 trec**, la prima rulare (`kronos-note-ec1`: 27 de verificări; cu cache, fără cache și oprită de două ori = unealta Kronos, N1 ≤ 2,46e-7). Cum am prezis.
