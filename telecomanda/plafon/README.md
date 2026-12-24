# plafon — câte cadre are voie telecomanda cât lucrează placa, partea OS-ului (T6)

**Ce face:** `Guard` spune când are voie să înceapă un cadru, măsoară cât costă cadrele antrenarea și coboară singur treapta (10 → 5 → 2 → oprit) dacă trece de 0,8 %. Regula: `../PROTOCOL.md` §12.
**De ce depinde:** de nimic. `no_std + alloc`, fără `unsafe`. Nu atinge placa și nici antrenarea: primește doar durata pașilor. Ora o dă OS-ul la fiecare chemare: microsecunde, de la ceasul care merge doar înainte (de la pornirea OS-ului, nu ora zilei).

**Cum se folosește în OS** (un singur `Guard`, care trăiește cât OS-ul, nu cât o legare):
- `work(ora, da)` când placa începe și termină un lucru;
- `step(sfârșit, durată)` pentru fiecare pas al antrenării, în ordine, **și când nu e nimeni legat**. Se poate spune mai târziu: firul antrenării doar lasă cele două numere undeva, firul telecomenzii le ia;
- înainte de fiecare cadru, înainte chiar de a lua imaginea: `start(ora)`. `false` = mai întreabă peste 1–5 ms;
- după codor și trimitere: `done(ora, s-a trimis ceva, mai urmează)`; al treilea e `Stats::more` al codorului;
- la o legare nouă: `ask()`; la rândul `poza`: `Encoder::reset()` și `ask()`;
- `state()` după fiecare tură; când s-a schimbat, `state().message()` e corpul mesajului pentru pagină, cu `PLC ` cu tot;
- `verdict()` = ultima măsurătoare (pasul cu cadru, de după cadru, liniștit; costul la mie): de scris în jurnalul OS-ului.

**Cum se verifică:** `cargo test --release` (13 probe, ~10 s: nopți întregi inventate, 1 milion de chemări la întâmplare); fără sistem: `cargo build --release --target x86_64-unknown-none`. Exemplu de legare: `../simulator/src/main.rs`, `Board`.

## Rezultatele (24 dec 2026) — SIMULARE, antrenări inventate
Zgomotul pașilor e luat din raportul din 17 dec (0,4 %, plus 2 % pași mult diferiți). 12 ore pe noapte, ecran care se schimbă mereu.
| Ce | Cifra |
|---|---|
| 20 de nopți fără pagubă | 0 coborâri; pauzele cel mult 1,4 % din timp; 9,8 cadre / s |
| pagubă de 3 %, 10 %, 50 % pe fiecare pas atins, 24 de nopți | prima coborâre după cel mult 160 de pași; antrenarea pierde 0,01–0,48 % |
| pagubă întreagă de 0,5 % / 2 % | coboară 0 din 10 / 10 din 10 |
| 402 salturi de viteză ale antrenării însăși | 0 coborâri greșite |
| zgomot mare (1 %), 20 de nopți | 1 noapte cu o coborâre greșită |

**Ce nu spun cifrele:** cât costă telecomanda antrenarea adevărată. Asta o spune doar proba de pe workstation (`../predare/T6-centru.md`).
**Știut:** o pagubă sub 0,8 % rămâne; o pagubă care ține mai mult de 200 ms după un cadru se vede doar în parte.
