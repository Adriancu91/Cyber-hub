# R15-1: o copie întreagă pe disc la fiecare pas (`construieste-r4`, `note-examene`, `note-r4`)

Constatarea celui de-al doilea cititor (`echipa-25/e25-revizie-os/RUNDA-5.md`, trecerea 14, „mărunt, sigur”): dacă redenumirea `.part` → nume
pica după ce fișierul vechi fusese șters, `.part` era singura copie întreagă, iar rularea următoare îl ștergea **primul**.
**Nimic nu e aplicat în depozitul OS și nu e pus în `legare.diff`-urile celor trei** (vezi „Ce NU am verificat”).

## Ce schimbă (doar funcția care scrie fișierul, aceeași în toate trei)
- fișierul vechi nu se mai șterge: întâi își schimbă numele în `<nume>.vechi`, apoi `<nume>.part` → `<nume>`, apoi `.vechi` se șterge;
- la pornire, dacă `<nume>` lipsește și `<nume>.vechi` există (rulare tăiată între cele două redenumiri), `.vechi` își ia numele înapoi;
- dacă redenumirea celui nou pică: vechiul e pus la loc, `.part` șters, cod 4; dacă nici punerea la loc nu merge, mesajul spune ambele nume, iar
  rularea următoare îl reface singură.
**Nu schimbă:** notarea, ecranul, conținutul fișierelor, opțiunile, codurile de ieșire; nimic în nucleu.
**De știut:** `<nume>.vechi` e de acum un nume al programului (ca `.part`): un fișier al omului cu exact acest nume, lângă ieșire, ar fi șters.

## Cum se aplică
După `legari/aplica-toate.sh` (sau după cele trei legări): `git apply <hub>/echipa-25/e25-integrator/legari/reparatii/R15-1/reparatie.diff`.
Atinge doar `user/src/bin/{construieste-r4,note-examene,note-r4}.rs`, făcute în întregime de legări, deci nu ține de `main`-ul OS-ului.

## Ce am verificat (pe Linux, NU în OS)
`bash proba/ruleaza.sh <hub> <dosar nou> [repede]`: programele adevărate din `legare.diff`, compilate peste un **înlocuitor** al bibliotecii OS-ului
(`proba/cyber_user/`: disc în memorie, scris de mine după felul cum o folosesc legările), cu pene puse la fiecare apel care schimbă discul:
curent tăiat (scrierea lasă jumătate), o eroare, eroare de acolo încolo. Două rulări la rând, toate combinațiile, apoi una fără pene.

| Program | fără pene = Python | două pene, codul din legări: fără nicio copie întreagă | codul reparat |
|---|---|---|---|
| `note-r4` | 40 / 40 (vechi și nou) | 21 din 432 | **0 din 735** |
| `note-examene` | 60 / 60 (vechi și nou) | 21 din 432 | **0 din 735** |
| `construieste-r4` (urmărit `SHA256SUMS`) | 28 / 28 (vechi și nou) | 21 din 37.926 | **0 din 68.187** |

A treia rulare, fără pene, reface de fiecare dată fișierele corecte și nu lasă `.part` / `.vechi`. Durata întreagă ~8 minute; `repede` (sub 1 minut) sare
peste penele de la `construieste-r4`. Urmărit e un singur fișier de fiecare program. Presupus: o redenumire se face întreagă sau deloc.

## Ce NU am verificat (de făcut înainte de unire)
Sesiunea aceasta nu a avut depozitul OS: **niciun `cargo check` pe OS, niciun QEMU.** De rulat: `cd user && cargo check --release`, apoi
`tools/test.sh note-r4 note-examene construieste-r4` (scenariile rămân neschimbate). Când trec, diferența intră în cele trei `legare.diff`.
