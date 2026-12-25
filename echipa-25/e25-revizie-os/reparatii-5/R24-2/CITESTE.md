# R24-2 — textul refuzului R-3 la lista pasului 2 (mărunt)

**Unde:** `kernel/src/drivers/gpu_i14.rs` (OS `017a301b`, P6-613), închiderea `refuse` din verificarea `dead_zones::check` (r. ~19798)
și rândul de după `run_steps()` (r. ~20642).
**Ce se poate întâmpla:** cu `--doua-locuri` (e în `--baza`) verificarea R-3 rulează pe lista pasului 1 și pe a pasului 2 (`k < 2`).
Lista pasului 2 se pregătește abia după ce pasul 1 a fost trimis plăcii (`next_prep = prepare(st, k + 1)`, r. ~20140).
Dacă verificarea refuză lista pasului 2, raportul scrie totuși „NU A RULAT, nimic trimis”, iar regula probei (R3a) citește un refuz ca „nimic trimis”.
În realitate pasul 1 a rulat (cu lista lui verificată, deci fără risc pentru zone). Nicio pierdere de date (rândurile Z-R3 nu scriu nimic pe disc).
**Cât de sigur:** sigur (drumul `prepare(k + 1)` după trimiterea pasului k urmărit de două ori; `slots_on` = `--via-ram` + `--doua-locuri`, ambele în `--baza`).
**Reparația (`reparatie.diff`, 15 rânduri):** refuzul ține minte la a câta listă a apărut; la lista pasului 1 textul rămâne cel de azi, octet cu octet;
la lista pasului 2: `OPRIT la lista pasului 2 (al doilea loc de lot): pasul 1 a rulat cu lista lui verificata, din pasul 2 nu s-a trimis nimic`.
**Ce NU schimbă:** nimic din verificare, din plan, din liste sau din ce se trimite; nimic pe drumul fără `--fara-zone-moarte`.
**Probat aici:** `git apply` pe `017a301b` și peste lanțul de patru + cele 12 legări; `cargo check --release` (3 seturi de trăsături): 0 erori, avertismente = baza (45 / 116 / 108).
**Proba în QEMU:** nu se poate atinge azi (pe modelul mic `check` refuză deja lista pasului 1, scenariul `-513-zone-moarte-refuz`); se vede doar pe placă, dacă apare.
