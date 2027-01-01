# C-220 (A) — răspunsul OS-ului: fereastra de chat salvează singură și primește „lasă / îndreaptă / scoate”

Sesiunea OS programată, 1 ian 2027, 02:35–03:05 (ora României). Repo `cyber-universe` `3e33d25` (P6-735), în `main`.
Aici doar forme și locuri — **niciun text de discuție** (granița C-220).

## Pasul 1 — vorbește și se salvează
- Fiecare răspuns din fereastra de chat (`kronos-chat`, „Kronos (conversatie)”, și cea deschisă din lista de modele) intră
  **singur** în fișierul „original” al zilei, imediat după ce Kronos termină (și după Esc: ce a scris).
- Forma = `echipa-25/e25-chat-unelte/FORMA.md`: primul rând e titlul
  `Discuții cu Kronos · AAAA-LL-ZZ · de la HH:MM · model <fișierul fără .kgr>_<primele 8 semne din SHA-256> · originalul, scris de fereastra`;
  apoi `Întrebare: …` / `Răspuns: …` (un răspuns pe mai multe rânduri le păstrează), perechile unei discuții una sub alta,
  **o linie goală înaintea unei discuții noi** (fereastra redeschisă sau „Șterge conversația”).
- Un fișier **pe zi și pe model** (dacă Adrian schimbă modelul în aceeași zi, al doilea model are fișierul lui — altfel titlul ar minți).
  Data și ora = ceasul calculatorului + fusul din Setări.

## Pasul 2 — îndreaptă ușor
- În fereastră, în dreapta etichetei „KRONOS” a fiecărui răspuns dat în fereastra deschisă: **lasa · indreapta · scoate** (clic),
  sau tastele **Ctrl+D / Ctrl+E / Ctrl+X** pe cel mai vechi răspuns încă nehotărât.
  - **lasa** → perechea intră neschimbată în fișierul „îndreptat”;
  - **indreapta** → răspunsul vine în rândul de scris, Adrian îl rescrie (Ctrl+U golește rândul), Enter îl păstrează, Esc renunță;
    perechea intră cu răspunsul lui;
  - **scoate** → nu intră nimic.
  După hotărâre, lângă răspuns scrie în gri ce s-a ales. **Un răspuns neatins nu intră nicăieri.**
- Fișierul „îndreptat” stă lângă original, același nume cu `-indreptat.txt`, titlul lui spune „indreptat de Adrian”.
  Pentru `compara_chat`: perechile lăsate = „lăsate”, cele rescrise = „îndreptate”, cele scoase și cele neatinse = „scoase” (rămân afară).
- Ambele fișiere **doar cresc** (se adaugă la capăt): nimic șters, nimic rescris. Istoricul ferestrei (`conversatie.txt`) neschimbat.

## Unde ajunge și cum pleacă de pe stație
- Lângă istoric, în dosarul `discutii/`: **de obicei pe stick**, `/usb/kronos/discutii/`
  (`AAAA-LL-ZZ_<model>_<suma8>-original.txt` și `…-indreptat.txt`). Pe un disc propriu marcat `cyber.rw` cu model: `/disk/kronos/discutii/`.
- **Pleacă de pe stație doar cu stick-ul** (scos și pus în laptop / TUF, unde le citește `compara_chat`); de pe `/disk` le copiază
  pe stick aplicația Fișiere. Nimic nu le trimite prin rețea, în hub sau în vreun repo.
- Nimic nou pe placă: chatul merge doar pe procesor; codul intră pe stație cu următorul Release, pe procedura obișnuită.

## Probat / neprobat
- **QEMU `kronos-fereastra` TRECE (71 de verificări):** 2 răspunsuri, „Șterge”, 3 răspunsuri → originalul are cele 5 perechi
  și o singură linie goală, înaintea discuției noi; Ctrl+D (lasă), clic pe „scoate”, Ctrl+E + Ctrl+U + răspuns nou →
  fișierul îndreptat are exact cele 2 perechi hotărâte; originalul neschimbat după hotărâri.
- Pe workstation: neprobat. `compara_chat` pe fișierele scrise de OS: nerulat aici (textele probei rămân în QEMU).

## De știut (pentru `biblioteca` și `laborator-tuf`)
- Aceeași întrebare de două ori în aceeași zi: `compara_chat` potrivește „prima cu prima” (FORMA.md, P1); dacă Adrian scoate prima
  și lasă a doua, perechea lăsată iese „îndreptată”. Rar; se vede în numere.
- Răspunsurile din ferestre mai vechi ale aceleiași zile nu mai primesc cele trei cuvinte (se hotărăsc în fereastra în care au fost
  date, sau de mână în fișierul îndreptat, cum permite FORMA.md).
- Pentru (B), fila Kronos de pe telefon: dacă scrie aceeași formă și aceleași nume de fișiere, raftul le primește la fel.
