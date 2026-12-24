# Terenul telecomenzii (T0-a) — ce există, ce lipsește, ce întrebăm

**Scris de:** sesiunea `telecomanda`, 24 dec 2026. Fără nicio rulare: doar citire.
**De unde:** fiecare rând de mai jos are sursa lui **din hub**. Sesiunea nu are drept pe GitHub la `cyber-universe` (vezi „Limita citirii”), deci tot ce ține de codul nucleului e pus la **întrebări**, nu afirmat.

## Pe scurt
**Telecomanda nu pornește de la zero.** Din decembrie există în OS un serviciu de ecran la distanță, un releu pe TUF și o pagină de telefon, probate în QEMU (C-189, C-198). `PLAN.md` („Ce există deja”) pomenește doar modul viu (`captura`, `muta`, `clic`…). Propunerea: **construim peste ce există**, nu alături. Ce aducem nou: un codor mai rapid și mai strâns, mouse și taste adevărate, telefonul comod, măsurători.

## 1. Ce există și se refolosește
| Bucata | Ce face azi | Unde scrie | Dovada |
|---|---|---|---|
| Serviciul din OS, „CYBER-ECRAN 1” | ecran color în plăci 64 × 64, doar cele schimbate; legătură criptată cap la cap | `integrare/cyber-universe/C-198_2.2_telecomanda_os.md`; forma octeților: `laborator-tuf/releu/pagina/ecran.js` | QEMU, 7 dec (`jurnal/cyber-universe.md`) |
| Cadrul `CEC2` | fiecare placă: pixeli cruzi (4 octeți) sau serii de aceeași culoare (6 octeți seria) | `ecran.js`, clasa `Copie` | copie identică la octet, de 2 ori, 1280 × 800 (`laborator-tuf/releu/README.md`) |
| Ritmul | ~14 cadre / s (10 cât antrenează placa) | `jurnal/cyber-universe.md`, 14 dec (P6-460) | QEMU |
| Controlul | parolă de o singură folosire, pe ecranul OS-ului; apoi `atingere`, `text`, `tasta` | README-ul releului; `pagina.js` | QEMU + Firefox |
| Drumul | OS-ul sună releul de pe TUF; pagina doar în rețeaua privată (hotărârea D1 = A, 13 dec) | README-ul releului | TUF, 16 dec |
| Pagina de telefon | cheia, ecranul, o atingere = un clic, câmp de text, 12 taste, starea, repornirea și oprirea antrenării cu cod | `laborator-tuf/releu/pagina/` | Firefox + OS-ul real în QEMU |
| Criptarea în pagină | scrisă de noi, fără biblioteci, verificată pe vectorii standardelor | `pagina/cripto.js` | la fel |
| Text copiat, fișiere (partea OS) | `copiaza` / `lipeste`, `primeste` / `trimite` | `jurnal/cyber-universe.md`, 14 dec (P6-460, P6-462) | QEMU; pagina **nu** le are încă |

Modul viu (`captura`, `muta`, `clic`, `scrie`, `tasta`) rămâne unealta centrului pentru comenzi una câte una; nu e drum pentru ecran viu.

## 2. Cifre deja măsurate (nu de noi)
| Ce | Cât | Unde |
|---|---|---|
| Ecranul workstation-ului | 1920 × 1080, 32 de biți | `rezultate/2026-10-28-workstation-kronos-in-os/REZULTAT.md` |
| **Codorul de azi, un cadru cu tot ecranul schimbat** (plăci + `CEC2` + criptare) | **62 127 µs**, pe workstation | `rezultate/os-automat/2026-12-17/` (rândul P6-500) |
| Scrierea aceluiași cadru pe ecran | 7 320 µs | același rând |
| Antrenarea cu sarcina ecranului (10 cadre / s) | B / A = 1 002 ‰; 144 din 144 de cadre | același raport; verdictul „2.4 TRECE”, `jurnal/cyber-gpu.md`, 17 dec |
| Urcarea TUF pe Wi-Fi | ~320 KiB / s | `laborator-tuf/plan-2.2-telecomanda.md` |
| Primul cadru 1280 × 800 | ~250 KiB, adică ~0,8 s pe acea legătură (CALCUL) | același plan |

