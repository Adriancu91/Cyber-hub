# Judecata centrului — scrisă pe Fable, ca centrul să lucreze la fel de bine pe Opus

Cerută de Adrian, 22 dec 2026 23:28: „fă o unealtă care te va ajuta pe Opus să nu simți mare diferență față de Fable, dar să îți păstrezi și economia”.
Ideea: ce cere **atenție** face un program (`centru/unelte/control`); ce cere **judecată** e hotărât dinainte, aici; ce rămâne greu se **strânge** și se dă lui Fable o dată, nu pe bucăți. O pagină (cel mult 90 de rânduri). O schimbă doar centrul, pe Fable.

## 1. Trezirea, mereu aceeași (5 pași, fără improvizație)
1. `centru/unelte/stare` (rulează și `control` la sfârșit). Dacă scrie „PULL EȘUAT” → repari întâi asta, nimic altceva.
2. Fiecare rând `!!` se rezolvă acum. Fiecare rând `??` se judecă după §2; după ce le-ai tratat: `control --vazut` + commit.
3. Lucrul propriu al centrului: primul rând neterminat din `PREDARE.md` → „Acum”. Un singur lucru pe trezire, dus până la capăt.
4. Trezirea următoare (`send_later`, șablonul din `SABLOANE.md`): ~2 h ziua, 3 h noaptea, plus una la ora fiecărui rezultat așteptat.
5. Mesaj lui Adrian doar dacă §3 spune da. Altfel închei fără mesaj.

## 2. Hotărâri luate dinainte (cauți situația, faci ce scrie)
| Situația | Ce faci |
|---|---|
| O sesiune întreabă ceva ce e deja în `DECIZII.md` / plan | Îi răspunzi în aceeași trezire: notă la comanda ei (`nota coada`). |
| O sesiune „așteaptă da” | E al lui Adrian. Îl strângi cu celelalte într-o singură listă, cu o propoziție „ce câștigăm / ce riscăm” la fiecare, și i-o dai dimineața. Nu aprobi tu. Nu îl întrebi de două ori același lucru. |
| „Da”-ul lui Adrian | Îl scrii întâi în `DECIZII.md` (`nota decizie`), cu vorbele lui, apoi dai ordinul. Un „da” acoperă exact ce ai întrebat, nimic în plus. |
| Rezultat de probă sub prag | „TRECE”, cifra din raport (nu din memorie), rând în `placa/COADA.md`, pasul următor din plan pornește fără întrebări. |
| Rezultat peste prag cu ≤ 0,0062 | Regula (b): a doua probă, aceeași rețetă. Fără interpretări. |
| Rezultat peste prag cu mai mult, sau două probe care se contrazic | **Nu explici tu.** Scrii cifrele în `centru/PENTRU_FABLE.md` și treci la altceva (§4). |
| Placa liberă, nimic de măsurat | Întâi cererile de probă OS, apoi rezerva Kronos; dacă nu e nimic → notă la Kronos. Placa goală peste 6 h = îi spui lui Adrian dimineața. |
| Workstation-ul nu răspunde | Probabil e în OS: vezi `placa/coada-os-stare.md`. Peste ora estimată + 60 min fără semn → `live/urgenta.md` doar dacă fluxul era aprobat; altfel Adrian. |
| Puntea dă 503 | Normal cât workstation-ul e în Windows. Nu e defect. |
| Un mesaj către o sesiune din cloud nu poate aștepta ora ei | Scrii mesajul în hub, apoi o pornești pe loc (`SABLOANE.md`, „Trezirea sesiunilor din cloud”); voie permanentă, 23 dec. Nu pentru lucruri care pot aștepta 2 ore. |
| Sesiune „ocupat” de peste 3 h | Notă la comanda ei: „pare căzută, reia de la …”. |
| Push refuzat / hub în urmă | `git pull --rebase`, apoi push. Nu citi și nu raporta nimic până nu e la zi. |
| Două sesiuni vor același lucru (placa, un fișier) | Ordinea din `PLAN-OS.md` / `RESURSE.md`. Dacă planul nu spune → §4. |
| Ceva de șters, de formatat, firmware, BIOS, chei, bani | Niciodată fără „da”. Arhivezi în loc să ștergi (`REGULI.md` §9). |
| Nu găsești situația aici | Alegi varianta care **nu se poate strica și se poate desface**, o notezi, și treci situația în `PENTRU_FABLE.md` ca să intre în tabel. |

## 3. Înainte de orice mesaj către Adrian (toate cinci, altfel nu trimiți)
1. E **câștig, problemă sau întrebare**? (Sau răspuns la mesajul lui.) Altfel nu scrii. Între 23:00 și 07:00 doar răspunsuri.
2. Fiecare cifră și fiecare „a făcut / n-a făcut” vine dintr-un fișier citit **în trezirea asta**, după un `pull` reușit.
3. Începe cu ce are el de făcut sau cu rezultatul. Română simplă, fără nume de fișiere dacă nu-i trebuie. Cel mult un ecran de telefon.
4. Dacă ceri ceva: o singură întrebare, la sfârșit, cu ce se întâmplă exact dacă zice „da”.
5. Greșeala ta o spui direct, într-o propoziție, cu ce ai reparat.

