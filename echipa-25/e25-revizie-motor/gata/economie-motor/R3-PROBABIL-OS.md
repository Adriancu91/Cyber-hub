# R-3, partea „probabil”: OS-ul citește `logits` sau `hf` la antrenare? Nu (sigur)
e25-revizie-motor, sesiunea 25, 2026-12-25 ~05:40. Doar citire de cod, în cloud, fără placă. **Nimic rulat pe placă.**
Citit: OS `main` `09b9240d` (`kernel/src/drivers/gpu_i14.rs`, funcția `train_513_resident`, r. 15342-21838),
Cyber-GPU `1951888` (fixat în OS) și `d52979c` (`train_step.rs`, `v10_step.rs`, `v10_head.rs`, `batch_ram.rs`, `nefinit.rs`, `grad_accum.rs`).

**Întrebarea** (Cyber-GPU, `stare/cyber-gpu.md` „Ce urmează” și `integrare/cyber-gpu/C-210/R3_ZONE_MOARTE_partea_sigura.md` §4):
ciornele drumului înapoi (162 MiB) în locul lui `logits` și `hf` (9 MiB) cer ca **OS-ul să nu citească aceste zone la antrenare**.
În `BUGET-FATA-IN-FATA.md` scrisesem „probabil, o căutare”. Acum: **sigur**, pe două drumuri diferite.

## 1. Răspunsul
**Pe drumul `#513` (deci și pe rândul nopții), OS-ul nu citește și nu scrie nici `logits`, nici `hf`, nici vreo ciornă a drumului înapoi.** (sigur)
- Drumul 1, după nume: în `train_513_resident` și funcțiile `*_513` (r. 15342-22470), zonele planului numite de OS sunt doar `w`, `g`, `m`, `v`, `res`, `loss_rows`, `tok`, `tgt`,
  `seg_tok`, `seg_pos` (numărate pe toate numele de plan din funcție: `plan`, `plan0`, `pl`, `p`, `pa`, `base`; plus `acc` din `Accum`).
  În `train_513_resident` (r. 15342-21838) cuvintele `logits` și `hf` nu apar deloc (0 rânduri; `dlogits` apare doar la copia f16 a capului v10).
  Căutarea `\b[a-z_0-9]+\.(logits|hf)\b` în tot fișierul dă doar `vas.logits` / `out.logits` (generarea). Cele 68 de rânduri din fișier care le au sunt în afara antrenării: generarea (`vas.logits`, r. 2729-2870) și probele vechi.
- Drumul 2, după locurile de citire: am luat fiecare loc din `train_513_resident` prin care trece un octet între arenă și procesor
  (copiile `copy(...)`, `read_vram_f32s`, `ram_vram_bytes`, `put_bytes`, copiile puse de OS în listă) și am urmărit adresa fiecăruia (tabelul de mai jos).
  Niciuna nu e `logits`, `hf` sau o ciornă.

| Unde (OS `09b9240d`) | Ce face | Ce zonă | Când |
|---|---|---|---|
| r. 18316-18330 | urcă toată arena, bucată cu bucată (zero + greutăți + valorile mici) | toată arena, doar **scriere** | o dată, înaintea pasului 1 |
| r. 18345-18365 | urcă `m`, `v` din punct (reluare) | `m`, `v` | o dată, înaintea pasului 1 |
| r. 18372-18382, 18401-18426 | `mixed_uploads` (1/S), `slot_uploads`, zonele micro-loturilor | zona lotului (`res` …) | o dată, înaintea pasului 1 |
| r. 18389-18399 | `acc = 0` | `acc` | o dată |
| r. 18740-18742, 18765-18769 | lotul fiecărui pas (`batch_uploads`: `tok`, `tgt`, cele 3 liste de segmente; Cyber-GPU `train_step.rs` r. 2295-2301) | zona lotului | la fiecare pas |
| r. 19507-19521 | copia pusă de OS în listă `acc = g` (`Accum::first_copy`, doar cu `--zone-comune`) | `g` → `acc` | în pas |
| r. 19525-19540 | copia pierderilor micro-lotului (`copies_out[0]` = `step_reads()[0]` = `loss_rows`) | `loss_rows` | în pas |
| r. 20117-20140 | pierderile și norma (`batch_ram::results` sau `read_vram_f32s`; micro-loturile prin `loss_a`) | `loss_rows`, `res` | după fiecare pas |
| r. 20195-20215 | `--nefinit-unde` | `g`, `acc` | doar la NaN |
| r. 20262-20275 | `--norme-grupuri` | `g` | pașii 1-10 |
| r. 20300-20316 | punctul de control | `w`, `m`, `v` | la punct |
| r. 20672-20690 | greutățile de la sfârșit | `w` | la capăt |
| r. 21277-21295 | cursa mm | matricea cursei (nu arena) | doar la proba de cursă, nu pe noapte |

