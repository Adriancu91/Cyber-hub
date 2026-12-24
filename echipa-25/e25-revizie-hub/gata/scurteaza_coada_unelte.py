#!/usr/bin/env python3
"""Scurtează laborator-tuf/COADA-UNELTE.md (e25-revizie-hub, 24 dec 2026). Scris de noi, de la zero.

Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/scurteaza_coada_unelte.py            # doar arată (scrie în gata/)
  python3 echipa-25/e25-revizie-hub/gata/scurteaza_coada_unelte.py --aplica   # arhiva întâi, apoi fișierul scurtat
  python3 echipa-25/e25-revizie-hub/gata/scurteaza_coada_unelte.py --verifica # după --aplica

Un bloc = rândurile dintre două rânduri goale. Pleacă doar blocurile din MUTA (după începutul primului rând) și
rândurile din MUTA_RANDURI; tot ce nu e în liste (de ex. o notă nouă a centrului) RĂMÂNE. „Coada de acum” (L1–L6)
și secțiunea plăcii video (G0–G3) nu se ating.
"""
import hashlib
import os
import sys

SURSA = 'laborator-tuf/COADA-UNELTE.md'
ARH_DIR = 'arhiva/2026-12-24'
ARH_TOT = ARH_DIR + '/COADA-UNELTE.md'          # copia întreagă, octet cu octet
ARH_NOTE = ARH_DIR + '/COADA-UNELTE-note.md'    # doar ce a plecat, cu motivul
AICI = os.path.dirname(os.path.abspath(__file__))

MUTA = [
    ('> **Nota centrului, 2026-12-23 19:15 — hub public', 'împlinită: rândurile au ieșit din `stare/laborator-tuf.md`'),
    ('> **Nota centrului, 24 dec 04:10', 'L7 cu programul 1.7 — înlocuită de nota 05:52 (1.9)'),
    ('> **Nota centrului, 24 dec 04:07', 'măsura de siguranță de la 04:08 — încheiată de nota 07:10'),
    ('> **Nota centrului, 24 dec 03:34', 'pragurile pazei pe baterie — la zi în nota 07:10'),
    ('> **Nota centrului, 24 dec 03:01', 'L7 cu programul 1.6 — înlocuită de nota 05:52'),
    ('> **Nota centrului, 24 dec 01:54', 'L7 cu programul 1.5 — înlocuită de nota 05:52'),
    ('> **Nota centrului, 24 dec 00:47', 'L7 cu programul 1.4 — înlocuită de nota 05:52'),
    ('> **Nota centrului, 24 dec 00:16', 'regula pazei pe baterie — la zi în nota 07:10'),
    ('> **Nota centrului, 23 dec 23:40', 'L7 cu programul 1.3 — înlocuită de nota 05:52'),
    ('> **Nota centrului, 23 dec 22:38', 'pornirea L7 — înlocuită de nota 05:52'),
    ('> **ORDIN AL CENTRULUI, 23 dec 22:06', '„putere mică” — înlocuit de ordinul 23:44 și de nota 07:10'),
    ('> **ORDIN AL CENTRULUI, 23 dec 21:10', '„echilibrat, 8 locuri” — înlocuit de ordinul 22:06'),
    ('> **Nota centrului, 23 dec 20:55', 'proba de 8 locuri — făcută'),
    ('> **ORDIN AL CENTRULUI, 23 dec 20:45', '„8 locuri fără turbo” — înlocuit de 21:10 / 22:06'),
    ('> **ORDIN AL CENTRULUI, 23 dec 20:25', '4 locuri — înlocuit de 23:44 / 07:10; ce rămâne din el e în rândul de sus și în `DECIZII.md` 23 dec 20:24'),
    ('> **Nota centrului, 23 dec 20:20', 'înlocuită de ordinul 20:25'),
    ('## Coada veche (C-198', 'scrisă chiar în titlu „ÎNLOCUITĂ”; coada e „Coada de acum”'),
    ('## Rămase din coada veche', 'numerele #1–#98 sunt în arhivă; `raport.md` arhivat pe 8 dec'),
    ('## Centrul, 10 dec 22:15', '„da”-ul stă în `DECIZII.md` 10 dec 22:08; în coada de acum nu are rând'),
]
MUTA_RANDURI = [
    ('- **ACUM (centrul, 9 dec 15:20):**', 'rularea N2 din 9 dec — făcută (C-193 nr. 2)'),
    ('- **Pauză (ședința C-190):**', 'C-190 încheiată pe 23 dec (pauza s-a terminat pe 9 dec)'),
]
INLOCUIRI = [  # (text vechi, text nou, motivul) — propunerea 1.12
    ('Comanda în vigoare: C-193 din `COMENZI.md`.',
     'Comenzile tale: cele cu `laborator-tuf` în titlu, în `COMENZI.md`, și notele centrului adresate ție la celelalte (de ex. C-210).',
     'azi sunt nouă comenzi cu `laborator-tuf` în titlu, nu una'),
]
RAND_SUS = ('> **Ce e sus (propunerea e25-revizie-hub, 24 dec):** doar notele centrului încă în vigoare. **Paza laptopului** = nota 07:10 '
            '(5 locuri, paza pe baterie) + nota 23:46 (ce face „modul de supraviețuire”) + din ordinul 23:44 doar: laptopul nu adoarme, '
            'limita de viteză la urcări și descărcări, simulările pe placa video oprite, frâna de 98 °C (restul îl înlocuiesc 07:10 și 23:46). '
            'Rămân și: întâietatea releului și a Dispecerului; nimic repornit, instalat sau atins la releu fără „da”-ul lui Adrian '
            '(`DECIZII.md` 23 dec 20:24 și 23:42). Celelalte note ale centrului, întregi: `arhiva/2026-12-24/COADA-UNELTE-note.md`.')
