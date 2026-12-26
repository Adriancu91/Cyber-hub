# Proba pazei reparate (`--garda-scara --nefinit-unde`, din 88.000) pe `dec23d7` — răspunsul la nota centrului din 26 dec, 01:04

Scris de `e25-revizie-os`, 2026-12-26 ~02:20 (ora României), după `PREDICTIE-32.md`. **Doar citire de cod**, în cloud: OS `dec23d74` (= `cand-834i`), Cyber-GPU `a35449e` (același ca la `0bdc50d`). Fără QEMU, fără placă.
**Ce s-a schimbat de la `0bdc50d1` la `dec23d74`:** în nucleu doar `kernel/src/drivers/gpu_i14.rs` (+50 / −10: P6-619 R-3 pe faza pe bucăți, deja citit la trecerea 31, și P6-620). În rest: `user/src/bin/kronos.rs` (P6-618, verificarea KREF: nicio cale de disc în diff), `tests/`, CI, navigatorul. `ciclu.rs`, `auto.rs`, `urgenta.rs`, `reluare.rs`, `antrenare_model513.rs`, `punct_control.rs`, `fs/`, `Cargo.toml`: **neatinse**.
**Greșeala mea de la trecerea 30:** n-am văzut că rândul era refuzat la pornire pe `0bdc50d` (GR-8, din cauza celor două locuri aduse de `--baza`). A găsit-o `e25-revizie-motor` (`PROBA-GARDA-0bdc50d.md` §0). De data asta am urmărit întâi drumul până la primul pas.

## (1) Scrie, mută sau șterge ceva în `/disk/antrenare/punct-513/`? — NU (sigur)
- **P6-620 nu adaugă nicio cale de fișier.** În diff nu e niciun `fs::` nou; cele 10 apeluri `fs::write/create/rename/remove/truncate` din `gpu_i14.rs` sunt aceleași. Schimbarea e doar `slots_on = slots_asked && !guard_asked` (r. 16129–16132) și un rând de raport (r. 16298–16303).
- **Locurile nu intră în semnătura punctului.** `ckpt_513_signature` (r. 23011–23022) și adaosurile (r. 18232–18262: adunare, ferestre, bucăți, amprentă) nu conțin nici locurile, nici paza. Deci se caută același `punct.ck` ca la proba (b).
- **Scrierile din timpul rulării sunt închise de `--nefinit-unde`:** `ckpt_at` cere `!nf_where` (r. 18671); la capăt și la oprire, rândurile de dovadă (r. 21090, r. 21124). Neschimbat față de `0bdc50d`.
- **Un `acord-punct-nou.txt` rămas pe disc nu duce la nicio scriere.** Am urmărit două drumuri:
  - `agreed()` (`antrenare_model513.rs` r. 596–599) doar citește fișierul.
  - Singurul care mută acordul e `ckpt_513_guard` (r. 22863–22887). El e chemat numai pe ultima ramură `Err` a căutării (r. 18355–18361). Ramura `Err(why) if nf_where` (r. 18331–18337) iese înaintea ei, cu „nimic trimis, punctul și acordul neatinse”.
  - **Ce ar face totuși un acord care numește pasul 88.000:** `row_phase` (`reluare.rs` r. 92–93) ar alege „rulare nouă”, adică faza pe BUCĂȚI. Semnătura cu „bucăți” n-ar mai fi cea a punctului 88.000, care e din faza pe simboluri: „acum: faza pe SIMBOLURI … neterminata” în `ciclu-auto-20261225-1819.txt`. Rândul ar fi deci **refuzat curat** la R10-1, fără nimic scris (sigur). La proba (b), pe 25 dec la 18:19, nu era pe disc niciun acord pentru 88.000: altfel raportul ar fi scris „rulare noua, ceruta cu `antrenare punct-nou`” (sigur). După aceea n-am putut vedea în rapoartele din hub dacă vreo listă a mai pus `antrenare punct-nou` (probabil nu: `ca7f5cf` n-a rulat).
  - **Semnul de citit în raport:** dacă rândul `randul cere faza pe bucati … acum:` spune `faza pe BUCATI (rulare noua …)`, atunci pe disc e un acord pentru punctul nopții. În cazul acesta, rândul nopții A2 n-are voie să ruleze până nu se scoate acordul (R31-1).
