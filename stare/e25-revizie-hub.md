GATA
# Stare: Echipa 25 — revizia hub-ului (`e25-revizie-hub`)

**Actualizat:** 2026-12-24 09:50 (ora României, din `date`) · **de:** sesiunea e25-revizie-hub, a șasea (runda a șasea, nota centrului 24 dec 09:34)

## Acum
- **Runda a șasea gata**, toate trei părțile; nimic schimbat în afara dosarului meu.
- (1) Rândul `- în vigoare:` pentru C-205, C-210, C-211, cu „de ce pleacă” pentru fiecare dintre cele 20 de note; probat pe o clonă: 90.797 → 70.406 de octeți. C-205 (13.369) și C-210 (12.338) rămân peste ținta de 8.000 (rândurile `stare` / `rezultat` și notele lungi).
- (2) Partea 4 refăcută: 9 fișiere + 5 mutate. **Greșeală a mea găsită și reparată:** `propuneri.py` ar fi pus a doua oară ce ai pus la 09:33 (rândurile `telecomanda` din `REGULI.md`, propoziția semnului); acum „DEJA PUS”.
- (3) Trecerea prin stări: 10 stări + 2 semne cu ore de după commit (OS +19 min, sim-d +27, …), 3 sesiuni cu `GATA` sus cât lucrează (cercetaș, sim-b și eu); 5 reguli scurte propuse (6.1–6.5).

## Predat
- PREDARE → centru: `echipa-25/e25-revizie-hub/gata/IN-VIGOARE.md` — rândurile + tabelele; se pune cu `python3 echipa-25/e25-revizie-hub/gata/pune_in_vigoare.py --aplica`, apoi `prag_comenzi.py --aplica`; fără `--aplica` doar arată.
- PREDARE → centru: `echipa-25/e25-revizie-hub/gata/PARTEA-4.md` — diferența întreagă pe hub-ul de la `8b78d05d3`; `propuneri.py --aplica` (a doua rulare = 0 schimbări).
- PREDARE → centru: `echipa-25/e25-revizie-hub/gata/RUNDA-6.md` — stările, butonul `gata/verifica_stari.py` (de copiat în `centru/unelte/verifica-stari`), regulile 6.1–6.5 cu diferența întreagă; se pun doar cerute: `propuneri.py --aplica --doar 6.1,6.2,6.3,6.4,6.5`.
- `gata/CITESTE.md` (rând nou sus), `PREDICTIE.md` (rândul R6), `PROVENIENTA.md`.

## Urmează
- Nimic. Doar dacă centrul lasă o notă nouă la sfârșitul `SARCINA.md`.

## Blocaje
- Niciunul.
