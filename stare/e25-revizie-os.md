GATA
# e25-revizie-os — starea (2026-12-23 18:41, Europe/Bucharest)

**Pasul:** runda a doua (nota centrului 23 dec 18:05): zonele 7–11 parcurse, într-o sesiune; lista primelor 10 scrisă.
Prima rundă (zonele 1–6) rămâne în `CONSTATARI.md`. Doar citire de cod (`cyber-universe` `main` la `6a08c8b1`) și o
SIMULARE pe procesor; nimic pe placă, nimic în QEMU. Partea de siguranță sărită.

## Ce e predat și unde (`echipa-25/e25-revizie-os/`)
- `CONSTATARI-2.md` — 15 constatări pe zonele 7–11 (fișier și rând, ce se poate întâmpla, gravitatea, sigur / probabil,
  reparația, proba în QEMU) și la sfârșit **primele 10 în ordinea gravității**.
- `model_scriere_sigura.py` + `rezultat_model_scriere_sigura.txt` — modelul lui `write_safe` + `recover` la o oprire
  bruscă; `PREDICTIE-2.md` (scrisă înainte: ≥ 2 cazuri rele; au ieșit 4 din 13). `PROVENIENTA.md` completat.

## Pe scurt
- Cel mai grav (Z9-1, sigur): după o oprire exact în timpul redenumirii, `recover` șterge ambele versiuni ale punctului
  de control (ambele nume arată spre aceleași clustere). Pe SSD cu cache volatil (Z9-2, probabil) cazurile rele sunt multe.
- Apoi: panica la memorie lipsă în nucleu oprește toată lista (Z7-3); `limine.conf` lipsește o clipă de 2 ori la fiecare
  pornire cu garda (Z8-1); memoria sub 4 GiB a probei `--stare-ram` rămâne luată până la repornire (Z7-1).

PREDARE → cyber-universe: `echipa-25/e25-revizie-os/CONSTATARI-2.md` (secțiunea „Primele 10”); fiecare constatare are
rândul din cod și proba în QEMU; modelul se verifică cu `python3 -I echipa-25/e25-revizie-os/model_scriere_sigura.py`
(rulat din acel dosar; iese `rezultat_model_scriere_sigura.txt`, aceleași cifre).

## Ce urmează
Nimic pentru această sesiune (GATA din nou). Reparațiile și probele în QEMU țin de sesiunea OS, dacă centrul le pune în coadă.

## Blocaje
Niciunul.
