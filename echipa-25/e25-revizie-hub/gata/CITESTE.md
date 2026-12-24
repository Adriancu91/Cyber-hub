# gata/ — runda a patra a reviziei hub-ului (nota centrului 24 dec 07:30)

**Runda a șaptea (24 dec 11:39–11:45):** `gata/BUTOANE.md` (comenzile de copiere a `prag_comenzi.py` + `verifica_stari.py` în `centru/unelte/`, cu butoanele bash `gata/butoane/prag-comenzi` și `verifica-stari`, și cele 2 rânduri pentru `centru/SABLOANE.md`; probat pe o clonă), `gata/STARE-REZULTAT.md` (rândurile scurte `- stare:` / `- rezultat:` la C-210 și C-205 + notele pentru proiecte; opțional `pune_stare_rezultat.py --aplica`, cu paza „rândul neschimbat de la 11:40”). `verifica_stari.py` are acum și capcana `SEMN` (semnul `ocupat` nereînnoit).

**Runda a șasea (24 dec 09:41–09:50):** `gata/IN-VIGOARE.md` (rândul `- în vigoare:` la C-205 / C-210 / C-211, cu `pune_in_vigoare.py`, întâi el, apoi `prag_comenzi.py --aplica`), `gata/PARTEA-4.md` refăcută (9 + 5; `propuneri.py` nu mai pune de două ori ce e deja pus), `gata/RUNDA-6.md` (trecerea prin stări, butonul `verifica_stari.py`, regulile 6.1–6.5 opționale).

**Runda a cincea (24 dec 08:41–08:52):** părțile 1–3 sunt puse de centru (08:20). **Partea 4 se citește acum din `gata/PARTEA-4.md`** (diferența întreagă, fișier cu fișier, pe hub-ul de azi) și se pune cu `propuneri.py --aplica`; pragul pe comandă, a doua trecere și propunerile noi (3.5b, 5.2–5.4, 3.7): `gata/RUNDA-5.md`. Tabelul „Partea 4” de mai jos e cel din runda a patra; numerele bune sunt în PARTEA-4.md. `aplica.sh` nu se mai rulează (ar reface părțile 1–3).

Scris de `e25-revizie-hub`, 24 dec 2026, 07:41–08:00, pe hub-ul de la commit-ul `ab45d918b` și următoarele. **Nimic pus în hub**: totul stă aici, gata de aplicat.

## Cum aplici (o comandă + o verificare)
```
bash echipa-25/e25-revizie-hub/gata/aplica.sh            # părțile 1–4, trei commituri, fără push
bash echipa-25/e25-revizie-hub/gata/aplica.sh --fara-4   # doar părțile 1–3, două commituri
```
- Commitul 1: copiile întregi în `arhiva/2026-12-24/` (`COMENZI.md`, `COADA-UNELTE.md`, `ACUM.md`, `placa-COADA.md`), verificate cu `cmp` (REGULI §9).
- Commitul 2: versiunile scurte + verificările de mai jos (dacă una iese „NU”, scriptul se oprește înainte de commit).
- Commitul 3: partea 4 (`propuneri.py --aplica`); fiecare fișier atins are întâi copia întreagă în `arhiva/2026-12-24/`.
- Programele lucrează pe **forma de azi** a fișierelor, nu pe o copie veche: dacă între timp s-au schimbat, scurtarea se reface singură; ce nu se mai potrivește se **sare** și se spune („SĂRIT …”).
- Probat de două ori pe o clonă a hub-ului (07:52 și 07:55): trece de la cap la coadă, `exit 0`, nicio propunere sărită.
- Să vezi doar ce s-ar face, fără să schimbi nimic: `python3 echipa-25/e25-revizie-hub/gata/<program>.py` (fără `--aplica`) scrie aici, în `gata/`.

