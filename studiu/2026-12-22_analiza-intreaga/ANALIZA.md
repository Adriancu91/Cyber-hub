# Analiza întregului proiect — ce avem, ce lipsește, ce am omis, ce urmează

**De la:** centrul de comandă, pe Fable, 22 dec 2026 23:35–23:45, la cererea lui Adrian („analizează tot proiectul, absolut tot… ce ne mai lipsește, ce am omis și ce urmează”).
**Citit pentru ea:** `PLAN-OS.md`, `DECIZII.md`, `COMENZI.md`, toate `stare/*.md`, `idei/` (46 de fișe), `PROIECTE.md`, `AMINTIRI.md`; depozitele Kronos și OS (planuri, sarcini, blocaje, surse de date, pre-înregistrări); discuțiile vechi despre „coding în OS”.
**Stare:** propunere. Nimic din ea nu pornește fără „da”-ul lui Adrian, afară de ce e deja aprobat. Scrisă ca s-o poată duce centrul pe Opus (§7).

## 1. Ce avem (pe scurt, doar ce e dovedit pe calculatorul adevărat)
- **OS propriu** care pornește pe workstation, cu driver propriu de calcul pe placa video și **motor propriu de antrenare**; Kronos învață în OS cu aceeași notă ca în Windows (1.9 trecut întreg, română 1,2441) și mai repede decât Windows + PyTorch.
- OS-ul, firmware-ul și Kronos pe SSD-ul propriu (Kingston); cheia de semnare a actualizărilor; coada din hub; oprirea de urgență; **puntea** prin care centrul lucrează direct în OS; releul; Dispecerul (etapa 1).
- Bancul de teste de pe TUF (~390 de scenarii), `std` complet, e-mail, documente, foi de calcul, PDF în OS (probate în QEMU).
- Motorul JavaScript propriu: 99,96 % din testele standardului.
- Kronos: ~98 de milioane de parametri (12 straturi × 768), rețetă proprie, examene cu praguri scrise dinainte.

## 2. Constatarea mare: casa e mult înaintea locatarului
Sistemul (OS, placă, motor, punte) e la nivel de produs de laborator serios. **Kronos însuși e partea cea mai mică a proiectului:** la examenele de conversație pe întrebări nevăzute, cele mai bune modele ale noastre iau ~13 % și ~22 % (26 și 44 din 200 sunt pragurile K-C1). E un model mic, bun la limba română scrisă; **încă nu e un asistent**. De aici încolo valoarea proiectului crește mai ales din Kronos, nu din încă o unealtă de sistem. Ordinea din C-205 e bună; mai jos sunt lipsurile care o pot ține pe loc.

## 3. Ce lipsește (pe grupe, cu cine și ce cere)

### A. Mutarea nu e terminată până nu trăiește calculatorul în OS
| Lipsa | De ce contează | Ce cere |
|---|---|---|
| BIOS-ul pornește tot Windows; Kingston doar cu F12 | fiecare rulare în OS trece azi prin Windows și scriptul lui | **o vizită**: ordinea de pornire + pornirea după pană de curent |
| Ceasul de pază hardware nu e armat | un OS înghețat = cineva la buton | la aceeași vizită: `permite-paznic` + o probă, cu Adrian lângă |
| Cheile punții nu sunt pe Kingston | pornit fără stick, nu-l mai putem conduce | „da” (cerut de OS) |
| Notarea modelelor (EC-1, verdictul) se face în Windows | fără ea, Kronos nu poate trăi doar în OS | Kronos + OS: examenele și verdictul în OS (pasul 3.7) |
| Poarta „7 zile fără Windows” (3.10) n-a început | abia ea închide mutarea | după cele de mai sus |
| Adrian n-a condus niciodată OS-ul 30 de minute de pe telefon (2.8) | e proba că telecomanda ajunge | 30 de minute, oricând e OS-ul pornit |

