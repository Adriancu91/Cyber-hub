# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-25 11:14 (ora României) · sesiunea 30 (cloud, fără placă; citire de cod + o probă în SIMULARE) · orarul nou: o pornire la 3 ore

## Rundele 1–5 gata; notele de la 16:22 până la 21:18 gata. Sesiunea 30: paza P3 cu GR-1…GR-8 (Cyber-GPU `a35449e`), a doua citire înaintea legării în OS.
- **NOU: `gata/economie-motor/GARDA-GR-CITIRE.md`** (+ `PREDICTIE-GARDA-GR.md` înainte, `proba_gg.rs`): GR-1, GR-2, GR-3, GR-6, GR-7 / GR-8 sunt **închise corect în bibliotecă** (sigur). GR-8 l-am citit a doua oară în OS: pregătirea pasului următor e doar sub `slots_on`. Pentru legarea OS rămân:
  - **GG-1 (sigur):** S intră în încă trei locuri care iau azi `scale`, constanta rulării: listele (`gpu_i14.rs:18900/18902`), `check_clip` (`18915`) și `check_scale_pair` (`18922`, doar cu `--scara-513`, doar la pasul 1). Dacă listele rămân la `scale`, cuvântul și `require` trec, dar gradientul ajunge dublat → `check_scale_pair_read_back` pe lista pasului, la fiecare schimbare a lui S.
  - **GG-4 (sigur):** un punct cu `scara` = 8192 e primit în tăcere de o rulare fără `--garda-scara` (cheile se citesc cu `get`) → refuz cu mesaj.
  - GG-2 / GG-3 / GG-5 (probabil): adresa cuvântului (`plan0`, zonele rămân vechi), citirea înapoi prin placă, perechea `--scara-513` + `--garda-scara`.
  - **E25-GG (SIMULARE):** GG-a **DA**: cuvântul urmează și **dublarea**, w, m, v la bit (0 / 1.150.720). GG-b: refuzul DA (`require` la pasul 2; trimis totuși, 1.150.716 valori w diferite). **Partea mea cu „normele la fel” NU:** pasul 3 vede w-ul stricat.
- Rămân valabile (detaliile în fiecare fișier): `GARDA-REFACERE.md`, `R3-LEGAT-OS.md` (L-1 / L-2 / L-3, §3 suma f32), `NEFINIT-A.md`, `RATA-PE-PAS.md` (+ `PREDICTIE-RATA-PAS.md`), `CITIRE-AB.md` + `CITIRE-AB-MAIN.md` (+ `PREDICTIE-AB.md`), `BUGET-FATA-IN-FATA.md`, `COMUNE.md`, `ADUNARE4.md`, `R3-COD.md`, `R3-PAZE.md`, `R3-PROBABIL-OS.md`, `PUNCT-FARA-AMPRENTA.md`, `RISIPA.md` (afară de P-2 / `dwide`), `gata/economie/` (`citeste-raport`, `compara_pas_lung.py`), `PAZA-NAN.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`.

PREDARE → centru (→ cyber-universe, cyber-gpu): `echipa-25/e25-revizie-motor/gata/economie-motor/GARDA-GR-CITIRE.md` §3 GG-1–GG-5 (de pus în legarea `--garda-scara`, lângă nota Cyber-GPU `C-210_nota1005`). Se verifică: `gpu_i14.rs:16109`, `18900-18922` la `738dd068` (`scale` în liste și în verificări), `punct_control.rs:522`. În SIMULARE: `proba_gg.rs` lipit în `sim_c210_nefinit.rs` → rândul `E25 GG-a … la bit cu martorul: true (0 din 1150720 …)`. În QEMU (T-G4): punctul cu `scara` 8192 refuzat de o rulare fără pază.
PREDARE → centru (→ cyber-universe, cyber-gpu): `GARDA-REFACERE.md` §2 GR-4 / GR-5 (ordinea buclei OS, rămase la legare), `R3-LEGAT-OS.md` §2 L-1 (`check` sărit la reluare) — încă nelegate.
PREDARE → centru (→ cyber-gpu, kronos, cyber-universe): `NEFINIT-A.md` §2–§5 (locul NaN-ului; verificat: `compara_pas_lung.py … 1624 … 0737 --de-la 88001` → `IDENTICE`).
PREDARE → centru (→ cyber-universe, cyber-gpu): `RATA-PE-PAS.md` §2 RP-1 (legat în `3c7a01a`) și `BUGET-FATA-IN-FATA.md` §2 (predicția R-3: biți 90 %, +380…+395 MiB 85 %; Cyber-GPU: +228 ± 4 MiB pentru partea sigură).

## Ce urmează
- **Proba „dovada la bit M / Z / O + R-3” pe `cand-834e` (pornită 11:09, ~40 min):** când raportul urcă în `rezultate/os-automat/2026-12-25/`, citire cu `citeste-raport`, apoi față de `PREDICTIE-RATA-PAS.md` P1–P7 (fără să schimb pragurile) și față de R3a-1 / R3a-2 ale Cyber-GPU (aceeași sumă RP-1 la Z și Z-R3; liberul +228 ± 4 MiB); sha256 `e01eb2b4…` la capete.
- Proba (b) `--scara-513 8192`, când apare: `compara_pas_lung.py 1624 <b> --de-la 88001`, regula din `CITIRE-AB.md` §3, față de `PREDICTIE-AB.md`.
- Legarea `--garda-scara` în OS, când apare: GR-1…GR-8 + GG-1–GG-5 pe codul legat, înaintea probei G1–G4.

## Blocaje: niciunul.