`step_reads()` (Cyber-GPU `train_step.rs` r. 2306-2311) dă exact `loss_rows` și `res`; `via_ram` ia copiile înapoi tot de acolo (`batch_ram.rs` r. 108-118). (sigur)

## 2. Trei lucruri legate, găsite pe drum
1. **Diagnosticul NaN nu se încurcă cu R-3b.** `locate` primește doar `g` și `acc` (`nefinit.rs` r. 154). Nu vede `logits` / `hf`, deci ce scrie
   proba `--nefinit-unde` nu se schimbă dacă ciornele stau în locul lui `logits`. (sigur)
2. **`hf` are doi cititori în listă, amândoi la cap:** înainte, `logits = hf · embᵀ` (`train_step.rs` r. 3202 la `d52979c`), și înapoi, `cap-dW = dlogitsᵀ · hf`
   (r. 3253). Scris de LayerNorm-ul final (r. 3193). După `cap-dW`, `hf` e mort. (sigur pentru planul de bază; rescrierile v10 folosesc copia f16 a lui, nu `hf`)
3. **Rescrierile v10 recunosc copia f16 după adresă, dar rezistă la locuri comune.** `v10_head` caută LayerNorm-ul al cărui `y` e operandul B al lui `cap-dW`
   (`v10_head.rs` r. 122), adică adresa lui `hf`. Dacă R-3 ar pune `hf` la aceeași adresă cu ieșirea altui LayerNorm, căutarea ar găsi primul.
   Nu strică nimic: `v10_step` dă copia f16 după aceeași adresă (`yh_of`, `v10_step.rs` r. 185-193), deci două LayerNorm-uri cu același `y` au aceeași copie,
   iar ordinea din listă o păstrează. Copiile f16 se suprapun exact cum se suprapun originalele. (sigur, urmărit de două ori)
   Altfel decât la `dlogits` (Z-1), unde adresa e un semn pentru o rescriere care schimbă programul.

## 3. Ce rămâne și al cui e
- **Partea OS e închisă** pentru `09b9240d`: R-3b nu are niciun cititor în OS. De refăcut o singură căutare (`plan.logits`, `plan.hf` în `gpu_i14.rs`) când R-3 se leagă în OS: codul de legare nu are voie să adauge citiri.
- **Partea bibliotecii** rămâne la Cyber-GPU, cum au scris ei: Z-3 (ordinea: micro-lotul următor rescrie `logits` abia după ce s-au terminat ciornele;
  OS-ul pune lanțurile micro-loturilor unul după altul în aceeași listă, r. 19546-19548, deci ține dacă lansările rulează în ordine — probabil, de văzut la ei)
  și `dead_zones::check` care să știe de noul loc comun.
- Din `BUGET-FATA-IN-FATA.md`: rândul „OS-ul nu citește `logits` / `dlogits` / `hf` la antrenare (probabil, o căutare)” devine **sigur** pentru `logits` și `hf`.
  `dlogits` rămâne cum e scris în `R3-COD.md` (OS-ul nu-l citește; rescrierile îl folosesc ca semn).
