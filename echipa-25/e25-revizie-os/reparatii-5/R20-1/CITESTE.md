# R20-1 — jurnalul de reluare EC1-3 nu știe de motor: o notare reluată pe alt OS amestecă răspunsurile a două motoare

Scris de `e25-revizie-os`, 2026-12-25 (trecerea 20). Citire de cod + model pe procesor + `cargo check`; nimic în QEMU, nimic pe placă.
**Baza:** OS `main` `09b9240d` + `e25-integrator/legari/note-ec1/legare.diff` (EC1-3, forma din 25 dec 03:31). Se aplică după legare: `git apply reparatie.diff`.

## Ce se poate întâmpla (sigur pentru mecanism: drumul cheii citit de două ori, `ec1.rs` r. 286 → `Journal::open` → `take`)
Cheia jurnalului (`<raport>.<8 hex>-<n>.partial`) e făcută doar din suma modelului, suma manifestului, suma listei de cuvinte și modul
(„cu cache” / „de la gol”). Suma de control a fiecărui rezultat acoperă întrebarea și răspunsul, nu motorul. Deci: notarea e tăiată
de ceasul listei pe OS-ul A; pe stick se pune OS-ul B (azi se schimbă aproape zilnic), cu altă versiune a lui `kgr.rs` sau a bibliotecii
`gpu-compute`; același rând în lista următoare → B ia toate răspunsurile lui A din jurnal și continuă de acolo. Nota iese **amestecată**
(o parte de la A, restul de la B), fără niciun semn în afară de „reluata: N rezultate”. `CITESTE.md` al legării o spune („ștergeți
fișierele `.partial`”), dar e un pas făcut de mână, pe stick, pe care nicio listă și nicio verificare nu-l face.
**Gravitate:** rezultat greșit tăcut la o notă (rar: cere o tăiere + un motor schimbat care chiar schimbă un răspuns). **Cât de sigur:**
mecanismul sigur; cât de des un `kgr.rs` nou schimbă un răspuns: necunoscut (probabil rar).

## Reparația (cea mai mică)
- `user/build.rs`: o amprentă FNV-1a de 64 de biți peste sursele programelor (`src/**/*.rs`, `note_ec1/src/**/*.rs`) și `Cargo.lock`
  (care fixează commitul `gpu-compute`), în ordinea căilor, dată programului ca `CYBER_USER_SRC_FNV`.
- `user/src/ec1.rs`: cheia primește încă un rând, `motor <amprenta>`.
**Ce NU schimbă:** forma jurnalului, regulile notelor, raportul, nimic din nucleu. Un jurnal scris de un program cu alte surse are altă cheie
→ alt nume de fișier → nu se citește (se calculează din nou; fișierul vechi rămâne, ca azi la alt model).
**Preț:** orice schimbare într-un program din `user/src/` (nu doar motorul) invalidează jurnalul — mai mult decât trebuie, în direcția sigură.

## Probe (aici, SIMULARE pe procesor)
- `model_reluare.py` (logica jurnalului rescrisă de mine după cod, `python3 -I model_reluare.py`), ieșirea în `IESIRE.txt`:
  - Proba A: 300 de rulări cu până la 8 tăieri fiecare, scrieri rupte la mijlocul unui rând, un bit stricat pe disc la 30 % din porniri →
    **300 / 300 la fel ca rularea fără tăieri** (logica reluării e corectă: locul, `from`, trunchierea, suma de control).
  - Proba B: prima rulare pe motorul 1, tăiată; a doua pe motorul 2. Cheia de azi: **0 / 50** note = ale motorului 2 (în medie 185 de
    răspunsuri ale motorului vechi în notă) → **pică azi**. Cu motorul în cheie: **50 / 50**, 0 luate din rularea veche → **trece reparat**.
    (În model motorul 2 schimbă orice răspuns: cazul cel mai rău; în realitate poate schimba puține sau niciunul.)
- `cargo check --release` al programelor (`user/`): 0 erori, 12 avertismente = baza (aceleași). Amprenta: `272e333895be88a4` pe baza cu
  reparația; cu un rând de comentariu adăugat în `kgr.rs` → `ba42cc4c6732ee4e`; înapoi → `272e333895be88a4` (se schimbă și se reface).

## Ce mai trebuie probat de sesiunea OS (QEMU)
`tools/test.sh kronos-note-ec1` cu reparația: aceleași 27 de verificări (cheia nouă nu schimbă nimic în cadrul aceluiași program).
Opțional, un caz nou: un `.partial` cu aceeași cheie de azi fără rândul `motor …` pus dinainte → rândul „reluare: …” **nu** apare.
