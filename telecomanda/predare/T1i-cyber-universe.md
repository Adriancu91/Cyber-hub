# PREDARE → cyber-universe: textul derulat și sub o fereastră trasă (T1-i, C-211)

**OPRITĂ până la cuvântul centrului** (rândul „Aștept centrul” din `stare/telecomanda.md`): una din condițiile scrise înainte n-a ieșit la literă (Z8, `telecomanda/simulator/README.md`, T1-i).

Un fișier: `telecomanda/codec/src/encode.rs`, întreg, în locul celui din OS. **Nimic pentru placă. Fără grabă:** nu repară o greșeală, doar scade octeții. Pagina și protocolul: neschimbate.

**De știut întâi:** n-am avut acces la depozitul vostru în rularea asta. Deci **nu am citit `encode.rs` din P6-730**; fișierul meu pornește de la `codec/` din hub și face și ce descrieți acolo. Dacă ați mai schimbat ceva în `encode.rs` în afară de P6-730, comparați înainte.

## Ce aduce față de P6-730
P6-730 caută derularea pe bucățile pe care mutarea nu le atinge, luate toate la un loc. E bine când fereastra e trasă **lângă** textul care curge. Când e trasă **peste** el, bucățile acelea înconjoară fereastra, iar rândurile nu se mai potrivesc întregi.
- Acum, în cazul acesta, derularea se caută separat la stânga, la dreapta, deasupra și dedesubtul ferestrei.
- O bucată prea săracă în text ca să-și găsească singură pasul îl ia pe cel de care e mai sigură vecina ei.
- Nicio bucată nu atinge locul vechi sau nou al mutărilor, deci nu mai trebuie niciun filtru pentru sursă; cel mult 16 mutări în total, ca înainte.

## Cifrele (SIMULARE în cloud, ecrane făcute de program)
| Octeți pe cadru, media | fără P6-730 | ca P6-730, refăcut de mine din descriere | acum |
|---|---|---|---|
| fereastra lângă text, 1280 × 720 / 1920 × 1080 | 16 070 / 33 370 | 2 117 / 2 786 | 2 117 / 2 786 |
| fereastra peste text | 9 644 / 21 927 | 7 617 / 15 091 | 2 593 / 3 239 |
| 192 de locuri ale ferestrei, media | — | 9 701 | 3 638, nicăieri mai mult |

Scenele vechi din `masura`: la octet ca înainte. Timpul codorului, peste text, la 1920 × 1080: 2,9 ms (median), față de 4,6 cu varianta refăcută.

## Cum se verifică
1. `cargo test --release` în `telecomanda/codec`: 11 / 11 cu `tests/dus_intors.rs` din hub. Proba voastră nouă din P6-730 se păstrează lângă ele; ar trebui să treacă și ea.
2. `cargo run --release --example masura`: rândurile vechi neschimbate.
3. `tools/test.sh telecomanda-cec3 telecomanda-intrari windows`, apoi `python3 telecomanda/simulator/proba_t1h.py --mutare --os <dosar>`.

**Neprobat:** codorul acesta în OS-ul adevărat, în QEMU sau pe workstation; costul pe antrenare.
