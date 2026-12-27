# Acoperirea — ce avem pe fiecare treaptă, pe fiecare fel de text (pasul B1b)

Scris de sesiunea `biblioteca`, 24 dec 2026. **Pagina pentru Adrian.** Treptele sunt cele din `HARTA.md`; felurile de
text: **(a)** explicație, **(b)** întrebare cu răspuns, **(c)** pas cu pas, **(d)** discuție. (e) examenele stau deoparte.

**Ce înseamnă „avem”:** text scris de oameni, cu licență limpede, care fie e deja în W2 (Kronos l-a văzut), fie e scos
și așteaptă (pe TUF sau la `examene`). Nu intră aici textul de model din W2 (TinyStories, fabulele, cod_instruct).
Cifrele: MB de text; **M** = măsurat, **S** = scris de sursă, **≈** = socotit. „W2” = partea din W2 (socotită din regula
amestecului, `CE-AVEM.md`). Wikipedia nu e încă tăiată pe domenii (pasul B2): până atunci apare o singură dată, sus.

## Ce e comun tuturor treptelor (încă netăiat pe domenii)
| sursa | română | engleză |
|---|---|---|
| Wikipedia RO în W2 | ≈513 MB (W2), din 0,76 GB curățat (M) | — |
| Wikipedia RO nouă (pe TUF, preliminar) | 205 MB (M) | — |
| web românesc (FineWeb-2, în W2) | ≈513 MB (W2), din 2,97 GB curățat (M) — amestec fără categorii | — |
| Europarl (dezbateri) | ≈130 MB (W2) | aceleași dezbateri în engleză, în același fișier |

