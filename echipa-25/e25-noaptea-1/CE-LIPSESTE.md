# CE LIPSEȘTE — ce nu am putut pregăti și de la cine depinde (pasul 4 al sarcinii)

Scris de `e25-noaptea-1`, 28 dec 2026. Am lucrat doar cu fișiere și cu unealta de verificat rândul, pe procesor; **n-am rulat nimic pe placă și nici în simulare.**

| # | Ce lipsește | De ce contează în seara de 5 | De la cine depinde |
|---|---|---|---|
| 1 | „Da”-ul lui Adrian pentru linia nouă, alegerea A / B și cele patru alegeri | fără ele nu se alege nicio listă și nu se pornește nimic | Adrian, pe ~3 ian, prin centru (`centru/PENTRU-ADRIAN-3-IAN.md`) |
| 2 | Cifrele adevărate ale listei: `--pasi-513`, `--punct-513`, `ceas`, `ore-max`, `reia` | în `LISTE/` sunt cele din exemplul sesiunii OS; alte cifre = altă sumă, dovada se reface | Kronos (bugetul și orele, ciorna §8) + centrul |
| 3 | Potrivirea pașilor cu orele: socoteala mea (estimare) dă ~12,4 ore pentru 170.000 de pași, iar exemplul are `ore-max 10` | noaptea s-ar opri și ar relua; e bine să fie hotărât dinainte, nu văzut dimineața | Kronos + centrul |
| 4 | Pachetul de text al liniei noi (nu există încă) și forma lui: 16 straturi din prima sau 12 crescut; cu sau fără fază pe bucăți | hotărăște coloana din `LISTE/CITESTE.md` și dacă rândul e primit de pachet | Kronos (B2, ~3–4 ian), după semnătura centrului pe rafturi |
| 5 | Cum ajunge pachetul pe discul OS-ului (rândul de copiere, cu numele pachetului) | n-am pregătit o listă pentru asta: numele pachetului nu există încă; e și o scriere pe disc (cere „da”) | Kronos + sesiunea OS + Adrian |
| 6 | Modelul de pornire „de la zero” (greutăți noi, cu sămânța din rețetă) | n-am găsit unde e făcut sau probat (la fel `echipa-25/e25-trei-ian/GATA-NU-GATA.md`, A6) | sesiunea OS + Kronos |
| 7 | Candidatul nopții: nu există încă. Verificările automate ale ultimelor schimbări erau „la coadă”; reparația RO55-1 cerută de revizie | `DOVADA.txt` e la `b5bc6f0`; pe alt candidat se reface (un minut) | sesiunea OS + bancul TUF + centrul |
| 8 | „Sigur”-ul celor două revizii pe liste | fără el nu pornește nicio probă; reviziile nu au citit încă `LISTE/` | `e25-revizie-motor`, `e25-revizie-os` (dacă orarul lor ține până pe 5 — nelămurit, `GATA-NU-GATA.md` E2) |
| 9 | Repetiția listei întregi într-o singură pornire, în simulare (A și B) | bucățile sunt probate, întregul nu (`docs/LISTA-NOPTII.md` §6) | sesiunea OS, pe bancul TUF |
| 10 | Rândurile așteptate pentru un pachet de 16 straturi din prima (fără `--mareste-16`): porțile, lotul, textul rândului lotului | cifrele din `DIMINEATA-DE-6.md` §3 sunt măsurate pe pachetul de 12 crescut la 16; pe celălalt sunt doar „probabil” aceleași | sesiunea OS + Cyber-GPU |
| 11 | Listele „fără economii”: rândul e alcătuit de mine (scos `--faza-bucati` și paza) și e primit ca formă, dar **nu are nicio probă pe placă la 16 × 768** | dacă Adrian alege „fără”, nu e gata de pornit | sesiunea OS (rândul) + centrul (o probă) |
| 12 | Predicția liniei noi: pierderea așteptată; regula pentru refacerile pazei în primii ~2.000 de pași | dimineața, fără ele, cifrele sunt doar „informativ” | Kronos + Cyber-GPU, înainte de „da” |
| 13 | Reluarea după o tăiere pe faza pe simboluri, la 16 straturi: doar în simulare | cu `ore-max` atins noaptea, asta se întâmplă pe placă prima oară | centrul hotărăște dacă cere o probă înainte |
| 14 | Locul liber pe discul OS-ului pentru copia de la A (~1,4 GB) | o copie nereușită oprește toată lista (așa e gândit) | centrul, din raportul unei porniri |
| 15 | Listele Z: n-am urmărit de două ori în cod ce face rândul fără acord pe discul de azi; am scris „probabil refuzat” din stare | Z e de folosit doar pe un loc de lucru gol | sesiunea OS, dacă centrul vrea Z |
| 16 | Repornirile de la sine ale stației din noaptea de 27–28 dec, nelămurite (`stare/kronos.md`) | o repornire în prima noapte ar tăia rularea (lista reia din punct) | centrul + Adrian |

## Ce am găsit lămurit pe drum
- Unirea pornirii rapide (ZERO-ACC) în `main`: **este** — commitul OS `2c84d39` (P6-648), strămoș al lui `b5bc6f0`. În `GATA-NU-GATA.md` (A2) era „fără dovadă găsită”.
- `1819610` (commitul la care e scrisă `docs/LISTA-NOPTII.md`) e strămoș al lui `b5bc6f0`; toate rândurile ei sunt primite și la `b5bc6f0`.
