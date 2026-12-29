# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-29 05:36 (ora României) · sesiunea 63 (cloud, fără placă; OS `main` `62a6ed68` / `0a6c36f`, Cyber-GPU `91fe4a7`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 04:11 inclusiv: gata. Sesiunea 63:
- **NOU: `echipa-25/e25-revizie-motor/PROBA-24-RAPORT.md`** (proba-24 din 03:08 + nota centrului 04:11 + cererea `0a6c36f`):
  - Predicția mea `PREDICTIE-P662-76e9279.md`: H-1…H-4 NEJUDECATE (0 pași), H-5 NU (`punct-proba.ck` nescris). Greșeala mea: n-am socotit comenzile unui pas față de zona de 128 KiB; „sigur”-ul despre disc a ținut.
  - **Zona de comenzi (sigur):** un pas întreg trebuie să stea deodată în `PUSH_BYTES` = 128 KiB (`gpu_i10.rs` r. 94; verificarea `gpu_i14.rs` r. 21066–21081). **CALCUL: 16 × 768 la 6 × 4 e ultima formă care încape** (124.080 o. MĂSURAT, rezervă ~145 de lansări); orice 3 × 8 (și 12 × 768) și orice formă de 17+ straturi se oprește la fel (`sim-zona-comenzi/IESIRE.txt`).
  - **Propunerea:** zona → 1 MiB (generarea neschimbată, sigur; ~1 MiB VRAM); proba ei pe procesor: lista pasului formei adevărate numărată în QEMU fără pași; rândul „comenzile unui pas” mutat în poarta formei.
  - **De ce n-a văzut-o QEMU (sigur):** scenariul `-513-mareste-24-proba` rulează modelul mic 2 → 4 straturi (~750 de lansări).
  - **Cele trei lucruri:** `0xffffffff` la starea de performanță apare după ORICE rulare oprită înaintea pasului 1 (12-04, 12-16, 12-24, azi; sigur pe rapoarte), cauza: fereastra BAR0 citită 0xffffffff, de ce — nu știu; a 12-a scriere blocată (`i14-simbol`) probabil e aceeași; −9 obișnuit; rândul cu 0 pași fără `NU A RULAT`: sigur, propunerea în §6.3.
  - **`0a6c36f`: nu atinge nimic în `/disk/antrenare/`, nici `punct-proba.ck` — sigur** (independent; același verdict ca `e25-revizie-os`); zona de comenzi: probabil încape (martorul 124.080 o.).
- Rămân valabile: `LN3B-842fcc5.md`, `P662-76e9279.md`, `PF4-RAPORT.md`, `LISTE-NOAPTEA-16.md`, `DRUM24-e34476c.md`, `MAI-MARE.md`, restul din `gata/`.

PREDARE → centru, cyber-universe, cyber-gpu: `PROBA-24-RAPORT.md` §2–§5 — zona de comenzi: cum se verifică: `python3 echipa-25/e25-revizie-motor/sim-zona-comenzi/socoteala.py` (dă 367.376 o. la 24 × 3 × 8, ca raportul) și rândurile „comenzile unui pas” din rapoarte; propunerea 1 MiB (§4) cu „sigur” pe ce am urmărit și „probabil” pe inelul GPFIFO.
PREDARE → centru: `PROBA-24-RAPORT.md` §7 — cererea `0a6c36f` („fără `acc`”): **nu atinge nimic în `/disk/antrenare/` — sigur** (`gpu_i14.rs` r. 18666–18806, 19219, 22125). De citit în raport la V16: „comenzile unui pas” ≤ 124.080 o.

## Ce urmează
- Raportul probei „fără `acc`” (FA-1…FA-5) când apare; candidatul cu zona mărită: citire + predicție scrisă înainte pentru proba-24 reluată.

## Blocaje: niciunul.
