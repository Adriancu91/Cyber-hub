# legari — lista legărilor și semnul, partea OS-ului (T5)

**Ce face:** `Log` ține ultimele 80 de legări și 20 de grupuri de chei greșite, răspunde la `legari` (`../PROTOCOL.md` §11) și spune ce scrie semnul de pe ecran.
**De ce depinde:** de nimic. `no_std + alloc`, fără `unsafe`. Ora o dă OS-ul la fiecare chemare (secunde de la 1970, UTC).

**Cum se folosește în OS:**
- la pornire: `Log::read(fișierul)`. Un fișier care lipsește = text gol; octeții care nu sunt UTF-8 se înlocuiesc. O legare fără sfârșit = OS-ul s-a oprit brusc;
- cheia bună: `begin(ora)`; rândul `nume`: `name(text)`; controlul dat sau luat: `control(ora, da)`; sfârșitul, oricum ar veni: `end(ora, End::…)`; cheia greșită (`GRESIT`): `refused(ora)`;
- **fiecare dintre ele dă textul de adăugat la sfârșitul fișierului**, dacă are ceva de scris;
- `long()` = fișierul a crescut: se scrie `whole()` într-un fișier nou, întreg, apoi acela ia locul celui vechi;
- rândul `legari`: `message(ora)` e corpul mesajului, cu `LEG ` cu tot;
- semnul: `sign(ora)`, la fiecare schimbare și o dată pe minut; `None` = nu e nimeni, semnul dispare.

**Cum se verifică:** `cargo test --release` (8 probe: una cu 1 milion de rânduri stricate, una cu fișierul tăiat la fiecare octet); fără sistem: `cargo build --release --target x86_64-unknown-none`. Exemplu de legare: `../simulator/src/main.rs`, `Journal`.
