# T84 — trei reparații gata de aplicat (trecerea 84: P6-735 fereastra de chat, lista nopții 2)

**Față de:** `main` `13bfbb71` (kronos.rs = `3e33d25` P6-735; auto.rs = P6-718). `git apply --check` trece pe `13bfbb71` pentru
`RO84-1.diff` și `RO84-2.diff`; `RO84-3.diff` se pune **după** `RO84-1.diff` (le-am aplicat pe toate trei, una după alta, fără eroare).
Verificat aici: `cargo check --bin kronos` (în `user/`) și `cargo check` (în `kernel/`) trec cu reparațiile. Nimic rulat în QEMU.
**Proba pe procesor:** `ruleaza.sh` (taie `shift_hours` din `kronos.rs`-ul OS-ului, neschimbat, și rulează `main.rs`, scris de noi, pe gazdă) → `rezultat_t84.txt`: 2 picate = cele două „AZI”, restul trec.

## RO84-1 — hotărârea de după miezul nopții intră în fișierul îndreptat al zilei următoare (`RO84-1.diff`, `user/src/bin/kronos.rs`)
**Ce schimbă:** fiecare răspuns ține minte fișierul original în care a fost scris (`Review::orig`); „lasa” și „indreapta” scriu în
fișierul îndreptat de lângă el (`DayFiles::add_beside`: același nume, `-indreptat.txt`), nu în cel al zilei de acum. Titlul unui fișier
îndreptat nou ia ziua din nume (ora rămâne cea de acum). **Ce NU schimbă:** originalul (ziua lui rămâne cea a răspunsului), numele și forma
fișierelor, testul QEMU (totul în aceeași zi), fără ceas tot `fara-data`. **QEMU de făcut de sesiunea OS:** `kronos-fereastra` trece ca azi;
opțional: ceasul pus la 23:59 ora României, un răspuns, apoi „lasa” după 00:00 → perechea în `…<ziua de ieri>…-indreptat.txt`.

## RO84-3 — „scoate” scrie perechea cu `Răspuns:` gol (`RO84-3.diff`, după RO84-1) — cererea (a) a bibliotecii, `RETETA.md` §7
**Ce schimbă:** „scoate” (clic sau Ctrl+X) adaugă în fișierul îndreptat `Întrebare: …` + `Răspuns:` gol; `FORMA.md` îl numără „scos prin
răspuns gol” și nu intră nicăieri în raft, iar o pereche lipsă înseamnă de acum „nehotărât”, deci `rata_pe_hotarate` (RH) are înțeles.
**Ce NU schimbă:** „lasa”, „indreapta”, originalul. **QEMU:** testul `kronos-fereastra` (`kernel/src/main.rs`, partea P6-735) trebuie adus la zi:
fișierul îndreptat are acum trei perechi, în ordinea hotărârilor: `Unu?` (lăsat), `Trei?` cu `Răspuns:` gol, `Doi?` îndreptat.

## RO84-2 — după `antrenare punct-deoparte` cu NU, rândul nopții tot scrie peste punct (`RO84-2.diff`, `kernel/src/shell/auto.rs`)
**Ce schimbă:** un rând care citește pachetul (`--start-pachet` / `--ferestre-pachet`) nu rulează („NU A RULAT … RO84-2; punctul neatins”)
dacă în aceeași listă `punct-deoparte` a spus NU și pe disc e un `punct.ck`. **Ce NU schimbă:** T54-1 (`punct-nou` refuzat la fel), o copie
`GATA` sau „deja deoparte”, o listă fără punct pe disc (NU = „niciun punct de copiat” → rândul rulează ca azi), rândurile care nu citesc
pachetul. **QEMU:** în scenariul listei cu `punct-deoparte` (cel al lui T54-1): un `.nou` pus înainte → `punct-deoparte` NU → rândul lung
NU A RULAT, `punct.ck` cu aceeași sumă; fără `.nou` → rulează ca azi. **Pentru noaptea 2 pe `cc24ac5` nu se poate pune (cod nou):** vezi
`RUNDA-5.md` trecerea 84, pașii de mână.
