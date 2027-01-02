# Rețeta `perechi-ro` v0.1 — numărătoarea perechilor (C-220; Î101 „da la toate”, nota centrului 2 ian 10:01)

Scrisă de sesiunea `biblioteca`, 2 ian 2027, ~13:10 (tura a șaptezeci și doua). Propunerea pe hârtie: `PROPUNERE.md`.
**v0.1 doar numără** (cerut de centru): nu scrie nicio pereche, niciun text. Raftul rămâne „numărat”, nu „gata”, până citește
Adrian proba de 30 (5 ian). Raftul **nu se adună la „scris de oameni”** (e același text a doua oară, în altă formă).

## 1. Unealta: `biblioteca/unelte/perechi_ro` 0.1.0
Rust `no_std + alloc`, fără dependențe din afară (folosește doar `numara_domenii` al nostru, pentru regulile 1–5 ale raftului
Wikipedia și citirea JSONL). Regulile, scrise în capul lui `src/lib.rs`, aceleași la fiecare rulare:
- **Definiții D1–D6** (cum au fost aprobate): prima frază a primului paragraf; începe cu titlul fără paranteza de la sfârșit;
  după titlu cel mult o paranteză **sau** o apoziție (≤ 12 cuvinte), apoi „este” / „sunt”; 6–60 de cuvinte; fără `[…]`, fără
  „se poate referi la”, fără „Listă de”. Întrebarea „Ce este X?” / „Ce sunt X?” (2 cuvinte de tipar); răspunsul = fraza, neschimbată.
  Doar articolele numărate la total de `numara_domenii` (fără `AFARA_AUTOMAT`, fără `IN_VIATA`, ≥ 300 de caractere, pe D01–D09).
- **Proverbe P1–P4:** doar pagina „Proverbe românești”, doar cu explicație, fără `[…]`; „Ce înseamnă proverbul «P»?” (3 cuvinte
  de tipar; P fără un singur „.” de la sfârșit); răspunsul = explicația, neschimbată.
- **Teatru T1–T7:** rândurile de scenă închid scena; rândul de vorbitor = un nume cu litere mari înaintea lui `:` / `(` sau singur
  pe rând (două așezări găsite în cele 28 de piese: „NUME: replică” și „NUME” pe rând separat); se scot numele, didascaliile
  dintre paranteze și linia de dialog de la început; perechi fără suprapunere, în aceeași scenă, vorbitori diferiți, replici de
  1–80 de cuvinte; piesa cu acoperire sub 80 % iese întreagă. Fără tipar: întrebarea e replica omului.
- **Două lărgiri doar numărate** (nu intră; hotărăște centrul, **Î102**): D2b titlul fără precizarea de după virgulă
  („Mlăceni, Vâlcea” → „Mlăceni”); D3b o paranteză **și** apoi o apoziție.
- **Teste:** 11 (`tests/perechi.rs`, texte inventate de noi) + martorul în Python `tests/martor.py`, scris separat: pe cele trei
  intrări de la §3 dă **aceleași numere, cheie cu cheie (0 diferențe)**. `examples/arata.rs` tipărește perechile doar pentru
  citirea probei în afara hub-ului; nu se rulează pe TUF.

## 2. Pașii pe TUF (Laboratorul; prioritate mică, un fir, fără rețea, ~2 minute SOCOTIT; o singură sarcină grea odată)
```sh
B=<hub>/biblioteca; W=<dosarul wiki_nou plin>; D=~/laborator-sim/wiki-nou; R=~/biblioteca-kronos/wikipedia-ro
S=<dosarul bibliotecii>/wikisource-ro-20261201; P=<ieșirea `proverbe` a Wikicitatului, cea mutată la rândul 5 din LISTA.tsv>
sha256sum $D/articole_plin_v7.jsonl $R/rafturi-fdc52ada/rafturi.tsv $B/potrivire/domenii_c219.tsv $S/raft/curat.jsonl \
  $P/proverbe.jsonl $B/retete/perechi-ro/piese.tsv
(cd $B/unelte/perechi_ro && cargo build --release --offline -q && cargo test --release --offline -q)
mkdir -p ~/biblioteca-kronos/perechi-ro/numarare-20270102
nice -n 19 $B/unelte/perechi_ro/target/release/perechi_ro \
  --articole $D/articole_plin_v7.jsonl --rafturi $R/rafturi-fdc52ada/rafturi.tsv --domenii $B/potrivire/domenii_c219.tsv \
  --proverbe $P/proverbe.jsonl --texte $S/raft/curat.jsonl --piese $B/retete/perechi-ro/piese.tsv \
  > ~/biblioteca-kronos/perechi-ro/numarare-20270102/numaratori.json
python3 -I $B/unelte/perechi_ro/tests/martor.py <aceleași argumente> > /tmp/martor.json   # al doilea cititor al numerelor
```
**În hub vine doar** `numaratori.json` (numere și id-uri de piese), în `laborator-tuf/biblioteca/perechi-ro/numarare-20270102/`,
plus sumele de mai sus și comparația cu martorul: fiecare număr scris de martor trebuie să fie la fel în `numaratori.json`
(comparate cu `json.load`, cheie cu cheie; martorul scrie doar o parte din cheile pieselor).