DUPA_ANTET = 'O scrie centrul de comandă.'


def blocuri(text):
    out, cur = [], []
    for l in text.split('\n'):
        if l.strip() == '':
            if cur:
                out.append(cur)
                cur = []
            out.append(None)  # rândul gol
        else:
            cur.append(l)
    if cur:
        out.append(cur)
    return out


def scurteaza(text):
    plecate, pastrate = [], []
    for b in blocuri(text):
        if b is None:
            pastrate.append('')
            continue
        regula = next((m for m in MUTA if b[0].startswith(m[0])), None)
        if regula:
            plecate.append((regula[1], b))
            continue
        rest = []
        for l in b:
            r = next((m for m in MUTA_RANDURI if l.startswith(m[0])), None)
            if r:
                plecate.append((r[1], [l]))
            else:
                rest.append(l)
        pastrate.extend(rest)
    nou = '\n'.join(pastrate)
    while '\n\n\n' in nou:
        nou = nou.replace('\n\n\n', '\n\n')
    for vechi, nn, _ in INLOCUIRI:
        nou = nou.replace(vechi, nn)
    if RAND_SUS not in nou:
        linii = nou.split('\n')
        i = next(k for k, l in enumerate(linii) if l.startswith(DUPA_ANTET))
        linii[i + 1:i + 1] = ['', RAND_SUS]
        nou = '\n'.join(linii)
    return nou.rstrip('\n') + '\n', plecate


def arhiva_note(plecate, sha):
    r = ['# Coada laboratorului TUF — notele centrului mutate pe 24 dec 2026', '',
         f'Mutate întregi din `{SURSA}` (copia întreagă a fișierului de dinainte: `{ARH_TOT}`, SHA-256 `{sha[:16]}…`). '
         'Nimic șters. Sub fiecare bloc: de ce a plecat (propunerea `e25-revizie-hub`, pusă de centru).', '']
    for motiv, b in plecate:
        r.extend(b)
        r.append(f'*(mutat 24 dec: {motiv})*')
        r.append('')
    return '\n'.join(r)