### B. Kronos: ce îl ține mic
| Lipsa | De ce contează | Propunere |
|---|---|---|
| **Datele** (~8 GB de text; conversație puțină) | la mărimea de azi limita e textul bun, nu placa; pentru un model de 3 ori mai mare trebuie de ~10 ori mai mult | un **plan de date** pe etape (ce, de unde, licența, cât), la agentul `examene` + Kronos; descărcările mari cer „da” |
| **Nicio probă citită de om** | cifra 1,2441 nu spune nimic nimănui; Adrian nu „simte” progresul | **20 de întrebări fixe**; fiecare model nou răspunde; Adrian vede vechi / nou alături (poarta K2 din „harta mare”) |
| **Fereastra „Kronos (conversație)” din OS** nu s-a deschis pe 21 dec | e singurul loc unde Adrian vorbește cu Kronos | de verificat pe placă la prima rulare în OS |
| **Memoria cu căutare** nu e în ordinea C-205 | la un model mic, căutarea în texte proprii aduce mai multă „inteligență” decât dublarea parametrilor (experimentul E3: ~80 % găsit din primele 3) | de pus imediat după conversație: conversație → **memorie cu căutare** → context → raționament → planificare → cod |
| Comparația cu modele din afară, de aceeași mărime | fără ea nu avem voie să spunem „mai bun” (regula prezentărilor) | reluată după K-C1, cu același examen |
| Creșterea fără reluare de la zero (lărgire / adâncire păstrând ce știe) | altfel fiecare mărime nouă costă săptămâni | Cyber-GPU pregătește deja 16 straturi; Kronos: rețeta de creștere, scrisă dinainte |

### C. Spațiul de lucru pentru cod (ținta Ț4, Etapa 4 din `PLAN-OS.md`) — „mediul de coding”
Există în plan din 4 noiembrie („coding direct în OS”) și e ținta Ț4: din OS schimbi codul, îl trimiți, testele rulează, versiunea nouă vine înapoi. Starea: `std` ✓ gata; **Git cu rețea (4.1)** — nefăcut, cere tokenul pe stick („da”); **editorul pentru cod (4.2)** — „de făcut” la laborator; **Claude ca agent de lucru în OS (4.4)** — pe jumătate acoperit de punte; **„construiește și testează” din OS (4.5)** și **hub-ul din OS (4.6)** — nefăcute. **Azi nu e comandat nimănui** (aștepta Etapa 3). A doua jumătate a ideii, mai târziu: **Kronos-Cod** (Kronos învață să scrie cod rulându-l într-un loc închis) — parcat; examenul lui îl pregătește acum agentul `examene`.

### D. Siguranța: ce ne poate costa săptămâni
| Riscul | Starea | Propunere |
|---|---|---|
| **Toate cele patru depozite sunt publice** (hub, Kronos, OS, Cyber-GPU) — văzut în lista contului; Kronos verificat și din afară | oricine poate citi planurile, jurnalul și codul. N-am găsit chei, tokenuri sau parole în ele; adresele releului nu sunt în hub | **hotărârea lui Adrian**: dacă e cu voie (teste gratuite), rămâne; dacă nu, se fac private (de văzut întâi minutele de teste) |
| **Nicio copie a modelelor și a datelor în afara workstation-ului** | stick, SSD și Kingston sunt în același calculator | copie pe TUF prin rețea sau pe un disc extern la o vizită; apoi automat după fiecare model bun |
| **TUF e punct unic**: releu, punte, Dispecer, banc, candidați | cu TUF căzut nu conducem OS-ul de departe | o pagină „cum refaci rolul TUF pe alt calculator într-o oră”; bancul are rezervă în testele de pe GitHub |
| Releul e pe internet | studiul de siguranță e aprobat, nefăcut | studiul 1 al centrului; amănuntele lui **nu se scriu într-un depozit public** |
| Licențele | „de verificat cu un avocat înainte de investitori” (principiul 19); o sursă de date e generată de alt model (fabulele) | de ținut minte înaintea oricărei prezentări în afară |
| Abonamentul | tot lucrul stă pe sesiuni; după 25 dec planul scade | ordinea în care rărim sesiunile, scrisă dinainte (`RESURSE.md`) |

