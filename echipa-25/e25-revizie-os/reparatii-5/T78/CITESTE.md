# RO78-1 — P6-719 numește de două ori un câmp lipsă din `argumente` (trecerea 78)

**Față de:** `main` `e87269aa` (= `a50ee5f1` P6-719 + documente). `git apply --check RO78-1.diff` trece pe `e87269aa`.
**Fișiere:** `RO78-1.diff` (3 rânduri în `kernel/src/shell/antrenare_verifica_pachet.rs`), `main.rs` + `Cargo.toml` + `ruleaza.sh`
(proba pe procesor, scrisă de noi: ia `add_missing` din fișierul OS-ului și îl rulează pe verdictul bibliotecii `pachet_kronos`), `rezultat_t78.txt`.
Verificat aici: `cargo check` în `kernel/` trece cu reparația. Nimic rulat în QEMU.

## De ce
`add_missing` (P6-719) înlocuiește rândul bibliotecii pentru același câmp ca să nu-l spună de două ori. Îl caută după textul
`reteta.json: lipsește <câmp cu cale>`. Dar în `argumente` biblioteca citește cu `int(a, "straturi")` / `real(a, "minute")`
(`pachet_kronos/src/noapte.rs` r. 469–476, 236–253), deci scrie doar numele cheii: `reteta.json: lipsește straturi`. Rezultatul:
două rânduri pentru același câmp și „REFUZAT: N motive” cu unul în plus (proba: 4 refuzuri în loc de 3). La `argumente` întreg,
`faze.*`, `setari_model.*` și `ferestre` textele se potrivesc (de aceea scenariul QEMU `fara-campuri` nu l-a prins).

## Cât de grav
Mărunt (sigur, probat pe procesor): verdictul nu se schimbă, doar raportul arată un câmp de două ori și un număr de motive mai mare.

## Ce schimbă
Pentru un câmp `argumente.<cheie>`, rândul bibliotecii se caută și sub forma scurtă `reteta.json: lipsește <cheie>` și e înlocuit.

## Ce NU schimbă
Lista câmpurilor, verdictul, rândul cu toate câmpurile, nimic pe disc sau pe placă. Pachetul bun rămâne BUN (proba: 0 refuzuri).

## Ce trebuie probat de sesiunea OS în QEMU
`tools/test.sh verifica-pachet aduna-pachet` — trec ca azi. Opțional: în `fara-campuri` o rețetă cu `argumente` fără `straturi`
→ un singur rând `lipseste argumente.straturi (P6-719)`.
