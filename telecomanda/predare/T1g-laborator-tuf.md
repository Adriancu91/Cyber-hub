# PREDARE → laborator-tuf: foaia pentru QEMU, cu telecomanda din `main` de acum (T1-g, C-211)

**Înlocuiește** `T2f-laborator-tuf.md` §1 și §2 și rândul din `T1f-laborator-tuf.md`. Pagina e **aceeași** ca la T1-f (suma: în `stare/telecomanda.md`).
**Ce s-a schimbat:** în `main` sunt, din 25 dec (P6-614), `CEC3`, mouse-ul, tastele, textul copiat și fișierele. Deci pagina **nu** mai trece pe formatul vechi, cum scria rândul 1 din foaia veche.
**Releul adevărat rămâne cum e.** Pagina se pune pe el numai la nota centrului și cu „da”-ul lui Adrian la voi.

## De probat: OS-ul din `main`, în QEMU, pe copia releului
Rândurile 1–7 le-am rulat aici, în cloud, fără KVM, de două ori: au trecut. Un program le face singur: `python3 telecomanda/simulator/proba_t1g.py --os <cyber-universe construit> --poze <dosar>` (~3 minute; Playwright cu Chromium; porturi libere alese de el; folosește `proba_t1c.py` și `proba_t1d.py` de alături). Dacă nu aveți Playwright, se fac de mână.

| Nr. | Ce | Bine înseamnă |
|---|---|---|
| 1 | legarea, „Verifică” după ce ecranul s-a schimbat | în jurnalul OS-ului „primul cadru CEC3”; copia identică; niciun „REFUZAT” |
| 2 | control cu parola de pe ecran; în editor un rând cu ă â î ș ț, Enter | textul întreg |
| 3 | rotița, F2, Page Up | pagina spune că OS-ul nu le știe încă; controlul rămâne |
| 4 | text copiat, în ambele sensuri; un fișier dus și luat înapoi | identice |
| 5 | fila ascunsă cu două fișiere în drum | cel început ajunge, al doilea așteaptă „Pornește” |
| 6 | „doar privesc” | niciun buton de control |
| 7 | QEMU oprit și pornit din nou | se leagă singură în ≤ 15 s, fără control |
| 8 | „Cere control” cât rulează un rând al listei | „control refuzat de OS” și motivul; nicio parolă |
| 9 | „Comenzi”, jos de tot, sertarul cu oprirea și repornirea | cer cele 4 cifre |
| 10 | pe „telefon”, în picioare și culcat, cu fereastra Kronos deschisă | cu „Încape” apăsat o dată bulele se citesc; se vede linia din jurul ecranului; culcat, „Tot ecranul” arată doar imaginea |
| 11 | 11 minute în spatele altei file, cu control | la 10 minute pagina închide ea; la întoarcere se leagă singură și spune cât a stat ascunsă |
| 12 | 1–4 în Firefox | la fel |
| 13 | cifrele din antet la mouse, scris, fereastră trasă | doar scrise. Predicția mea la 1280 × 800, cu KVM: ≥ 13 cadre / s, 65 % |

Predicția mea: 1–12 din prima, 80 %; fiecare în parte, cel puțin 90 %.

## Un rând la rezultat, vă rog
La următorul roșu pe `telecomanda-cec3`: rândurile cu `telecomanda:` din jurnalul serial al acelei rulări. Bănuiala mea: în sesiunea a doua apare „primul cadru: ecranul” în loc de „primul cadru CEC3” (`T1g-cyber-universe.md`).

## Ce așteaptă încă legarea din OS
`schimb/` în forma T1-d (`T1d-laborator-tuf.md`), `legari/` și `plafon/` (`T5-`, `T6-laborator-tuf.md`), `avertizare/` (`T2c-cyber-universe.md`, `T2e-laborator-tuf.md`).