## Ce face fiecare fișier
| Fișier | Ce s-a mutat, unde | Cum verifici | Numerele (hub la 07:44) |
|---|---|---|---|
| `scurteaza_comenzi.py` → `COMENZI.md` | (R1) la fiecare `- rezultat:` rămâne **cea mai nouă intrare a fiecărui proiect**; (R1b) rezultatele tăiate pe 22 dec la jumătate de frază (C-191, C-192, C-194, C-197, nimic mai nou de 19 dec) → doar trimiterea la arhive; (R2) 5 note ale centrului răspunse sau înlocuite (C-206 22 dec 22:58 și 23 dec 05:01; C-208 05:01; C-209 10:43 și 10:45, „ANULAT”); (R3) 6 rânduri de istorie (C-205 rândul „kronos:” din 21–22 dec, C-197 rândul „kronos:” din 10–12 dec, cele 3 rezultate C-193 din 8–10 dec → un rând). Lista exactă: secțiunea nouă **„Mutate pe 24 dec 2026”** de la sfârșit. Totul întreg în `arhiva/2026-12-24/COMENZI.md`. | `python3 …/scurteaza_comenzi.py --verifica`: titlurile, `- data:`, `- stare:` neschimbate (54 de rânduri); **notele centrului de la C-205, C-210, C-211 întregi** (23); fiecare bucată plecată se găsește întocmai în arhivă (42); niciun rând nou afară de cele scurtate; sub 80 KiB | **93.199 → 76.311 octeți (74,5 KiB)**; 205 → 214 rânduri (lista de la sfârșit are 10). Pleacă 42 de bucăți, ~17 KB, din care C-210 singură 8,7 KB de rezultate. |
| `scurteaza_coada_unelte.py` → `laborator-tuf/COADA-UNELTE.md` | Sus rămân: nota **07:10** („5 locuri”, paza pe baterie), **L7** (definiția 19:45 + ultima stare 05:52), **04:44** (proba paginii Telecomenzii), plus două pe care le-am păstrat fiindcă 07:10 se sprijină pe ele: **23:46** (singura care spune ce face „modul de supraviețuire”) și **23:44** (de acolo rămân: laptopul nu adoarme, limita de viteză la urcări, simulările pe placa video oprite, frâna de 98 °C). Un rând nou sus spune asta. Pleacă 16 note ale centrului (19:15 împlinită; L7 cu programele 1.3–1.8; pazele din 00:16 și 03:34, la zi în 07:10; ordinele 20:20–22:06, înlocuite), „Coada veche (C-198)”, „Rămase din coada veche”, nota 10 dec 22:15 și 2 rânduri din „Cum lucrezi” (9 dec, C-190) → **`arhiva/2026-12-24/COADA-UNELTE-note.md`**, fiecare bloc cu motivul sub el. Antetul: „Comanda în vigoare: C-193” → „Comenzile tale: cele cu `laborator-tuf` în titlu…” (1.12). **„Coada de acum” (L1–L6) și secțiunea plăcii video (G0–G3) nu sunt atinse.** | `--verifica`: niciun rând nou afară de rândul de sus și antet; fiecare rând plecat e în arhiva de note (76); L1–L6 și G0–G3 neatinse; cele 6 note de sus prezente; ≤ 100 de rânduri | **181 → 87 de rânduri**; 40.766 → 17.037 octeți. Pleacă 76 de rânduri. |
| `ACUM.md` | Rescris după `centru/PREDARE.md` 07:45 și `DECIZII.md`: împuternicirea de azi (07:22) și granițele ei; Echipa 25 până luni; ce așteaptă de la Adrian (laptopul TUF scos: hotărât 07:09; resetarea de mâine 09:30); un rând pe proiect pentru 9 proiecte (erau 6; noi: Examene, Telecomanda, Echipa 25; Suita → OS în loc de „oprită”, 1.10); placa; „De nu uitat” (bateria TUF; ceasul de pază; amintirea „2 din 4” la mărire, 4.6). Forma veche: `arhiva/2026-12-24/ACUM.md`. | `aplica.sh` îl pune doar dacă `ACUM.md` e încă cel din 23 dec 05:07 (SHA-256 scris în script) | 24 → 33 de rânduri (limita 40); pleacă 14, vin 22. |
| `placa-COADA-acum.md` → „Acum” din `placa/COADA.md` | Tabelul „Acum (22 dec, seara)” (K-C1 „așteaptă”, C-206 p. 1–2) → „Acum (24 dec, 07:50)”: S228 în Windows, M-1 din nou, M-2 / K3 / copierea prin punte, G-1 + brațul B, ecranul viu; stick `cand-801k`, Q-23, urgența 14. **Jurnalul plăcii nu e atins.** | se pune doar dacă secțiunea e încă cea din 22 dec (SHA-256 în script) | 60 → 62 de rânduri (limita 80); pleacă 5, vin 7. |
| `propuneri.py` (+ `RESURSE.md`, `PROIECTE.md`, `README.md` de aici) | Partea 4, vezi tabelul de mai jos. Previzualizarea: `gata/fisiere/<cale>` (fără `COMENZI.md`, care e prea viu). | rulat fără `--aplica`: fiecare propunere „DA” sau „SĂRIT” cu motivul; pentru fiecare fișier: rânduri înainte / după, câte pleacă, câte vin | vezi mai jos |

