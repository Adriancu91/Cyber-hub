# R36-2 — după o tăiere între cele două redenumiri ale punctului, rularea care scrie pornește de la pasul 1

**Bază:** `bffcfc24` (se aplică și pe `main` = `b855e3ab`; `git apply --check` trece pe amândouă; 15 rânduri). `cargo check --release`: 0 erori, 45 de avertismente, cât baza.

**Drumul (citit de două ori):** rescrierea lui `punct.ck` (`bucati::commit_new`, `kernel/src/fs/bucati.rs` 177–199) face `punct.ck → punct.ck.vechi`, apoi `punct.ck.nou → punct.ck`. O tăiere de curent între ele lasă pe disc doar `.vechi` și `.nou`. La pornirea următoare, `row_phase_513` (`gpu_i14.rs` 23426) citește faza, apoi `ckpt_513_find` (23563) caută punctul. Amândouă citesc cu `punct_control::head` (602), care nu cheamă `recover`. Rezultatul: „niciun punct de control”, deci faza pe bucăți de la pasul 1. `ckpt_513_guard` (23339) nu vede nici el punctul și lasă rularea să pornească de la pasul 1. Abia prima salvare, la pasul 4.000, cheamă `recover` (`punct_control.rs` 339): pune `.vechi` la loc și apoi îl rescrie cu punctul de la 4.000.
**Ce se pierde:** tot drumul nopții până la ultimul punct. Punctul 88.000 nu se pierde: copia lui din `deoparte/` nu e atinsă. **Gravitate:** pierdere de date, rar (fereastra e cât durează o redenumire). **Sigur** pentru drum; cât de des se întâmplă: nu știu.

**Ce schimbă:** o rulare care scrie (fără `--nefinit-unde`, nu probă) cheamă `bucati::recover(punct.ck)` mai devreme, în două locuri. Primul e înainte să citească faza (`row_phase_513`, pentru rândurile `--faza-bucati`), al doilea înainte să caute punctul. E același lucru pe care l-ar face prima ei salvare.
**Ce NU schimbă:** `--nefinit-unde` și probele nu ating `punct.ck`, nici prin `recover`. Funcția `head` rămâne doar de citit. Nu se schimbă nici `punct-deoparte`, nici primirea cu copia.

**Testul pe procesor:** `test_r36_2.py`, un model al celor cinci funcții, scris de noi. Pică pe codul de azi („pornesc de la pasul 1”, primul punct = 4.000) și trece cu reparația („REIAU de la 92000”). Ieșirea e în `IESIRE.txt`.
**În QEMU mai trebuie:** în testul de pornire, `punct.ck` mutat în `punct.ck.vechi`, plus un `punct.ck.nou`. Apoi `ckpt_513_find` după `recover` trebuie să dea punctul vechi. De făcut de sesiunea OS.

**Până la reparație (pentru centru):** dacă noaptea 2 e tăiată și se repornește, verifici din Windows, înainte de a doua pornire, că există `antrenare\punct-513\punct.ck`. Dacă există doar `punct.ck.vechi`, nu pornești lista și întrebi sesiunea OS.
