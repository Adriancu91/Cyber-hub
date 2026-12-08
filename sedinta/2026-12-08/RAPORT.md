# Ședința generală C-190 — RAPORT: inventar și analiză

**Scris:** 8 dec 2026, ~11:00 (ora României) · **de:** sesiunea Cyber Universe OS pe Fable, la cererea directă a lui Adrian din chat
(8 dec ~10:20: „analizezi, vezi ce oprim, ce aruncăm, unde greșim, ce urmează; redistribui sarcinile; facem o sesiune nouă a centrului”).
**Statut:** PROPUNERE. Nimic din ce scrie aici nu e în vigoare până la „da”-ul lui Adrian. Nimic nu a fost șters sau mutat.
**Fișierele pachetului:** `RAPORT.md` (acesta) · `PLAN.md` (organizarea nouă, deciziile SG-1…SG-15, sarcinile) · `CENTRU-PORNIRE.md` (pentru chatul nou al centrului) · `SARCINI-PROGRAMATE.md` (textele noi ale sarcinilor programate) · `ciorne/` (textele noi pentru `REGULI.md`, capul lui `DECIZII.md` și `RESURSE.md`). Forma a doua, după o verificare independentă.
**De unde vin datele:** predările C-190 ale OS, Cyber-GPU și laboratorului TUF; pentru Kronos (fără predare) din `stare/kronos.md`, `jurnal/kronos.md`, `plan/coada.md`, `plan/pentru_adrian.md`; plus `COMENZI.md`, `DECIZII.md`, `REGULI.md`, `RESURSE.md`, `placa/`, cele două `CLAUDE.md`, `REGULI_CASCADA.md`, sarcinile programate. Repo-ul `cyber-gpu` nu a fost citit direct (doar fișierele lui din hub). Ce e marcat „de verificat” nu e sigur.

## 1. Unde suntem (pe scurt)
| Proiect | Ce merge, dovedit | Ce stă |
|---|---|---|
| **Cyber Universe OS** | `main` construiește, CI 631 verde, `os-631`. Antrenarea #513 pe placă, date reale, lot 6: **70,2 ms / pas = 43 753 simb/s (~112 % din Windows)**, determinist. Ciclul automat de teste, rețea, stick, agentul de bord, ecranul la distanță (pașii 1, 2, 4). | `--date-reale` are fix 10 pași. P6-388, P6-399 pasul 3 și 5, P6-351 (proba paznicului), discul neformatat (C-188). |
| **Cyber-GPU** | 1–5 dec pasul a coborât 108 → 70,3 ms. F7 (FlashAttention) pe placă: 63,9 ms = 48 069 simb/s (~123 %), **oprit** (pierderea pasului 8 abătută 1,31e-3 > 1e-3). Lot 9: 46 016 simb/s (date sintetice) = recordul din `placa/record.json`. | Din 5 dec pasul implicit nu s-a mai mișcat. După F7 lista de câștiguri mari e practic goală. |
| **Kronos** | Rețeta „A la 38 min” atinge în 38 min ținta veche de 60 (2 semințe). L3 („ferestre scurte întâi”) confirmat la 38 și 76 min. Pachetul pentru antrenarea în OS livrat (S165). | S171 la noapte (aprobat). S172 așteaptă „da/nu”. Poarta K1 și proba P1 (c) nu pot rula până nu există antrenarea lungă în OS. |
| **Laboratorul TUF** | ~90 de unelte livrate și unite în `main`; bucla proprie de teste; arhiva Kronos (48,4 GB); simulările L (L3 a intrat la Kronos). Navigator 32,0 %. | N2 (172 de commit-uri) neunit și cu 4 conflicte față de `main`. Wi-Fi: codul e în `main`, proba pe placa reală așteaptă „DA”. |
| **Suita office** | 0.9.6 pe ThinkPad. | Nicio veste în hub din 6 nov (32 de zile). Nu se dirijează prin hub (decizia din 20 oct). |