## Partea 4 — propunerile rămase, făcute fișiere (în `propuneri.py`)
| Nr. | Fișierul | Ce | Rânduri: înainte → după (pleacă / vin) |
|---|---|---|---|
| 1.4 + 3.3 | `RESURSE.md` (întreg) | placa: „Kronos lucrează în Windows” → antrenările în OS, Windows rezervă; TUF cu pazele de azi; excepțiile C-190 scoase; orarul trimite la DECIZII r. 21 (OS și Cyber-GPU erau la 2 / 3 ore); calea lui `REGULI_CASCADA.md` | 51 → 44 (18 / 13) |
| 1.4 | `placa/GHID_OPUS.md` | rândul „Kronos lucrează în Windows” | 56 → 56 (1 / 1) |
| 1.6 | `COMENZI.md` C-209 | notă: „limita de învățare” nu mai e condiția pentru 16 × 768 | +1 rând |
| 1.7 | `COMENZI.md` C-203 | numerele 3.4 / 3.5 / 3.6 → 3.5 / 3.6 / 3.7, ca în PLAN-OS | 1 rând schimbat |
| 1.10 | `COMENZI.md` C-198, `PLAN-OS.md` 5.8 și „pe sesiuni” | suita „oprită” → `suita-os` | 1 + 2 rânduri |
| 1.10 + 1.11 + 3.3 | `PROIECTE.md` (întreg) | depozitul Kronos public; secțiuni noi `examene`, `suita-os`, Echipa 25; Kronos se antrenează în OS; orarele → DECIZII; C-183 → C-205 / C-210; 3 legături noi | 51 → 68 (7 / 21) |
| 1.12 | `in-lucru/README.md`, `REGULI.md` §1–§2, `DECIZII.md` r. 4 | „Lucrul continuu” inexistent → §4–§5; calea `REGULI_CASCADA.md`; `kronos-exec` în §1; „înlocuiește: …” doar când schimbă ceva | câte 1 rând |
| ext. | `REGULI.md` §1, `DECIZII.md` r. 21 | Echipa 25 „23–25 dec” → până luni 28 dec 20:00 (Adrian 07:22) | câte 1 rând |
| 2.9 | `posta/centru.md`, `posta/kronos-exec.md` | rândurile fără mesaj → `S-<sesiune>-<n>`; al doilea M-2 → M-2b; M-1 `livrat` → `făcut` | 2 + 1 rânduri |
| 3.5 | `in-lucru/README.md`, `REGULI.md` §4 p. 2 | semnul: primul cuvânt `ocupat` / `liber`; `reînnoit` o dată pe oră la lucrurile lungi | câte 1 rând |
| 4.1 | `centru/PREDARE.md`, `PLAN-OS.md`, `PLAN-15DEC.md` | cele 4 reguli ale turei de control mutate cuvânt cu cuvânt în PREDARE; D0, DK, D2, D5 „✓” cu data; `PLAN-15DEC.md` → `arhiva/2026-12-24/` | PREDARE 55 → 61 (0 / 5); PLAN-OS 4 rânduri |
| 4.2 | `README.md` (întreg), `PANOU.md` | prima pagină: 9 proiecte, fără `PANOU` / `rezumate`; `PANOU.md` → `arhiva/2026-12-24/` | 27 → 17 (18 / 10) |
| 4.5 | `idei/` | cele 3 idei care scriu singure „înlocuit / retras / rezolvat” → `arhiva/idei/` (o idee veche, `2026-11-04_planul-independentei-os.md`, mai pomenește una dintre ele: rămâne context) | 3 fișiere mutate |
| 4.6 | `ACUM.md` (în fișierul de aici) | „La mărirea 16 × 768: amintirea «2 din 4»” | +1 rând |

