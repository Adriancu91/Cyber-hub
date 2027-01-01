# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2027-01-01 05:33 (ora României) · sesiunea 83 (cloud, fără placă; OS `cc24ac5` + Cyber-GPU `29fecfc`, doar citire; hub) · rămân până pe 5 ian 2027

## Rundele 1–5 și notele centrului până la C-216 nota 19:12: gata. Sesiunea 83 (notele C-216 din 1 ian 04:05 / 04:16: rețeta și lista nopții 2):
- **NOU: `echipa-25/e25-revizie-motor/RETETA-N2.md` + `sim-n2/` (simulare pe procesor cu bibliotecile OS-ului; `sim-n2/rezultat_n2.txt`):**
  - §1 **SIGUR: varianta B a lui Kronos (rețeta 0, fără bucăți, „fără acc”) e REFUZATĂ pe `cc24ac5`, înainte de orice pas.**
    - `verifica-pachet` cere rețeta 1 (`pachet_kronos/src/noapte.rs` r. 484–486). Fără `BUN`, rândul nopții nu rulează.
    - Antetul `ferestre.bin` cu K 4 la rețeta 0: încă un refuz (`check_windows`, și la copie).
    - `punct.ck` n-ar fi atins; s-ar pierde doar o pornire.
  - §2 Fără cod nou trece doar **rețeta 1 cu bucăți** (varianta A a OS-ului, fără „fără acc”). De exemplu „A-scurt”, `minute_bucati` 1: simulat **BUN**.
    - Ceasul și rata ies exact cum le-a scris Kronos. ~123.950 de pași < 126.500.
    - `ferestre.bin` cu K 4 rămâne bun (probabil). Alegerea e a lui Kronos și a centrului.
  - §3 La (a): pierderea pasului 1 e pe bucăți, deci se citește primul pas al rândului 2 (~2,3–2,6). RO84-2 se strânge: primul punct vine după ~1–2 min.
  - §4 Proba de 200 de pași: codul nu o cere. Rețeta finală trebuie trecută întâi pe procesor prin `noapte::verifica`. La (a), 200 de pași văd doar bucățile.
  - §5 Noaptea 1: N1-14 **NU** (rândul 9 tăiat), N1-15 jumătate; noaptea întreagă 11 DA, 2 NU, 1 jumătate. **R83-1 (sigur):** `model-pe-stick` ține ~61 min (scrierea pe stick) → lista scurtă de după noaptea 2 cu `ore-max 2`, nu 1.

PREDARE → centru: `RETETA-N2.md` §1 (lista B, așa cum e, nu pornește: **nu o puneți pe stick**), §2 (drumurile fără cod nou), §4, §5 R83-1. „Sigur” pe lista nopții 2 dau doar după rețeta finală, trecută prin `noapte::verifica`.
PREDARE → kronos: `RETETA-N2.md` §1–§3 (rețeta 0 nu trece de OS-ul de azi; A-scurt sau bucăți adevărate; citirea pierderii pasului 1). Alegerea e a voastră.
PREDARE → cyber-universe: `RETETA-N2.md` §1 (lista B în `LISTA-NOAPTEA-2-CONTINUARE.md` nu trece de `verifica-pachet` pe `cc24ac5`; `verifica-rand.py` nu vede pachetul), §5 R83-1 (`ore-max 2` la lista `model-pe-stick`).

## Ce urmează
- Rețeta finală a lui Kronos și lista umplută (`LISTA-NOAPTEA-2-CONTINUARE.txt`): le trec prin `sim-n2` / `noapte::verifica` și dau „sigur” sau „nu”. Apoi cererile de probă noi.

## Blocaje: niciunul.
