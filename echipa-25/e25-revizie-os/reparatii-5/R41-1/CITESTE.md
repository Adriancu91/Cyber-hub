# R41-1 — `raport-lung` pică uneori pe TUF la încărcare (mărunt, probabil)

**Unde:** `kernel/src/drivers/gpu_i6.rs` r. 1484–1498 (`console_turns_self_test`, pe `18126e15`); lacătul consolei `kernel/src/gfx/console.rs` r. 236.
**Ce se întâmplă:** `main` iese roșu fără nicio greșeală în cod. Laboratorul l-a văzut de trei ori, de fiecare dată cu gazda încărcată: 17.12 (`f4e638d`, 10 rânduri, încărcarea 12,6), 23.12 (`5a945d7`, 11 rânduri, 9,7), 26.12 (`0c7b63f`, 12 rânduri, 12,9). Singur, scenariul trece 3 din 3 (nota laboratorului, 23.12 09:20). Pe `515b191` (același cod + P6-634) a trecut.
- Codul dintre `01d203a` (verde) și `0c7b63f` nu atinge `gfx/` și nici testul — sigur (`git diff --stat`).
- Lacătul consolei n-are rând: la fiecare eliberare intră cine prinde primul. Testul numără câte rânduri scrie celălalt fir cât așteaptă unul. Pe o gazdă încărcată, procesorul QEMU al celui care așteaptă pierde ferestre, iar o singură rundă de 10 rânduri ajunge peste 8 — probabil.
**Cât de grav:** mărunt. Nu pierde date și nu oprește nopți, dar un `main` roșu ține pe loc verdictul de 3 ore al laboratorului.

## Reparația (`reparatie.diff`, 1 fișier, doar testul)
Măsurarea de 10 rânduri se reia de cel mult 3 ori. Testul pică doar dacă toate cele 3 runde trec de 8 rânduri. Rândul din raport spune și runda (`(runda N din 3)`). Textul pe care îl caută `tests/scenarios.txt` (`… a asteptat cel mult `) rămâne același.
**Ce NU schimbă:** nucleul, lacătul, pragul de 8, consola. O consolă care chiar ține celelalte fire pe loc pică în continuare la fiecare rundă.
**Altă cale, mai mare (n-o propun acum):** un lacăt cu rând (bilet) pentru consolă. Ar face așteptarea de cel mult un rând, și pe placă. Atinge însă tot ce scrie pe ecran, inclusiv calea cu întreruperile oprite (`output`, r. 352) și `force_unlock`.

## Proba
- `model_r41_1.py` → `IESIRE.txt`: un model cu șansa q a celuilalt fir la fiecare eliberare. **q e presupus, nu măsurat.** La q = 0,4 testul pică azi ~9,6 %, iar reparat ~0,09 %. La q = 0 pică și reparat (paza rămâne).
- QEMU (sesiunea OS): `tools/test.sh raport-lung` trece ca azi, cu `(runda 1 din 3)` în raport. Cu încărcare pe gazdă (de ex. 12 procese `yes > /dev/null` pe 16 nuclee), de 10 ori la rând, trebuie să nu mai pice, sau să pice mult mai rar decât fără reparație.
- `git apply --check` pe `18126e15`: trece. Nucleul nu l-am construit aici (n-am lanțul `no_std`). Sintaxa `(a, b) = (0, 0);` e Rust stabil din 1.59.
