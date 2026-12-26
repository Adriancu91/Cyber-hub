# Fișa „religie, limbă veche” — Biblia de la București (1688) din Wikisource RO — sesiunea `biblioteca`, 26 dec 2026

**Starea: împărțit, curățat și verificat pe probă (30 / 30); NU e „gata”.** Raft separat, după Î19 (b): niciodată pe treapta 1,
în niciun set până hotărăște Adrian. Rămâne de lămurit la centru o întrebare de licență (**Î51**, mai jos) înainte de orice
„gata”. Nimic de adus: arhiva e deja pe TUF. Niciun text în hub. Rețeta: `retete/religie-veche/RETETA.md`.

## 1. Sursa și licența
- Aceeași arhivă ca raftul „literatură veche RO” (`rafturi/wikisource-ro.md` §1): `rowikisource-20261201-pages-articles-
  multistream.xml.bz2`, SHA-256 `485baae8…c93c` (MĂSURAT aici azi, 08:35: la fel cu rețeta `wikisource-ro`). Paginile:
  CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citit 24 dec 18:44).
- **Opera:** Biblia tipărită la București în 1688 (pagina „Prima pagină” și „Note la Biblia din 1688” din arhivă: tipărită
  în noiembrie 1688, cu cheltuiala lui Șerban Cantacuzino; tipograful, episcopul Mitrofan). Traducătorii și tipograful sunt
  morți de peste 300 de ani: domeniu public. `texte_vechi` o pune la „neclar · fără nume și fără an” (87 de pagini, MĂSURAT),
  pentru că pagina nu are câmpul de autor; Î19 (b) a hotărât s-o luăm totuși, pe raft separat.
- **Ce am găsit nou, citind pagina-cuprins** (`Biblia(Biblia de la București)`, revizia din 1 ian 2026): textul paginilor e
  luat din **„Biblia de la București, Ediția tricentenară, 1988”** (PDF pe archive.org, adresa scrisă pe pagină), iar
  rezumatele capitolelor **din Biblia ortodoxă din 1914** (ediția Sfântului Sinod). Adică literele sunt ale transcrierii
  făcute pentru ediția din 1988 (din chirilică în alfabetul de azi, cu `ț`, `â`, ghilimele „ ”), nu ale unui voluntar
  Wikisource. Ediția din 1988 are și completări de editor între paranteze drepte („[la]”, „[nu]”; 40 de locuri scurte, 47 de
  cuvinte, în 13 cărți, MĂSURAT). Cine a făcut transcrierea nu scrie nici pe pagină, nici în articolele enciclopediei despre Biblie (citite
  azi: `ro.wikipedia`, prin wikiwand, și `en.wikipedia.org/wiki/Bucharest_Bible`).
- **Legea română** (Legea 8/1996 republicată, citită azi într-o copie neoficială, `ispaim.mapn.ro` și `oar.archi`,
  articolele 1–35): art. 28 (2) dă un drept de 25 de ani celui care publică prima dată o operă nepublicată, ieșită din
  protecție (aici nu se potrivește: Biblia era publicată din 1688); un drept separat pentru **ediții critice** al operelor din
  domeniul public **nu l-am găsit** în articolele citite (de la art. 36 încolo n-am citit). Dacă transcrierea din 1988 ar fi
  socotită operă derivată a unui colectiv (art. 8, art. 31: 70 de ani de la publicare), drepturile ar ține până în 2058;
  dacă e o transcriere fidelă fără creație proprie, nu are drepturi. **N-o hotărăsc eu: Î51.**

