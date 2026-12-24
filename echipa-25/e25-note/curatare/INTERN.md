# Semnul `INTERN` prin program? — măsurătoare și propunere (e25-note, runda R8, pasul 4; 24 dec 2026)

**Doar măsurătoare și propunere. Hotărârea e a lui `biblioteca`.** SIMULARE pe procesor; niciun text din surse în hub.

## Ce am măsurat
`unelte/masura_intern.py` caută două feluri de urme (lista întreagă e în program):
- **(a) legături și marcaj de wiki:** un spațiu de nume urmat de `:` și de un semn lipit (`Wikipedia:`, `WP:`, `Utilizator:`,
  `Discuție:`, `Format:`, `Special:`, `Categorie:`, `Fișier:`, `Portal:` …), `[[`, `{{`, `~~~~`;
- **(b) cuvinte de lucru ale site-ului:** 50 de începuturi de cuvânt (articol, pagin-, administr-, șter-, redirec-, format,
  categori-, utilizat-, notabil-, surs-, vandal-, bloc-, protej-, reveni-, robot, wiki, ciot, consens, vot, arhiv- …); un
  cuvânt numără o singură rădăcină, cea mai lungă.

Două probe:
1. **Exemple inventate de mine** (`unelte/exemple_intern.py` → `vectori/intern_exemple.jsonl`; 78 de replici scurte, niciuna
   copiată): 32 `INTERN` (ștergeri, reveniri, formate, roboți, vot, semnături, unele fără diacritice), 32 despre subiect
   (limbă, istorie, natură) și **14 capcane** — cuvintele de lucru cu alt sens („articolul 5 din Constituție”, „pagina 12 a
   cărții”, „administratorul blocului”, „ștergerea datoriilor”, „sursa râului”…).
2. **Text românesc adevărat, niciunul `INTERN`:** 1.512 texte de 60–800 de cuvinte din UD_Romanian-RRT (știri, legi, știință,
   literatură) și UD_Romanian-Nonstandard (texte vechi), CC BY-SA 4.0, în afara hub-ului (`vectori/intern_ud.json`, doar cifre).

## Cifrele (MĂSURAT; `vectori/intern_masura.json`, `vectori/intern_ud.json`)
| regula | `INTERN` prinse (din 32) | subiect luate drept `INTERN` (din 32) | capcane căzute (din 14) | UD RRT (din 475) | UD vechi (din 1.037) |
|---|---|---|---|---|---|
| (a) legături / marcaj | 6 | 0 | 0 | **0** | **0** |
| (b1) ≥ 1 cuvânt de lucru | 30 | 0 | 14 | 379 | 81 |
| (b2) ≥ 2 cuvinte de lucru | 29 | 0 | 1 | **257 (54 %)** | 2 |
| (b3) ≥ 3 cuvinte de lucru | 18 | 0 | 0 | 170 | 0 |
| (c8) ≥ 2 cuvinte de lucru **și** ≥ 8 la suta de cuvinte | 29 | 0 | 1 | 0 | 0 |
| **(a) sau (c8)** | **30** | **0** | **1** | **0** | **0** |

## Ce înseamnă (cinstit)
- **Legăturile spre spații de nume nu greșesc** (0 din 1.512 texte adevărate, 0 capcane), dar în exemplele mele au fost
  puține (6 din 32) — cât prind ele cu adevărat se vede doar pe discuțiile reale; după fișa bibliotecii (Î23), multe fire
  `INTERN` au legături `Special:`, nume de formate și adrese de unelte, deci probabil mai multe.
- **Cuvintele de lucru, numărate simplu, nu merg pe text lung:** legile și știrile spun „articol”, „modificare”, „categorie”,
  „surse” — (b2) ar fi luat drept `INTERN` **jumătate din textele RRT**. Pe exemplele mele (b2) arăta foarte bine (29 / 32,
  0 / 32): **exemplele inventate sunt prea ușoare**, fiindcă tot eu am scris și lista de cuvinte. De aceea nu propun nimic
  doar pe baza lor.
- **Densitatea** (≥ 8 cuvinte de lucru la suta de cuvinte) scoate greșelile de pe UD (0 din 1.512), dar am adăugat-o **după**
  ce am văzut cifra (b2) pe UD: pragul 8 e ales pe aceleași date, deci cifra de 0 e optimistă.
- Capcana căzută la toate regulile cu ≥ 2 cuvinte: „administratorul blocului” (două rădăcini într-o propoziție scurtă).

## Propunerea (pentru `biblioteca`)
1. **Un SEMN, nu o scoatere:** `INTERN_PROBABIL` = (a) sau (c8). Folosit doar ca să ordoneze munca (de ex. firele cu semnul
   merg întâi la raftul „discuții despre Wikipedia” propus la Î23, unde le confirmă cititorul), niciodată ca să arunce.
2. **Întâi măsura pe TUF, față de verdictele cititorilor**, cu același program, care scrie **doar numere**:
   `python3 -I masura_intern.py --tuf CITITE.jsonl`, cu câte un rând `{"id","text","cod"}` din feliile deja citite (cele
   3.263 + 1.382 `INTERN` și celelalte texte ale acelorași felii). Ies, pe fiecare regulă: `INTERN` prinse / scăpate, altele
   luate drept `INTERN` / lăsate. Pragul de adoptare îl propun dinainte: **cel puțin 9 din 10 la amândouă** (prinse și
   lăsate), ca la sită.
3. Dacă trece, îl scriu în `curata --sita` (Rust, cu vectori și mutații, ca restul §5); dacă nu, rămâne al cititorilor.
