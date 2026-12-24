# PREDARE → cyber-universe: codorul `CEC3`, pentru T1 „doar privit” (C-211)

**Ce:** `telecomanda/codec/` — biblioteca `cyber_telecomanda` (Rust, `no_std + alloc`, fără dependențe, fără `unsafe`). Se pune **lângă** codorul de azi; `CEC2` rămâne pentru paginile vechi.
**Mai nou (24 dec, T4):** codorul are o funcție în plus; se ia cel de acum, vezi `T4-cyber-universe.md`. Restul notei rămâne valabil.
**Suma dosarului:** în `stare/telecomanda.md`; se verifică cu `sh telecomanda/predare/suma.sh codec`.
**Forma octeților și regulile:** `telecomanda/PROTOCOL.md` §2, §3, §5, §6. Nu intră înaintea C-205 / C-210 (ordinea centrului).

## Ce se leagă, pe scurt (T1, fără mouse și taste noi)
1. **Salutul.** După `TXT OK…`, OS-ul așteaptă cel mult 1 s rândul `salut 1 cec3`. Dacă vine: răspunde `SAL 1 cec3`, apoi `MOD vedere`, și trece pe codorul nou cu un cadru întreg. Dacă nu vine: totul ca azi. Cu `salut 1 cec3 doar-vedere`, `control` e refuzat toată sesiunea.
2. **Cadrul.** `Encoder::new(lățime, înălțime)` pe sesiune; la fiecare tact `frame(pixeli, pas, mutări, 0, buget, &mut octeți)`. `Ok(None)` = nimic de trimis. Mutările pot lipsi (`&[]`): derularea o găsește singur.
3. **Frâna.** Ține `trimis` și `confirmat` (rândul `primit N`). La 2 cadre neconfirmate nu mai ia imaginea. `ritm F B` = cadre pe secundă și octeți pe cadru cerute de pagină (implicit 15 și 65 536); plafonul OS-ului cât lucrează placa e mereu mai tare.
4. **Rândurile mici:** `cadru-intreg` → `reset()`; `verifica` → `HSH ` cu perechea din `sent()`; `viu N` → `VIU N`; 30 s fără niciun rând → sesiunea se închide.
5. **Ce rămâne neatins:** salutul `CYBER-ECRAN 1`, criptarea, parola, refuzurile, `stare`, `reporneste`, `opreste-antrenarea`.

Un exemplu întreg, din partea OS-ului (sesiunea, frâna, trecerea pe `CEC2`): `telecomanda/simulator/src/main.rs`, funcția `session`. E pentru probă: criptarea de acolo **nu** se ia.

## Cum se verifică
- `cargo test --release` în `codec/`: 8 / 8. Fără sistem: `cargo build --release --target x86_64-unknown-none`.
- În QEMU, cu pagina nouă: `verifica` → „copia e identică”, după mouse, scris, derulare și o fereastră trasă; antetul paginii arată cadrele pe secundă și KB / s.
- Pe placă, când vrea centrul: aceeași măsurătoare ca P6-500, cu codorul nou lângă cel de azi (62 127 µs pe un cadru cu tot ecranul schimbat). Predicția noastră pentru timpul codorului pe workstation, fără criptare: ≤ 31 ms la zgomot pe tot ecranul (în cloud: 21,5–30,9 ms); încredere 70 %.

## Memoria
O copie a ecranului (8,3 MB la 1920 × 1080) și, trecător, un cadru.

## Întrebările din `TEREN.md` §4
Pentru T1 ajută doar 3 și 4 (mutările ferestrelor, dreptunghiul schimbat); fără ele merge, doar cu mai mulți octeți la o fereastră trasă (~8 KB în loc de ~0,4 KB pe cadru). Pentru T2 trebuie 1, 2 și 5.
**O întrebare nouă, 7:** ce face azi OS-ul cu un rând pe care nu-l cunoaște (`salut …`)? Pagina trimite unul la începutul fiecărei sesiuni; merge cu OS-ul de azi doar dacă răspunsul e un simplu `TXT`, fără închidere.
