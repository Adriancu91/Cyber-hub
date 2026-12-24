# cod — codul de control, partea OS-ului (T2-d)

**Oprit și nelegat:** hotărârea e a lui Adrian; i-o duce centrul (nota din 24 dec, 22:39). Până atunci nu se leagă nimic în OS, iar în pagină e stins (`COD_CONTROL = false`).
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

**Cum se verifică:** `cargo test --release` (7 probe ale ei și 2 ale criptării de probă; una face un milion de lucruri în orice ordine); fără sistem: `cargo build --release --target x86_64-unknown-none`; cu pagina: `../simulator/proba_cod.py`.
