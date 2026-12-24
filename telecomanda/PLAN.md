# Telecomanda — planul (scris de centru, 2026-12-24 02:30)

**Cererea lui Adrian (24 dec 02:19 și 02:24, `DECIZII.md`):** un program de control de la distanță pentru Cyber Universe OS, ca la un sistem de birou obișnuit: **ecran viu, tastatură și mouse, de pe telefon și de pe alt calculator sau laptop** — pentru momentele când e nevoie de el acolo, când centrul vrea ca el să vadă ecranul și pentru probele uneltelor de zi cu zi. „Pornește toate etapele până la aplicația finală.”

## Ce există deja (de folosit, nu de rescris)
- **„CYBER-ECRAN 1” (C-189, C-198 2.2; adăugat de centru pe 24 dec 03:00, după `telecomanda/TEREN.md` — lipsea din prima formă a planului):** serviciul de ecran la distanță din OS (plăci 64 × 64 schimbate, cadrul `CEC2`, legătură criptată cap la cap, ~14 cadre / s, 10 cât antrenează placa), releul de pe TUF și pagina de telefon a Laboratorului (`laborator-tuf/releu/pagina/`: ecranul, o atingere = un clic, text, 12 taste, starea, repornirea / oprirea antrenării cu cod). Probat în QEMU; **pe workstation ecranul viu încă nu e probat.** Telecomanda se construiește **peste** acestea.
- În OS, modul „viu” (`cyber-universe/docs/LIVE.md`): `captura` (poza ecranului, micșorată, în tonuri de gri), `muta`, `clic`, `scrie`, `tasta`, `ecran` — la comandă, una câte una.
- Puntea OS ↔ releul de pe TUF ↔ rețeaua privată a lui Adrian (telefonul și calculatoarele lui sunt deja legate). **Nimic nu se deschide spre internet.**
- În OS: cititor / scriitor PNG, JPEG, HTTP propriu (`user/src/`).

## Cele trei bucăți
1. **Serviciul din OS** (îl leagă sesiunea OS): ia imaginea desktopului, trimite doar plăcile de ecran schimbate, primește mouse și taste și le dă desktopului adevărat.
2. **Drumul** (Laboratorul TUF + sesiunea OS): un canal nou prin releu, pentru șirul de imagini într-un sens și de comenzi în celălalt; pagina e servită doar în rețeaua privată.
3. **Pagina** (sesiunea `telecomanda`): o singură pagină web, fără instalare, pentru telefon și calculator.

## Etapele (fiecare are o probă scrisă dinainte; nu se sare peste niciuna)
| # | Etapa | Gata când |
|---|---|---|
| T0 | Protocolul și simulatorul: formatul plăcilor de ecran și al comenzilor, scris o dată; un „OS de probă” care joacă un ecran înregistrat | pagina arată ecranul de probă în simulator; codorul și decodorul dau aceiași octeți la dus-întors |
| T1 | **Ecran viu, doar de privit** (color, plăcile schimbate) | în QEMU pe TUF, apoi pe workstation: se vede desktopul, cu întârzierea și cadrele pe secundă măsurate |
| T2 | **Mouse și tastatură de pe calculator** | clic, dublu clic, tras, rotiță, taste cu modificatori, în QEMU apoi pe workstation; cere **cheia lui Adrian** (vezi „Siguranța”) |
| T3 | **Telefonul**: atingere = mouse, tastatură pe ecran, mărire și plimbare, ecran culcat | Adrian deschide un program și scrie un rând de pe telefon |
| T4 | **Confortul**: text copiat în ambele sensuri, trimis și luat fișiere (prin copia punții), calitate după legătură, reluare singură după o cădere | probele fiecăruia, în QEMU |
| T5 | **Forma de aplicație**: pagină care se pune pe ecranul telefonului și ca pictogramă pe calculator; modul „doar privit”; semn pe ecranul OS-ului cât cineva e legat; jurnalul legărilor în OS | Adrian o folosește o zi fără terminal |
| T6 | **Fără să încurce placa**: plafon de cadre cât rulează o antrenare, măsurat | viteza antrenării scade cu cel mult 1 % cu telecomanda pornită (altfel se oprește singură cât lucrează placa) |

**Ținte (le scrie sesiunea ca predicții înainte de fiecare măsurătoare; nu sunt praguri de trecere până nu le fixează centrul):** în rețeaua privată, ≥ 10 cadre / s la mișcare obișnuită pe desktop, întârziere de la clic la imagine ≤ 300 ms, ≤ 1 nucleu de procesor în OS, 0 pe placa video.

## Siguranța (ce se poate scrie aici; restul rămâne la centru)
- Până la T2 e **doar privit**. De la T2, controlul cere o cheie pe care o pune **doar Adrian**; nimeni nu scrie chei, parole sau adrese în hub, în cod sau în probe (probele folosesc o cheie de probă, făcută pe loc).
- Doar prin rețeaua privată; nicio poartă nouă spre internet. Cine stă la calculator are întâietate și poate opri legătura dintr-o tastă.
- Comenzile care cer azi „DA” de la tastatura adevărată **rămân așa**: telecomanda nu le poate da.
- Repornirea releului și orice instalare pe TUF cer „da”-ul lui Adrian **direct în sesiunea Laboratorului** (regula din 23 dec 17:38).
- O slăbiciune găsită pe drum **nu se descrie în hub** (e public): „Aștept centrul: am o constatare de siguranță”.

## Cine ce face
- **`telecomanda`** (cloud, sarcină programată): protocolul, codorul / decodorul (Rust `no_std + alloc`, fără dependențe), pagina, simulatorul, probele, predările. Scrie doar în `telecomanda/`.
- **Sesiunea OS** (C-211): leagă serviciul în OS din predările `telecomanda` (ca la Navigator), pe ramură, cu probă în QEMU.
- **Laboratorul TUF** (C-211): canalul prin releu și probele în QEMU; pe workstation doar după „da”-ul centrului, **niciodată cât rulează o antrenare**.
- **Centrul:** ordinea, verificarea predărilor, probele pe workstation, ce cere „da”-ul lui Adrian.
