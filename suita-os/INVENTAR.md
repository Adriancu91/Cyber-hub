# Inventarul suitei office (Cyber Office Studio), pentru OS

Scris de agentul `suita-os`, 23 dec 2026 (pasul 1 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026).
Doar descriere, scrisă de noi; niciun rând de cod din suită. Modulele de firmă sunt lăsate deoparte, după regula din `suita-os/CLAUDE.md` §2.

## Pe scurt
- Suita: aplicație Electron + React + TypeScript, ≈ 179.000 de rânduri în modulele de mai jos (fără traduceri și fără modulele de firmă). Rulează și ca pagină web (aceleași module).
- 7 module + ecranul Acasă. Toate sunt marcate „gata” în suită și au câte o fișă `module.toml` după `standarde/modul-v0.md`.
- **Toate formatele proprii sunt text JSON**, cu câmpurile `format` (numele) și `version` (azi **1** peste tot). Fișierele altor programe (.docx, .xlsx, .pptx, .odt, PDF, poze, clipuri) se citesc și se scriu, dar suita lucrează în formatul ei.

## Modulele
| Modul | Mărime (fișiere / rânduri) | Ce face | Fișierul propriu | Citește și din | Scrie și în | Acoperire măsurată* |
|---|---|---|---|---|---|---|
| Notițe | 39 / ≈ 10.100 | caiete, secțiuni, notițe cu formatare, liste de bifat, etichete, desene, mementouri | `.snotes` (caietul), `.snote` (o notiță) | e-mail, pagini web lipite, exporturile altor aplicații de notițe | .docx, .odt, .html, .mht, .md, .ics | ≈ 84 % |
| Docs | 155 / ≈ 30.400 | documente: stiluri, tabele, imagini, comentarii, modificări urmărite, cuprins, note de subsol | `.sdoc` | .docx, .doc, .odt, .rtf, .txt, .eml | .docx, .odt, PDF | ≈ 91 % |
| Sheets | 100 / ≈ 42.600 | foi de calcul: motor de formule propriu (≈ 500 de funcții cu nume românești), filtre, grafice, tabele pivot | `.ssheet` | .xlsx, .xls, .ods, .csv, .tsv | .xlsx, .ods, .csv, PDF | ≈ 92 % (formulele ≈ 82 %) |
| Slides | 71 / ≈ 23.100 | prezentări: teme, forme, animații, tranziții, prezentare pe ecran, note | `.sslides` | .pptx, .ppt, .odp | .pptx, .ppsx, .potx, .odp, PDF, poze | ≈ 92 % |
| PDF | 132 / ≈ 28.600 | citire, adnotări, formulare, semnături, OCR în română, unire / împărțire, căutare în dosar | — (lucrează direct pe PDF) | PDF | PDF, .txt, .csv, .xlsx, .pptx, .tiff, .xml, .xfdf | ≈ 87 % |
| Imagini | 94 / ≈ 26.700 | editor de poze: straturi, măști, selecții, ajustări, retușare, text | — (straturile se păstrează în .psd) | .jpg, .png, .webp, .bmp, .gif, .tiff, .heic, .psd, RAW | aceleași + PDF | ≈ 85 % |
| Video | 5 / ≈ 7.400 | montaj: poze și clipuri, texte, subtitrări, muzică, narare | `.svideo` | clipuri și sunete obișnuite, .srt | film (prin FFmpeg, instalat separat), .srt, .webm | ≈ 82 % |

\* Din inventarele interne ale suitei (oct–nov 2026): funcțiile aplicației de referință a fiecărui domeniu, numărate una câte una; „parțial” contează pe jumătate. E o cifră de orientare, nu o probă.

## Formatele proprii (toate `version: 1`)
| `format` | Extensie | Ce ține | Câmpuri de sus | Unde stă | Pasul din coadă |
|---|---|---|---|---|---|
| `suite-note` | `.snote` | o singură notiță: titlu, text, data | 5 | oriunde, ales de om | 2 |
| `suite-notes` | `.snotes` | caietul întreg: notițele, secțiunile, culorile, grupurile, coșul, celelalte caiete | 9 (3 obligatorii) | dosarul „Documente/Suite”, `Notițe.snotes`; atașamentele în dosarul vecin `Notițe-atașamente` | 2 |
| `suite-doc` | `.sdoc` | documentul: un arbore de noduri (paragrafe, titluri, liste, tabele, imagini) cu „mărci” (aldin, culoare…) + așezarea în pagină | 5 | oriunde | 3 |
| `suite-sheet` | `.ssheet` | tabelul: foile, celulele cu valori și formule, nume definite, stiluri, pivoturi, legături | 19 (5 obligatorii) | oriunde | 3 |
| `suite-slides` | `.sslides` | prezentarea: tema, mărimea, slide-urile cu elementele lor, modelele (master), notele | 28 (5 obligatorii) | oriunde | 3 |
| `suite-video` | `.svideo` | proiectul video: cadrele (poză / clip, durată, text, efect), muzica, vocea, subtitrările; **fișierele media rămân pe disc, legate prin cale** | 23 (6 obligatorii) | oriunde | după pasul 3 (nu e în coadă încă) |
| `suite-image-actions` | `.sactions` | acțiunile înregistrate în Imagini (pași de repetat pe alte poze) | 3 | oriunde | mic, nu e în coadă |

Formate interne, care **nu** sunt fișiere de schimb (nu le cere nimeni din OS deocamdată): `suite-pdf-index` (catalogul de text pentru căutarea în dosar, în dosarul de setări), `suite-pdf-embedded-index` (același text, pus ca date private în interiorul unui PDF), `suite-slides-clip` (doar în clipboard, la copiere de elemente), setările, fișierele recente și variantele vechi ale fișierelor.

## Ce înseamnă pentru OS (observații)
- Cel mai ușor de citit în OS: **Notițe** (text și câteva liste) — de aceea e pasul 2.
- **Docs**: forma conținutului vine din biblioteca de editare folosită de suită (licență MIT); pasul 3 trebuie să listeze exact tipurile de noduri și de mărci, ca OS-ul să nu depindă de bibliotecă.
- **Sheets**: greutatea e în formule (≈ 500 de funcții, nume românești, virgulă zecimală); descrierea formatului trebuie să vină cu lista funcțiilor și regulile de calcul.
- **Video**: fișierul e doar „rețeta” montajului; fără clipurile de pe disc nu se poate reface filmul.
- **PDF** și **Imagini** n-au format propriu: în OS contează ce citesc și scriu din formatele publice (PDF, .png, .jpg…), adică lista de funcții (pasul 4).
- Comparația cu aplicațiile din OS (pasul 6): `suita-os/COMPARATIE.md` (28 dec), făcută după rapoartele laboratorului din hub, pentru că `laborator-tuf/aplicatii/` nu există.
