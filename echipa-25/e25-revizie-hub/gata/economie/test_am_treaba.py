#!/usr/bin/env python3
"""Testele lui `am-treaba` pe un hub inventat (C-213, U1). Scris de noi. Fac un depozit git în /tmp, nu ating hub-ul.
Rulare: python3 test_am_treaba.py   → „TOATE TRECUTE (N)” sau lista celor picate; ieșirea 1 la orice picat."""
import os
import subprocess
import sys
import tempfile
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import am_treaba as A  # noqa: E402

D = tempfile.mkdtemp(prefix='hub-inventat-')
picate, trecute = [], [0]


def scrie(cale, text, ora, mesaj, autor='Adriancu91'):
    p = os.path.join(D, cale)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(text)
    env = dict(os.environ, GIT_AUTHOR_DATE=f'{ora} +0200', GIT_COMMITTER_DATE=f'{ora} +0200',
               GIT_AUTHOR_NAME=autor, GIT_AUTHOR_EMAIL='x@example.invalid', GIT_COMMITTER_NAME=autor,
               GIT_COMMITTER_EMAIL='x@example.invalid')
    subprocess.run(['git', '-C', D, 'add', '-A'], check=True, env=env)
    subprocess.run(['git', '-C', D, 'commit', '-qm', mesaj], check=True, env=env)


def adauga(cale, rand, ora, mesaj, autor='Adriancu91'):
    p = os.path.join(D, cale)
    vechi = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    scrie(cale, vechi + rand + '\n', ora, mesaj, autor)


def vezi(ses, ora, astept, contine=''):
    hub = A.Hub(D, datetime.strptime(ora, A.FMT).replace(tzinfo=A.RO))
    v, motive, _ = A.judeca(hub, ses)
    txt = v + ': ' + '; '.join(motive)
    if v == astept and contine in txt:
        trecute[0] += 1
    else:
        picate.append(f'{ses} la {ora}: aștept {astept} „{contine}”, am primit {txt}')


