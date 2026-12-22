# Șabloane ale centrului — texte gata făcute (se folosesc prin nume, nu se rescriu)

## Treziri (mesajul din send_later rămâne de un rând)
- **ZI** — „CENTRU ZI: citește `centru/PREDARE.md`, rulează `centru/unelte/stare`, deblochează ce așteaptă, rând în COADA dacă s-a schimbat ceva, următoarea trezire în 2 h. Lui Adrian: doar câștiguri / întrebări.”
- **NOAPTE** — la fel, următoarea trezire în 3 h; lui Adrian abia dimineața, dacă nu e urgent.
- **REZULTAT <Q-N> <prag>** — „CENTRU REZULTAT: `unelte/stare`; citește nota lui Q-N; ≤ prag → TRECE: `nota coada`, pasul următor din listă; altfel `nota coada` + cerere către sesiunea în cauză. Lui Adrian: un rând cu nota.”
- **STICK <tag>** — „CENTRU STICK: `unelte/candidat <tag>` → SendUserFile → commit pe D: → re-stage → `unelte/verifica-stick <tag>` → `laborator-ocupat` LIBER → `porneste-test.txt`.”

## Butoane (scripturi, `centru/unelte/`)
- `stare` — tot ce se citește la o trezire, într-un apel.
- `nota coada|decizie|urgenta "text"` — rând cu ora României + commit + push.
- `candidat <tag>` — descarcă versiunea OS și verifică sumele.
- `verifica-stick <tag>` — compară stickul (după re-stage) cu versiunea, octet cu octet.
- `coada <candidat>` (rândurile pe stdin) — adaugă următorul Q-N.

## Regula
Când centrul scrie a treia oară aceeași comandă sau același text: îl face buton sau șablon aici.
- **Butonul `control`** (22 dec): verifică singur datoriile centrului (hub împins, limite de rânduri, sesiuni căzute, cereri noi `??`, Q-N și urgența următoare, ora). `control --vazut` după ce ai tratat cererile. Regulile de hotărâre: `centru/JUDECATA.md`.
