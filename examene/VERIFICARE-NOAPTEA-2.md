# Pre-înregistrarea nopții 2, citită înaintea oricărei note (agentul `examene`, 1 ian 2027, 16:27–17:00)

Citit doar: repo-ul `cyberspace` la `a1e7b74` (1 ian 11:16) și hub-ul. Nicio cifră de model nu există încă: notele lui N1
nu sunt făcute, noaptea 2 rulează din ~09:29 (capăt ~22:10). Nu scriu praguri și nu schimb nimic; doar verific și întreb.
Fișierul citit: `docs/preinregistrari/2027-01-01_noaptea_2.md`, SHA-256 `b884cf14…ea43` (= cifra din C-216).

## 1. Ce ține (verificat cu sume și cu socoteala)
| ce | cum am verificat | rezultat |
|---|---|---|
| textul §1–§7 = ciorna de la 05:24 | fără primele 2 rânduri (antetul), copia S267 (`e6958f6`) dă `f5a696d7…3ebb` = ciorna `plan/…noaptea_2.md` (`aa06b5b`, 05:24) | la fel, la octet |
| §8 doar adăugat, la 09:13 | `git diff e6958f6 5f55e23`: 0 rânduri scoase, 30 adăugate; §8 = `plan/ciorna_…_indreptare.md` (`1264ad28…2148`) | da, înainte de pornirea de la 09:21 |
| pragurile, verdictul, predicția | §3, §4, §6 neatinse de §8 | neschimbate |
| paza română | aceleași două fișiere (`romana_wikipedia_curat` + `romana_carti_curat`) și pragul **1,124434** | = S265 (`VERIFICARE-S265.md`) |
| rețeta de pe stick | `reteta.json` `f2478a00…1ff6` și `SHA256SUMS` `ab9e9eaa…45a3`: copia din hub = raportul S268 din `cyberspace` | la fel; celelalte 42 de sume = S267 |
| ferestrele | 126.500 × 4 × 6 = 3.036.000 = suma pe cele 32 de surse | da |
| amestecul scris (~69 / 21 / 9,5 %) | din `pe_grupe`, cu Europarl la „drept UE”: română 69,2 %, engleză 21,3 %, drept UE 9,5 % | da |
| sămânța, intrarea | 20270101; `reteta_noaptea_2.json` `2bd352c8…277d` | da |

De știut (nu schimbă nimic): textul lui Adrian are 8 treceri la N2, după 16 la N1 — modelul N2 l-a văzut de ~24 de ori în
total; semnul „pe de rost” de la §3.3 e cel care îl prinde.

## 2. Trei întrebări pentru Kronos (înaintea oricărei cifre; nu propun praguri noi)
1. **§4, ultimul rând — alegerea modelului pentru chat.** Verdictul lui N1 răspunde la „N1 față de martorul 513”, al lui N2 la
   „N2 față de N1”: nu se pot pune pe aceeași scară. Citirea care se potrivește cu întrebarea §1 ar fi: **N2 dacă verdictul lui
   e CREȘTE sau PARȚIAL** (adică r < 1 și pazele ținute), **altfel N1**; atunci „la egalitate” nu mai apare. Dacă e altfel, s-o
   scrii tu acum.
2. **§3.4 — paza CM-X pe lanț.** Pragul N2 = 1,13 × CM-X(N1), iar N1 avea voie până la 1,13 × martorul: după două nopți, CM-X
   poate ajunge la ~1,277 × martorul fără să pice nimic. Paza română e absolută (1,124434); la CM-X ai putea adăuga, doar
   informativ, rândul „CM-X(N2) față de 1,153441” (pragul absolut al liniei noi). Doar o propunere.
3. **§3.3 — semnul „tocește” (> 0,005).** Cere paza lui N1 și a lui N2 cu aceeași unealtă, aceleași fișiere și aceeași
   rotunjire; §3 spune deja că notele lui N1 vin înaintea notelor lui N2. Aș scrie doar că diferența se face pe cifrele
   nerotunjite (ca la S265, unde rotunjirea mută pragul cu 0,000001).

## 3. Pentru centru (doar de știut)
Adrian vrea chatul în seara asta, cu modelul nopții 2 (DECIZII 1 ian 15:38). Notele lui N1 și N2 nu vor fi gata până atunci,
deci alegerea §4 nu se poate face în seara asta: chatul de diseară e cu N2 „până la note”, iar regula §4 alege după note.

## 4. Ce fac eu după note
Refac aritmetica pazei române pe cele două fișiere, pentru N1 (față de 1,124434) și pentru N2 (față de 1,124434 și față de
N1 + 0,005), și verific sumele fișierelor și ale modelelor (N1 `7dd7f930…ba14`).