subprocess.run(['git', 'init', '-q', D], check=True)
S = 'e25-sim-c'
# 1. pornirea: sarcina, semnul, starea GATA
scrie(f'echipa-25/{S}/SARCINA.md', '# sarcina\n- pasul 1\n', '2026-12-24 08:00', 'centru: sarcina')
scrie('COMENZI.md', '# Comenzi\n### C-210 · cyber-gpu, cyber-universe · PROGRAMUL\n- stare: nou\n', '2026-12-24 08:01', 'centru: comenzi')
scrie('posta/grup.md', '# Poșta grupului\n', '2026-12-24 08:02', 'centru: posta')
scrie(f'in-lucru/{S}.md', 'ocupat · început 2026-12-24 09:00 · sarcina: pasul 1 · estimat gata: 10:00\n', '2026-12-24 09:00', f'{S}: semn ocupat')
vezi(S, '2026-12-24 09:30', 'NIMIC', 'altă pornire lucrează')
scrie(f'stare/{S}.md', 'GATA\n# Stare\n', '2026-12-24 09:50', f'{S}: pasul 1 gata; GATA')
scrie(f'in-lucru/{S}.md', 'liber · terminat 2026-12-24 09:50 · următorul pas: niciunul\n', '2026-12-24 09:51', f'{S}: liber')
vezi(S, '2026-12-24 10:29', 'NIMIC')
# 2. o notă nouă a centrului → TREABA
adauga(f'echipa-25/{S}/SARCINA.md', '## Nota centrului, 2026-12-24 10:40 — pasul 2', '2026-12-24 10:40', 'centru: nota sim-c', 'Centrul de comanda')
vezi(S, '2026-12-24 11:29', 'TREABA', 'nota: 1 rânduri noi în echipa-25/e25-sim-c/SARCINA.md')
# 3. nota venită CÂT sesiunea lucra (capcana din 24 dec 11:16): după GATA tot TREABA
scrie(f'in-lucru/{S}.md', 'ocupat · început 2026-12-24 11:30 · sarcina: nota 10:40 · estimat gata: 13:00\n', '2026-12-24 11:30', f'{S}: ocupat')
adauga(f'echipa-25/{S}/SARCINA.md', '## Nota centrului, 2026-12-24 11:50 — pasul 3', '2026-12-24 11:50', 'centru: nota 2', 'Centrul de comanda')
scrie(f'stare/{S}.md', 'GATA\n# Stare (pasul 2)\n', '2026-12-24 12:20', f'{S}: pasul 2; GATA')
scrie(f'in-lucru/{S}.md', 'liber · terminat 2026-12-24 12:20 · următorul pas: niciunul\n', '2026-12-24 12:21', f'{S}: liber')
vezi(S, '2026-12-24 12:29', 'TREABA', 'pasul 3' if False else 'nota: 1 rânduri noi')
# 4. regula propusă „văzut”: pornirea care n-a găsit nimic își scrie semnul → nota de dinainte nu mai e nouă
scrie(f'in-lucru/{S}.md', 'liber · văzut 2026-12-24 12:35 · terminat 2026-12-24 12:20 · următorul pas: niciunul\n', '2026-12-24 12:35', f'{S}: văzut')
vezi(S, '2026-12-24 13:29', 'NIMIC')
# 5. semnul părăsit (peste 3 h) → TREABA semn
scrie(f'in-lucru/{S}.md', 'ocupat · început 2026-12-24 13:30 · sarcina: x · estimat gata: 14:00\n', '2026-12-24 13:30', f'{S}: ocupat')
vezi(S, '2026-12-24 14:29', 'NIMIC', 'altă pornire')
vezi(S, '2026-12-24 16:59', 'TREABA', 'semn: `ocupat` părăsit')
# 6. paza de 75 de minute: semn vechi, dar commit al sesiunii de acum 20 de minute
scrie(f'echipa-25/{S}/x.txt', 'bucata\n', '2026-12-24 16:40', f'{S}: bucata')
vezi(S, '2026-12-24 17:00', 'NIMIC', 'commit de acum 20 min')
# 7. starea fără GATA → TREABA stare
scrie(f'stare/{S}.md', '# Stare (pasul 4 în lucru)\n', '2026-12-24 17:10', f'{S}: stare')
scrie(f'in-lucru/{S}.md', 'liber · terminat 2026-12-24 17:10 · următorul pas: pasul 4\n', '2026-12-24 17:11', f'{S}: liber')
vezi(S, '2026-12-24 18:29', 'TREABA', 'stare: nu începe cu GATA')

