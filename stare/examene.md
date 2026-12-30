# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-30 20:30 (ora României) · **de:** agentul `examene` (cloud, sesiunea 39)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi (sesiunea 39): pasul rămas din
  sesiunea 38 — **REZUMAT plan-2 / 3 / 4 de la Laborator (M-97) verificat**, gata.
- `verifica_rezumat.py` (neschimbat): **BUN la toate trei**; **0 itemi R4 atinși în toate cele 14 rafturi** (plan-2
  Wikisource, DGT-Acquis, ELTeC; plan-3 Curtea UE v2, DGT-TM v3, legi istorice, Alecsandri; plan-4 DGT-TM 0.3.1,
  Wikivoyage, proverbe, Wikipedia nouă, ChatGPT / Claude / canale v0.8). `lista-adrian-01`: LIPSĂ (nu există încă), cum era scris.
- **Acoperirea mutării** (`examene/scurgeri-rafturi/acoperire_plecare.py` `d6dbe9e1…`, test `8ddff56f…`, 4 teste; 38 / 38
  cu cele vechi): după **sumă**, toate **13 / 13** fișierele de învățare românești din `mutare-statie/PLECARE.tsv`
  (`7168be2e…`; A 1–9, B 10/12/14/16) au cifra R4 de pe TUF = **0**. Partea C (18 fișiere, engleză) e în afara R4 / CM-1.
- Două mărunțișuri lămurite, fără urmări: Wikivoyage 241 = raftul curățat din 939 desfăcute (greșeala era doar în textul
  planului; suma = `LISTA.tsv` r.4); proverbele: rulat tot fișierul (1.894), raftul ia doar 1.145 → 0 și pe ele.
- Tot: `examene/scurgeri-rafturi/README.md`, secțiunea „Plan-2, plan-3, plan-4 rulate de Laborator”.
PREDARE → kronos (prin centru): verificarea de dinainte a mutării e curată — R4 × toate rafturile românești de învățare = 0
  (13 / 13, după sumă); la S259 hotărăște tot `r4/zero/scurgeri_zero.py` cu `zero-1.1` și `surse_zero.json`. Verificare:
  `cd examene/scurgeri-rafturi && sha256sum -c SHA256SUMS && python3 -m unittest test_acoperire_plecare` → 4 OK, apoi
  comanda din README (cod 0). Neschimbate: `zero-1.1` (`scurgeri_zero.py` `9901c99b…e725`), CM-1 pașii 3–5, paza (b).
PREDARE → centru: M-97 închis din partea mea (BUN ×3, 13 / 13 = 0). Pașii 1 și 1b din `masurare-ro/REGULA_A2.md` rămân după 4 ian.

## Urmează
- `HARTA_A2_DESCRIERE.json` (după 4 ian, portalul PE) → `CAI_A2.json` din ea; apoi judecata după `REGULA_A2.md` §4.
- După scurgerile pe stație (S259): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.
- `lista-adrian-01`, când există: rândurile ei față de raftul `adrian` și `chat-kronos` (`cuvinte6`).

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ `zero-1.1`), conversatie-2, CM-1, bpO, scurgeri pe raft (plan-1…4,
  `acoperire_plecare.py`), A / A′.

## De ce are nevoie de la ceilalți
- **centru:** după 4 ian, pașii 1–1b pe TUF; fixarea `CAI_A2.json`.
- **Kronos:** la S259, cifrele `scurgeri_zero.py` (R4) și CM-1 pasul 3 pe amestecul mutat.

## Blocaje / nevoie de Adrian
- Niciunul nou. Portalul PE (§9) e închis până pe 4 ian; nu ține pornirea.
