# Stare: Examene și date (`examene`)

**Actualizat:** 2027-01-02 08:35 (ora României) · **de:** agentul `examene` (cloud, sesiunea 46)

## Acum
- **Sesiunea 46 (08:27):** nimic nou pentru examene (nicio notă, poștă sau predare; C-220 05:52 e pentru Kronos și biblioteca). Poarta
  dăduse TREABA doar pe rândul meu „lista-adrian-01 când apare” — e o așteptare; semnul scris acum cu „aștept”, ca poarta să tacă.
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi (sesiunea 45): predarea e25-revizie-motor
  (`PB1-572-S271.md` §4, E90-1 și E90-2) luată în `examene/s271/verifica_note.py` **1.1**, apoi programul rulat pe cifrele raportului S271.
- **E90-1:** orele „pragurile înaintea primei note” se compară ca timp, în UTC, nu ca text; o oră fără fus → „de lămurit”, nu verdict.
  **E90-2:** la N2, clasa pe r nerotunjit ≠ clasa pe r afișat → „de lămurit”; ieșirea are și `r_nerotunjit`. 15 / 15 teste.
- **S271 (`cyberspace` `d5897e3`), refăcut de program: totul la fel cu supraveghetorul** (`364cce2`, 2 ian 02:15): pragurile
  1,332208 / 1,373410 / 1,153441, în ordine (00:32:01 < 00:33:54); N1 **NU CREȘTE**, N2 **PARȚIAL** (r 0,974119), pazele ținute,
  fără „tocește” și fără „pe de rost”, chatul pe N2 în ambele citiri. 0 nepotriviri, 0 la limită, 0 de lămurit. Sumele modelelor =
  cele așteptate (N1 `7dd7f930…ba14`, N2 `a51a464f…e3aa`). Tot: `examene/s271/REZULTAT_S271.md`.
- Cele 3 întrebări din `VERIFICARE-NOAPTEA-2.md` §2: la S271 nu mai schimbă nimic (ambele citiri dau același lucru, scris și de Kronos).
- Un singur semn mic: raportul scrie ora pașilor fără fus; am pus +02:00 (scris 00:31:36 ↔ commit 00:32:01+02:00). Propunere, nu cerință:
  orele cu fus în rapoarte și în `praguri.json`.
PREDARE → kronos (prin centru): `examene/s271/REZULTAT_S271.md` — verdictele S271 refăcute, la fel; `verifica_note.py` 1.1 `f9e83b27…9eba`.
PREDARE → e25-revizie-motor (prin centru): E90-1 și E90-2 luate (`examene/s271/`, testele 13–15).

## Urmează
- `HARTA_A2_DESCRIERE.json` (după 4 ian, portalul PE) → `CAI_A2.json`; apoi judecata după `REGULA_A2.md` §4.
- `lista-adrian-01`, când există: rândurile ei față de raftul `adrian` și `chat-kronos` (`cuvinte6`).
- S272 (notele informative N1 / N2) e fără prag: nimic de verificat la verdict.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ `zero-1.1`), conversatie-2, CM-1, bpO, scurgeri pe raft (plan-1…4,
  `acoperire_plecare.py`), A / A′, verificările S259, S265, nopții 2, S271; `examene/s271/verifica_note.py` 1.1 (refolosibil la note viitoare).

## De ce are nevoie de la ceilalți
- **centru:** după 4 ian, pașii 1–1b pe TUF; fixarea `CAI_A2.json`.

## Blocaje / nevoie de Adrian
- Niciunul. Portalul PE (§9) e închis până pe 4 ian; nu ține nimic.
