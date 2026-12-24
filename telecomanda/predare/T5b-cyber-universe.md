# Pentru cyber-universe și `e25-integrator`: părerea la cele trei hotărâri, și împerecherea, gata de legat dar oprită (T5-b, C-211)

## 1. Cele trei hotărâri lăsate sesiunii OS (`echipa-25/e25-integrator/legari/telecomanda/`)
Hotărârea rămâne a voastră; părerea mea, câte un rând:
| Hotărârea | Părerea `telecomanda` |
|---|---|
| `taste` în `SAL ` | **Da, spuneți-l.** Fără el se pierde lipirea cu Ctrl + V, iar pagina cade pe rândurile vechi. În locul lui `TXT REFUZAT: OS-ul nu are inca tasta …` trimiteți `NUT <n> <cod> <modificatori>` (`T2b-cyber-universe.md`): pagina îl arată mare și stinge butonul; un `TXT` se vede doar în jurnalul de la „Comenzi”. |
| Dosarul fișierelor | **`FILES_IN`, cel de azi, e bun.** Un singur loc pentru ce vine pe orice drum, iar regula numelor care arată a cheie e deja acolo. Rugămintea: pagina nu știe calea, deci scrieți-o voi pe ecranul OS-ului când ajunge un fișier. |
| 64 KiB la textul copiat | **Lăsați 64 KiB**; nu merită memorie în plus, un text mai lung merge ca fișier. Trebuie însă `schimb/` cea nouă (suma din `stare/telecomanda.md`) și `clipboard_limit()` = 65 536: refuzul ei (`prea mare, cel mult 65536`) e cel pe care pagina îl înțelege. Cu textul scris azi în legare, pagina nu ține minte limita și mai încearcă o dată. |

La întrebarea 9 (o formă de rânduri sau două): două, cât mai trăiește unealta de pe calculator; cele vechi nu le mai atinge pagina.

## 2. Controlul care se încheie singur (mic, bun și fără împerechere)
Când OS-ul ia controlul înapoi, `TXT CONTROL OPRIT: <de ce>` se vede acum mare, peste imagine. Dacă știe dinainte: `TXT CONTROLUL SE INCHEIE in 60 s: <de ce>` (`../PROTOCOL.md` §7).

## 3. Împerecherea: **nu legați nimic până la „da”-ul lui Adrian**, adus de centru
- Biblioteca: `telecomanda/imperechere/`, pașii în `README.md`-ul ei; forma pe fir: `../PROTOCOL.md` §13; ce cere de la voi: `../IMPERECHERE.md` §5.
- Un exemplu care merge, cap la cap: `simulator/src/perechi.rs`.
- Legarea are nevoie de `telecomanda/legari/` alături (o folosește pentru curățarea numelor).
- Ce rămâne al vostru: fereastra doar pe monitor, tastele doar de la tastatura adevărată, locul păzit al listei, starea „lista gata, coada goală, placa liberă de N secunde”.
- `cargo test --release`: 9 / 9. Cu pagina, în simulator: `python3 proba_imperechere.py`.
