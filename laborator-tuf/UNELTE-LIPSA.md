# Uneltele care lipsesc — lista laboratorului (23 dec 2026, cerută de centru la C-210)

Semne: ✓ = în `main` și merge · ~ = există, dar lipsește proba pe workstation sau o bucată · ✗ = lipsește.
Ce e „~” e probat doar în QEMU. Ziua uneltelor pe workstation (PLAN-OS 5.7) încă nu s-a făcut.
Sursa: `main` `aa7d5bf` (`user/src/bin/`, `docs/TASKS.md`) și `PLAN-OS.md`. Ordinea o dă centrul.

## (a) Ce folosește un om zi de zi fără Windows
| Unealta | Stare | Cine | Ce lipsește |
|---|---|---|---|
| Fișiere, căutare, arhive, seif, captură, ceas, calculator, notițe, agendă | ~ | OS | proba pe workstation (5.7) |
| Editor de text și de cod | ✓ | laborator | lotul 2 (anulare, selecție, indentare) așteaptă unirea (`wip/tuf-editor-cod2`) |
| Documente `.docx` (citit și scris cu formatare) | ~ | laborator | modulele K.G.B. rulează în OS; lipsește proba „deschis și salvat fără pierderi” pe fișierele de probă (5.1) |
| Foi de calcul `.xlsx` cu formule | ~ | laborator | la fel (5.2) |
| PDF: citit · adnotări și formulare | ✓ · ~ | laborator | ștampilele și formularele sunt în modulele K.G.B., dar aplicația `pdf` doar citește (5.3) |
| Prezentări `.pptx` | ~ | laborator | doar vederea; editarea lipsește |
| E-mail | ~ | OS + Adrian | `email proba` e gata; lipsește contul cu parola de aplicație pe stick (la vizită) |
| Navigator: pagini fără JavaScript | ~ | laborator | bara măsurată (`navigator-progres.md`) |
| Navigator: pagini cu JavaScript, autentificare pe site-uri | ✗ | Navigator | N3b (motorul JS e în `js/`, nelegat de `web/`) |
| Webmail, magazine, bănci în navigator | ✗ | Navigator | după N3b și N4; lista de site-uri a lui Adrian (D2) |
| Imprimarea | ✗ | OS + laborator | modelul imprimantei (D4, Adrian) |
| Scanarea | ✗ | laborator | după imprimare, dacă e multifuncțională (5.5) |
| Muzică, video, poze | ~ | OS | sunetul și video pe workstation, nedovedite (5.7) |
| Apeluri video (cameră, microfon) | ✗ | — | nu e în plan; centrul hotărăște dacă intră |
| Wi-Fi | ~ | laborator | oprit până la „DA”-ul lui Adrian; workstation-ul merge pe cablu |
| Telecomanda de pe telefon | ~ | laborator + OS | proba reală 2.3 / 2.8 (Adrian conduce 30 de minute de pe telefon) |

## (b) Ce ne trebuie ca sistemul să se construiască și să se antreneze din el însuși
| Unealta | Stare | Cine | Ce lipsește |
|---|---|---|---|
| Git cu rețea (clone, pull, push pe ramuri) | ~ | OS | probat în QEMU; un commit din OS care apare pe GitHub de pe workstation |
| Claude în OS ca agent de lucru (citește, scrie, commit, push cu „Da”) | ~ | OS | sarcina mică făcută cap-coadă pe workstation |
| Editorul de cod: culori, căutare în proiect, arbore, diferențe | ✓ | laborator | — |
| `std` pentru programele Rust obișnuite | ✓ | laborator | pașii 1–6 sunt în `main` |
| „Construiește și testează” din OS (pornește bancul TUF / GitHub, verde sau roșu cu motivul) | ✗ | OS + laborator | 4.5; cere 3.5 (actualizarea semnată) |
| **Compilarea OS-ului în OS** (compilatorul Rust și testele QEMU rulate în OS) | ✗ | — | decizia D3, „mult mai târziu”; azi construirea e pe TUF și GitHub |
| Actualizarea OS-ului din OS, semnată, cu revenire | ~ | OS + Adrian | cheia reală de semnare e a lui Adrian (3.5) |
| OS-ul pe SSD (două copii A / B) | ✗ | OS + Adrian | „da”-ul lui Adrian (3.6) |
| Antrenarea lungă a lui Kronos în OS | ✓ | OS | — |
| **Notarea lui Kronos în OS** | ~ | OS + Kronos | `--note-kronos` dă 4 note (română, cod, numere, fabule); notele de conversație ale lui Kronos (S218, „cele cinci”) se fac azi doar în Windows; prima probă pe placă a căzut din memorie (P6-481) și încă nu s-a reluat |
| Pregătirea pachetelor de antrenare (date → `ferestre.bin`, sumele) | ✗ | Kronos + OS | azi Python pe Windows; în OS lipsește unealta care face pachetul din text |
| Executantul fără Windows (Kronos scrie în coadă, OS-ul rulează și trimite notele) | ✗ | Kronos + OS | 3.7; așteaptă 1.7 |
| Coada din hub, rulată de OS | ~ | OS + centrul | „o zi pe workstation” (3.1) |
| Partea „pe bucăți” la antrenare | ✗ | OS | 1.9 (P6-519, liber) |
| Copii de siguranță ale modelelor și punctelor, în afara workstation-ului | ✗ | centrul + laborator | 3.9; azi modelele stau doar pe workstation și pe stick |
| Copiile de siguranță ale discului OS (fișierele lui Adrian) | ~ | OS | `copii` există; lipsește o țintă în afara workstation-ului |
| Bancul de teste (QEMU, bucla CI) | ✓ | laborator | rulează pe TUF, nu în OS |

## Ce aș face întâi (propunere, centrul hotărăște)
1. **Unealta de pachete de antrenare în OS** și **notele de conversație ale lui Kronos în OS**. Fără ele, Kronos depinde de Windows la fiecare antrenare.
2. **Copiile modelelor în afara workstation-ului** (de exemplu pe TUF, prin releu). Azi o defecțiune a discului pierde tot.
3. **Proba cap-coadă pe workstation**: Git cu rețea, Claude-agent, documentele (5.1–5.2), într-o singură vizită sau de la distanță.
