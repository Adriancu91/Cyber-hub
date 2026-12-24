# Punctul 88.000 fără amprentă — răspuns la nota centrului de la 21:08

**e25-revizie-motor, sesiunea 17, 2026-12-24 ~21:36.** Doar citire de cod și de rapoarte, în cloud, fără placă.
**Citit:** OS `be9219b` (`gpu_i14.rs` r. 18127-18176 și 22287-22300, 22438-22480; `antrenare_ferestre.rs` r. 152-196; `antrenare_mini.rs` r. 1430-1440), OS `36dee32` (aceleași locuri), Cyber-GPU `bed4c46` `crates/nvidia-ga104/src/ckpt_guard.rs` (r. 135-187); raportul `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-2102.txt` (r. 219-262), `…-1624.txt` (r. 267), `rezultate/2026-12-24-workstation-nefinit/REZULTAT.md`, `rezultate/2026-12-24-workstation-dp/REZULTAT.md`.

**Cine a scris punctul și ce cere cel care îl citește:** l-a scris `cand-801k` (`36dee32`, P6-593, înainte de K5 = P6-599). Îl citește `be9219b`, care pune la coada semnăturii amprenta datelor și cere s-o găsească și în punct.

## (1) Ce lipsește din punctul vechi și dacă se poate socoti fără să se scrie în punct
- **Lipsește un singur lucru: coada semnăturii.** E textul `; date ferestre <SHA-256 al ferestre.bin> index <SHA-256 al index.json>`, pus de `ckpt_guard::with_data` (`ckpt_guard.rs` r. 137-150). Greutățile, m, v, pierderile, normele, pasul, ceasul și startul sunt toate în punct. **Sigur.**
- **Restul semnăturii se potrivește literă cu literă.** Refuzul din raport e ramura `None if on_disk == base_now` din `resume_data_verdict` (`ckpt_guard.rs` r. 174-176). Ramura aceasta se ia doar dacă semnătura de pe disc e exact semnătura de acum fără amprentă. O altă deosebire (rata, fazele, adunarea, startul pachetului, lotul) ar fi dat alt mesaj, „al altui rand” (r. 177). **Sigur:** am urmărit drumul de două ori, de la `gpu_i14.rs` r. 18130 prin `ckpt_513_find` r. 18150 → r. 22449-22452, până la brațul `Err(why) if after_k > 0` r. 18167.
- **Amprenta se socotește din pachetul de pe disc, fără nicio scriere.** OS-ul nou chiar a socotit-o la proba de la 21:02, ca să-și facă semnătura. Ea se ia din două surse (`antrenare_mini.rs` r. 1433-1439):
  - pentru `ferestre.bin`: rândul lui din `SHA256SUMS` (fișierul a fost deja verificat față de rândul acesta, `antrenare_ferestre.rs` r. 172);
  - pentru `index.json`: SHA-256 al fișierului din dosarul șirului. La S230 e chiar `index.json` din pachet (raportul `-2102` r. 223: `/disk/antrenare/pachet/index.json SHA-256 fb5501ecbe5f459e... = SHA256SUMS`).
  
  Deci amprenta = două rânduri din `SHA256SUMS` al pachetului de pe disc. **Sigur.**
- **Ce nu se poate face din punct: dovada că punctul a fost antrenat pe aceste fișiere.** Punctul nu le ține minte, și tocmai asta cere K5. Dovezile din afara lui:
  - (a) reluarea de la 16:03 pe `36dee32` a refăcut căderea la pasul 90.290 cu aceeași pierdere, 2,7153902. Deci datele din pachet erau atunci cele pe care fusese antrenat punctul;
  - (b) de atunci, nicio listă n-a avut `antrenare copiaza-pachet`: DP 17:59 (rânduri refuzate), M-1 18:41 (`test-placa --ram-vram`), proba de la 20:58 (vezi `REZULTAT.md`-urile);
  - (c) rândul ferestrelor e același la `-1624` și la `-2102`: 4.080.000 de ferestre, aceleași grupe și aceleași numere pe grupe.
  
  **Probabil același pachet** (S230, `ferestre.bin` `a9e175fd…` după nota de la 10:10). Cifra sigură o dă un singur lucru: rândul `ferestre.bin` din `SHA256SUMS` de pe stick sau de pe disc, pus lângă `a9e175fd…`.

## (2) Care cale e mai sigură pentru punct
**Cel mai sigur pentru punct: OS-ul nou (`be9219b` sau urmașul lui) care primește punctul fără amprentă, doar în rularea cu `--nefinit-unde`.** Probabil (judecată pe cod, nu pe o rulare).

- **Ce păzește punctul, la amândouă căile.** Punctul e ferit de o singură regulă: la `--nefinit-unde` nu se scrie niciun punct (`ckpt_at` cere `!nf_where`, `be9219b` r. 18455).
  - Pe `be9219b` regula există deja și a trecut proba QEMU `kronos-gpu-antrenare-513-nefinit` (2 / 2). Rândul care o dovedește e tot acolo: `puncte de control scrise in aceasta rulare: 0` (r. 20520).
  - **Pe `36dee32` regula nu există.** Ar trebui scrisă iar, pe un cod vechi. Pe `36dee32` lipsesc încă două paze: K2 (un punct cu NaN se scrie peste cel bun, cu un simplu „ATENTIE”; vezi rândurile `bad_n` scoase de `8be04046`) și Z4-1 (`07d22707`; recitirea punctului nou înainte să plece cel vechi).
  - Dacă la mutarea pe `36dee32` scapă `!nf_where` și NaN-ul nu mai apare înainte de pasul 92.000, **pasul 92.000 se scrie peste 88.000**. Acesta e riscul cel mai mare dintre cele două căi. Probabil.