P = 'cyber-gpu'
# 8. proiect: „următorul pas” tăiat la „;” (capcana din 23 dec 04:35 la OS)
scrie(f'in-lucru/{P}.md', 'liber · terminat 2026-12-24 08:00 · următorul pas: aștept centrul; K-1 așteaptă proba\n', '2026-12-24 08:05', f'{P}: liber')
vezi(P, '2026-12-24 09:05', 'NIMIC')
scrie(f'in-lucru/{P}.md', 'liber · terminat 2026-12-24 09:10 · următorul pas: M-2 în cod; probele (după legarea; aștept OS) așteaptă centrul\n', '2026-12-24 09:10', f'{P}: liber')
vezi(P, '2026-12-24 10:05', 'TREABA', 'pas: „M-2 în cod”')
scrie(f'in-lucru/{P}.md', 'liber · terminat 2026-12-24 10:10 · următorul pas: 6 (comparația; așteaptă laboratorul)\n', '2026-12-24 10:10', f'{P}: liber')
vezi(P, '2026-12-24 11:05', 'NIMIC')
# 9. COMENZI: rândul `- stare:` sau `- **kronos:**` scris de alt proiect nu e notă; nota centrului e
adauga('COMENZI.md', '- **cyber-universe:** preluat (2026-12-24 11:00, sesiunea OS)', '2026-12-24 11:10', 'cyber-universe: C-210 preluat')
vezi(P, '2026-12-24 12:05', 'NIMIC')
adauga('COMENZI.md', '- **notă centru (2026-12-24 12:10):** proba M-1 a ieșit', '2026-12-24 12:10', 'centru: C-210 nota', 'Centrul de comanda')
vezi(P, '2026-12-24 13:05', 'TREABA', 'nota: 1 rânduri noi la C-210')
vezi('cyber-universe', '2026-12-24 13:05', 'TREABA', 'C-210')
vezi('navigator', '2026-12-24 13:05', 'NIMIC')  # C-210 nu e a lui
# 10. poșta: mesaj `nou` în cutia ei; rând nou în poșta grupului
scrie(f'stare/{P}.md', '# Stare\n', '2026-12-24 13:10', f'{P}: stare')  # sesiunea a lucrat → nota de la 12:10 e văzută
scrie(f'in-lucru/{P}.md', 'ocupat · început 2026-12-24 13:10 · sarcina: nota\n', '2026-12-24 13:10', f'{P}: ocupat')
scrie(f'in-lucru/{P}.md', 'liber · terminat 2026-12-24 13:20 · următorul pas: aștept\n', '2026-12-24 13:20', f'{P}: liber')
vezi(P, '2026-12-24 14:05', 'NIMIC')
scrie(f'posta/{P}.md', '# Poșta\n- M-50 · 2026-12-24 14:10 · centru → cyber-gpu · obișnuit · **nou** · citește nota\n', '2026-12-24 14:10', 'posta: M-50', 'Dispecerul')
vezi(P, '2026-12-24 15:05', 'TREABA', 'posta: 1 mesaje necitite')
scrie(f'posta/{P}.md', '# Poșta\n- M-50 · 2026-12-24 14:10 · centru → cyber-gpu · obișnuit · **făcut 15:10** · citește nota\n', '2026-12-24 15:10', f'{P}: M-50 făcut')
vezi(P, '2026-12-24 16:05', 'NIMIC')
adauga('posta/grup.md', '- M-51 · 2026-12-24 16:10 · centru → grup · obișnuit · **nou** · tuturor', '2026-12-24 16:10', 'centru: grup', 'Centrul de comanda')
vezi(P, '2026-12-24 17:05', 'TREABA', 'posta/grup.md')
vezi(S, '2026-12-24 17:05', 'TREABA', 'posta/grup.md')
# 11. predarea: `PREDARE → <nume>` nou în starea altcuiva (cu numele lung „Cyber-GPU”)
scrie(f'in-lucru/{P}.md', 'ocupat · început 2026-12-24 17:10 · sarcina: grup\n', '2026-12-24 17:10', f'{P}: ocupat')
scrie(f'in-lucru/{P}.md', 'liber · terminat 2026-12-24 17:15 · următorul pas: aștept\n', '2026-12-24 17:15', f'{P}: liber')
adauga('stare/e25-revizie-motor.md', '- PREDARE → Cyber-GPU: harta pasului, `echipa-25/e25-revizie-motor/HARTA.md`', '2026-12-24 17:20', 'e25-revizie-motor: harta')
vezi(P, '2026-12-24 18:05', 'TREABA', 'predare: 1 rânduri')
vezi('cyber-universe', '2026-12-24 18:05', 'TREABA')  # are oricum C-210 nouă; predarea nu e a lui:
hub = A.Hub(D, datetime.strptime('2026-12-24 18:05', A.FMT).replace(tzinfo=A.RO))
if any('predare' in m for m in A.judeca(hub, 'cyber-universe')[1]):
    picate.append('cyber-universe a luat predarea către Cyber-GPU')
else:
    trecute[0] += 1
