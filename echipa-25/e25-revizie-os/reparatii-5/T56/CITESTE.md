# T56 — trei reparații peste lanțul `e25-chat-os` 01–07 (trecerea 56, 2026-12-28)

**Baza:** OS `main` `e34476c6` + `echipa-25/e25-chat-os/diff/01…07` aplicate în ordine (`git apply`). `reparatie.diff` se aplică după ele. Un singur fișier: `user/src/bin/kronos.rs`. Construit aici: `cd user && cargo build --release --bin kronos`, fără avertismente.

## Ce schimbă
- **RO56-2:** `append` scrie în bucăți de cel mult 64 KiB (`WRITE_MAX`). Nucleul refuză întreg un `write` mai mare (`kernel/src/syscall/mod.rs`, `write`: `len > 64 * 1024` → `E_INVALID`). Fără reparație, Ctrl+S / `--scoate` pică pe o discuție de peste 64 KiB și lasă un fișier `-scoasa-N.txt` gol.
- **RO56-4:** `is_label`. Un rând al modelului care începe ca o etichetă, așa cum o citește `compara_chat`, oprește răspunsul. Asta înseamnă orice literă mare sau mică, cu sau fără diacritice, cu spații înainte de „:” (`Răspuns:`, `intrebare :`). Folosit în `answer_text` și `answer_ended`. Răspunsul pe un rând (`--conversatie`, `--intreaba`) rămâne cel de dinainte.
- **RO56-3:** în fereastră, tastele se citesc între simboluri cel mult o dată la `LOOK_MS` = 100 ms, nu după fiecare simbol. `wait_event_for(1)` așteaptă până la următoarea bătaie a ceasului (`HZ` = 100, deci până la 10 ms). Rândul de stare se scrie la fiecare citire.

## Ce NU schimbă
Formatul istoriei și al fișierului scos, alegerea modelului, desenul bulelor, promptul, oprirea din Esc (rămâne; răspunde în cel mult ~100 ms + un simbol). Nu atinge `/disk/antrenare`, placa sau antrenarea.

## Proba pe procesor (SIMULARE)
`t56.rs` (comenzile sunt în capul lui), ieșirea în `IESIRE.txt`: **TOATE TREC** (10 verificări).
- RO56-1, pe `main` de azi: o istorie de 92.580 de octeți, apoi un răspuns. `save` pică, iar istoria rămâne de **0 octeți** (pierdută). Cu diff 06 rămâne întreagă, cu 801 schimburi.
- RO56-2: discuția scoasă de 94.179 de octeți. Fără reparație: eroare, fișier gol, 0 perechi. Cu reparația: toți octeții și 800 de perechi citite de `compara_chat`.
- RO56-4: trei ieșiri ale modelului se citesc în `compara_chat` altfel decât le ține OS-ul. Cu reparația, fiecare dă o singură pereche.

Funcțiile din probă sunt cele din `kronos.rs`, luate cu `e25-chat-os/proba/ia-functiile.py` (cu `pub` în față). Discul din memorie e cel al `e25-chat-os` plus limita nucleului.

## Ce rămâne de probat în QEMU (sesiunea OS)
1. `kronos --scoate` pe o istorie de peste 64 KiB: fișierul are toate perechile.
2. `kronos-fereastra` cu un răspuns lung: Esc îl oprește. Timpul pe simbol cu reparația față de cel fără ea (`ms` din rândul de stare), la același `--n`.
3. Testul `kronos-fereastra` (`--n 12`) cere probabil răspunsul așteptat înregistrat din nou după 02 (cum scrie `e25-chat-os`).
