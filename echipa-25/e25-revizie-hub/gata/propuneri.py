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


if __name__ == '__main__':
    main()