**Ținta ×5 (C-170, P = V × R × D ≥ 5):** azi R × D ≈ 1,58 (60 min → 38 min, în Windows). V (viteza OS față de Windows) e 1,12 azi și 1,23 cu F7, dar **V contează doar când antrenarea rulează în OS** — iar asta nu se poate încă (10 pași). Socoteala mea: P ≈ 1,6 azi; ≈ 1,8–1,9 abia după ce antrenarea lungă merge în OS. Cea mai mare pârghie măsurată până acum e timpul de antrenare: dublarea lui a adus −0,113 la română, de 4–5 ori mai mult decât orice truc (S170).

## 2. Unde greșim (cauze, cu cifre)
1. **Drumul de la idee la cifra de pe placă e prea lung: 8–13 ore de obicei, 35 de ore în cel mai rău caz.** Fiecare probă cere un Release întreg pe GitHub (~55 min când merge bine, până la 2,5–3 ore cu coadă), chiar când pentru placă nu e nimic nou. Aproape tot timpul CI (~95 % din 1 602 minute-mașină) îl mănâncă simulările de placă — generația de azi și toate cele vechi — refăcute la fiecare Release.
2. **Drumul scurt există și nu e folosit.** `tools/candidat.sh` + `tests/set-placa.txt` scot pe TUF un „candidat de placă” (`cand-NNNx`) în 7,5–9,6 minute (măsurat pe 4 dec). Niciun `cand-` nu apare în rapoarte. Lipsesc: proba paznicului (P6-351) și, posibil, un drept pe tokenul TUF.
3. **Probele merg una câte una și peste jumătate pică.** Din ~24 de variante judecate pe placă într-o săptămână, ~14 au ieșit „nu”. Fiecare a avut Release propriu, notă, predicție, legare. Regula „un singur lucru nou pe test” a devenit frână pentru măsurători.
4. **Sesiuni care pornesc fără să aibă ce face.** Cyber-GPU: 22 de sesiuni la rând (6–7 dec) „niciun cod”. OS: între un sfert și o treime din intrările pe 8 zile sunt „trecere scurtă” (45 din 182 în jurnal; 57 din 175 în `STATE.md`). Kronos: ~35 % din trecerile supraveghetorului nu aduc nimic. Fiecare trecere goală face totuși 2 commit-uri în hub și unul în repo, deși regula spune „fără commit”.
5. **Fișierele de pornire s-au umflat fiindcă stările sunt folosite ca jurnal.** OS citește peste 10 000 de rânduri, Cyber-GPU peste 17 000, laboratorul ~4 500; `plan/coada.md` are 1,17 MB cu sarcinile vii la sfârșit. Regula „stare de cel mult ~40 de rânduri, rescrisă complet” e respectată doar de Kronos.
6. **`COMENZI.md` a devenit jurnal și avizier.** 189 de comenzi, 870 KB; ~30 terminate dar neînchise; 23 fără rândul `- stare:` (de aceea C-188 a fost ratată o dimineață); notele centrului ajung sub comanda greșită (rezultate F7 stau în C-165).
7. **Aceeași regulă e scrisă în mai multe locuri și nimeni nu le aduce la zi.** Vezi §4. Kronos lucrează după regula plăcii din 19 nov, centrul după cea din 30 nov.
8. **Placa stă.** Kronos a antrenat ~24 de ore din 168 (14 %). Peste 30 de ore s-au pierdut în așteptări (bilet rămas după un test, workstation blocat o noapte în OS, un `git pull` blocat, verdictul care vine doar la trecerea de 3 ore).
9. **Fiecare îl așteaptă pe celălalt la F7.** OS așteaptă „varianta F7 reparată”; Cyber-GPU spune că fără placă nu poate găsi cauza. Adrian a cerut (8 dec 09:12) întâi cauza, apoi o antrenare lungă ca judecător: amândouă cer placa, deci merg într-un singur pachet (SG-1).
10. **Laboratorul lucrează în loturi tot mai mici, pe o țintă care nu mai poate urca.** Navigatorul a stat la ~32 % în ultimele ~65 de loturi, fiindcă JavaScript și DOM (34 din 100 de puncte) sunt la zero până la N3. Predarea lui are două greșeli: „Wi-Fi nu a început” (codul e în `main`, os-628) și „N3 = moduri de scriere” (ordinul lui Adrian din 7 dec: N3 = motorul JavaScript).
11. **Versiuni șterse cu teste în așteptare.** Pe GitHub mai sunt doar os-625, 628–631 și patru vechi. os-616 (cifra pentru P6-388), os-611 și os-620 (versiunea recordului) nu mai există; `RELEASES_PASTRATE.md` s-a oprit la os-295.
12. **Nume care înseamnă mai multe lucruri.** „K1” are trei sensuri (paza de memorie, poarta Kronos, treapta „limba”); la fel P1, R4, L2 / L3; laboratorul are trei numerotări (#NN, P6-TUF-NN, „lotul NN”).

## 3. Ce oprim și ce parcăm (propuneri — nimic nu se șterge)
| Ce | De ce | Propunere |
|---|---|---|
| Micro-vitezele sub ~1 ms (logit f16 C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul automat) | Câștig ≤ 1–2 % fiecare, cost un Release și o probă fiecare | **Parcate** până după verdictul F7 și antrenarea lungă în OS |
| Familiile închise cu verdict NU (atenția A2 / v6, F1 și „D1”, `-rcm`, `-dy`, `-lns`, `-rw`, `-pp`, `d3p`, înregistratorul de pas, `cp.async`) | Deja judecate pe placă | Un tabel „închise — nu se reiau” în starea Cyber-GPU; opțiunile rămân în cod |
| Loturile mici de CSS la navigator (N2) | Bara nu mai poate urca fără JavaScript | Unire, apoi **N3 = motorul JavaScript**, în loturi mari |
| Trecerile goale (OS la 30 min, Cyber-GPU din oră în oră) | Zero rezultat, umflă fișierele | Sesiuni mai rare, o sarcină întreagă pe sesiune (`PLAN.md` §4, SG-4) |
| Coordonatorul hub-ului și `PANOU.md` | Oprit din 24 oct; panoul e din 26 oct | Desființat formal; în loc, `ACUM.md` ținut de centru |
| Panoul live TUF | Deja pe pauză (C-189, 7 dec) | Rămâne pe pauză; pasul 3 din C-189 parcat odată cu el |
| Scrierile pe placa laptopului GA106 (C-116 pasul 3) | TUF e acum mașină de lucru pe Ubuntu | Parcat |
| Kronos-Cod (C-28), „Kronos își alege datele” (C-62), C-85 pașii 6–8, S3, S73, S131 | Fără mișcare de săptămâni; Adrian, 16 nov: „lasă codul” | Parcate scris, cu un rând fiecare |
| Suita office în hub | Nu se dirijează prin hub | Stare marcată „adormit din 6 nov”; C-65 închisă ca „în chatul suitei” |
| C-7, C-11 (din 22 oct), C-184 | Depășite de C-143, de proiectul cyber-gpu, respectiv de C-188 | Închise ca „înlocuit” |

## 4. Reguli care se contrazic — și textul unic propus
| Subiect | Ce scrie azi (și unde) | Textul unic propus |
|---|---|---|
| **A cui e placa** | 4 texte: „stăpân Kronos” (RESURSE tabelul 1); „teste la orice oră, Kronos pe pauză” (RESURSE tabelul 2); „pe lucrări, zi și noapte” (`placa/COADA.md`); „ziua OS, noaptea Kronos 19–07” (REGULI_CASCADA, practica din 5 dec) | **Ziua 07:00–19:00 probele OS / driver, noaptea 19:00–07:00 Kronos.** Un singur text, în `RESURSE.md`, cu excepțiile ei scrise tot acolo, doar de centru (SG-5). |
| **Kronos „pe pauză” (C-156)** | RESURSE: „nicio antrenare”; în fapt S146–S170 au rulat, S171 e aprobată | „Laboratorul Kronos rulează noaptea. Linia lungă de conversație rămâne pe pauză.” **Cere „da”** (SG-5). |
| **Memoria plăcii la Kronos** | 7.000 MB oprire (CLAUDE.md Kronos, REGULI_CASCADA, executant) vs 7.000 avertizare / 7.900 oprire (DECIZII 1 dec) | Alege Adrian (SG-6): rămâne 7.000 cum e în cod, sau 7.900 cu schimbări în `cyberspace`. Până atunci, cifra mai strictă. |
| **Lista proiectelor** | 3 în REGULI și CLAUDE.md, 4 în PROIECTE.md; în fapt 5 + centrul | REGULI: `kronos`, `cyber-universe`, `cyber-gpu`, `laborator-tuf`, `suita-office` (adormit), plus centrul |
| **Un singur lucru nou pe test** | DECIZII 22 oct (D-013), REGULI | Rămâne pentru tot ce schimbă drumul implicit. Pentru **măsurători** (opțiuni oprite implicit): pachet mic, cu condițiile H3. **Cere „da”** (SG-2). |
| **Ce înseamnă „GATA DE TEST”** | GHID §2: Release + CI GitHub verde; C-181: „TUF principal, GitHub rezervă” | Probă pe placă = candidat `cand-NNNx` verde pe TUF **sau** Release oficial. Record / implicit = doar pe Release oficial `os-NNN`. (SG-3) |
| **Trecerea fără nimic de făcut** | REGULI: „fără commit”; practica: 2–3 commit-uri | Verifici întâi dacă ai de lucru; **abia apoi** scrii `ocupat`. Fără lucru = zero commit-uri. |
| **De unde ia OS-ul sarcinile** | CLAUDE.md: din `TASKS.md`; în fapt: din C-158 și din predări | O singură coadă: secțiunea „Coada” din `docs/TASKS.md`. C-157 și C-158 se închid. |
| **Cât de des verifică centrul** | „din oră în oră” / „la 20 de minute” / „la ~10 minute” | Verificări la :50, din 2 în 2 ore între 07 și 23, plus o trezire pentru fiecare rezultat așteptat |
| **Numele hub-ului** | `cyber-hub` (CLAUDE.md-uri) vs `Cyber-hub` | `Adriancu91/Cyber-hub`, cu C mare, peste tot |
| **Laptopul TUF** | „Windows 11, sub 5,5 GB” (CLAUDE.md Kronos); lipsă din RESURSE | RESURSE: TUF = laboratorul, Ubuntu, sub 5,5 GB memorie video, paza termică |
| **Navigator fără / cu JavaScript; N3** | Ambele texte în COADA-UNELTE; predarea zice altceva | N3 = motorul JavaScript (Adrian, 7 dec) |
| **Panoul live** | Cerut de C-179 / C-181 / C-182, pus pe pauză de C-189, dar pasul 3 din C-189 e o filă în el | Panoul rămâne pe pauză; pasul 3 din C-189 parcat până atunci (SG-12) |
| **Discul** | C-184 (partiție pe NVMe) vs C-188 (SSD SATA nou) | C-188; C-184 „înlocuit” |
| **Biblioteci străine** | „de la zero, fără raft” vs `office/vendor/` (zip, flate2) și cutii de pe crates.io | De lămurit cu Adrian într-un rând în DECIZII (SG-12) |
Alte texte depășite (fără decizie, doar de adus la zi): programul din `PROIECTE.md` („OS de 8 ori pe zi”), ThinkPad „1–2 săptămâni de la 20 oct”, „coada testelor” din RESURSE (oprită la 21 nov), GHID §1b / §3 / §7, D-003 / D-006 din OS, `docs/SCHEDULE.md`, promptul Cyber-GPU (vorbește de C-18 / C-20).

## 5. Lucruri care par uitate
- **Proba paznicului pe workstation** (P6-351), **formatarea SSD-ului** (C-188), **proba ecranului la distanță** (C-189 pasul 5), **cifra `cpu proba-rezervare 500`** (P6-388): toate cer câteva minute cu Adrian la workstation și țin pe loc „mutarea în OS”.
- **Un punct stabil nou pentru Cyber-GPU**: singurul tag e din 23 oct; `main` nu există; copia din hub e din 21 nov.
- **Defectul E10** (C-170 U2, „prioritar” din 30 nov) a mai apărut pe 2 și 5 dec. **B-007** (eroare rară de memorie a nucleului, 16 nov) e nelămurită. **Oprirea la `i7-citit` după FLR** (6 din 487 de jurnale).
- **„dO lângă subnormalele f16 la lot 6”** privește și drumul implicit, nu doar F7 — nemăsurat.
- **Lanțul pe placă P7** (aprobat 21 nov): nicio treaptă predată — de verificat.
- **Propunerea „`std` pentru OS”** (6 dec) nu are verdictul sesiunii OS și nici decizia lui Adrian; de ea depind PDF-ul și foile de calcul.
- **Cheia reală de semnare a actualizărilor** (de făcut pe TUF cu Adrian) — de verificat dacă s-a făcut. **D-011**: criptografia proprie „nu pentru date sensibile până la o verificare separată”, dar pe ea stau seiful și comenzile semnate. **D-015**: „de verificat cu un avocat” — nefăcut.
- **Scadențe fără stăpân:** decizia de hardware „la jumătatea lui decembrie” (cumpărare 10–15 ian 2027).
- **Estimarea „când ne mutăm definitiv în OS”** (cerută 7 dec): a răspuns doar Kronos (5–9 zile de lucru după antrenarea lungă în OS).
- **Procesele de fundal de pe TUF** (`ci-tuf.sh`, serviciul panoului, raportul de duminică) nu sunt sesiuni și nu se opresc singure în pauză.
- **Trei valori pentru reperul Windows** (39 115 / 39 265 / 39 300) și un record oficial măsurat pe date sintetice, la alt lot decât reperul.

## 6. Ce se arhivează (mutat, nu șters — cine și cum e în `PLAN.md` §6)
| Fișier | Azi | Rămâne scurt |
|---|---|---|
| `COMENZI.md` (hub) | 870 KB, 189 comenzi | doar comenzile deschise (~20), ≤ 15 rânduri fiecare |
| `stare/cyber-gpu.md` | 565 KB | ≤ 40 de rânduri (97 % e istorie) |
| `stare/cyber-universe.md` | 482 KB | ≤ 40 de rânduri |
| `DECIZII.md` | 84 KB | sus „În vigoare acum” (~35 de rânduri) |
| `docs/STATE.md` (OS) | 1,15 MB, 3 547 rânduri | ≤ 150 de rânduri |
| `docs/TASKS.md` (OS) | 242 KB | „Coada” + sarcinile deschise + tabelul fazelor |
| `plan/coada.md` (Kronos) | 1,17 MB | ≤ 300 de rânduri, sarcinile vii sus |
| `laborator-tuf/raport.md` | 343 KB | `stare/laborator-tuf.md` ≤ 40 de rânduri |
| `docs/IMPLEMENTATION_STATUS.md` (Cyber-GPU) | 9 871 rânduri | ≤ 200 de rânduri |
| `RESURSE.md`, `PROIECTE.md`, `PANOU.md`, GHID, `placa/COADA.md` | depășite | rescrise la zi |