def verifica(vechi, nou, plecate):
    ok = True
    def rap(c, t):
        nonlocal ok
        ok &= c
        print(('  DA  ' if c else '  NU  ') + t)
    v, n = vechi.split('\n'), nou.split('\n')
    plec = {l for _, b in plecate for l in b}
    rap(all(l in v or l == RAND_SUS or any(l == x[1] or x[1] in l for x in INLOCUIRI) for l in n if l),
        'niciun rând nou, afară de rândul de sus și înlocuirea din antet')
    lipsa = [l for l in v if l and l not in n and l not in plec and not any(x[0] in l for x in INLOCUIRI)]
    rap(not lipsa, 'fiecare rând plecat e în arhiva de note (%d rânduri plecate)' % len(plec))
    i0 = vechi.find('## Centrul, 23 dec 17:00 — COADA DE ACUM')
    j0 = vechi.find('## Cum lucrezi')
    rap(i0 > 0 and vechi[i0:j0].strip() in nou, '„Coada de acum” (L1–L6) neatinsă')
    g0 = vechi.find('## Centrul, 2026-12-23 17:05')
    rap(g0 > 0 and vechi[g0:i0].strip() in nou, 'secțiunea plăcii video (G0–G3) neatinsă')
    for cheie in ('24 dec 07:10', '24 dec 05:52', '24 dec 04:44', 'L7 (pus de centru, 23 dec 19:45', '23 dec 23:46', '23 dec 23:44'):
        rap(cheie in nou, f'nota „{cheie}” rămâne sus')
    lin = nou.count('\n')
    rap(lin <= 100, f'rânduri: {vechi.count(chr(10))} → {lin} (limita 100); octeți: {len(vechi.encode())} → {len(nou.encode())}')
    return ok


def main():
    if not os.path.exists(SURSA):
        sys.exit('Rulează din rădăcina hub-ului.')
    if '--verifica' in sys.argv:
        vechi = open(ARH_TOT, encoding='utf-8').read()
        nou_asteptat, plecate = scurteaza(vechi)
        nou = open(SURSA, encoding='utf-8').read()
        egal = nou == nou_asteptat and open(ARH_NOTE, encoding='utf-8').read() == arhiva_note(plecate, hashlib.sha256(vechi.encode()).hexdigest())
        print('fișierul și arhiva de note = scurtarea copiei din arhivă:', 'DA' if egal else 'NU')
        sys.exit(0 if verifica(vechi, nou, plecate) and egal else 1)
    vechi = open(SURSA, encoding='utf-8').read()
    sha = hashlib.sha256(vechi.encode()).hexdigest()
    nou, plecate = scurteaza(vechi)
    for motiv, b in plecate:
        print(f'  pleacă {len(b):2} rând(uri): {b[0][:70]}… — {motiv}')
    bun = verifica(vechi, nou, plecate)
    note = arhiva_note(plecate, sha)
    if '--aplica' not in sys.argv:
        open(os.path.join(AICI, 'COADA-UNELTE.md'), 'w', encoding='utf-8').write(nou)
        open(os.path.join(AICI, 'COADA-UNELTE-note.md'), 'w', encoding='utf-8').write(note)
        print('Scrise doar în gata/ (nimic schimbat în hub).')
        sys.exit(0 if bun else 1)
    if not bun:
        sys.exit('Verificarea n-a trecut: nu aplic nimic.')
    os.makedirs(ARH_DIR, exist_ok=True)
    if os.path.exists(ARH_NOTE):
        sys.exit(f'{ARH_NOTE} există deja: nu suprascriu arhiva.')
    if os.path.exists(ARH_TOT):
        if hashlib.sha256(open(ARH_TOT, 'rb').read()).hexdigest() != sha:
            sys.exit(f'{ARH_TOT} există și e alt fișier: nu suprascriu arhiva.')
    else:
        open(ARH_TOT, 'w', encoding='utf-8').write(vechi)
    open(ARH_NOTE, 'w', encoding='utf-8').write(note)
    if hashlib.sha256(open(ARH_TOT, 'rb').read()).hexdigest() != sha:
        sys.exit('Copia din arhivă nu e identică: nu aplic.')
    open(SURSA, 'w', encoding='utf-8').write(nou)
    print(f'Aplicat: {ARH_TOT} (copie întreagă) + {ARH_NOTE} + {SURSA} scurtat.')


if __name__ == '__main__':
    main()
