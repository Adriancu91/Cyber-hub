# R15-1 și R16-2: o copie întreagă pe disc la fiecare pas (`construieste-r4`, `note-examene`, `note-r4`)

**Din 25 dec 2026, noaptea, reparația e ÎN cele trei `legare.diff`. `reparatie.diff` nu se mai aplică**: rămâne aici ca să se vadă ce s-a schimbat și ca
proba să poată reface codul vechi. Nimic nu e aplicat în depozitul OS.

- **R15-1** (`e25-revizie-os/RUNDA-5.md`, trecerea 14): dacă redenumirea `.part` → nume pica după ce fișierul vechi fusese șters, `.part` era singura
  copie întreagă, iar rularea următoare îl ștergea **primul**.
- **R16-2** (trecerea 15): prima formă a reparației ștergea `.part` la o redenumire picată și când nu exista fișier vechi. Acum rămâne, cu numele spus.

## Ce schimbă (doar funcția care scrie fișierul, aceeași în toate trei)
- fișierul vechi nu se mai șterge: întâi își schimbă numele în `<nume>.vechi`, apoi `<nume>.part` → `<nume>`, apoi `.vechi` se șterge;
- la pornire, dacă `<nume>` lipsește și `<nume>.vechi` există (rulare tăiată între cele două redenumiri), `.vechi` își ia numele înapoi;
- dacă redenumirea celui nou pică: vechiul e pus la loc și `.part` șters; fără fișier vechi, `.part` rămâne și mesajul îi spune numele; dacă nici punerea la loc
  nu merge, mesajul spune ambele nume, iar rularea următoare îl reface singură. Codul de ieșire: 4, ca înainte.
**Nu schimbă:** notarea, ecranul unei rulări bune, conținutul fișierelor, opțiunile; nimic în nucleu.
**De știut:** `<nume>.vechi` e de acum un nume al programului (ca `.part`): un fișier al omului cu exact acest nume, lângă ieșire, ar fi șters.

## Cere R16-1 în nucleu
Pe FAT-ul OS-ului o redenumire tăiată la mijloc lasă un fișier cu două nume, iar `remove` de azi eliberează datele amândurora
(`e25-revizie-os/reparatii-5/R16-1/CITESTE.md`). Reparația de aici nu poate ocoli asta din program: **R16-1 se aplică înaintea legărilor**.
`aplica-toate.sh` scrie `ATENTIE: R16-1 nu e in …` dacă lipsește (nu se oprește: greșeala e și în programele de azi).

## Ce am verificat (pe Linux, NU în OS)
`bash proba/ruleaza.sh <hub> <dosar nou> [repede]`: programele adevărate din `legare.diff`, compilate peste un **înlocuitor** al bibliotecii OS-ului
(`proba/cyber_user/`: disc în memorie, scris de mine). Numele arată spre un lanț de date; o redenumire poate fi tăiată între cele două jumătăți ale ei; un lanț
eliberat e primul luat de fișierul următor. „Disc stricat” = după două rulări tăiate, una întreagă și două fișiere străine: un conținut greșit, două nume pe
același lanț sau un nume spre un lanț liber. „Vechi” = codul dinainte de R15-1.

| Proba | `note-r4` | `note-examene` | `construieste-r4` (`SHA256SUMS`) |
|---|---|---|---|
| fără pene = Python, vechi și nou | 40 / 40 | 60 / 60 | 28 / 28 |
| două pene la rând, fără nicio copie întreagă: vechi → **nou** | 21 din 432 → **0 din 735** | 21 din 432 → **0 din 735** | 21 din 37.926 → **0 din 68.187** |
| două tăieri, și la mijlocul redenumirii, `remove` **ca azi**, disc stricat: vechi → nou | 13 din 63 → 24 din 123 | 13 din 63 → 24 din 123 | 281 din 5.765 → 586 din 11.903 |
| la fel, `remove` **cu R16-1**: vechi → **nou** | 0 din 63 → **0 din 123** | 0 din 63 → **0 din 123** | 0 din 5.765 → **0 din 11.903** |
| fără fișier vechi, redenumirea pică: `.part` întreg și numele spus | da | da | da |

- Rândul al treilea: **fără R16-1, codul nou nu e mai bun la discul stricat** (cam aceeași parte din combinații ca la cel vechi).
- Martor: cu prima formă a reparației (fără R16-2), ultimul rând pică la toate trei, deci proba prinde greșeala.
- Cele trei `legare.diff`: doar secțiunea programului s-a schimbat; `reparatie.diff` se aplică invers peste ele.
- **Pe OS:** `e25-revizie-os` (trecerea 15) a compilat **prima formă** peste cele 13 legări, pe `49ad1288`: 0 erori, 0 avertismente în cele trei programe.
  Cele câteva rânduri R16-2 de după aceea sunt compilate doar pe Linux.
- Durata: ~10 minute; `repede` (~20 s) sare peste penele de la `construieste-r4`.
- Simplificat: un lanț = un fișier întreg (un FAT adevărat dă clustere una câte una); urmărit e un singur fișier de fiecare program.

## Ce NU am verificat (sesiunea OS)
Niciun `cargo check` pe OS al formei finale și niciun QEMU: sesiunea nu are depozitul OS. `aplica-toate.sh` le face pe amândouă; doar pentru acestea:
`tools/test.sh note-r4 note-examene construieste-r4` (scenariile sunt neschimbate și nu taie curentul).

## Proba lărgită cu R21-1 (25 dec, tura a noua)
Pe FAT-ul OS-ului o redenumire tăiată poate lăsa numele nou **cu 0 octeți**, înaintea stării cu două nume întregi. Proba o are acum și pe aceasta (`Pana::TaiereGol`) și încearcă și fără fișier
dinainte. **Codul celor trei programe: neschimbat.** Forma nouă, două tăieri la rând, disc stricat la capăt:
| | `note-r4` | `note-examene` | `construieste-r4` |
|---|---|---|---|
| cu fișier dinainte, **cu R16-1** | 0 din 172 | 0 din 172 | 0 din 17.194 |
| fără fișier dinainte, **cu R16-1** | 0 din 79 | 0 din 79 | 0 din 15.921 |
| cu fișier dinainte, `remove` ca azi | 56 din 172 | 56 din 172 | 1.422 din 17.194 |

Cu fișier dinainte, după orice două tăieri e mereu o copie întreagă pe disc (0 cazuri fără). Fără fișier dinainte poate să nu fie niciuna (15 din 79 la `note-r4`): nici înainte nu era, iar rularea
următoare o face din nou. Un fișier gol sub numele bun nu blochează aceste programe: îl înlocuiesc.
