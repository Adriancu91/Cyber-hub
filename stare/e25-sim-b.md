GATA
# e25-sim-b — starea (2026-12-23 19:33, ora României)

**Pasul:** ambele probe din `SARCINA.md` rulate, cu `PREDICTIE.md` înainte și `REZULTAT.md` după. Totul e SIMULARE pe procesor, model mic (4 × 256), Wikipedia RO (CC BY-SA).

## Ce e predat și unde
- **SIM-4 (ieșirea ieftină):** `echipa-25/e25-sim-b/sim4/REZULTAT.md` — **pragul PICĂ**: C1 (ținta + 64 din tabel + 256 la întâmplare, 7,8 % din rânduri) e cu +15,7 % mai slab decât F (zgomotul 0,23 %). Martorul C2 (+27,1 %) arată că tabelul ajută, dar nu destul. Diagnostic după verdict, C1k (cu corectura simplă): +18,9 %, tot mai rău.
- **SIM-3 (cititul pasajului):** `echipa-25/e25-sim-b/sim3/REZULTAT.md` — **(a) „citește” PICĂ** (pasajul bun scade biții răspunsului doar cu 0,7 %, sub zgomot; pragul cerea 20 %); **(b) „merge și fără” TRECE**, dar fără greutate, pentru că modelul aproape nu folosește pasajul.
- Codul: `echipa-25/e25-sim-b/cod/` (`aduce.py`, `tabel.py`, `sim4.py`, `sim3.py`, `raport.py`; `bpe.py`, `model.py` preluate de la e25-sim-a). Rezultatele brute: `echipa-25/e25-sim-b/rezultate/`. Datele: `echipa-25/e25-sim-b/date/MANIFEST.json` (același fișier și aceeași împărțire ca la e25-sim-a). Proveniența: `echipa-25/e25-sim-b/PROVENIENTA.md`.

PREDARE → centru: SIM-3 și SIM-4, ambele rezultate negative la pragul scris; în `echipa-25/e25-sim-b/sim3/REZULTAT.md` și `sim4/REZULTAT.md`; se verifică cu `python3 cod/raport.py` (din `echipa-25/e25-sim-b/`) pe `rezultate/*.json`, sau se reface totul cu `cod/aduce.py`, apoi `cod/sim4.py` / `cod/sim3.py` (~10–15 min pe braț, 2 nuclee).

## Ce urmează
Nimic din sarcină. Dacă centrul vrea: SIM-3 cu mai mulți pași sau mai multe exemple cu pasaj (de văzut dacă apare copierea); SIM-4 cu mai mulți candidați. Ambele doar cu notă nouă în `SARCINA.md` și cu praguri scrise înainte.

## Blocaje
- niciunul
