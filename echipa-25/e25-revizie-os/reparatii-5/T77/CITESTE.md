# RO77-1 — o copie de pachet eșuată nu oprește rândurile care citesc pachetul (trecerea 77)

**Față de:** `main` `7c210775` (= `cc24ac5` P6-717 + documente).
**Fișiere:** `RO77-1.diff` (aplicare: `git apply RO77-1.diff` pe `7c210775`), `t77.py` (modelul porții listei, scris de noi), `rezultat_t77.txt`.
Verificat aici: `cargo check` în `kernel/` trece, cu și fără `--features test-auto`. Nimic rulat în QEMU.

## De ce
Din P6-717, lista probei (și lista nopții 1) verifică pachetul **de pe stick, după nume**, iar rândurile plăcii citesc **`/disk/antrenare/pachet`**. Poarta din `auto.rs` (P6-703) se închide doar când `verifica-pachet` nu spune `BUN`; un rând `copiaza-pachet` care se termină cu `REFUZAT` nu o închide. De obicei nu contează: copia scoate întâi `SHA256SUMS` vechi (r. 246–250) sau, la un refuz cu nume, `retire()` îl scoate (r. 91–100), și atunci `--start-pachet` refuză (`LIPSESTE PACHETUL`). Dar dacă și scoaterea aceea pică (`ATENTIE: pachetul vechi a ramas pe disc`), stickul e BUN, poarta rămâne deschisă și rândul plăcii rulează pe **pachetul vechi** (S230, 12 straturi; fără `--mareste-16` antrenează 12 — RO72-1); în lista nopții, `punct-nou` ar scrie acordul pentru el.

## Ce schimbă
- `antrenare_copiaza_pachet.rs`: două constante cu textele unei copii întregi (`: GATA: `, `: DEJA PE DISC: `), aceleași cu cele tipărite azi.
- `auto.rs`, după fiecare rând rulat: un `antrenare copiaza-pachet` care nu conține niciunul din cele două texte închide poarta (`LIST_REFUSED`, ca la `verifica-pachet`), adaugă „NU TRECE” la rezultate și un rând în raport. Rândurile care citesc pachetul scriu `NU A RULAT`, `punct-nou` nu scrie acordul.

## Ce NU schimbă
- Copia, verificarea și rândul plăcii merg la fel când copia iese `GATA` sau `DEJA PE DISC` (`t77.py`: cazul obișnuit, la fel azi și reparat).
- Nimic pentru placa video, nimic pe disc în plus. Poarta se șterge tot la începutul fiecărei liste.

## Ce trebuie probat de sesiunea OS în QEMU
- `tools/test.sh auto-lista-pachet-bucati auto-lista-noaptea-1 antrenare-copiaza-pachet` — trec ca azi.
- Opțional, un scenariu cu un pachet pe stick refuzat de copie (de ex. lipsă de loc sau un `SHA256SUMS` fără `start_f32.kgr`) și un `SHA256SUMS` vechi rămas pe disc: așteptat `auto: copia pachetului NU s-a incheiat (RO77-1)` și rândul plăcii `NU A RULAT`.
