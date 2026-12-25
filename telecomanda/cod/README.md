# cod — codul de control: IDEE PARCATĂ, nu se construiește

**Hotărât: nu** (Adrian, 25 dec 2026, 09:47, prin centru: „4 nu pt ca doar eu am cheia acum”). Telecomanda rămâne doar cu cheia de azi. Nu se leagă în OS, nu e în pagină, nu e în `PROTOCOL.md` și nu se predă nimănui. Dosarul stă aici doar ca să nu se piardă ideea.
**Dacă o cere vreodată Adrian:** ultima pagină care avea câmpul și proba lui întreagă sunt în istoria hub-ului, la commit-ul `dd4f962` (`telecomanda/pagina/telecomanda.html`, `telecomanda/simulator/proba_cod.py`).

**Ce face:** controlul cere, **în plus** față de tot ce cere azi, un cod pus de Adrian la tastatura calculatorului. Legarea și privitul rămân neschimbate, cu cheia de azi.
**De ce depinde:** de nimic. `no_std + alloc`, fără `unsafe`. HMAC-SHA256, octeții întâmplători, ceasul și fișierul le dă OS-ul.

| Ce | Cum e |
|---|---|
| codul | 6–32 de litere fără diacritice și cifre; majusculele, spațiile și liniuțele nu contează; cele prea ușoare (`123456`, `111111`) sunt refuzate |
| fișierul | niciodată codul, doar din ce se vede dacă un cod e bun, plus numărul greșelilor; păzit ca fișierul cheii |
| greșelile | după 5 la rând controlul de departe e închis, și după o repornire, până îl deschide cineva de la calculator; privitul merge |
| fișier stricat | închis, nu „fără cod” |

**Cum s-ar folosi în OS** (exemplu: `../simulator/src/cod.rs` și `main.rs`, `door`):
1. La pornire: `Kept` = `None` dacă fișierul lipsește, altfel `Some(Lock::read(…))`.
2. `telecomanda cod pune` / `deschide` / `scoate`, **doar de la tastatura adevărată**: `Lock::new`, `Lock::open`, ștergerea fișierului; `state()` dă rândul pentru Terminal. Codul se cere de două ori și nu se arată.
3. `control` → întâi tot ce se verifică azi și `../avertizare`. Abia când toate spun „mergi”: `Door::ask`. `Go` = parola, ca azi. `Ask(m)` = trimite `m`.
4. Rândul `cod …` → `Door::code`; `keep` scrie fișierul nou întreg, îl pune în locul celui vechi și spune dacă a mers. Ține 50 000 de treceri HMAC (aici ~90 ms): nu în întrerupere. Rândul nu se scrie în niciun jurnal.
5. Parola bună → `Door::begin`, apoi `Guard::begin` din `../avertizare`. Bun pentru un singur control.

**Cum se verifică:** `cargo test --release` (7 probe ale ei și 2 ale criptării de probă; una face un milion de lucruri în orice ordine); fără sistem: `cargo build --release --target x86_64-unknown-none`.

## Forma pe fir, cum fusese gândită (mutată din `PROTOCOL.md` §15)
Un cod pus de Adrian la tastatura calculatorului, cerut **în plus** față de tot ce cere azi controlul. Doar dacă OS-ul a spus la salut `cod`. Salutul, cheia și privitul nu se schimbă cu niciun octet.

| Rândul / mesajul | Ce |
|---|---|
| pagina: `control cod`, `control avertizare cod` | pagina știe să ceară codul. Fără cuvântul `cod`, un OS care are un cod pus refuză, cu motivul |
| OS: `COD <n>` | scrie codul; mai sunt `n` încercări (1–5). Vine după avertizare și înainte de parolă; din nou după un cod greșit, cu `n` mai mic |
| pagina: `cod <textul>` | codul, așa cum l-a scris omul: 6–32 de litere și cifre; majusculele, spațiile și liniuțele nu contează |

- Cod bun: urmează parola, ca azi (`TXT CONTROL: …`). E bun 3 minute și pentru un singur control; la următorul se cere din nou.
- `n` greșeli la rând = 5: `TXT CONTROL REFUZAT: codul de control e inchis; se deschide de la tastatura calculatorului`. Rămâne așa și după o repornire. Privitul merge.
- Ce nu poate fi un cod (prea scurt, alte semne) nu se numără. 3 minute fără răspuns: `cere din nou controlul`.
- Pagina nu ține minte codul și nu-l scrie în mesaje; OS-ul nu-l scrie în niciun jurnal.

Exemplu (proba `the_example_in_the_document`):
```
control avertizare cod    →  COD 5            (placa e liberă: fără avertizare)
cod casa42 galben         →  COD 4
cod casa42 verde          →  TXT CONTROL: …   (parola, ca azi)
```
