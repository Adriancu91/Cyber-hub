#!/usr/bin/env python3
"""Partea (4) a rundei a patra (e25-revizie-hub, 24 dec 2026): propunerile rămase, gata de pus. Scris de noi.

Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py             # doar arată: scrie fișierele noi în gata/fisiere/<cale>
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica    # copiile întregi în arhiva/2026-12-24/, apoi schimbările
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py --doar 1.4,1.10   # doar unele propuneri (merge și cu --aplica)
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica --fara 4.2,5.3   # toate, afară de unele
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica --doar 3.7        # pragul pe comandă (schimbă o regulă: doar cerut pe nume)

Două feluri de schimbări:
  * ÎNTREG: fișierul se înlocuiește cu gata/<nume>, doar dacă fișierul de azi e exact cel citit de mine (SHA-256);
  * ÎNLOCUIRE: un text vechi, care trebuie să apară o singură dată, devine textul nou. Altfel propunerea se sare și se spune de ce.
Nimic nu se șterge: înainte de prima schimbare a unui fișier, copia lui întreagă merge în arhiva/2026-12-24/ (dacă nu e deja).
"""
import hashlib
import os
import sys

AICI = os.path.dirname(os.path.abspath(__file__))
ARH = 'arhiva/2026-12-24/partea-4'  # copiile de dinaintea părții 4 (în arhiva/2026-12-24/ stau deja cele de dinaintea părților 1–3)

INTREG = [  # (propunerea, fișierul, SHA-256 al formei citite, fișierul nou din gata/, motivul)
    ('1.4+3.3', 'RESURSE.md', '45d3d18d574c7c458f6a3ea20edf5f5223d74641454d315ed5cf66cb908d6e63', 'RESURSE.md',
     'placa: „Kronos lucrează în Windows” → antrenările în OS (DECIZII 3, 9; C-205); TUF: pazele de azi; excepțiile C-190 încheiate; orarul trimite la DECIZII r. 21'),
    ('1.10+1.11+3.3', 'PROIECTE.md', '9136c9b00cbc6d2b3bcee2746942dcd0fd7ba00118248e5e0c79fe50313d8480', 'PROIECTE.md',
     'depozitul Kronos e public; examene, suita-os, Echipa 25 lipseau; orarele trimit la DECIZII r. 21; C-183 închisă'),
    ('4.2', 'README.md', 'b4270c1e2936a31c4562e60fd7073af144cc15385928f7b66a5798c8bdb1ef05', 'README.md',
     'prima pagină numea doar 3 proiecte și trimitea la `PANOU.md` (gol din 8 dec) și la `rezumate/` (oprite din 24 oct)'),
]

MUTARI = [  # (propunerea, de unde, unde, motivul) — copia merge întâi în arhivă, apoi pleacă din locul vechi
    ('4.1', 'PLAN-15DEC.md', 'arhiva/2026-12-24/PLAN-15DEC.md', 'planul turei din 15 dec, depășit; cele 4 reguli ale turei trec în `centru/PREDARE.md` (tot 4.1); 0 trimiteri vii'),
    ('4.2', 'PANOU.md', 'arhiva/2026-12-24/PANOU.md', '„înlocuit” de `ACUM.md` din 8 dec; singura trimitere era în `README.md` (4.2)'),
    ('4.5', 'idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md', 'arhiva/idei/2026-11-04_cyber-universe-dezvoltare-din-interior.md', 'ideea scrie singură „înlocuit” (4 nov)'),
    ('4.5', 'idei/2026-11-24-kronos-oracol-513-pytorch.md', 'arhiva/idei/2026-11-24-kronos-oracol-513-pytorch.md', 'ideea scrie singură „retras” (24 nov)'),
    ('4.5', 'idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md', 'arhiva/idei/2026-12-05-cyber-universe-p6-366-adunare-cap-v10.md', 'ideea scrie singură „rezolvat” (5 dec)'),
]