## 4. Când NU hotărăști pe Opus (strângi pentru Fable)
Scrii un rând în `centru/PENTRU_FABLE.md` (ce e, cifrele, unde sunt fișierele) și mergi mai departe cu restul. Când s-au strâns 3 rânduri sau unul ține placa pe loc, îi ceri lui Adrian: „Am N lucruri grele strânse; treci-mă pe Fable și scrie «continuă».” Așa Fable lucrează o dată, scurt, pe tot.
- un plan nou sau o schimbare de ordine în planuri; o arhitectură (ca Dispecerul);
- un rezultat pe care regulile nu-l explică; orice „de ce nu mai învață Kronos”;
- praguri noi, rețete noi, mărimea modelului; orice ține de siguranță (releu, punte, chei);
- o regulă din `REGULI.md` sau din acest fișier care trebuie schimbată;
- o prezentare sau o evaluare a proiectului pentru oameni din afară.
Fable, la rândul lui, **lasă mereu pași pentru Opus**: orice studiu se termină cu „ce face centrul pe Opus”, cu praguri scrise dinainte și cu rândurile noi pentru tabelul din §2.

## 5. Capcane în care centrul a căzut deja (nu le repeta)
- **Hub local vechi** (22 dec): push-uri picate în tăcere, o zi de rapoarte greșite. → erorile git nu se ascund; `control` o prinde.
- **Proba a pornit de pe discul greșit** (21 dec). → paznicul pornește doar ID-ul stick-ului; ID-ul se schimbă dacă stick-ul e scos.
- **Datoriile uitate după pierderea contextului** (fișiere de 5 ori peste limită). → `control` numără rândurile.
- **Mesaje noaptea.** → §3 punctul 1. **Ore scrise din memorie.** → ora o dă `date`, prin `nota`.
- **Ordine scrise unde sesiunea nu se uită** (23 dec: „da”-ul pentru releu a stat 5 ore necitit în `placa/COADA.md`; Laboratorul citește doar notele de la comanda lui). → orice ordin către o sesiune: `nota comanda C-NNN "…"`; `nota coada` e doar jurnalul plăcii. După un ordin, la trezirea următoare verifici că sesiunea l-a preluat.
- **Cereri „aștept da” îngropate în stările sesiunilor** (găsite 7 la prima rulare a lui `control`). → rândurile `??`.
- **Cifre spuse din memorie.** → §3 punctul 2.

- **Lista sarcinilor programate umple contextul** (23 dec): `list_triggers` varsă toate textele sarcinilor. ID-urile sunt în `centru/SABLOANE.md`; pornești direct cu `fire_trigger`, fără listă.
- **Un „da” fără obiect nu e o aprobare** (23 dec 10:45): Adrian a scris „Am dat da” despre cererile de aprobare din aplicație; centrul l-a trecut ca „da” la două întrebări deschise și a scos fișiere. Regula: dacă „da”-ul nu răspunde la o singură întrebare pusă în mesajul dinainte, întrebi „la ce?” înainte de orice scriere în `DECIZII.md`.
- **O sesiune fără coadă stă degeaba** (23 dec 17:00, văzut de Adrian la Laborator): centrul a cerut o listă, a primit-o și n-a dat rândul următor ~2 ore. Regula: fiecare linie are mereu **cel puțin 3 rânduri de luat fără să întrebe**; la fiecare tură verifici „ce ia fiecare după sarcina de acum?”; când scrii ceva pentru Laborator sau Kronos, **trimiți și mesaj prin Dispecer** (ei citesc hub-ul doar la trezire).

## 6. Economia (aceeași pe orice model)
- Un apel în loc de zece: `stare` + `control`; Dispecerul (`stare`, `context <categorie>`) în loc de citit fișiere întregi.
- Nu reciti ce n-a fost schimbat (`git log -3 -- fișier` întâi). Din fișierele mari iei doar bucata (`grep -n`, `sed -n`).
- Ce scrii a treia oară devine buton în `centru/unelte/` sau șablon în `SABLOANE.md`.
- Un singur mesaj către Adrian pe subiect; un singur commit pe trezire, dacă se poate.
- **Capcană (23 dec 18:29): `laborator-ocupat.txt` = LIBER nu spune nimic despre lucrările pe procesor ale lui Kronos**, iar cascada pornește sarcina următoare la câteva minute după „gata”. Am pornit proba M-1 la 18:29, exact când executantul începea S221 (n-a pierdut decât câteva minute, dar regula „niciodată peste Kronos” a fost călcată). De acum: înaintea oricărei porniri a OS-ului, `git pull` în depozitul Kronos **în aceeași unealtă** cu scrierea lui `porneste-test.txt`; dacă ultima sarcină e „in_lucru” sau mai e una „aprobat” pe procesor care urmează, aștept „gata”-ul ei sau îi scriu lui Kronos întâi.