## Tabla
| # | treapta | (a) explicație | (b) întrebare–răspuns | (c) pas cu pas | (d) discuție | golul cel mai mare |
|---|---|---|---|---|---|---|
| 1 | Limba română | ro: Wikisource ≈130 MB (W2), Tatoeba 1,65 MB (M); en: — | — | — | — | dicționar, gramatică, proverbe: **0** azi (în catalog: Wikționar, Wikicitat, UD) |
| 2 | Conversația, viața de zi cu zi | ro: — ; en: Cookbook 1,02 MB (M) | ro: Oracol ≈1 MB (din fire); en (B5, de luat): Reference desk ≈430 MB (≈, 36.172 de pagini ≤ 2022, M; rețeta de adus ~0,9 GB), QuAC 77 MB (S) | ro: — ; en: Cookbook (aceeași) | ro: discuțiile Wikipedia ≈17 MB (5,8 M simboluri, M; mai ales despre Wikipedia), teatrul vechi din Wikisource (28 de piese); en (B5, de luat): **MultiWOZ 7,28 MB de text, 1.362.213 cuvinte (M, după MW0–MW6; rețeta W1, Î39)**, Taskmaster-1 scris ≈0,8–1,2 mil. cuvinte (M/≈, după Î40), PEP-urile ≈1,6 mil. cuvinte (≈) | **sfaturi practice și dialog de zi cu zi în română: aproape 0**; discuțiile articolelor Wikipedia (Î2) ar fi cel mai mare câștig |
| 3 | Lumea, pe scurt | ro: Wikipedia (sus); en: — | en: ARC 0,7 MB (M) | — | — | engleză simplă (Simple English Wikipedia, în catalog, nemăsurată) |
| 4 | Numere și matematică | ro: doar Wikipedia + 34 de pagini de Wikimanuale; en: — | — | en: GSM8K 3,7 MB (M) | — | **orice în română** (manuale, probleme rezolvate); în engleză OpenStax (Î7) |
| 5 | Raționament și planificare | en: forall x (rețetă, 0,04 mil. cuv.); 36 de cărți vechi de logică și gândire (rețetă, 2,63 mil. cuv., MĂSURAT) | en: ARC (la treapta 3) | en: GSM8K, Cookbook (mai sus) | — | **orice în română** |
| 6 | Științele | ro: Wikipedia (sus); **en: Gutenberg treapta 6, 1.126 de cărți vechi (autori morți până în 1955), „gata” 28 dec (M, pe TUF; cu treapta 7: 83,4 mil. cuvinte) — `rafturi/gutenberg-en.md` §9** | en: ARC (o parte) | — | — | manuale libere: în română **0** (căutat la B6); în engleză fizica lui Crowell (230 MB surse, S) și ModEL (Î28), chimie și biologie doar OpenStax (Î7) — `rafturi/manuale.md` |
| 7 | Scrisul; engleza | ro–en: Europarl ≈130 MB, Tatoeba en–ro 1,5 MB (W2); **en: Gutenberg treapta 7 (limba engleză, scris și retorică), 161 de cărți vechi, „gata” 28 dec (M)** | — | — | — | scrisori, cereri, rezumate, eseuri: **0** — de căutat |
| 8 | Calculatoare și programare | cod Python ≈660 MB (W2; The Stack); en: MBPP + Exercism 0,75 MB (M) | — | en: MBPP / Exercism (cerință → cod) | — | documentații, cărți, întrebări-răspuns (Stack Exchange nu se poate, `NU-SE-POATE.md`); **nimic în română**; găsite la B7: **SICP + documentația Go + cărțile Rust + documentațiile Python 3.11.1 și PostgreSQL 15.1 — rețete gata, ≈3,05 mil. cuvinte (M, pe copia de probă), neaduse** (`retete/programare-en`); catalogate: MDN, Algorithms (Erickson) — `CATALOG.md` 8.1–8.11 |
| 9 | Societate, drept, bani | ro: Wikipedia (sus); Wikimanuale: manuale juridice despre custodie (mici) | — | — | — | **legile: 0** (B4); economie, contabilitate: 0 — și în engleză aproape tot e NC (B6); rămâne doar OpenStax (Î7) |
| 10 | Meserii și tehnică | ro: Wikipedia (sus) | — | — | — | medicină, inginerie, auto: **0 în română** dincolo de Wikipedia; în engleză (B6, de luat): instrumentația lui Kuphaldt (307 MB surse, M), ModEL (Î28), Mechanics Map, Open RN (Î29); manualele FAA ~0,7–1,6 mil. cuvinte (≈, Î42) |
| 11 | Cultură și creație | ro: Wikisource (la treapta 1); Wikipedia (sus) | — | — | — | analiza literară, teoria muzicii, umor: 0 |
| 12 | Vârful | — | — | — | — | se lasă la urmă (`HARTA.md`) |

## Ce spune tabla, pe scurt
- **Azi Kronos are o singură hrană mare scrisă de oameni în română: Wikipedia** (și web-ul amestecat). Felul (a).
- Felurile **(b), (c), (d) în română aproape lipsesc**: singurele sunt Oracolul și Cafeneaua (≈18 MB, mai ales
  despre Wikipedia). Asta se potrivește cu ce vede Kronos la examene: „vorbește” în formă bună, dar slab la fapte noi.
- În **engleză** există bucăți mici, dar curate, pentru (b) și (c) (GSM8K, ARC, Cookbook, MBPP, Exercism — toate la
  `examene`, toate sub 4 MB).
- Cele mai mari câștiguri pe care le văd acum, în ordine: (1) **Wikipedia tăiată pe domenii** (B2: face din ≈720 MB
  rafturi pentru treptele 3, 4, 6, 9, 10); (2) **discuțiile articolelor Wikipedia** (Î2 aprobat cu condiții; fereastra 1–6 ianuarie 2027, confirmată, Î8);
  (3) **pachetul „Wikimedia RO mic”** (Î1: dicționar, proverbe, cărți, călătorii, știri — ≈86 MB comprimat);
  (4) **manualele OpenStax în versiunea CC BY** (Î7; în engleză, dar acoperă treptele 4, 6 și 10).
- Golurile care nu se umplu cu ce e liber azi (în română): manuale școlare, culegeri de probleme, legi (până la B4),
  sfaturi practice. Pentru ele textul liber scris de oameni, pur și simplu, nu există sau nu se poate lua.