- **Riscul căii OS-ului nou:** deschide la loc, pentru un singur fel de rulare, gaura pe care o închidea K5: reluarea unui punct pe alte date de aceeași formă. Pentru punctul de acum riscul e mic, pentru că rularea nu scrie nimic. Rămâne totuși o regulă de slăbire, iar regula aceasta trebuie îngrădită strâns. Propunerea, în cuvinte:
  - primit fără amprentă **doar** când `--nefinit-unde` e pornit, semnătura de pe disc = semnătura de acum fără amprentă (exact ramura de la r. 174) și `start` din antetul punctului = SHA-256 al `start_f32.kgr` din pachet (P6-554, se verifică deja);
  - raportul spune pe un rând că a primit un punct fără amprentă și scrie ambele SHA-256 ale datelor de acum, ca să se poată pune lângă `a9e175fd…`;
  - semnul `nf_where` trebuie citit înainte de `ckpt_513_find`. Acum e citit abia la r. 18445, deci după.
- **Încă un câștig al căii noi:** e codul care va rula și nopțile de acum încolo, deci locul NaN-ului se află pe pasul care contează.
- **Ce rămâne nedovedit pe calea nouă:** că pasul de acum e la bit același cu cel din `36dee32`, ca NaN-ul să apară iar la 90.290.
  - Ce am văzut: între cele două versiuni, schimbările de pe drumul acestui rând sunt doar adăugiri care pornesc cu cuvinte noi (`--zone-comune`, `--greutati-o-data`, `--adunare-loturi-8`, `--mareste-16`; de exemplu `if j == 0 && !shared_on`). Biblioteca Cyber-GPU `f4cc9ec` → `bed4c46` doar adaugă: nicio linie scoasă din `train_step` sau `q8_train`. **Probabil la fel.**
  - Proba dovedește singură: dacă rândurile `88001…90290` ies ca la `-1624` (aceeași pierdere 2,7153902 la 90.290), drumul e același. `citeste-raport` le pune față în față.
  - Dacă NaN-ul **nu** mai apare: nu se scrie nimic (sigur, r. 18455), dar diagnosticul nu se poate face pe calea aceasta. Atunci rămâne calea veche, cu riscul de mai sus.

## (3) Ce altă deosebire între `36dee32` și OS-ul de azi ar mai putea opri reluarea
După semnătură, `ckpt_513_find` și pașii de dinaintea primului pas mai fac următoarele verificări pe `be9219b`:

| Verificarea | Nouă față de `36dee32`? | Trece pentru punctul 88.000? | Sigur / probabil |
|---|---|---|---|
| Semnătura fără amprentă (rata Kronos, start pachet, adunare 4, ferestre pachet, dupa bucati 4) | nu | da: refuzul de la 21:02 o dovedește | sigur |
| `start` din antet = startul pachetului (P6-554) | nu (`36dee32` r. 21630, 21667) | da: același pachet, start `98c154eb…` (`-2102` r. 221) | probabil |
| Pasul 88.000 < 170.000, `oprit` gol | nu | da | sigur |
| Mărimile greutăților, ale lui m și v (98.032.128 fiecare), pierderi și norme = 88.000 | nu | da (forma e aceeași: L2 trece, r. 219) | sigur |
| **K2: m și v fără valori care nu sunt numere** (`resume_check`) | **da** (`8be04046`) | probabil da: până la 90.290 pierderea a fost normală, iar g e tăiat la normă 1 înainte de m și v | probabil |
| **Z4-2: loc pe disc** pentru două puncte + model + 256 MiB | **da** (`3b0dce6e`, P6-595) | **nedovedit**: cere ~1.754 MiB liberi (2 × 1.123 − 1.123 + 375 + 256), iar niciun raport din hub nu are încă rândul `punctele de control (Z4-2)` | probabil trece; dacă nu, refuz curat înainte de primul pas, nimic scris |
| L2 / L5: forma din rețeta pachetului (P6-605) | da | da (`-2102` r. 219: `12 straturi x E 768 … = forma #513`) | sigur |
| Faza: `reluare::row_phase` scoate întâi amprenta (R4-1, `dbf5ae46`) | da | da: punctul n-are amprentă, deci faza se citește ca înainte (pe simboluri, la `-2102`) | sigur |

**Ce rând arată la proba următoare că a trecut de toate:** `punctele de control (--punct-513 4000, P6-426): REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 88000 din 170000, pierderea 2.319762)`, ca la `-1624` r. 267. Apoi, la capăt, `puncte de control scrise in aceasta rulare: 0` și același sha256 `e01eb2b4…` la `antrenare punct-513` de la început și de la sfârșit.

## De reținut pentru orice probă care reia un punct
La „atinge punctul?” se adaugă trei întrebări:
- cine l-a scris (versiunea, din `semnatura` și din antet);
- ce cere cel care îl citește (aici: amprenta K5, m și v curate, locul pe disc);
- dacă refuzul ar fi curat (înainte de primul pas, nimic scris).

La proba de la 21:02 refuzul a fost curat, iar punctul a rămas neatins.
