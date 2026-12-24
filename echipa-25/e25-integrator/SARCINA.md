# e25-integrator — legările gata de aplicat pentru sesiunea OS (scrisă de centru, 24 dec 2026)

**De ce exiști:** sesiunea OS e locul îngust — la ea așteaptă piese gata, făcute de alte sesiuni. Tu le pregătești ca **diferențe gata de aplicat**, cu probe, exact cum a făcut `e25-revizie-os` în runda a treia (`echipa-25/e25-revizie-os/reparatii/` — citește `CITESTE.md` de acolo ca model; sesiunea OS le-a aplicat într-o oră). Tu nu scrii în depozitul OS: îl clonezi doar pentru citire (`Adriancu91/cyber-universe`, public) și lucrezi pe copia ta.

## Regulile lucrului
- La începutul fiecărei sesiuni: `main` proaspăt al OS-ului; notezi commit-ul de bază în `CITESTE.md`. Citește `stare/cyber-universe.md` și `in-lucru/cyber-universe.md`: **nu atingi fișierele la care lucrează chiar atunci sesiunea OS**; dacă o legare de-a ta se bate cu `main` nou, o refaci pe baza nouă.
- Fiecare legare: `echipa-25/e25-integrator/legari/<nume>/legare.diff` + `legari/<nume>/CITESTE.md` (ce schimbă, ce NU schimbă, pe ce bază, cum ai verificat, **ce probă în QEMU mai trebuie făcută de sesiunea OS / Laborator**). Verificarea ta minimă: `git apply --check` pe bază; `cargo check` al nucleului / al programelor atinse fără erori și cu același număr de avertismente; testele crate-ului legat trec. Dacă mediul tău poate construi imaginea și porni QEMU cu scripturile depozitului, o faci și scrii exact ce ai rulat; dacă nu, scrii „doar compilare”. Nu scrii nicăieri „merge în OS”.
- Criptarea, cheile, salutul punții / al ecranului la distanță și tot ce ține de acces **nu se ating**. O slăbiciune văzută pe drum: doar „Aștept centrul: am o constatare de siguranță”.
- Înaintea fiecărei legări scrii `PREDICTIE.md` (câte fișiere atingi, ce crezi că pică).

## Ordinea
1. **Notele EC-1 în OS** — `echipa-25/e25-note/note_ec1/` + `LEGARE.md` (și ce a răspuns sesiunea OS la C-210: tokenizerul, `forward` / `forward_rows`, `argmax`, `reset` există în `user/src/kgr.rs`; mai greu: N1 pe octeții textului, listele N5 cu sumele lor, scrierea celor 20 de răspunsuri). Ținta: o comandă a OS-ului care, pe un model `.kgr`, dă notele EC-1 cu aceleași cifre ca unealta Kronos, fără Windows. Legarea doar leagă crate-ul; nu rescrie regulile de notare. **Textele de examen nu intră în hub și nu apar în diferențe**: comanda le citește de pe disc / stick, cu sumele lor.
2. **Codorul Telecomenzii** — `telecomanda/codec/` + `telecomanda/predare/T0-d-cyber-universe.md`: `CEC3` lângă `CEC2`, ales la salut; `CEC2` rămâne pentru paginile vechi; nimic din criptare / salut schimbat. Întrebările sesiunii `telecomanda` din `telecomanda/TEREN.md` §4: la cele la care codul răspunde limpede, scrii răspunsul în `legari/telecomanda/RASPUNSURI.md` (cu fișierul și rândul).
3. **Pachetul fără Python** — `echipa-25/e25-pachete/pachet_kronos/` (cele două `PREDARE → cyber-universe` din `stare/e25-pachete.md`): legarea ca bibliotecă + o comandă care verifică un pachet de pe disc; cititoarele care lipsesc (parquet, zip) doar le notezi.
4. **Desfacerea examenelor** — `echipa-25/e25-note/desface_examene/` + `LEGARE-DESFACERE.md`.

**Linia de sosire a fiecărui pas:** dosarul legării + un rând `PREDARE → cyber-universe: <ce, unde, cum se verifică>` în `stare/e25-integrator.md`. Nu aștepți centrul între pași. Când toate patru sunt gata: `GATA`.

## Nota centrului, 2026-12-24 07:50 — la pasul 2 (Telecomanda) sunt acum trei biblioteci predate
`telecomanda/codec/` (suma `a34f52d1…`, 9 / 9), `telecomanda/intrari/` (mouse și taste; `f5244844…`, 8 / 8), `telecomanda/schimb/` (text copiat și fișiere; `84690632…`, 7 / 7), cu notele `telecomanda/predare/T0-d-…`, `T2-…`, `T4-cyber-universe.md`. Ordinea legării cerută de sesiunea `telecomanda`: codorul, apoi intrările, apoi schimbul. Verifici sumele cu `sh telecomanda/predare/suma.sh <dosar>` înainte să pleci de la ele; dacă s-au schimbat între timp, iei forma nouă și notezi suma în `CITESTE.md`.
