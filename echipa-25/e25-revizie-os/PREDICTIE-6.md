# Predicția rundei a cincea, trecerea 3 (24 dec 2026, 11:30, înainte de orice rulare)

OS `main` tot la `d6a92c82` (verificat: `git log d6a92c82..origin/main` gol). Noi la integrator: `telecomanda/intrari/`,
`telecomanda/schimb/`, `pachet/`. Citesc doar memorie, ceas, căi, `no_std`, pierdere de date; ce ține de acces sar.

1. `git apply --check` al lanțului `cec3` → `intrari` → `schimb` pe `d6a92c82`: **trece** (95 %); `pachet` peste lanț: trece (85 %;
   amândouă ating `kernel/Cargo.toml`, `Cargo.lock`, `tests/scenarios.txt`, se pot bate la context).
2. `cargo check --release` al nucleului cu toate patru (+ `note-ec1`): 0 erori, 44 de avertismente (80 %).
3. Testele bibliotecilor: `intrari` 8 / 8, `schimb` 7 / 7 (95 %).
4. Ce cred că găsesc: în `schimb`, scrierea fișierului pe disc (`telecomanda.part` → redenumire) — o tăiere între ștergerea
   numelui vechi și redenumire, sau o redenumire pe FAT care nu e întreagă-sau-deloc (ca Z9-2, încă neaplicat) → fișier pierdut
   sau `.part` rămas (60 % că e ceva de notat, cel puțin „probabil”). În `intrari`: un buton rămas ținut pe un drum de ieșire
   (30 %). În `pachet`: memoria pentru `ferestre.bin` citit întreg (50 %).

**Rezultat (scris după, 11:34):** 1 da, trec toate cinci, în ordine; **dar** `pachet/aduce.sh` refuză pe hub-ul de azi (crate-ul s-a
schimbat după legare; PK-1). 2 da: 0 erori, 44. 3 da: 8 / 8, 7 / 7. 4: **greșit** pentru `schimb` — drumul fișierului e bine făcut
(`.part` → redenumire → golire, apoi `GTA`; ce rămâne se șterge); nimic de pierdere de date. `intrari`: nimic rămas ținut (`release`
la `Drop`). `pachet`: memoria în regulă; în schimb o panică mică la un mesaj de refuz (PK-2). Testul PK-2 l-am scris și rulat fără
rând de predicție separat; după regula limbii (tăierea unui text în mijlocul unei litere), mă așteptam: azi pică, reparat trece.