# 12. trecerea periodică cerută în semn
scrie('in-lucru/e25-revizie-hub.md', 'liber · terminat 2026-12-24 12:00 · următorul pas: o trecere la 2–3 ore\n', '2026-12-24 12:00', 'e25-revizie-hub: liber')
scrie('stare/e25-revizie-hub.md', 'GATA\n', '2026-12-24 12:00', 'e25-revizie-hub: GATA')
vezi('e25-revizie-hub', '2026-12-24 13:39', 'NIMIC')
vezi('e25-revizie-hub', '2026-12-24 14:39', 'TREABA', 'trecere: semnul cere o trecere la 2 h')
# 13. raportul trimis automat de OS-ul de pe placă nu e o pornire a sesiunii
scrie('rezultate/os-automat/r.txt', 'raport\n', '2026-12-24 18:30', 'cyber-universe: raport din OS (r.txt, trimis automat)', 'Adrian')
hub = A.Hub(D)
if hub.al_ei('cyber-universe', hub.log[0]):
    picate.append('raportul „trimis automat” socotit commit al sesiunii OS')
else:
    trecute[0] += 1

# 14. U2 fișa: textul notei noi întreg; notele vechi doar cu titlul; regulile citate din fișierul hub-ului
import fisa as F  # noqa: E402
scrie('echipa-25/REGULI.md', '# Regulile echipei\n## 1. Pornirea\nREGULA-PROBA-1\n', '2026-12-24 18:40', 'centru: reguli', 'Centrul de comanda')
scrie('DECIZII.md', '# D\n## În vigoare acum\n17. legea ABC\n5. altceva\n## Decizii noi\n', '2026-12-24 18:41', 'centru: decizii', 'Centrul de comanda')
adauga(f'echipa-25/{S}/SARCINA.md', '## Nota centrului, 2026-12-24 18:45 — pasul 5\nTEXTUL-NOTEI-NOI rândul doi', '2026-12-24 18:45', 'centru: nota 5', 'Centrul de comanda')
hub = A.Hub(D, datetime.strptime('2026-12-24 19:29', A.FMT).replace(tzinfo=A.RO))
t = F.fisa(hub, S)
for ce, ok in (('textul notei noi', 'TEXTUL-NOTEI-NOI rândul doi' in t), ('regula echipei citată', 'REGULA-PROBA-1' in t),
               ('rândul 17 din În vigoare', '17. legea ABC' in t), ('rândul 5 lăsat afară', '5. altceva' not in t),
               ('nota veche doar cu titlul', '## Nota centrului, 2026-12-24 10:40 — pasul 2' in t and t.count('pasul 2') == 1)):
    if ok:
        trecute[0] += 1
    else:
        picate.append('fișa: ' + ce)
# 15. U4 șabloanele: câmp lipsă → ieșirea 2; paza: sumă în hex → semnalată; trezirea scurtă
import sablon as T  # noqa: E402
try:
    T.umple('trezire', {'ora': '1'}); picate.append('șablon: câmpul lipsă n-a fost prins')
except KeyError:
    trecute[0] += 1
_t, pb = T.umple('trezire', dict(ora='1', fel='ORDIN', titlu='x', nota='a' * 40 + 'f' * 10, raspuns='y'))
trecute[0] += 1 if pb else 0
if not pb:
    picate.append('șablon: paza n-a prins o înșiruire hex de 50')
# 16. U3 ritmul: treapta „plin” = orarul de azi; OS-ul nu se rărește pe nicio treaptă (planul: „Ce NU se încetinește”)
import ritm as R  # noqa: E402
os_ = [x for x in R.S if x[0] == 'cyber-universe'][0]
trecute[0] += 1 if all(x[4][2] == x[3] for x in R.S) and os_[4] == (1, 1, 1) else 0
if not (all(x[4][2] == x[3] for x in R.S) and os_[4] == (1, 1, 1)):
    picate.append('ritm: „plin” diferă de azi sau OS-ul e rărit')

if picate:
    print('PICATE:\n  ' + '\n  '.join(picate) + f'\n(trecute {trecute[0]})')
    sys.exit(1)
print(f'TOATE TRECUTE ({trecute[0]})  · hub inventat: {D}')