## Ce NU am făcut fișier (cere o hotărâre a centrului, a lui Adrian sau a stăpânului)
- **2.2** (C-208, sesiunile din cloud și `masuratori.md`): nu știu dacă Dispecerul trezește sesiunile din cloud — o știe centrul. **2.3** (cererile către centru: eticheta Cyber-GPU din 8 dec, parola Telecomenzii, întrebările Navigatorului): răspunsurile sunt ale centrului. **2.5** (rândurile `- stare:` terminate în „· ·”): le rescrie fiecare proiect; R1b a rezolvat doar rezultatele. **2.6** („nou” → „în lucru”): schimbă felul stărilor pe care îl citesc sesiunile și uneltele. **2.7** (Laboratorul în starea C-209): îl scrie Laboratorul. **2.8**: expirat.
- **2.10** — **o contradicție nouă:** `REGULI.md` (aplicat din 1.2) spune că un ordin pus în `placa/COADA.md` nu e valabil, dar `centru/PREDARE.md` („Cine și cum”) spune „Ordinele către sesiuni merg prin hub (`COMENZI.md`, `placa/COADA.md`)”. Una din două trebuie schimbată; capcana de 5 ore din 23 dec a venit exact de aici.
- **3.4** (o stare pentru fiecare pas din PLAN-OS): am pus doar D0 / DK / D2 / D5, cu dovadă; restul pașilor cer dovezile pe care le vede centrul. **3.6** (jurnalul Kronos pe luni): e al lui Kronos. **3.7 / 3.8** (limite în KB pentru o comandă și pentru rapoartele din `rezultate/os-automat/`): pragurile le alege centrul. **3.9** (`posta/kronos.md`, `laborator-tuf/dispecer/masuratori.md`, `laborator-tuf/aplicatii/`): centrul alege calea. **3.10** (antetul stărilor Echipei 25): e în `echipa-25/REGULI.md`, al centrului. **4.3 / 4.4** (fișierele vechi din `integrare/` și din `laborator-tuf/`): le hotărăsc stăpânii. **4.5** restul (regula de arhivare a ideilor, lista „propus” de peste 30 de zile pentru Adrian).

## Văzute azi (noi, pentru centru)
- **Marja lui `COMENZI.md`:** după scurtare 74,5 KiB; C-210 a crescut cu ~3 KB doar între 07:08 și 07:44. Fără o limită în KB pe comandă (3.7), fișierul trece iar de 80 KiB în ~1–2 zile.
- **`centru/PREDARE.md`, „Chei de lucru”:** „Coada OS … (următorul: **Q-22**)” și „Repornire de urgență … (următorul: **13**)”, dar în „Acum” al aceleiași fișe: Q-23 și 14 (rândul 13 s-a făcut la 05:53). Tot acolo, rândurile „Echipa 25 (până pe 25 dec 09:00…)” și „Lanțul de poștă … închiderea Echipei 25 pe 25 dec 09:00” se bat cu „VALUL 2” de deasupra. În `live/urgenta.md`, rândul 13 scrie încă `nou`.
- **Notele de sus din `COADA-UNELTE.md`:** după `stare/laborator-tuf.md` (07:20), L7 cu 1.9 și proba paginii Telecomenzii sunt **făcute**; le-am lăsat sus cum ai cerut, dar la trecerea următoare pot pleca și ele.
- **Nota 07:10** pomenește „modul de supraviețuire” fără să-l descrie; descrierea stă doar în nota 23:46 — de aceea am păstrat-o.
