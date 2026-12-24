# Legarea `pachet_kronos` și comanda `antrenare pachet-refa` (pasul 3) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Se aplică pe **`main` la `d6a92c8`**, singură sau împreună cu celelalte legări, în orice ordine
(probat: întâi aceasta, apoi telecomanda și `note-ec1`; și invers). Din rădăcina depozitului OS:
```
sh <hub>/echipa-25/e25-integrator/legari/pachet/aduce.sh <hub> .     # copiază crate-ul, cu suma verificată
git apply <hub>/echipa-25/e25-integrator/legari/pachet/legare.diff
```
- **Crate-ul:** `echipa-25/e25-pachete/pachet_kronos/` din hub, doar `Cargo.toml` + `src/` fără `src/bin/` → `pachet_kronos/` în OS. Sunt aproape 900 KB de surse:
  o diferență cu ele n-ar încăpea în 1 MB, de aceea le aduce `aduce.sh`.
- **Adus la zi la 12:40, 24 dec:** `e25-pachete` lucrează mai departe la crate (două schimbări de la prima formă a legării). De aceea `aduce.sh` ia acum **versiunea probată**, din
  commit-ul hub-ului scris în `SUMA.txt` (`8812d8c0`, suma `8e85fbef…`), nu fișierele de azi; merge și dintr-o clonă scurtă. `legare.diff` e neschimbată; cu crate-ul acesta,
  `antrenare-pachet-refa` și `antrenare-pachet` rulate din nou în QEMU: trec. O versiune mai nouă: se schimbă cele două rânduri din `SUMA.txt` și se rulează cele două scenarii.
- **Se aplică și pe `main` la `4022d32b`**, cu toate celelalte legări.
- **Adus la zi din nou la 14:05, 24 dec:** `SUMA.txt` = commit-ul **`52e381e5f`** (suma `ff2a2d8e…`), ultimul al crate-ului (`e25-pachete` e GATA), pentru `pachet_kronos::noapte`
  (legarea `../verifica-pachet/`). `legare.diff` e neschimbată; cu crate-ul acesta `antrenare-pachet-refa` și `antrenare-pachet` rulate din nou în QEMU: trec.
- **Adus la zi a treia oară, 24 dec 17:40 (legarea `aduna-pachet`):** `SUMA.txt` = commit-ul **`3a3d9249d`** (suma `86ec16de…`), runda 14 a
  `e25-pachete` (`aduna`, `zstd`, parquet DELTA / GZIP, `verifica_noapte` la zi). Toate legările trec cu el (`../LEGARI-TOATE.md`).

## Ce schimbă
| Fișier | Ce |
|---|---|
| `pachet_kronos/` (adus) + `pachet_kronos/README.md` | biblioteca, `no_std + alloc`, fără dependențe |
| `kernel/Cargo.toml`, `Cargo.lock` | dependența |
| `kernel/src/shell/antrenare_pachet_refa.rs` (nou) | comanda |
| `kernel/src/shell/mod.rs` | un rând la `antrenare`, plus rândul din `folosire` |
| proba | scenariul `antrenare-pachet-refa` (`test-shell`), `tests/disk/pachet-refa/` (două pachete de aur ale `e25-pachete`, făcute cu `unelte/pachet_os.py` al lui Kronos, și trei stricate; 38 KB) |

**Nu schimbă:** `antrenare pachet` (care citește ferestrele cu cititorul Cyber-GPU și cheile startului), `copiaza-pachet`, nimic din antrenare sau placă.

## Comanda
`antrenare pachet-refa <dosar> <harta.json>` — doar citire, pe procesor:
1. `SHA256SUMS`: `FORMAT.md`, `ferestre.bin`, `reteta.json` la fel; celelalte (`start_f32.kgr`) doar numite (le verifică `antrenare pachet`);
2. `FORMAT.md` = textul fix al uneltei, cu `\r\n` (Windows) sau `\n` (Linux), spus pe ecran;
3. harta: suma ei = `date.harta.sha256` din rețetă, când rețeta o are; `verificari.toate_ok`;
4. `ferestre.bin` citit (KFE1), antetul = rețeta, fiecare fereastră în șir; apoi **ferestrele trase din nou aici** din `argumente.samanta`, `ferestre.pasi`,
   `adunare`, `lot`, `setari_model.context` / `k_bucata` și `amestec.text` (exact numerele pe care le ia `pachet_os`) și comparate octet cu octet;
   la diferență spune prima fereastră diferită.
