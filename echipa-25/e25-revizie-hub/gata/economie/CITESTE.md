# C-213, economia planului: uneltele U1–U4 (e25-revizie-hub, 24 dec 2026, 19:40–20:10)

Toate sunt scrise de noi, în Python fără biblioteci noi. Toate **doar citesc hub-ul și tipăresc**: nu pornesc sesiuni, nu schimbă orare, nu ating chei. Nu le-am mutat nicăieri. Tot ce e mai jos e citire de cod și de istorie git, nimic de pe placă.

**Verificarea, dintr-o comandă** (din rădăcina hub-ului):
`python3 echipa-25/e25-revizie-hub/gata/economie/test_am_treaba.py` → `TOATE TRECUTE (35)` (un hub inventat în /tmp: 27 de cazuri pentru U1, 5 pentru U2, 2 pentru U4, 1 pentru U3).

## U1 · `am-treaba <sesiune>` (`am_treaba.py`)
Tipărește `TREABA: <motive>` (ieșirea 0) sau `NIMIC` (ieșirea 1). `--toate` = un rând pe sesiune; `--la "AAAA-LL-ZZ HH:MM"` = cum arăta hub-ul atunci; `--detalii` = și rândurile noi.
**Motive:** notă nouă (SARCINA / COADA / CLAUDE / PLAN ale ei și comenzile din `COMENZI.md` care o au în antet, fără rândurile `- stare:` / `- **<proiect>:**` / trimiterile la arhivă); poștă necitită (`nou` / `livrat` / `nelivrat`) și rânduri noi în `posta/grup.md`; `PREDARE → <ea>` nouă în starea altcuiva; semn `ocupat` părăsit (peste 3 h); Echipa 25 fără `GATA` / `OPRIT` sus; `GATA` cu lucru făcut după el (stările care mint, nota 18:01 p. 3); proiecte: „următorul pas” cu o bucată care nu e așteptare; „o trecere la N ore” cerută în semn. `NIMIC` și când semnul e `ocupat` proaspăt (sau, la Echipa 25, commit în ultimele 75 de minute).
**„Nou” se socotește de la începutul ultimei rulări** (commitul care a pus `ocupat`), nu de la ultimul commit: o notă venită cât sesiunea lucra poate să nu fi fost citită (așa au „mințit” `e25-sim-b` pe 23 dec 21:39 și `e25-sim-c` pe 24 dec 11:16).

**Proba (pornirile după orarul fiecărei sarcini; adevărul = sesiunea a făcut un commit al ei până la pornirea următoare):**

| Fereastra | Porniri | TREABA + a lucrat | TREABA, n-a lucrat | NIMIC, altă pornire lucra | NIMIC, n-a lucrat | **RATATE** |
|---|---|---|---|---|---|---|
| 21 dec 19:40 → 24 dec 19:40 (72 h, **de reglaj**) | 539 | 243 | 112 | 132 | 52 | **0** |
| la fel, cu regula „văzut” (mai jos, P1) | 539 | 243 | 102 | 132 | 62 | **0** |
| 19 dec 19:40 → 21 dec 19:40 (48 h, **nevăzute**) | 104 | 44 | 55 | 5 | 0 | **0** |

Fișierele: `PROBA-72H.txt`, `PROBA-72H-cu-vazut.txt`, `PROBA-48H-INAINTE.txt`; refacere: `python3 …/proba_am_treaba.py --pana "2026-12-24 19:40"` (35 s).
- **Pragul din sarcină (nicio pornire cu treabă ratată): ținut în toate trei.** Cinstit: fereastra de 72 h a fost folosită la reglaj (prima rulare: 6 ratate, toate înțelese și îndreptate — 3 la OS: „următorul pas” tăiat la „;” și rapoartele „trimis automat” ale plăcii; sim-b / sim-c: nota venită în timpul rulării; telecomanda: „…; altfel …”). Am încercat apoi și o pază de 6 h la începutul rulării: a dat 2 ratate (sim-c are rulări de 8 h cu `reînnoit`), am scos-o. Fereastra de 48 h n-am văzut-o înainte de predicție (`PREDICTIE.md`, U1). **Mai rămâne fereastra de după 24 dec 19:40**, la trecerea următoare.
- **Ce câștigă azi:** 184 din 539 de porniri (34 %) ar fi fost `NIMIC`. Dintre ele, 132 sunt „altă pornire lucra” — acelea ies și azi repede; câștigul adevărat sunt **52 de porniri (10 %) care azi citesc tot hub-ul ca să spună „Nimic nou.”**. Pe 19–21 dec: doar 5 %.
- **Unde greșește spre siguranță (112 „TREABA, n-a lucrat”; defalcarea socotită la 19:58, totalul e același):** cyber-gpu 43 („următorul pas” fără cuvântul „aștept”, deși așteaptă), cyber-universe 20 (coada din depozitul OS nu se vede din hub), navigator 20 (doar „următorul pas”; de ce n-a lucrat în acele ore n-am lămurit), examene 18, revizie-hub 13 (trecerile periodice), kronos 12 (supraveghetorul e lăsat mereu să pornească). P1 și P2 de mai jos ar tăia probabil o bună parte (n-am măsurat cât).
- **Ce nu vede:** coada din depozitul proiectului (`docs/TASKS.md`, `docs/COADA.md`, `plan/coada.md`); **textul lipit de centru la o trezire pe loc** (`fire_trigger`): o pornire cu text are mereu treabă — poarta se pune doar la pornirile din orar.