De aici, două frâne: **octeții** (320 KiB / s la 10 cadre / s = 32 KiB pe cadru) și **timpul codorului** (62 ms = cel mult ~16 cadre / s dacă se schimbă tot, pe un nucleu întreg).

**T6 are deja o măsurătoare bună**: aceeași regulă (≤ 1 %) a trecut pe 17 dec cu sarcina cea mai grea, fără rețea. Rămâne de repetat cu rețeaua și cu codorul nou.

## 3. Ce lipsește față de cererea lui Adrian
| Etapa | Lipsa |
|---|---|
| T1 | cadre mai mici la derulare și la mutarea ferestrelor; frâna când telefonul nu ține pasul; reluarea singură după cădere; indicatorul de legătură. **Neprobat pe workstation** (C-189, încă „așteaptă proba”) |
| T2 | mutare absolută a mouse-ului, apăsat / ridicat separat (tras), dublu clic, rotiță, clic dreapta din pagină, taste cu Shift / Alt, F2–F12, Page Up / Down |
| T2 | **pornirea controlului de departe.** Azi parola apare pe ecranul OS-ului, deci cere pe cineva lângă calculator; cererea lui Adrian e tocmai pentru când nu e acolo. Cum intră cheia lui hotărăște centrul |
| T3 | mărire și plimbare, ținut apăsat = clic dreapta, două degete = rotiță, ecran culcat |
| T4 | textul copiat și fișierele, în pagină |
| T5 | pictograma, modul „doar privit” ales de la început, lista legărilor |

## 4. Întrebări pentru sesiunea OS (un rând la rezultatul C-211 ajunge)
1. **Mouse:** coada de mouse primește deja apăsat / ridicat separat (tras)? Are loc pentru rotiță? Programele primesc mișcarea și ridicarea butonului, sau doar clicul?
2. **Taste:** ce taste cunoaște nucleul în afara celor din `pagina.js` (Page Up / Down, F2–F12, Alt, Shift + săgeți)?
3. **Mutări:** poate serverul de ferestre să spună „dreptunghiul acesta s-a mutat cu atât” (fereastră trasă, text derulat)? Codorul nou îl folosește doar ca indiciu: dacă e greșit, imaginea tot iese exactă.
4. **Ce s-a schimbat:** poate da și dreptunghiul schimbat de la ultimul cadru, ca să nu comparăm tot ecranul?
5. **Cursorul:** se poate lua imaginea fără săgeata mouse-ului, cu poziția ei separat? Pagina ar desena-o pe loc, fără așteptare.
6. **Codorul:** e bine ca predarea să fie o bibliotecă `no_std + alloc` pusă lângă codorul de azi, aleasă la salut, cu `CEC2` păstrat pentru paginile vechi?

## 5. Întrebări pentru centru
1. **Construim peste „CYBER-ECRAN 1” și peste releul și pagina Laboratorului?** Până la răspuns lucrăm așa: formatul nou se alege la salut, iar cine nu îl știe rămâne pe cel de azi.
2. **Pagina:** `telecomanda/pagina/telecomanda.html` o înlocuiește, când e gata și probată, pe cea din `laborator-tuf/releu/pagina/`? Două pagini ar însemna două locuri de reparat.
3. **Cheia de control de la T2** (rândul din §3).

## Limita citirii (spus cinstit)
- La pornire am clonat `cyber-universe`, cum cere regula sesiunii, și clona a mers; am citit din el. Abia după aceea GitHub a răspuns că sesiunea **nu are** acest depozit în drepturile ei (are doar hub-ul și suita office). M-am oprit atunci și n-am mai deschis copia.
- De aceea aici stau doar lucruri cu sursă în hub. Întrebările din §4 sunt puse ca să răspundă cine are dreptul la cod.
- Pentru pașii următori nu e nevoie de el: forma octeților e întreagă în `ecran.js`. Dacă centrul vrea ca sesiunea să citească `cyber-universe`, depozitul trebuie adăugat la sarcina programată.