Verdict: `PACHET REFACUT` sau `REFUZAT: <de ce>`.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic cu un pachet adevărat)
| Proba | Rezultat |
|---|---|
| `aduce.sh` + `git apply --check` pe `d6a92c8`; în ambele ordini cu telecomanda și `note-ec1` | da |
| crate-ul pentru `x86_64-unknown-none`, fără nicio schimbare | se construiește |
| `cargo check --release` al nucleului (trei feluri), singur și cu toate celelalte legări | 0 erori; avertismente 44 / 116 / 108, ca baza |
| QEMU `antrenare-pachet-refa`: pachetul cu amestec și cel uniform | `PACHET REFACUT`, ferestrele identice octet cu octet (14 133 și 8 517 octeți) |
| alt `argumente.samanta` cu sumele refăcute / un octet schimbat / altă hartă (o grupă cu un simbol mai scurtă) / dosar lipsă | toate patru `REFUZAT`, fiecare cu motivul lui (prima fereastră diferită: 0) |
| QEMU `antrenare-pachet` (ce era) | trece |
| tot arborele: `d6a92c8` + cele cinci legări (pachet, cec3, intrari, schimb, note-ec1), din copie curată | `antrenare-pachet-refa` și `telecomanda-schimb` trec |
| mărimea nucleului (fără trăsături) | +18 KB cod încărcat; fișierul ELF cu informațiile de depanare: +5,5 MB |

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh antrenare-pachet-refa antrenare-pachet`.
2. **Pe un pachet adevărat** (S160, S171, S174, S181 de pe stick / disc) cu harta lui `harta_surse_w2.json`: `antrenare pachet-refa /disk/antrenare/pachet <harta>`.
   Pachetele adevărate au ~390 000 de ferestre (3,5 MB); timpul și memoria pe workstation: necunoscute, aici doar pachete mici.
   Harta nu e în pachet: trebuie adusă lângă el (din proiectul Kronos); fără ea comanda nu poate trage.
3. Scenariul nu e în `tests/durate-ci.txt` (aici: ~1 minut de QEMU).

## Cititoarele care lipsesc (doar notate)
- **parquet:** sursele brute ale lanțului W2 (FineWeb-2, Wikipedia de la Hugging Face, The Stack) și textele C2/C3 ale examenelor de context vin ca parquet;
  `pachet_kronos::curatare` primește textul deja scos din parquet. În OS nu există cititor parquet (nici Thrift, nici Snappy / ZSTD).
- **zip:** perechile OPUS (Tatoeba, Europarl) vin arhivate zip; `curatare::perechi` primește fișierele `.en` / `.ro` scoase. În OS: niciun cititor zip (deflate).
- **bz2 / XML / wikitext** există acum în crate (runda a zecea a `e25-pachete`) și vin cu `aduce.sh`, dar **nicio comandă a OS-ului nu le cheamă încă**.

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
- **LG-1 / LG-2 (`e25-revizie-os`):** diferența nu mai are în context rândurile cu revizia Cyber-GPU, deci o urcare a bibliotecii nu o mai strică:
  dependența stă în `kernel/Cargo.toml` după `cyber_tls`, iar `kernel/Cargo.lock` **nu mai e în diferență** (prima construire îl completează singură, fără
  descărcări, ca la `user/Cargo.lock`). Probat: se aplică pe `be9219b7`, pe `b04649d1` și pe o copie cu o revizie inventată.
- **PK-2 (`e25-revizie-os`), pusă în legare:** suma hărții din rețetă se taie fără panică și când nu e hexazecimală. Caz nou în `antrenare-pachet-refa`: pachetul
  `harta-rea` (făcut de `proba/fa_harta_rea.py`) → `REFUZAT: harta are alta suma…`. `reparatii-5/PK-2/` nu mai trebuie aplicată separat.
