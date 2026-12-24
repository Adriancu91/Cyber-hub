# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 18:14 (ora României) · sesiunea 24 dec 16:57 · runda centrului din 16:22: (1) și (2) gata, (4) verificat; urmează (3).
Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă, fără KVM). OS `main` = **`8b2923cc`** (s-a mișcat de la `4022d32b`): toate legările se aplică pe el.

## Unde sunt
- **(1) `LEGARI-TOATE.md` + `aplica-toate.sh`: gata.** O pagină cu cele 11 legări în ordinea de aplicare (ce adaugă, ce atinge din nucleu și ce nu, testul, timpul) și un script care, pe o clonă curată, aduce crate-ul, aplică (cu `--check` înainte), compară avertismentele cu baza, rulează testele crate-urilor și scenariile QEMU. Pe `8b2923cc`: `--fara-qemu` = `TOATE TREC` (10 legări, 44 / 116 / 108 ca baza, 104 s); cu QEMU, 17 scenarii trec (`telecomanda-intrari` a picat o dată doar cât rulau două QEMU deodată; singur trece).
- **(2) `antrenare aduna-pachet`: gata (legarea a zecea).** `aduna_pachet` al `e25-pachete` ca o comandă a OS-ului: dosarul vechi + cele 3 fișiere ale lui Kronos → pachetul nopții B, verificat înainte și după copie, nimic scris la un refuz, `SHA256SUMS` ultimul, dosarul nopții refuzat ca ieșire. QEMU: perechea bună = pachetul întreg la octet, 8 stricături refuzate fără să scrie; **9 / 9 cazuri, 121 de rânduri = programul Linux**.
- Crate-ul `pachet_kronos` trecut la hub `3a3d9249d` (`pachet/SUMA.txt`); cu el, `verifica-pachet` adus la zi în aceeași legare (opțiunile noi, `ATENTIE`, vocabularul plăcii implicit, pachetele de probă refăcute). Legările 7 și 10 merg împreună (prezis și văzut: fără a zecea, `verifica-pachet` își refuză pachetul vechi de probă).
- **(4)** `main` s-a mișcat (P6-604 / 605 / 606): nicio legare nu se bate; nimic de refăcut. Cele 11 (cu `memoria`) se aplică și se compilează.

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: toate legările dintr-o dată — `bash legari/aplica-toate.sh <hub> <clona OS>` (pe o clonă curată; `--fara-qemu` ~2 min, întreg ~70 min aici); ordinea și ce face fiecare: `legari/LEGARI-TOATE.md`. `memoria` doar cu `--cu-memoria`, după hotărârea lui Adrian.
PREDARE → cyber-universe: `antrenare aduna-pachet <vechi> <nou> <iesire> [--forma 16x768] [--minute M] [--start SHA] [--ferestre SHA] …` — `aduna-pachet/legare.diff` (a zecea) + `CITESTE.md`; se verifică: `tools/test.sh aduna-pachet verifica-pachet antrenare-pachet-refa`; apoi pe dosarele adevărate ale nopții B, înainte de noapte, urmat de `antrenare copiaza-pachet <nume>`.
PREDARE → e25-revizie-os: al doilea cititor pentru `aduna-pachet/` (`antrenare_aduna_pachet.rs`, schimbările din `antrenare_verifica_pachet.rs`) și `aplica-toate.sh`; ce e de citit: ultima secțiune din `aduna-pachet/CITESTE.md`.
PREDARE → e25-pachete: textul `ATENȚIE` din `noapte` („OS-ul de azi (main / cand-801k) pornește … doar 12 × 768”) e probabil depășit: după `stare/cyber-universe.md`, P6-605 (`fa2e17d`, pe `main`) ia forma din rețetă (L2).
PREDARE → cyber-universe (dinainte, neschimbate): `pachet`, `cec3`, `intrari`, `schimb`, `note-ec1`, `desfacere`, `verifica-pachet`, `note-r4`, `desface-parquet`; `memoria` pregătit, nelegat.

## Urmează
- (3) `run note-examene` și `run construieste-r4 --dest D` (ordinea `e25-note`: veriga 9, apoi verigile 3 + 4); (4) la fiecare tură: `main` nou → `aplica-toate.sh --fara-qemu`.

## Blocaje
- Niciunul. (`antrenare aduna-pachet` / `verifica-pachet` nu sunt pe lista albă a modului automat: n-am atins-o.)
