GATA
# e25-sim-a — starea (2026-12-25 00:25, ora României)

**Pasul:** gata toți pașii din `SARCINA.md`: SIM-1, SIM-2, SIM-2b, SIM-R, SIM-N, SIM-R2, SIM-Z, SIM-R3, SIM-1b, SIM-K (23–24 dec) și acum
**SIM-R4 („o felie sau două”)**, cu citirea confirmată de centru la 21:29. Totul e SIMULARE pe procesor, pe modele mici.

## Ce e predat și unde (`echipa-25/e25-sim-a/`)
- SIM-1 … SIM-K: `sim1/`, `sim2/`, `sim2b/`, `simR/`, `simN/`, `simR2/`, `simZ/`, `simR3/`, `sim1b/`, `simK/` (`REZULTAT.md` în fiecare).
- **SIM-R4:** `simR4/PREDICTIE.md` (în hub la 22:49, înaintea cifrelor), `simR4/REZULTAT.md`; cifrele `rezultate/simR4/` (p-s1, p-s2,
  f4-s2, paza-f16-s1); cod `cod/lantR4.sh`, `cod/analizaR4.py` (brațele cu `cod/simR2.py` neschimbat).
  Brațul nou p = aceeași felie de 1×, doar 2,5 % din poziții, 4 treceri. Din câștigul felie de 4× față de nicio felie (−0,626 pe
  conversația nevăzută): **74 % e prezența** (p), **26 % textul nou**. Pe aceiași 7,5 % de poziții: încă 12 treceri prin același text
  (Kronos azi) −0,050, text nou −0,162 (de ~3 ori mai mult); ambele peste prag (0,022). Câștigul repetării scade pe drum (−0,165 la
  pasul 1.000, −0,058 la 3.800). Paza: f16-s1 refăcut pe mașina nouă dă aceleași cifre la bit.
- PREDARE → centru: SIM-R4 în `simR4/REZULTAT.md`; se verifică cu `python3 cod/analizaR4.py` (citește doar json-urile, fără date sau
  modele); refacerea e la sfârșitul lui `REZULTAT.md`.

## Ce urmează
Nimic din `SARCINA.md`. Aștept o notă nouă a centrului; altfel sesiunea se închide luni, 28 dec, 20:00.

## Blocaje
- Niciunul.