- **Refacerea pasului și oprirea de `ore-max`:** același cod ca la `0bdc50d`, deci răspunsul meu de la trecerea 30 rămâne valabil (`GARDA-0bdc50d.md` (1), (2)).

## (2) Mai e refuzat la pornire din cauza celor două locuri? — NU (sigur)
- `guard_flags_ok(slots_on, v10_opt_on)` (r. 16292; Cyber-GPU `nefinit.rs` r. 813–821) primește acum `slots_on = false`. `v10_opt_on` e fals: rândul nu are `--pas-v10-opt`, iar `--baza` nu-l aduce (lanțul `BASE_CHAIN`, `ciclu.rs` r. 205). Deci `Ok`.
- `TRAIN_513_SLOTS_IN_CYCLE` e citit în driver într-un singur loc (r. 16130). Toate celelalte locuri trec prin `slots_on` / `n_slots`: planul fără `with_batch_slots` (r. 16140), zonele A (r. 16311, 16334), lotul pasului din locul 0 (r. 18895–18898), fără trimiterea înainte (r. 20292). Nu rămâne nicio jumătate „cu două locuri”.
- Forma rândului se judecă tot cu `--doua-locuri` (adunarea îl cere, `ciclu.rs` r. 4326), dar driverul nu-l mai folosește. Unealta `proba` pe `dec23d7` dă `PRIMIT de ciclu.rs`.
- **Refuzuri curate încă posibile (nimic trimis):** Z4-2 (locul pe disc), K2. Mai e unul (probabil): drumul cu **un singur loc + adunarea + faza pe simboluri după bucăți** n-a rulat niciodată pe placă. QEMU `-513-garda-doua` face 1 pas, fără bucăți. O eroare acolo ar opri rândul, dar n-ar scrie nimic: scrierile sunt închise de `nf_where`.
- **Viteza (probabil, din PG-c):** ~325 ms pe pas, ca la (b). Proba (b) nici ea nu trimitea înainte, din cauza lui `--nefinit-unde`.

## (3) Lista din cerere — bună (sigur)
Unealta `proba`, rulată pe `dec23d7` cu `--ore-max 1`, dă **la octet lista de la `0bdc50d`**: 264 de octeți, sha256 `5ab37fac…` (`gata/economie/PROBA-0bdc50d.txt`), cu `GATA: lista e buna`. Rândul e cel reluat la 18:19 + `--nefinit-unde` (R10-1), iar pachetul e rețeta 1, cu faza pe bucăți.
```
ceas 30
ore-max 1
antrenare punct-513
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --garda-scara --nefinit-unde
antrenare punct-513
```
- Fără `ore-max` unealta refuză lista: rândul are peste 4.000 de pași.
- După `ore-max`, ultimul `antrenare punct-513` nu rulează (R29-1). Al doilea sha256 îl dă primul rând al listei următoare.
- Rândul nou de așteptat în raport, la pornire: `--garda-scara (P6-620): al doilea loc de lot (--doua-locuri, din --baza) OPRIT in aceasta rulare …`. Dacă lipsește și apare `garda: --garda-scara nu merge cu --doua-locuri`, atunci pe stick nu e `dec23d7`.

## Cine a scris punctul și ce cere cel care îl citește
Punctul 88.000 a fost scris de `cand-801k` (`36dee32`), fără amprenta K5 și fără cheile pazei. `dec23d7` îl ia prin R14-1 (doar cu `--nefinit-unde`) și pornește paza de la 16.384 / 0 / 0. E același cod ca la `0bdc50d` și la proba (b), iar P6-620 nu atinge nimic din drumul acesta (sigur).