## 2. Ce iese (MĂSURAT aici; programele: `texte_vechi` din `pachet_kronos`, `biblia_veche` nou, `curata_texte`)
| pas | texte | cuvinte | ce iese și de ce |
|---|---|---|---|
| paginile arhivei cu titlul `Biblia(Biblia de la București)…` | 89 | — | 2 cuprinsuri („Testamentul Vechi”, „Testamentul Nou”) le scoate deja `texte_vechi` |
| luate de `texte_vechi` | 87 | 856.957 | — |
| `FARA_TITLU`: pagina-cuprins (lista cărților, nota despre 1914, adresele surselor) | −1 | −55 | nu e textul din 1688 |
| `REZUMAT_CAP`: rândul-rezumat de după `CAP <n>` | (75 de cărți) | −10.685 | 1.201 rânduri din 1.208 capitole; sunt ale editorilor (din 1914), nu din 1688 |
| `SAGETI`: semnele `[n.↟]` | (4 cărți) | — | 244 de semne de trimitere ale paginii (Esdras, Esdra, Esthir, Neemia), rămase ca text |
| curățarea `curatare` §1 + §2 (`curata_texte --limba-ro`) | 86 | +1 | 10 texte atinse: 14 spații de la capăt de rând, 1 punctuație lipită („jidovi.Al” → „jidovi. Al”); `ALTA_LIMBA` 0 |
| **raftul „religie, limbă veche”** | **86** | **846.082** | 5.288.397 o. |

- Regulile lui `biblia_veche` (scrise în `unelte/biblia_veche/src/lib.rs`, 5 teste): un paragraf e rezumat doar dacă vine
  imediat după `CAP <n>`, nu începe cu cifră sau cu `[` (versete), se termină cu `.`, `?` sau `!` (așa rămân literele
  ebraice „Alef” din Plângeri) și are cel mult 300 de caractere (cel mai lung rezumat are 294; primul verset din Esthir, fără
  număr, 379). Titlurile `PSALMUL <n>` nu se ating: după ele vine inscripția psalmului („Rugăciunea lui Moisi…”), care e în
  textul din 1688. **A doua trecere a tuturor regulilor nu mai schimbă nimic** (MĂSURAT: `biblia_veche` 0 / 0, `curata_texte`
  `texte_schimbate` 0). Prima mea regulă, mai largă, ar fi scos și un verset pus între paranteze (Iosip 15) și, la a doua
  trecere, alte 14 paragrafe-verset: am strâns-o înainte de probă.
- Rămân, știute (din desfacere, nu din text): „înălțatuluidomn” în „Stihuri asupra stemei” (`<br/>` care dispare, cererea
  e deja la `e25-pachete` prin centru, `rafturi/wikisource-ro.md` §7) și un rest de marcaj `<sup` singur pe rând în Luca.
  2 locuri în 846.082 de cuvinte; nicio îndreptare de mână (0 cuvinte).
- Ortografia e a transcrierii din 1988 și rămâne cum e („Dumnezău”, „iaste”, „sânt”, `’` în „s’au”): nu se aduce la zi (Î1).

## 3. Proba: 30 de bucăți luate la întâmplare (sămânța 20261226), citite de mine — începutul (~380 de semne) și sfârșitul (~200)
Bucata = un capitol, un psalm sau o pagină de început (1.357 de bucăți în cele 86 de texte, MĂSURAT).
**30 / 30 curate:** fără marcaj, fără rezumate de capitol, în română veche, scrise de oameni, nicio dublură, nimic tradus
automat. Fel: 23 de capitole din Testamentul Vechi (de la Facerea la Maccavei, cu Iezechiil 41 și listele de nume din
Paralipomenon), 5 din cel Nou, un psalm (89, cu inscripția lui) și predoslovia lui Marco. Nicio greșeală de bătut găsită.
Delicate (punctul 3, doar le pomenesc): tot raftul e text religios (de aceea e separat); războaie și pedepse din cărțile
istorice, popoare numite după felul vremii; nimic de scos pentru asta.

## 4. Ce e deja în datele lui Kronos
În copia Wikisource din 1 dec 2023 (W2) au intrat **toate** paginile, fără regula celor 70 de ani (`rafturi/wikisource-ro.md`
§3), deci și Biblia de la București, cu rezumatele din 1914 și semnele de trimitere. Raftul de aici e același text, fără
adaosurile editorilor. (N-am numărat pe id-uri: lista din 2023 e pe TUF; Laboratorul o poate număra la rulare.)

## 5. Ce cer
- **Î51** (aprobare, punctele 1, 5 și 8): transcrierea din 1988 și completările „[…]”; apoi raftul „gata” (pe larg în `INTREBARI.md`).
- **PREDARE → centru (rețetă, fără descărcare):** `retete/religie-veche/RETETA.md` — două programe peste `tv/texte.jsonl`,
  care e deja pe TUF de la rețeta `wikisource-ro`; sub 10 s, sub 100 MB de memorie.
