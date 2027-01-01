# compara_chat — numără greșelile lui Kronos din discuțiile îndreptate de Adrian

**0.3.0 (sesiunea `biblioteca`, 1 ian 2027, C-220 D): forma ferestrei din OS.** Fișierul îndreptat al ferestrei are doar
perechile hotărâte. Reguli noi, scrise în `FORMA.md` înainte de cod: **CK2** (aceeași întrebare de mai multe ori: întâi
perechea cu același răspuns), **CK3** (paza etichetei: un rând cu răspunsul întocmai ca unul al lui Kronos din discuție merge
mereu la `kronos-primit.jsonl`), **RH** (`rata_pe_hotarate`, `lipsa_din_indreptat`) și **C** (`cuvinte_raft`: ale lui Adrian,
ale lui Kronos neschimbate). Felurile și `rata_greselilor` rămân cele din 0.1.0. 26 de teste (`t23`–`t26` noi; `t22`
schimbat la CK3: în 0.2.0 trei răspunsuri ale lui Kronos sub întrebări noi ieșeau „scrise de Adrian”).

**Copia bibliotecii, 0.2.0 (sesiunea `biblioteca`, 28 dec 2026, ~19:45).** Luată în primire din
`echipa-25/e25-chat-unelte/compara_chat` (0.1.0; 20 de teste trecute aici, din nou) și mutată aici, la cererea predării.
Singura schimbare: regula **CK1** (în `FORMA.md`, la sfârșit) — o pereche adăugată de Adrian care poartă **întocmai
răspunsul lui Kronos** dintr-o pereche scoasă (Adrian a schimbat mult doar întrebarea) merge în `kronos-primit.jsonl`,
cu eticheta lui Kronos, nu în `adrian-scris.jsonl`. Felul perechilor și rata greșelilor rămân cele din 0.1.0.
22 de teste (2 noi, `t21`, `t22`). Rețeta: `biblioteca/retete/chat-kronos/RETETA.md`; fișa: `biblioteca/rafturi/chat-kronos.md`.

Făcută de sesiunea temporară `e25-chat-unelte` (28 dec 2026), după decizia lui Adrian din 28 dec, 19:07: el vorbește
cu Kronos, discuția se salvează, **el** o verifică și o îndreaptă. Unealta doar **compară și numără**: nu alege și nu
judecă textul. Tot ce e aici a fost încercat doar ca SIMULARE pe procesor, pe texte inventate.

## Pe scurt, pentru Adrian
1. Programul din OS scoate discuția ca fișier text: `Întrebare: …` și, pe rândul următor, `Răspuns: …`.
2. Faci o **copie** a fișierului și lucrezi doar pe copie:
   - răspunsul e bun → îl lași cum e;
   - răspunsul e greșit → îl rescrii tu (sau ștergi toată perechea, sau lași `Răspuns:` gol);
   - vrei ceva în plus → adaugi perechi noi. Poți și muta perechi.
   - Întrebarea las-o cum e (dacă o schimbi mult, programul o vede ca pe o pereche scoasă și una nouă).
3. Programul compară cele două fișiere și îți scrie `raport.txt`: câte ai lăsat, câte ai îndreptat, câte ai scos,
   câte ai adăugat și **rata greșelilor** = (îndreptate + scoase) / (lăsate + îndreptate + scoase).
   Nu e nicio muncă în plus pentru tine: greșelile se numără din ce ai schimbat.

## Cum se rulează (pe calculatorul lui Adrian, lângă fișiere)
```
cargo build --release
target/release/compara_chat --original <discutia-scoasa.txt> --indreptat <copia-indreptata.txt> --iesire <dosar>
```
Cod 0 = a mers; cod 1 = eroare spusă pe ecran (fișier lipsă, fișier care nu e text UTF-8). Nu sare nimic pe tăcute.

