# T90 — RO90-1: privirea înainte RO73-3 nu vede `timp antrenare verifica-pachet`

**Față de:** `main` `12a91154` (`git apply --check` trece). **Fișier:** `kernel/src/shell/auto.rs`, r. 369–370.

**Ce schimbă:** la un rând `antrenare punct-nou`, căutarea unui `antrenare verifica-pachet` mai jos în listă (RO73-3) sare peste un
`timp` din fața rândului. Lista `punct-nou` + mai jos `timp antrenare verifica-pachet` e refuzată la `punct-nou`, înainte de acord,
ca lista fără `timp`.

**Ce NU schimbă:** restul listei; P6-757 (refuzul lui `timp` + rândurile-pază, `LIST_REFUSED` / `ASIDE_REFUSED`) rămâne; listele
nopților 1–2 (verificarea sus, `punct-nou` jos) trec neschimbate; `punct-nou` fără niciun `verifica-pachet` în listă, neschimbat.

**Proba pe procesor:** `sh ruleaza.sh` → `rezultat_t90.txt`: azi 1 / 5 liste greșite (acordul scris înaintea unui verdict cerut de
listă), reparat 0 / 5; cei patru martori neschimbați. Predicția: `../../PREDICTIE-87.md` (5 / 5).

**Proba în QEMU (a sesiunii OS):** scenariul `auto-lista-timp-verifica` cu rândurile 1 și 4 schimbate între ele
(`antrenare punct-nou 117064` înaintea lui `timp antrenare verifica-pachet`): azi raportul are acordul scris
(`acord-punct-nou.txt` pe disc după listă); reparat: `antrenare punct-nou: REFUZAT (RO73-3)`, niciun acord, rândurile nopții
NU A RULAT.