### E. Începute și lăsate
- **Navigatorul:** motorul e predat de 40 de ori și copiat în OS, dar **nu e legat de navigatorul din OS** (`web/`): Adrian nu poate deschide încă un site cu el, iar pragul „ce cer site-urile” nu se poate măsura. Lipsește și lista lui Adrian de 15–20 de site-uri (D2).
- **Ziua uneltelor pe workstation (5.7):** aproape toate uneltele desktopului sunt probate doar în QEMU.
- **Ideea lui Adrian „copierea progresivă”** (3 dec): „de evaluat”, neevaluată. Alte 8 fișe din `idei/` stau pe „propus” fără răspuns.
- **Suita office:** starea din hub e din 6 noiembrie; drumul ei în OS (P5-07) n-are plan.
- **Cereri fără răspuns:** 7 „aștept da”; întrebările Navigatorului către centru (filmele; citirea testelor publice); întrebarea laboratorului (parola de control doar pe ecranul OS-ului); eticheta `stabil-2026-12-08` cerută de Cyber-GPU.
- Wi-Fi pasul 6; imprimanta (D4); prezentarea (oprită din 5 dec).

## 4. Ce urmează — ordinea propusă
1. **Fără Adrian, de acum:** K-C1 la prima confirmare a OS-ului; probele C-206; Dispecerul etapa 2; agentul `examene`; studiile centrului; răspunsurile restante ale centrului.
2. **O vizită la workstation (~30–40 de minute)** deblochează tot grupul A: BIOS, ceasul de pază, cheile pe Kingston, proba de pe telefon. După ea pornește numărătoarea celor 7 zile fără Windows.
3. **Kronos:** conversația (K-C1, apoi valul doi de date) → cele 20 de întrebări citite de Adrian → memoria cu căutare → context → raționament → planificare → cod. Mărimea crește doar când cea de azi nu mai învață.
4. **Spațiul de lucru pentru cod (Etapa 4), în paralel:** laboratorul ia editorul (4.2) după Dispecer; OS-ul ia Git cu rețea (4.1) după C-206.
5. **Navigatorul legat în OS**, cu lista de site-uri.
6. **Copiile de siguranță** în afara workstation-ului.

## 5. Hotărârile care îl așteaptă pe Adrian (pe scurt; lista întreagă dimineața)
1. ~~Depozitele publice~~ — **hotărât 22 dec 23:46: „Deocamdată stăm pe gratuit”** (rămân publice). Urmarea: nimic sensibil în ele (regula 20), iar amănuntele studiului de siguranță nu se scriu în hub.
2. Memoria cu căutare imediat după conversație — da / nu.
3. Spațiul de lucru pentru cod pornit acum, în paralel — da / nu.
4. Copia modelelor: pe TUF prin rețea sau pe disc la vizită.
5. Vizita la workstation: când.
6. Cele 7 „aștept da” ale sesiunilor.

## 6. Ce n-am putut verifica
- Hub-ul, OS-ul și Cyber-GPU „publice”: din lista contului, nu și din afară (pagina n-a putut fi citită de două ori; limita e a uneltei de citit). Kronos: verificat din afară.
- Fereastra de conversație din OS: nu știu dacă a fost reparată după 21 dec.
- Depozitul suitei office și cel `Cyber-multiverse`: necitite.

## 7. Ce face centrul pe Opus cu această analiză
- Dimineața: lista din §5 către Adrian, o întrebare pe rând, cu „ce câștigăm / ce riscăm”.
- La fiecare „da”: `nota decizie`, apoi comanda către sesiune (un rând din tabelele §3 = o comandă de cel mult 15 rânduri).
- Răspunsurile restante ale centrului (§3 E) se dau din `DECIZII.md` (citirea standardelor și a testelor publice e permisă de principiul 17).
- Rândurile din §3 se bifează aici, cu data, când dovada e în hub. Nimic din §3 B și D nu se hotărăște pe Opus fără Adrian.