## U2 · `fisa <sesiune>` (`fisa.py`)
O pagină Markdown: (1) ce e nou — rândurile întregi ale notelor, mesajelor, predărilor și deciziile noi din `DECIZII.md`; (2) semnul, starea (12 rânduri), capul sarcinii și doar titlurile notelor vechi; (3) regulile, cuvânt cu cuvânt: Echipa 25 — `echipa-25/REGULI.md` întreg + `REGULI.md` §2, §7, §8; proiectele — §2, §4–§8; plus rândurile din „În vigoare acum” care o pomenesc și 17, 20, 22, 27. `--scurt` (propunere): regulile doar dacă s-au schimbat de la ultima ei rulare. Exemplu: `FISA-exemplu-e25-sim-c.md`.
**Cuvintele citite la o pornire, azi 20:00 (`fisa --masura`, `FISA-MASURA.txt`):** azi, după REGULI §4 p. 5, **477.712 pentru câte o pornire a celor 21 de sesiuni** (~22.700 de fiecare; cel mai mult: stările celorlalți, ~12.000). Fișa: **90.383 (de 5,3 ori mai puțin)**; scurtă: **69.625 (de 6,9 ori)**. Predicția mea (de 8–20 de ori) n-a ieșit: regulile citate întregi (~1.400 de cuvinte) și deciziile noi de azi (multe) țin fișa mare; la `suita-os` și `examene` (rulări rare) fișa e mare tocmai din deciziile noi.

## U3 · `ritm` + `RITM.md` (`ritm.py`)
`ritm` = tabelul; `ritm economic|normal|plin` = lista schimbărilor pe care le-ar face **centrul** (ID-ul sarcinii, orarul de azi → cel nou, cu `CRON_TZ=Europe/Bucharest`); `ritm --md` scrie `RITM.md`. Verifică singur că fiecare ID apare în hub (azi: toate 20).
**Treptele (propunerea mea; orarul nu se schimbă până luni):** **plin** = azi, 480 de porniri pe zi · **normal** = orarul vechi aprobat pentru după 28 dec (`DECIZII.md` r. 21) + biblioteca la 2 h + Echipa 25 la 2 h = **238** · **economic** = **161**: OS rămâne din oră în oră pe toate treptele („Ce NU se încetinește”), Kronos 3 h, Cyber-GPU 3 h, Examene / Telecomanda / Biblioteca 4 h, Navigator 6 h, Suita 8 h, Echipa 25 la 3 h. Cu poarta `am-treaba`, încă ~10–34 % din porniri s-ar opri din primele secunde. Centrul și Laboratorul TUF nu sunt în tabel (centrul își pune singur trezirile; Laboratorul îl trezește Dispecerul).

## U4 · `sabloane/` + `sablon <nume> câmp=valoare …` (`sablon.py`)
Patru șabloane: `trezire.txt` (un rând: felul, titlul, **unde e nota întreagă**, ce faci în ≤ 25 de cuvinte, unde răspunzi), `nota.md` (De ce / Temeiul / Fă / Nu faci / Linia de sosire), `rezultat.md` (versiunea, lista, pragul scris înainte, ce a rulat și ce nu, punctul înainte și după, verdictul), `registru.txt` (rândul din `DECIZII.md`, vorbele lui Adrian întregi). Umplutorul spune ce câmp lipsește și ține paza Dispecerului (≤ 1.500 de caractere, nimic ce arată a cheie, sumă sau adresă).
**Măsura (`sablon --masura`, `SABLOANE-MASURA.txt`):** cele 43 de mesaje ale centrului din `posta/` au în medie 113 cuvinte (57–185). Trei mesaje adevărate (M-36, M-37, M-43 către Laborator) rescrise cu șablonul: **488 → 119 cuvinte, de 4,1 ori mai scurte** (pragul din plan: de 3 ori — trece). Câștigul vine din faptul că mesajul de azi repetă nota care stă deja în `COADA-UNELTE.md`. Media mesajelor de azi (113) e sub ce credeam (300–600) — „~500 de cuvinte” din nota centrului socotește probabil și nota scrisă alături.

## Propuneri pentru regulile de luni (hotărârea e a lui Adrian, prin centru)
- **P1 — „văzut”:** o pornire cu `TREABA` care n-a găsit nimic de făcut scrie un singur rând `liber · văzut AAAA-LL-ZZ HH:MM · …` (un commit mic). `am-treaba` o citește deja: notele de până atunci nu mai sunt „noi”. În probă: 10 porniri în plus tăiate.
- **P2 — „următorul pas”:** când proiectul așteaptă, semnul începe cu `aștept …` (azi cyber-gpu scrie „verdictele probelor … (după legarea în OS)”). La cyber-gpu ar fi tăiat probabil cele 43 (nemăsurat).
- **P3 — poarta:** la pornirea din orar, primul lucru e `centru/unelte/am-treaba <ID>`; `NIMIC` → „Nimic nou.” fără să citească restul. Trezirile cu text (`fire_trigger`) sar poarta.
- **P4 — fișa:** în loc de REGULI §4 p. 5, sesiunea citește `fisa <ID>` (sau `--scurt`), iar fișierele întregi doar când fișa le pomenește.

## Mutarea în `centru/unelte/` (o face doar centrul; probată pe o clonă la 20:06: toate patru merg de acolo)
```
G=echipa-25/e25-revizie-hub/gata/economie
cp $G/am_treaba.py $G/fisa.py $G/ritm.py $G/sablon.py centru/unelte/
cp $G/butoane/am-treaba $G/butoane/fisa $G/butoane/ritm $G/butoane/sablon centru/unelte/
mkdir -p centru/sabloane && cp $G/sabloane/* centru/sabloane/
cp $G/RITM.md centru/RITM.md
```
Rândul pentru `centru/SABLOANE.md`: `- **Economia (C-213):** am-treaba <ID> | --toate · fisa <ID> [--scurt] | --masura · ritm [economic|normal|plin] · sablon trezire|nota|rezultat|registru câmp=… (șabloanele în centru/sabloane/).`