## Ce scrie în dosarul de ieșire
| Fișier | Ce are | Unde poate merge |
|---|---|---|
| `numaratori.json` | doar numere și sume SHA-256 | **singurul** care poate urca în hub |
| `raport.txt` | numerele + fiecare pereche doar cu numărul ei (niciun cuvânt din text) | la Adrian |
| `kronos-primit.jsonl` | perechile lăsate; eticheta „răspuns al lui Kronos, primit de Adrian” | doar pe TUF |
| `adrian-scris.jsonl` | perechile îndreptate și adăugate; eticheta „răspuns scris de Adrian” | doar pe TUF |

Un rând din `.jsonl`: `{"eticheta","fel","nr_original","nr_indreptat","discutie","intrebare","raspuns"}`.
`fel` = `lasat` / `indreptat` / `adaugat`; `nr_original` = a câta pereche din discuția scoasă (`null` la cele
adăugate); `nr_indreptat` = a câta din fișierul lui Adrian; `discutie` = a câta discuție din fișierul lui (perechile
dintre două linii goale), ca biblioteca să le poată pune la loc una sub alta. Textul e cel din fișierul lui Adrian,
după normalizarea N (ș ț cu virgulă, un singur spațiu); niciun cuvânt nu e schimbat.
Răspunsurile scoase de Adrian nu ajung în niciun fișier de ieșire.

## Regulile de numărat
Sunt în `FORMA.md` (scrise înainte de cod): normalizarea N, potrivirea întocmai P1, potrivirea „aproape” P2
(cel mult un sfert din cuvintele întrebării schimbate; se numără separat), ce înseamnă lăsată / îndreptată / scoasă /
adăugată / mutată, cum se numără cuvintele schimbate (cel mai lung șir comun de cuvinte).

## Testele
`cargo test` — 26 de teste (20 din 0.1.0 + `t21`, `t22` pentru CK1 + `t23`–`t26` pentru 0.3.0), toate pe texte inventate: pereche mutată (una și două), întrebare ușor schimbată,
întrebare schimbată mult, răspuns gol (patru feluri), diacritice cu sedilă, fișier fără nicio schimbare, fișier gol
(trei feluri), spații / BOM / rânduri de Windows, aceeași întrebare de două ori, cuvinte schimbate numărate de mână,
etichetele și cele două JSONL, raportul fără text, titlu și răspuns pe mai multe rânduri, ghilimele în JSONL,
programul întreg (aceeași ieșire la octet la două rulări, cod 1 la fișier lipsă sau stricat), SHA-256 cu valorile
din standard.

## Ce nu face și ce e de știut
- Nu spune dacă un răspuns e bun sau rău și nu alege nimic: felul fiecărei perechi vine doar din ce a schimbat Adrian.
- Nu caută date despre oameni în text: asta o face `primire_text`, la intrarea pe raft.
- P2 poate lega două întrebări diferite care seamănă foarte mult (de pildă aceeași întrebare despre două luni
  diferite). Raportul le arată mereu cu „întrebarea ușor schimbată”, ca Adrian să le poată vedea.
- Un răspuns îndreptat doar la ş → ș sau la spații se numără „lăsat”.
- Literele scrise ca literă + semn lipit (alt fel de codare a diacriticelor) nu sunt aduse la aceeași formă;
  sfârșiturile de rând vechi de Mac (doar CR) nu sunt primite.
- Forma fișierului scris de fereastra OS (P6-735, `integrare/cyber-universe/C-220/RASPUNS-A.md`) se citește fără nicio schimbare
  la `citeste`: titlul e un „rând în afara perechilor”. Numele fișierelor și titlurile le verifică rețeta (`verifica.sh`).
- `fel` în `.jsonl` poate fi și `indreptat_raspuns_din_chat` (CK3), tot în `kronos-primit.jsonl`.
- Biblioteca folosește `no_std + alloc`; programul (`src/bin`) folosește `std` doar pentru fișiere. Fără dependențe.