## 3. Ce am măsurat eu pe copiile publice (MĂSURAT; în afara hub-ului, nepăstrat; nimic adus pe TUF)
| parte | intrarea mea | ce a ieșit |
|---|---|---|
| teatru | `texte_vechi` pe `rowikisource-20261201` (SHA-256 `485baae8…`, aceeași arhivă ca la B3), **fără** `curata_texte` | 28 de piese; **27 intră** (Hamlet: pagina e o listă de traduceri, acoperire 0); **7.639 de perechi**, 1.838 cu „?”; 87.732 + 90.743 = **178.475 de cuvinte** |
| proverbe | `proverbe` pe `rowikiquote-20261201` (SHA-1 `48f220b2…`) | 1.145 pe pagină, **501 perechi** (cum s-a măsurat la raft); 4.640 de cuvinte în întrebări (1.503 de tipar) + 2.544 în răspunsuri |
| definiții | `desface --plin` pe 25 de fluxuri bz2 din `rowiki-20261201`, alese după SHA-256 („20270102b⇥nr”): 941 de articole, 715 ≥ 300 de caractere; **fără filtrul raftului** (`rafturi.tsv` e doar pe TUF) | **208 perechi (29,1 % din 715)**; afară: cu titlul nepotrivit 279 (**D2b ar aduce 141**, aproape toate „Sat, Județ”), `[…]` în frază 142, fără „este / sunt” 71 (D3b: 1), fără frază 10, liste 5; ~24,6 cuvinte pe răspuns |

**Predicția pentru TUF (scrisă înainte):** definiții **25.000–50.000** de perechi (~29 % din ~125.000 de articole fără biografii,
SOCOTIT; **mai puțin decât 60.000–100.000 din propunere**: acolo socoteam pe wikitext, iar după desfacere 20 % din primele
fraze au `[…]` și 20 % au titlul cu virgulă), ~0,6–1,2 mil. de cuvinte în răspunsuri; proverbe **501**; teatru **7.500–7.700**
(textul raftului trece prin `curata_texte`, care schimbă doar litere și semne, nu rânduri; piesele scoase de regula celor 70 de ani
apar cu `"lipsa": true`).

## 4. Proba mea (30 luate după SHA-256 al rândului, sămânța scrisă înainte; citite de mine în copiile publice)
- **Teatru, proba 1** (sămânța `20270102t`): 28 curate · **2 cu resturi**: într-un cântec de cor, rândurile de vorbitor
  „BALTAG — ZULNIA” și „… - SOTIR și CORUL” nu erau prinse și rămâneau în replică; într-o replică, un rând care pare nota
  editorului la o vorbă latinească (*Răzvan și Vidra*; rămâne, e în textul paginii). **Am îndreptat regula T2** (numele poate avea
  `—` `–` și „și” / „cu” între două nume) și am repetat: **proba 2** (`20270102u`): **29 curate · 1 în altă limbă** (replici în
  franceză, scrise așa de autor, *Chirița în provincie*) · 0 cu nume rămase · 0 didascalii rămase · 0 replici amestecate. **29 / 30.**
- **Proverbe** (`20270102p`): **27 potrivite** · 2 cu „explicația” care nu e tâlc (o continuare a proverbului; un loc: „în
  bostănărie”) · **1 proverb vulgar** (conținut pentru adulți, punctul 3) → **Î102 (3)**. **27 / 30 = 90 %**, la limită.
- **Definiții** (`20270102d`, pe proba fără filtrul raftului): **30 / 30 cu text neschimbat și frază de definiție**; de știut: 1
  despre un om în viață (pe TUF iese prin `IN_VIATA`) și deci „Ce este …?” despre un om; 1 „este situat la …” (loc, nu definiție);
  **21 / 30 sunt cioturi de tipar** (arii protejate cehe, orașe slovace, plante): pe TUF multe ies prin `AFARA_AUTOMAT`, restul se
  văd pe domeniu (D05) în numărătoare.
- Proba de 30 pentru Adrian (10 definiții, 10 proverbe, 10 perechi de teatru) o scrie v0.2, după numărătoarea de pe TUF și Î102.

## 5. Atribuirea (ce cere licența, lângă date)
Definițiile: Wikipedia RO, CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`), ca la raft. Proverbele: Wikicitat RO,
CC BY-SA 4.0. Teatrul: Wikisource RO, CC BY-SA 4.0 pentru pagini, operele în domeniul public (regula celor 70 de ani).
Eticheta raftului: „perechi așezate de un program din text scris de oameni (textul neschimbat; întrebarea = replica dinainte
sau un tipar fix)”.
