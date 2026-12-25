# PENTRU KRONOS — bucata de Wikipedia a unui pachet nou, cu desfacerea plină (`--plin`) (e25-pachete, 25 dec 2026)

O foaie. Ce e `--plin`: `TABELE-SABLOANE.md` (tabelele ca rânduri de text, șabloanele de valori desfăcute, golurile marcate
`[…]`). Ce rămâne marcat și de ce: `RAMASE.md` §3. Totul e SIMULARE pe procesor; hotărârea de a lega e a ta / a lui Adrian.

## 1. Cum se face bucata (aceleași argumente ca azi, plus `--plin`)
```sh
cargo build --release --offline --bin wiki_nou --bin desface          # crate-ul pachet_kronos, fără dependențe
wiki_nou --plin --arhiva rowiki-20261201-pages-articles.xml.bz2 --sha256-sursa <suma arhivei> \
         --w2-id-titlu w2_id_titlu.tsv [--w2-curat antrenare.txt --w2-curat validare.txt] [--deoparte titluri.txt] \
         [--ferit validare_curata.txt --ferit examen_ec1.json …] --tokenizer bpe_16384.json --iesire wiki_nou_plin
# sau în doi pași, același rezultat: desface --plin <arhiva> > articole_plin.jsonl ; wiki_nou --articole articole_plin.jsonl …
```
Manifestul scrie `"desfacere": "pachet_kronos::plin v1 (TABELE-SABLOANE.md, peste wikitext v1)"`, deci se vede din fișier
cu ce desfacere e făcută bucata. **Din 25 dec 04:30: `plin v2`** — formulele `<math>` / `<chem>` lasă `[…]` (`--formule gol`,
implicit) sau sursa LaTeX (`--formule latex`); doar cele 3.672 de articole cu formule se schimbă (`FORMULE.md`). Felul îl
hotărăști tu cu Adrian. Mai departe nimic nou: simbolurile, bucățile, `index.json`, ferestrele și `reteta.json`
se fac cu aceleași unelte ca azi; `verifica_noapte` înainte de stick.

## 2. Ce se schimbă (MĂSURAT aici, fără filtrele tale: fără deoparte / ferit / W2 curat; doar lista id ⇥ titlu publică)
| bucata `wiki_nou` (articolele care nu sunt în W2) | desfacerea de azi | `--plin` |
|---|---|---|
| texte de antrenare / validare | 103.081 / 1.032 | 103.363 / 1.037 |
| simboluri de antrenare | 62.580.603 | **71.949.169 (+14,97 %)** |
| octeți de antrenare | 205.225.719 | 225.756.112 (+10,0 %) |
| prea scurte (< 300 de litere) / „stricate” | 5.550 / 27 | 4.554 / **736** |
- Cele 709 „stricate” în plus sunt aproape toate tabele de cifre (sub 75 % litere și spații, regula ta din W2; 699 din 727
  verificate au ≥ 10 celule ` | `) — regula lucrează cum trebuie, nu e o greșeală.
- **Numărul de ferestre al unei nopți nu se schimbă**: e `pași × adunare × lot` din rețetă (FORMAT.md §3). Se schimbă locurile
  valide ale grupei Wikipedia (`valide[g]` ≈ simbolurile ei, cu `lungime` = 516): cu ~15 % mai multe la bucata nouă, deci mai
  puține repetări ale aceluiași text. Dacă ponderile amestecului le socotești după mărime, crește și partea Wikipediei.
- Textul: ~60 % din articolele care nu sunt în W2 au cel puțin un `[…]` (mai ales valori din Wikidata: primarul, datele nașterii, „este /
  a fost”). Alegerea ta: (a) le lași `[…]` (modelul învață „aici lipsește ceva”, în loc de frază ciuntită în tăcere);
  (b) scoți frazele cu `[…]`; (c) scoți textele cu `goluri > 0` (rândul din `articole_plin.jsonl` le numără).
- Ce a învățat Kronos până acum (W2, nov. 2023) nu se poate „repara” din copia W2: e deja text turtit. Ar trebui desfăcută din
  nou arhiva din noiembrie 2023 (dacă o mai găsim publică) sau înlocuită cu arhiva din 2026; asta e o hotărâre separată.

## 3. Compararea cinstită A / B
1. **Două pachete care diferă doar prin bucata Wikipedia**: A = desfacerea de azi, B = `--plin`; restul surselor, rețeta
   (straturi, lățime, `lot`, `adunare`, pași, ponderile grupelor), startul și semințele — **aceleași**. Același număr de
   ferestre, deci aceeași putere de calcul. `verifica_noapte` pe amândouă.
2. **Atenție la validare:** `wiki_nou` pune un text la validare după amprenta textului (`amprenta % 100 == 0`). Textul se
   schimbă la `--plin`, deci și care texte ajung la validare (1.032 față de 1.037, nu aceleași). Nu compara A pe validarea lui
   A cu B pe validarea lui B. Măsoară **amândouă** modelele pe **aceleași** mulțimi: (i) validările care nu depind de desfacere
   (W2 validare, celelalte surse, examenele tale); (ii) ambele validări Wikipedia, încrucișat (A și B pe validarea A, A și B pe
   validarea B).
3. **Aceeași unitate:** pierderea pe simbol se compară doar pe același text; pe texte diferite, pe literă (biți / caracter).
4. **Cel puțin două semințe** pe braț dacă se poate (diferența așteptată e mică: Wikipedia nouă e o parte mică din pachet);
   o diferență sub împrăștierea dintre semințe = „nu se vede”, nu „B e mai bun”.
5. Dacă vrei să vezi doar efectul golurilor: un braț C = B fără frazele cu `[…]` (varianta b de mai sus).