INLOCUIRI = [  # (propunerea, fișierul, textul vechi, textul nou, motivul)
    ('1.4', 'placa/GHID_OPUS.md',
     '- Kronos lucrează în Windows: workstation-ul lăsat în OS peste noapte i-a pierdut o noapte întreagă (6→7 dec).',
     '- Noaptea: o singură antrenare Kronos, aleasă până la 17:15 (`RESURSE.md`, „Placa”); fără ea, workstation-ul stă în Windows pentru rezerva C-196 — pe 6→7 dec, lăsat în OS fără sarcină, s-a pierdut o noapte întreagă.',
     'ghidul repeta regula veche „Kronos lucrează în Windows”, contrară DECIZII 3 / 9'),
    ('1.6', 'COMENZI.md',
     '- suita office: rămâne în afara hub-ului; centrul îi propune lui Adrian cum o reluăm.\n',
     '- suita office: rămâne în afara hub-ului; centrul îi propune lui Adrian cum o reluăm.\n'
     '- **notă centru (24 dec, după `DECIZII.md` 23 dec 10:40):** pentru 16 × 768, condiția „limita de învățare semnalată de Kronos” de mai sus nu mai e valabilă: mărirea vine după EC-1 + G-1 și după comparația A / B (nota din 23 dec 10:40 de la C-205). Peste 16 × 768: alt „da”.\n',
     'Cyber-GPU citește C-209 ca pe comanda lui; condiția veche îl ținea pe loc'),
    ('1.7', 'COMENZI.md', '(3) **3.4 actualizarea singur**', '(3) **3.5 actualizarea singur**', 'numerele din PLAN-OS: 3.5 = actualizarea'),
    ('1.7', 'COMENZI.md', '(4) **3.5 OS-ul instalat pe SSD-ul Kingston**', '(4) **3.6 OS-ul instalat pe SSD-ul Kingston**', 'PLAN-OS: 3.6 = OS-ul pe SSD'),
    ('1.7', 'COMENZI.md', '(5) **3.6 Kronos pornit din OS**', '(5) **3.7 Kronos pornit din OS** (numerele îndreptate după `PLAN-OS.md` pe 24 dec; textul pașilor neschimbat)',
     'PLAN-OS: 3.7 = executantul fără Windows'),
    ('1.10', 'COMENZI.md', '- **suita-office:** rămâne oprită (5.8).',
     '- **suita-office:** proiectul rămâne în afara hub-ului; partea lui pentru OS o face agentul `suita-os` (5.8, C-209).',
     'DECIZII 22 dec 23:19 și 23 dec 08:13: suita în OS reluată prin `suita-os`'),
    ('1.10', 'PLAN-OS.md', '| 5.8 | suita office | rămâne oprită; dă doar fișierele de probă și lista de funcții | — | — |',
     '| 5.8 | suita office (`suita-os`) | proiectul suitei rămâne în afara hub-ului; agentul `suita-os` dă formatele, fișierele de probă și lista de funcții (pentru 5.1–5.3) și cerințele paginii web (pentru N3b) | — | `suita-os/COADA.md` |',
     'Laboratorul și OS-ul citesc planul: „oprită” le spunea să nu aștepte nimic de la suită'),
    ('1.10', 'PLAN-OS.md', '- **Suita office:** oprită (5.8).',
     '- **Suita → OS (`suita-os`):** formatele → funcțiile → cerințele paginii (5.8, `suita-os/COADA.md`).', 'la fel'),
    ('1.12', 'in-lucru/README.md', 'Regulile: `REGULI.md`, secțiunea „Lucrul continuu”.',
     'Regulile: `REGULI.md` §4 (pornirea sesiunii) și §5 (sfârșitul sesiunii).', 'secțiunea „Lucrul continuu” nu există'),
    ('1.12', 'REGULI.md', 'granițele din `REGULI_CASCADA.md`;', 'granițele din `REGULI_CASCADA.md` (depozitul Kronos, `plan/REGULI_CASCADA.md`);',
     'fișierul nu e în hub; fără cale nu se găsește'),
    ('1.12', 'REGULI.md', '| `kronos` | Kronos / Cyberspace (AI propriu) | supraveghetor în cloud + executant pe workstation |',
     '| `kronos` | Kronos / Cyberspace (AI propriu) | supraveghetor în cloud + executant pe workstation (executantul are cutia lui de poștă, `posta/kronos-exec.md`) |',
     '`kronos-exec` are cutie în poștă, dar nu era nicăieri în §1'),
    ('ext', 'REGULI.md', 'sesiuni temporare (23–25 dec 2026), câte una pe sarcină;',
     'sesiuni temporare (23–28 dec 2026, până luni la 20:00; Adrian, 24 dec 07:22), câte una pe sarcină;',
     'Echipa 25 a fost prelungită azi la 07:22'),
    ('1.12', 'DECIZII.md', 'Dedesubt: deciziile noi, cea mai nouă jos, fiecare cu „înlocuiește: …”.',
     'Dedesubt: deciziile noi, cea mai nouă jos, cu „înlocuiește: …” când schimbă o decizie mai veche.',
     'din cele peste 40 de decizii noi, doar câteva au „înlocuiește”: regula scrisă nu se ținea'),
    ('1.12', 'REGULI.md', '| `DECIZII.md` | sus „În vigoare acum”; dedesubt deciziile noi, fiecare cu „înlocuiește: …” |',
     '| `DECIZII.md` | sus „În vigoare acum”; dedesubt deciziile noi, cu „înlocuiește: …” când schimbă o decizie mai veche |',
     'același text ca în antetul `DECIZII.md` (propunerea de mai jos), ca să nu se bată'),
    ('ext', 'DECIZII.md',
     'Orarul (23 dec 16:55, până pe 25 dec 09:00): OS, Cyber-GPU, Navigator, Examene și Echipa 25 din oră în oră; Suita → OS la 2 ore; Kronos neschimbat. De pe 25 dec 09:00: Cyber-GPU la 2 ore, Navigator la 3, Examene la 2, Suita → OS la 4, OS din oră în oră;',
     'Orarul (23 dec 16:55; valul 2, 24 dec 07:22), până luni 28 dec 20:00: OS, Cyber-GPU, Navigator, Examene, Suita → OS (:47), Kronos supraveghetor (:15), `telecomanda` (:34) și Echipa 25 din oră în oră (minutele: `echipa-25/PLAN.md`). De luni 28 dec 20:00 (închiderea Echipei 25): Kronos la 02:15, 05:15, … din 3 în 3 ore, Cyber-GPU la 2 ore, Navigator la 3, Examene la 2, Suita → OS la 4, `telecomanda` la 2, OS din oră în oră;',
     '„În vigoare acum” închidea Echipa 25 și schimba orarul pe 25 dec 09:00; valul 2 a mutat amândouă pe 28 dec 20:00 și a pus Kronos și Suita din oră în oră'),
    ('2.9', 'posta/centru.md',
     'C-208. Răspunsurile sesiunilor la mesajele centrului: un rând, „- M-<n> · ora · <sesiune> · răspunsul”. Nu se trimit mai departe ca mesaje.',
     'C-208. Răspunsurile sesiunilor la mesajele centrului: un rând, „- M-<n> · ora · <sesiune> · răspunsul”. Nu se trimit mai departe ca mesaje. '
     'Un rând care nu răspunde la un mesaj al centrului (o veste sau o întrebare a sesiunii) se scrie „- S-<sesiune>-<n> · ora · …”, ca să nu se încurce cu `M-<n>`.',
     'paza „același M-<n> nu se livrează de două ori” și uneltele de numărat cer numere unice'),
    ('2.9', 'posta/centru.md', '- M-2 · 2026-12-23 08:46 · laborator-tuf ·', '- M-2b · 2026-12-23 08:46 · laborator-tuf ·', 'M-2 apărea de două ori'),
    ('2.9', 'posta/kronos-exec.md', '· obișnuit · **livrat 05:16** ·', '· obișnuit · **făcut 05:16** (răspuns în `posta/centru.md`, transcris de laborator) ·',
     'mesajul a primit răspuns, starea rămăsese „livrat”'),
    ('3.5', 'in-lucru/README.md',
     'Un `ocupat` mai vechi de 3 ore se consideră părăsit (sesiunea a căzut) și poate fi preluat.',
     'Un `ocupat` mai vechi de 3 ore se consideră părăsit (sesiunea a căzut) și poate fi preluat. '
     'Primul cuvânt e mereu `ocupat` sau `liber`; orice altceva se citește `liber`. Un lucru mai lung de 2 ore își rescrie rândul cel puțin o dată pe oră '
     '(`ocupat · început AAAA-LL-ZZ HH:MM · reînnoit AAAA-LL-ZZ HH:MM · …`), iar cele 3 ore se numără de la ultimul „reînnoit” (sau de la „început”, dacă nu e niciunul). Ora se ia din `TZ=Europe/Bucharest date` în clipa scrierii, nu se estimează.',
     'un semn fără `ocupat` / `liber` nu se poate citi, iar un lucru lung își pierdea semnul după 3 ore → două sesiuni deodată'),
    ('3.5', 'REGULI.md', '2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul mai nou de 3 ore → ieși, fără niciun commit.',
     '2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore → ieși, fără niciun commit (regula semnului: `in-lucru/README.md`).',
     'la fel'),
    ('3.5b', 'echipa-25/REGULI.md',
     '2. Dacă `in-lucru/<ID>.md` scrie `ocupat` cu începutul mai nou de 3 ore: mesajul final „Altă sesiune <ID> lucrează.”, fără commit.',
     '2. Dacă `in-lucru/<ID>.md` scrie `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore: mesajul final „Altă sesiune <ID> lucrează.”, fără commit. Un lucru mai lung de 2 ore își rescrie rândul cel puțin o dată pe oră: `ocupat · început … · reînnoit AAAA-LL-ZZ HH:MM · …` (ora din `TZ=Europe/Bucharest date`, nu estimată).',
     'e25-sim-d (estimat 7 h) și e25-sim-c (4 h) lucrează peste 3 ore: fără „reînnoit”, sesiunea de la :45 / :29 îi ia semnul și lucrează a doua oară'),
    ('3.5b', 'telecomanda/CLAUDE.md',
     '2. Dacă `in-lucru/telecomanda.md` scrie `ocupat` cu începutul mai nou de 3 ore: mesajul final „Altă sesiune telecomanda lucrează.”, fără commit.',
     '2. Dacă `in-lucru/telecomanda.md` scrie `ocupat` cu începutul sau cu ultimul `reînnoit` mai nou de 3 ore: mesajul final „Altă sesiune telecomanda lucrează.”, fără commit (regula semnului: `in-lucru/README.md`).',
     'aceeași regulă a semnului ca în `REGULI.md` §4'),
    ('3.5b', 'centru/unelte/control',
     "    m = re.search(r'(\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d)', t)\n",
     "    m = (re.findall(r'(?:început|reînnoit)\\s+(\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d)', t) or re.findall(r'(\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d)', t)[:1] or [None])[-1]  # ultima dintre „început …” / „reînnoit …” (in-lucru/README.md); nu „estimat gata”\n",
     'butonul număra cele 3 ore de la început: o sesiune lungă care se reînnoiește ar ieși „căzută”'),
    ('3.5b', 'centru/unelte/control',
     "        h = (acum - datetime.strptime(m.group(1), '%Y-%m-%d %H:%M')",
     "        h = (acum - datetime.strptime(m, '%Y-%m-%d %H:%M')",
     'la fel (m e acum textul datei)'),
    ('5.2', 'REGULI.md',
     '| `suita-os/` (restul) | descrierile, listele și fișierele de probă | agentul `suita-os` | fișier ≤ 1 MB |',
     '| `suita-os/` (restul) | descrierile, listele și fișierele de probă | agentul `suita-os` | fișier ≤ 1 MB |\n'
     '| `telecomanda/CLAUDE.md`, `telecomanda/PLAN.md`, notele centrului din `telecomanda/COADA.md` | regulile, planul și ordinea agentului Telecomanda (C-211) | centrul | — |\n'
     '| `telecomanda/` (restul) | protocolul, codorul, pagina, simulatorul, predările | agentul `telecomanda` | fișier ≤ 1 MB |',
     'dosarul `telecomanda/` (C-211, 24 dec) nu avea stăpân scris în tabel'),
    ('5.2', 'REGULI.md',
     "| `suita-os` | agentul Suita → OS: formatele, lista de funcții și cerințele paginii web a suitei, pentru OS și Navigator (C-209) | cloud; citește depozitul suitei, scrie doar în hub, `suita-os/` |",
     "| `suita-os` | agentul Suita → OS: formatele, lista de funcții și cerințele paginii web a suitei, pentru OS și Navigator (C-209) | cloud; citește depozitul suitei, scrie doar în hub, `suita-os/` |\n"
     "| `telecomanda` | agentul Telecomanda: ecran viu, tastatură și mouse pentru OS, de pe telefon și de pe alt calculator (C-211) | cloud, fără placă; totul în hub, `telecomanda/` |",
     '`telecomanda` lucrează din 24 dec 02:44, dar nu era în lista proiectelor'),
    ('5.3', 'REGULI.md',
     '| `arhiva/`, `rezumate/`, `prezentari/`, `studiu/`, `sedinta/` | istorie | nu se mai scrie; nu se citește la pornire | — |',
     '| `studiu/<data>_<subiect>/` | studiile și judecățile centrului (azi: `studiu/2026-12-23_programul-x10/`, direcția lui Adrian, și `PROBE-1.md`) | centrul | — |\n'
     '| `arhiva/`, `rezumate/`, `prezentari/`, `sedinta/` | istorie | nu se mai scrie; nu se citește la pornire | — |',
     'tabelul zicea „studiu/ = istorie, nu se mai scrie”, dar acolo s-au făcut 21 de commituri din 23 dec, iar PREDARE trimite la `PROGRAM.md`'),
    ('5.3', 'REGULI.md',
     '| `idei/` | un fișier nou pe idee | oricine propune; doar Adrian aprobă | — |',
     '| `idei/` | un fișier (sau un dosar, pentru o idee cu mai mulți pași) nou pe idee | oricine propune; doar Adrian aprobă | — |',
     '`idei/2026-12-23-adrian-memoria-numarata/` e dosar, cu pașii lui'),
    ('5.4', 'echipa-25/PLAN.md', '| # | Sesiunea | Felul | Ce predă până pe 25 dec 09:00 | Cine preia |', '| # | Sesiunea | Felul | Ce predă (întâi până pe 25 dec 09:00; din valul 2, până luni 28 dec 20:00) | Cine preia |', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('5.4', 'echipa-25/PLAN.md', '2. Verificări mari: 24 dec dimineața și seara (ce e predat, ce bate pasul pe loc → se oprește), **25 dec 09:00 închiderea**.', '2. Verificări mari: în fiecare dimineață și seară (ce e predat, ce bate pasul pe loc → se oprește), **luni 28 dec 20:00 închiderea** (valul 2, mai jos; trezirea de pe 25 dec 09:00 nu mai închide echipa).', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('5.4', 'echipa-25/PLAN.md', 'orarul lor: minutul M, din oră în oră, doar 23–25 dec)', 'orarul lor: minutul M, din oră în oră, 23–28 dec — valul 2, mai jos)', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('5.4', 'echipa-25/PLAN.md', '**Orarul vechi, de pus la loc pe 25 dec:**', '**Orarul vechi, de pus la loc la închiderea echipei (luni 28 dec 20:00, valul 2; întâi era 25 dec):**', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('5.4', 'echipa-25/PLAN.md', 'Acum: din oră în oră, Suita la 2 ore (schimbat 23 dec 16:51).', 'Acum: din oră în oră (23 dec 16:51); Suita → OS și Kronos tot din oră în oră din 24 dec 07:43 (valul 2).', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('5.4', 'echipa-25/PLAN.md', '**Sesiune nouă, în afara echipei (nu se închide pe 25 dec):**', '**Sesiune nouă, în afara echipei (nu se închide odată cu ea):**', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('5.4', 'echipa-25/PLAN.md', 'Pe 25 dec 09:00, odată cu orarul vechi: de rărit la 2 ore', 'La închiderea echipei (luni 28 dec 20:00), odată cu orarul vechi: de rărit la 2 ore', '„închiderea pe 25 dec” din partea de sus a planului se bate cu „Valul 2” de la sfârșitul lui; la trezirea de pe 25 dec 09:00 cine citește doar partea de sus închide echipa și pune orarul vechi'),
    ('3.7', 'REGULI.md',
     '| `COMENZI.md` | doar comenzile deschise | centrul scrie comanda; proiectul schimbă doar `- stare:` și `- rezultat:` la comenzile lui | 15 rânduri pe comandă |',
     '| `COMENZI.md` | doar comenzile deschise | centrul scrie comanda; proiectul schimbă doar `- stare:` și `- rezultat:` la comenzile lui | fișierul ≤ 80.000 de octeți (`wc -c`); o comandă ≤ 15 rânduri și ≤ 8.000 de octeți; o notă a centrului ≤ 1.500, `- stare:` ≤ 800, `- rezultat:` ≤ 1.500 (pragul pe comandă: sub tabel) |',
     'rândul „15 rânduri pe comandă” nu ține mărimea: C-210 are 20 de rânduri, dar 21,7 KB (un rând până la 2,6 KB); fișierul a trecut iar de 80.000 la 08:41, la 20 de minute după scurtare'),
    ('3.7', 'REGULI.md', 'În repo-uri scrie doar agentul proiectului.',
     '**Pragul pe comandă (`COMENZI.md`, 24 dec):** când o comandă trece de 8.000 de octeți, centrul scrie întâi rândul `- în vigoare:` (ordinele și aprobările încă valabile, pe scurt, cu data notei și trimiterea la `DECIZII.md`), apoi rulează `centru/unelte/prag-comenzi --aplica`: copia întreagă a fișierului merge în `arhiva/<data>/COMENZI-<HHMM>.md`, iar la comandă rămân `data`, `stare`, `ce`, rândurile fără dată, `- în vigoare:`, ultimele 3 note ale centrului și `- rezultat:` (cea mai nouă intrare a fiecărui proiect); notele plecate devin un singur rând cu trimiterea la arhivă. O notă mai lungă de 1.500 de octeți se scrie într-un fișier (`integrare/<id>/`, `studiu/…`), iar la comandă rămân fraza ei și calea. Fără `--aplica`, butonul doar arată mărimile.\n\n'
     'În repo-uri scrie doar agentul proiectului.',
     'regula de mutare a notelor vechi, scrisă o dată, ca a patra scurtare să fie un buton (regula „a treia oară”, 22 dec)'),
    ('3.7', 'COMENZI.md',
     'Fiecare comandă are `- data:`, `- stare:`, `- ce:`, `- rezultat:` și cel mult 15 rânduri.',
     'Fiecare comandă are `- data:`, `- stare:`, `- ce:`, `- rezultat:` și cel mult 15 rânduri și 8.000 de octeți (`REGULI.md` §3); ordinele și aprobările încă valabile ale unei comenzi lungi stau pe scurt în rândul `- în vigoare:`.',
     'același prag, scris unde îl văd sesiunile'),
    ('4.1', 'centru/PREDARE.md', '## Datoriile centrului (',
     '## Tura de control (regulile din `PLAN-15DEC.md`, 15 dec — fișierul e acum în `arhiva/2026-12-24/`; mutate aici pe 24 dec)\n'
     '1. Placa: niciodată goală. Liberă + probă gata → o pornești; liberă fără probă → rezerva Kronos (C-196 / C-201 p.4).\n'
     '2. Sesiunile: `in-lucru/*.md` „ocupat” de peste 3 ore = căzută → notă la comanda ei; „liber” cu „aștept centrul” → răspunzi la comanda ei în aceeași tură.\n'
     '3. Ordinea: nimic din rândul A(n+1) nu ia placa înaintea lui A(n), afară de rezerva Kronos.\n'
     '4. Lui Adrian: doar rezultate, întrebări sau o sesiune blocată pe care nu o poți debloca singur. Doar în română.\n\n'
     '## Datoriile centrului (',
     'cele 4 reguli ale turei nu stăteau nicăieri altundeva; `PLAN-15DEC.md` pleacă în arhivă'),
    ('4.1', 'PLAN-OS.md', '| D0 | noaptea repetată în OS (pasul 1.2) | acum |', '| D0 | noaptea repetată în OS (pasul 1.2) | ✓ 13 dec 08:15 (`DECIZII.md`) |', '„acum”, deși „da”-ul e din 13 dec'),
    ('4.1', 'PLAN-OS.md', '| DK | „da” pentru pachetul S181 pe disc (1.3); marja K1 (0,0062 sau 0,0082) | acum |',
     '| DK | „da” pentru pachetul S181 pe disc (1.3); marja K1 (0,0062 sau 0,0082) | ✓ 13 dec 08:15 (`DECIZII.md`) |', 'la fel'),
    ('4.1', 'PLAN-OS.md', '| D2 | lista celor 15–20 de site-uri care trebuie să meargă | până la N3b |',
     '| D2 | lista celor 15–20 de site-uri care trebuie să meargă | ✓ 15 dec 18:24: 13 site-uri (`DECIZII.md`) |', 'lista a venit pe 15 dec'),
    ('4.1', 'PLAN-OS.md', '| D5 | e-mailul: unealtă proprie sau prin navigator | înainte de 5.6 |',
     '| D5 | e-mailul: unealtă proprie sau prin navigator | ✓ 15 dec 18:24: ambele (unealta proprie în OS + webmail prin navigator) |', 'răspunsul din 15 dec'),
    # —— runda a șasea (24 dec 09:45): regulile pentru stări; schimbă reguli, deci doar cerute pe nume (--doar 6.1,…) ——
    ('6.1', 'echipa-25/REGULI.md',
     '4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push.',
     '4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push. '
     'Dacă `stare/<ID>.md` are sus `GATA` (pornești pe o notă nouă a centrului), în **același commit** primul rând al stării devine '
     '`ÎN LUCRU: nota centrului AAAA-LL-ZZ HH:MM` (restul neatins); `GATA` se pune la loc doar la sfârșit (§5).',
     'e25-cercetas, e25-sim-b și e25-revizie-hub (24 dec, ~09:45) lucrau cu `GATA` sus: `centru/unelte/posta` îi arăta terminați'),
    ('6.2', 'echipa-25/REGULI.md',
     'Când toți pașii sunt gata: `GATA` pe primul rând.',
     'Când toți pașii sunt gata: `GATA` pe primul rând. Orele din `stare`, `jurnal` și `in-lucru` se iau din `TZ=Europe/Bucharest date` '
     'chiar înaintea commitului, nu se estimează: nu pot trece de ora commitului (`centru/unelte/verifica-stari` le arată).',
     '24 dec ~09:45: 6 stări din Echipa 25 (și un semn `liber`) scriau ore cu 3–27 de minute după commitul lor'),
    ('6.3', 'REGULI.md',
     '1. `stare/<ID>.md` rescris complet după `stare/_SABLON.md`, cel mult 40 de rânduri. Starea nu e jurnal.',
     '1. `stare/<ID>.md` rescris complet după `stare/_SABLON.md`, cel mult 40 de rânduri. Starea nu e jurnal. '
     'Ora din `Actualizat` (și din `terminat`, p. 4) se ia din `TZ=Europe/Bucharest date` chiar înaintea commitului: nu se estimează.',
     'OS (+19 min), Laboratorul (+5), Navigator (+4), suita-os (+4) scriau ora de după commit: centrul citea „la zi” ce nu era încă'),
    ('6.4', 'stare/_SABLON.md', '(ora României)', '(ora României, din `TZ=Europe/Bucharest date` chiar înaintea commitului)',
     'șablonul e locul de unde se copiază rândul: acolo se vede regula'),
    ('6.5', 'centru/unelte/posta',
     'grep -l "^OPRIT\\|OPRIT:" stare/e25-*.md 2>/dev/null | head -8; grep -l "^GATA" stare/e25-*.md 2>/dev/null | head -8',
     'grep -l "^OPRIT\\|OPRIT:" stare/e25-*.md 2>/dev/null | head -8\n'
     'for f in $(grep -l "^GATA" stare/e25-*.md 2>/dev/null | head -8); do i="in-lucru/$(basename "$f")"; '
     'if grep -q "^ocupat" "$i" 2>/dev/null; then echo "$f — GATA în stare, dar semnul e ocupat: LUCREAZĂ"; else echo "$f"; fi; done',
     'butonul arăta `GATA` și sesiunile care lucrau deja la o notă nouă (azi: e25-cercetas, e25-note, e25-sim-b)'),
]


def sha(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()


def main():
    if not os.path.exists('COMENZI.md'):
        sys.exit('Rulează din rădăcina hub-ului.')
    aplica = '--aplica' in sys.argv
    doar = None
    if '--doar' in sys.argv:
        doar = set(sys.argv[sys.argv.index('--doar') + 1].split(','))
    # 3.7 schimbă o regulă: se pune doar cerută pe nume (--doar 3.7)
    OPTIONALE = {'3.7', '6.1', '6.2', '6.3', '6.4', '6.5'}
    fara = set(sys.argv[sys.argv.index('--fara') + 1].split(',')) if '--fara' in sys.argv else set()
    alese = lambda p: ((doar is None and p not in OPTIONALE) or (doar is not None and any(x in doar for x in p.split('+')))) and not any(x in fara for x in p.split('+'))
    noi, sarite, facute = {}, [], []
    citeste = lambda f: noi[f] if f in noi else open(f, encoding='utf-8').read()
    for p, f, baza, nume, motiv in INTREG:
        if not alese(p):
            continue
        azi = citeste(f)
        if sha(azi) != baza:
            sarite.append((p, f, 'fișierul s-a schimbat după ce l-am citit (SHA-256 altul): de refăcut pe forma nouă'))
            continue
        nou = open(os.path.join(AICI, nume), encoding='utf-8').read()
        noi[f] = nou
        facute.append((p, f, f'întreg: {azi.count(chr(10))} → {nou.count(chr(10))} rânduri', motiv))
    for p, f, vechi, nou_t, motiv in INLOCUIRI:
        if not alese(p):
            continue
        azi = citeste(f)
        if nou_t in azi:  # textul nou e deja acolo (de multe ori îl conține pe cel vechi: altfel s-ar pune a doua oară)
            sarite.append((p, f, 'DEJA PUS: textul nou e deja în fișier'))
            continue
        n = azi.count(vechi)
        if n != 1:
            sarite.append((p, f, f'textul vechi apare de {n} ori (trebuie o dată): poate e deja pus sau s-a schimbat'))
            continue
        noi[f] = azi.replace(vechi, nou_t)
        facute.append((p, f, 'înlocuire', motiv))
    mutari = []
    for p, src, dst, motiv in MUTARI:
        if not alese(p):
            continue
        if not os.path.exists(src):
            sarite.append((p, src, 'nu mai există (poate e deja mutat)'))
        elif os.path.exists(dst):
            sarite.append((p, src, f'{dst} există deja'))
        else:
            mutari.append((src, dst))
            facute.append((p, src, f'mutat → {dst}', motiv))
    for p, f, ce, motiv in facute:
        print(f'  DA    {p:13} {f:24} {ce} — {motiv}')
    for p, f, de_ce in sarite:
        print(f'  SĂRIT {p:13} {f:24} {de_ce}')
    for f, t in noi.items():
        vechi = open(f, encoding='utf-8').read()
        v, n = vechi.split('\n'), t.split('\n')
        print(f'  {f}: {len(v) - 1} → {len(n) - 1} rânduri; pleacă {len([l for l in v if l not in n])}, vin {len([l for l in n if l not in v])}')
    if not aplica:
        for f, t in noi.items():
            dest = os.path.join(AICI, 'fisiere', f)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, 'w', encoding='utf-8').write(t)
        print('Scrise doar în gata/fisiere/ (nimic schimbat în hub).')
        return
    os.makedirs(ARH, exist_ok=True)
    for f, t in noi.items():
        copie = os.path.join(ARH, f.replace('/', '-'))
        vechi = open(f, 'rb').read()
        if os.path.exists(copie) and open(copie, 'rb').read() != vechi:
            # o copie mai veche există deja (de la o aplicare de dinainte): forma de acum merge alături, cu ora
            from datetime import datetime, timedelta, timezone
            copie = f'{copie}-{datetime.now(timezone(timedelta(hours=2))):%H%M}'
        if not os.path.exists(copie):
            open(copie, 'wb').write(vechi)
            if open(copie, 'rb').read() != vechi:
                sys.exit(f'Copia {copie} nu e identică: mă opresc înainte să schimb {f}.')
        open(f, 'w', encoding='utf-8').write(t)
        print(f'  pus: {f} (forma de dinainte: {copie})')
    for src, dst in mutari:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        date = open(src, 'rb').read()
        open(dst, 'wb').write(date)
        if open(dst, 'rb').read() != date:
            sys.exit(f'Copia {dst} nu e identică: mă opresc înainte să mut.')
        os.remove(src)
        print(f'  mutat: {src} → {dst} (identic la octet)')


if __name__ == '__main__':
    main()
