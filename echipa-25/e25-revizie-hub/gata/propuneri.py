#!/usr/bin/env python3
"""Partea (4) a rundei a patra (e25-revizie-hub, 24 dec 2026): propunerile rămase, gata de pus. Scris de noi.

Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py             # doar arată: scrie fișierele noi în gata/fisiere/<cale>
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica    # copiile întregi în arhiva/2026-12-24/, apoi schimbările
  python3 echipa-25/e25-revizie-hub/gata/propuneri.py --doar 1.4,1.10   # doar unele propuneri (merge și cu --aplica)

Două feluri de schimbări:
  * ÎNTREG: fișierul se înlocuiește cu gata/<nume>, doar dacă fișierul de azi e exact cel citit de mine (SHA-256);
  * ÎNLOCUIRE: un text vechi, care trebuie să apară o singură dată, devine textul nou. Altfel propunerea se sare și se spune de ce.
Nimic nu se șterge: înainte de prima schimbare a unui fișier, copia lui întreagă merge în arhiva/2026-12-24/ (dacă nu e deja).
"""
import hashlib
import os
import sys

AICI = os.path.dirname(os.path.abspath(__file__))
ARH = 'arhiva/2026-12-24'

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
    ('ext', 'DECIZII.md', 'Orarul (23 dec 16:55, până pe 25 dec 09:00): OS, Cyber-GPU, Navigator, Examene și Echipa 25 din oră în oră;',
     'Orarul (23 dec 16:55, până pe 25 dec 09:00): OS, Cyber-GPU, Navigator, Examene și Echipa 25 din oră în oră (Echipa 25 până luni, 28 dec, 20:00 — 24 dec 07:22);',
     '„În vigoare acum” închidea Echipa 25 mâine dimineață'),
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
     '(`ocupat · început … · reînnoit HH:MM · …`), iar cele 3 ore se numără de la „reînnoit”. Ora se ia din `TZ=Europe/Bucharest date` în clipa scrierii, nu se estimează.',
     'un semn fără `ocupat` / `liber` nu se poate citi, iar un lucru lung își pierdea semnul după 3 ore → două sesiuni deodată'),
    ('3.5', 'REGULI.md', '2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul mai nou de 3 ore → ieși, fără niciun commit.',
     '2. Citești `in-lucru/<ID>.md`. `ocupat` cu începutul (sau `reînnoit`) mai nou de 3 ore → ieși, fără niciun commit (regula semnului: `in-lucru/README.md`).',
     'la fel'),
    ('4.1', 'centru/PREDARE.md', '## Datoriile centrului (',
     '## Tura de control (regulile din `PLAN-15DEC.md`, 15 dec; mutate aici pe 24 dec)\n'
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
    alese = lambda p: doar is None or any(x in doar for x in p.split('+'))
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
        if not os.path.exists(copie):
            open(copie, 'wb').write(vechi)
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
