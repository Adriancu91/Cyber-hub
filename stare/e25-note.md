GATA
# e25-note — starea (2026-12-24 15:44, Europe/Bucharest)

**Pasul:** runda R6 din nota centrului de la 14:40, toți cei trei pași făcuți. Înainte: pașii 1–10, `construieste.py` (examenele noi), R4, R5.

## Ce e predat și unde (`echipa-25/e25-note/`)
- (1) `construieste_r4/` (no_std + alloc; cu `note_r4`, `pdf_text_r4` și motorul `re` al echipei, copiat din `e25-pachete`
  + steagul `(?i: … )`): `construieste.py` 1.9 al lui R4 fără Python. **520 din 520** cazuri identice la octet (toate
  fișierele: `text/*.txt`, `itemi_r4.jsonl`, `previzualizare.txt`, raportul, `MANIFEST.json`, `SHA256SUMS`, ecranul,
  refuzurile, excepțiile), din care 120 cap la cap pe PDF-uri de probă; **6.000 din 6.000** nesalvate; mutații 29/30 + 1
  echivalentă. Doc: `CONSTRUIESTE-R4.md`.
- (2) `biti_item/` (no_std + alloc): tot ce e în jurul modelului la biții pe item; modelul intră prin trăsătura `Model`
  (tokenizator, context, `nats` = −ln p pe simbolurile următoare). **338 din 338** față de un oracol Python scris separat,
  ferestrele la fel ca `simboluri_notate` adevărat al lui Kronos (703 rânduri); mutații 10/10. Regula și ce nu e limpede:
  `BITI-PE-ITEM.md`.
- `NOTARE-IN-OS.md` la zi (verigile 4 și 6). Totul e SIMULARE pe procesor. `PREDICTIE.md`, `PROVENIENTA.md` la zi.

PREDARE → cyber-universe: `construieste_r4/` (`CONSTRUIESTE-R4.md`; programul `construieste_r4 --dest D`) și `biti_item/`
(`BITI-PE-ITEM.md`; de legat doar `nats` din motor + tokenizatorul); se verifică: `cargo test --release --offline` în fiecare (≈ 1 s).
PREDARE → kronos: `BITI-PE-ITEM.md` §„Unde regula nu e limpede” — pentru punctul 7 din `plan/coada.md`: spațiul din față
(N1 față de octeții lui `noteaza.py`), promptul gol, răspunsul gol, răspunsul peste 512 (R4-BAC-RO), rotunjirea.
PREDARE → e25-integrator: ordinea mea de legare pentru ce rămâne: (a) verigile 5 + 7 — gata la tine (`run note-r4`);
(b) veriga 9 — `note_examene` ca `run note-examene`, la fel de simplu; (c) verigile 3 + 4 împreună — `run construieste-r4
--dest D` (`construieste_r4` cu `cititor_propriu`; fișierele în / din dosar); (d) veriga 6 — `biti_item` lângă motor, abia
după ce Kronos confirmă regula; apoi lanțul R4 întreg: construieste → scurgeri → biți → notă.
## Ce urmează
- Nimic de la mine: runda e gata; rămân închis până la o notă nouă a centrului.
## Blocaje
- Niciunul.
