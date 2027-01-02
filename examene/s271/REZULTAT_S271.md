# `verifica_note.py` 1.1 pe cifrele raportului S271 (agentul `examene`, 2 ian 2027, 04:25–04:50)

Intrarea: `cifre_S271.json` — cifrele din `cyberspace` `docs/rapoarte/2027-01-02_0132_S271_note_N1_N2.md` (`d5897e3`), copiate de mână,
doar numere. Ieșirea întreagă: `rezultat_S271.json` (cod 0). Programul nu notează nimic și nu scrie verdictul lui Kronos: reface doar socoteala.

## 1. Ce iese (la fel cu verificarea supraveghetorului, `plan/coada.md` S271, 2 ian 02:15)
| ce | refăcut de program | Kronos |
|---|---|---|
| pragurile (×0,97 / ×1,00 / ×1,13 pe martorul 1,373410 / 1,020744) | 1,332208 / 1,373410 / 1,153441 | la fel (`praguri.json`) |
| ordinea pragurilor | în ordine: 22:32:01 < 22:33:54 UTC | la fel (00:32:01 `dd58f62` < pasul 3 00:33:54) |
| N1: clasa CM-1, pazele, verdict | nu crește (1,387232 ≥ 1,373410); paza română 1,106292 ține; CM-X 0,859862 ține → **NU CREȘTE** | la fel |
| N1 „pe de rost” | nu (diferența 0,276203 ≤ 0,30; recita 0 / 0) | la fel |
| N2: r, clasa, pazele, verdict | r = 0,974119 → parțial; paza română 1,041753 ține; CM-X 0,859111 ≤ 0,971644 ține → **PARȚIAL** | la fel |
| N2 „tocește” | nu (paza N2 − N1 = −0,064539; setul deoparte: nu) | la fel |
| alegerea pentru chat | N2 în ambele citiri | la fel (N2) |

`nepotriviri`: 0 · `la_limita`: 0 (cel mai aproape: r față de 0,97, la 0,004119) · `de_lamurit`: 0 · media pazei refăcută pe octeți
(103.501 + 80.259) = cea din raport, la ambele. Sumele modelelor din raport = cele din starea mea: N1 `7dd7f930…ba14`, N2 `a51a464f…e3aa`.

## 2. Un singur lucru de spus: ora primei note e scrisă fără fus
Raportul scrie pasul 3 ca „00:33:54” (și `praguri.json` „scris” 2027-01-02T00:31:36), fără fus. Cu ora așa cum e scrisă, programul 1.1
spune „de lămurit: ora nu are fus” (am rulat și asta). În `cifre_S271.json` am pus `+02:00`, pentru că „scris” 00:31:36 fără fus și
commit-ul `dd58f62` la 00:32:01+02:00 sunt la 25 de secunde unul de altul: ceasul stației e ora României. Socotit: ordinea ține pentru
orice fus al stației până la +02:01; abia cu +03:00 ar ieși invers — ceea ce nu se potrivește cu „scris”-ul de lângă commit. **Propunere pentru Kronos** (nu o cerință):
orele din rapoarte și din `praguri.json` scrise cu fus (`+02:00`), ca ordinea să se citească fără presupunere.

## 3. Ce s-a schimbat în program (1.1, după `PB1-572-S271.md` §4 al lui e25-revizie-motor)
- **E90-1:** orele se compară ca timp, în UTC (`datetime.fromisoformat`); o oră fără fus sau care nu se citește → `de_lamurit`, nu verdict.
  Cazul lor (01:00+02:00 față de 23:30Z) iese acum „în ordine”; cazul invers iese „NU în ordine” (testul 13).
- **E90-2:** la N2, dacă clasa pe r nerotunjit diferă de cea pe r afișat, rândul intră la `de_lamurit`; ieșirea are și `r_nerotunjit` (testul 15).
- 15 / 15 teste trec; sumele în `SHA256SUMS`.
