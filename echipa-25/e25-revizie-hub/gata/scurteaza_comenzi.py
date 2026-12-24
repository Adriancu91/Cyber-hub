#!/usr/bin/env python3
"""Scurtează COMENZI.md fără să șteargă nimic (e25-revizie-hub, 24 dec 2026).

Scris de noi, de la zero. Se rulează din rădăcina hub-ului.

  python3 echipa-25/e25-revizie-hub/gata/scurteaza_comenzi.py            # doar arată (scrie gata/COMENZI.md)
  python3 echipa-25/e25-revizie-hub/gata/scurteaza_comenzi.py --aplica   # copia întreagă în arhivă, apoi COMENZI.md scurtat
  python3 echipa-25/e25-revizie-hub/gata/scurteaza_comenzi.py --verifica # după --aplica: verificările, fără să scrie nimic

Ce mută (totul rămâne întreg în arhiva/2026-12-24/COMENZI.md):
  R1. în fiecare `- rezultat:` cu mai multe intrări `**<proiect> (<data>)…`: rămâne cea mai nouă intrare a fiecărui proiect;
  R2. notele centrului răspunse sau înlocuite (lista NOTE_MUTATE, cu motivul);
  R1b. rezultatele tăiate pe 22 dec la jumătate de frază (fără nimic din 20 dec încoace): doar trimiterea la arhive;
  R3. rânduri vechi de istorie ale proiectelor (lista ISTORIE), înlocuite cu un rând scurt.
Ce NU atinge: titlurile, `- data:`, `- stare:`, `- ce:`, cozile, notele centrului de la C-205, C-210, C-211.
"""
import hashlib
import os
import re
import sys

ARH_DIR = 'arhiva/2026-12-24'
ARH = ARH_DIR + '/COMENZI.md'
AICI = os.path.dirname(os.path.abspath(__file__))
PROTEJATE = ('C-205', 'C-210', 'C-211')  # notele centrului de aici rămân întregi (nota centrului 24 dec 07:30)

# (comanda, începutul rândului, de ce pleacă)
NOTE_MUTATE = [
    ('C-206', '- **notă centru 2026-12-22 22:58', 'ceasul de pază: răspuns de OS în `- stare:` (P6-103; cere „da” + proba cu Adrian de față)'),
    ('C-206', '- **notă centru (2026-12-23 05:01)', 'răspunsurile lui Adrian stau în `DECIZII.md` 23 dec 00:35'),
    ('C-208', '- **notă centru (23 dec 05:01)', 'împlinită: etapa 2 pornită 05:07, punctele (a)–(c) în `- rezultat:`'),
    ('C-209', '- **notă centru (2026-12-23 10:43)', 'înlocuită de nota 10:48 (răspunsul lui Adrian)'),
    ('C-209', '- **notă centru (2026-12-23 10:45)', 'nota „ANULAT”, înlocuită de nota 10:48'),
]

# (comanda, începutul rândului, numele în lista de la sfârșit, rândul nou sau None = pleacă tot)
ISTORIE = [
    ('C-205', '- kronos: planul pentru pasul 2', 'rândul „kronos:” cu istoria pasului 2 (21–22 dec)',
     '- kronos: planul pasului 2 și S215–S219 (21–22 dec), pe larg în `arhiva/2026-12-24/COMENZI.md`; ultimul semn: {ULTIM}'),
    ('C-205', '- laborator-tuf (2026-12-21 23:52): preluat.', 'rândul laboratorului din 21 dec 23:52 (cheia de semnare: rândul din 22 dec rămâne)', None),
    ('C-197', '- **kronos:** preluat (2026-12-10 08:15, supraveghetor);', 'rândul „kronos:” cu notele din 10–12 dec',
     '- **kronos:** preluat (2026-12-10 08:15, supraveghetor); notele 10:55 (11 dec) și 07:15 (12 dec) preluate — pe larg în `arhiva/2026-12-24/COMENZI.md`.'),
    ('C-193', '- rezultat (nr. 2, 2026-12-09 19:40):', 'rezultatul nr. 2 (9 dec)', None),
    ('C-193', '- rezultat (nota 18:33 + nr. 3, 2026-12-10 22:40):', 'rezultatul nr. 3 (10 dec)', None),
    ('C-193', '- rezultat: curățenia gata:', 'rezultatul curățeniei (8 dec), cu nr. 2 și nr. 3 într-un rând',
     '- rezultat: curățenia (8 dec), nr. 2 = N2 predat (9 dec 19:40) și nr. 3 = bancul de candidați (10 dec 22:40) gata — cele trei rânduri întregi în `arhiva/2026-12-24/COMENZI.md`.'),
]

# R1b: rezultate tăiate pe 22 dec la jumătatea unei fraze, fără nimic mai nou de 19 dec
FRAGMENT = '- rezultat: (istoria până la 22 dec: `arhiva/2026-12-22/COMENZI.md`) …'
FRAGMENT_NOU = ('- rezultat: rezultatele vechi (până la 19 dec) sunt întregi în `arhiva/2026-12-22/COMENZI.md` și '
                '`arhiva/2026-12-24/COMENZI.md`; ce e deschis acum spune rândul `- stare:`.')

INTRARE = re.compile(r' · (?=\*\*[^*\n]{1,60}?\((?:20\d\d-\d\d-\d\d|\d\d:\d\d))')
DATA = re.compile(r'^\*\*([^*(]{1,60}?)\s*\((20\d\d-\d\d-\d\d \d\d:\d\d|\d\d:\d\d)')
POINTER = re.compile(r'^\(istoria[^)]*\)\s*(?:…\s*)?')


def proiect(nume):
    n = nume.strip().lower()
    return 'cyber-gpu' if n.startswith('cyber-gpu') else n


def scurteaza_rezultat(linie):
    """R1: rămâne cea mai nouă intrare a fiecărui proiect. Întoarce (linie_noua, mutate)."""
    cap = '- rezultat: '
    if not linie.startswith(cap):
        return linie, []
    bucati = INTRARE.split(linie[len(cap):])
    if len(bucati) < 2:
        return linie, []
    vechi_ptr = ''
    if bucati[0].startswith('(istoria') and bucati[0].rstrip().endswith(')') and len(bucati[0]) < 90:
        vechi_ptr = bucati.pop(0)
    cele_mai_noi = {}
    for i, b in enumerate(bucati):
        m = DATA.match(b)
        if not m:
            cele_mai_noi.setdefault(('?', i), (None, i))
            continue
        cheie = proiect(m.group(1))
        d = m.group(2)
        d = d if len(d) > 5 else '0000-00-00 ' + d  # fără zi = cea mai veche
        if cheie not in cele_mai_noi or d > cele_mai_noi[cheie][0]:
            cele_mai_noi[cheie] = (d, i)
    pastrate = sorted(i for _, i in cele_mai_noi.values())
    if len(pastrate) == len(bucati):
        return linie, []
    mutate = [b for i, b in enumerate(bucati) if i not in pastrate]
    ptr = '(istoria: `arhiva/2026-12-22/COMENZI.md`, apoi `arhiva/2026-12-24/COMENZI.md`; aici, cea mai nouă intrare a fiecărui proiect)' \
        if vechi_ptr else '(intrările mai vechi: `arhiva/2026-12-24/COMENZI.md`; aici, cea mai nouă a fiecărui proiect)'
    return cap + ptr + ' · ' + ' · '.join(bucati[i] for i in pastrate), mutate


def scurteaza(text):
    linii = text.split('\n')
    iesire, jurnal, cmd = [], [], None
    for l in linii:
        if l.startswith('### C-') and ' · ' in l:
            cmd = l[4:].split(' · ')[0].strip()
        elif l.startswith('## '):
            cmd = None
        if cmd and cmd != 'C-<număr>':
            nota = next((n for n in NOTE_MUTATE if n[0] == cmd and l.startswith(n[1])), None)
            if nota and cmd not in PROTEJATE:
                jurnal.append((cmd, 'notă', nota[1][4:].rstrip(' —'), nota[2], [l]))
                continue
            ist = next((h for h in ISTORIE if h[0] == cmd and l.startswith(h[1])), None)
            if ist:
                if ist[3] is None:
                    jurnal.append((cmd, 'istorie', ist[2], 'mutat întreg', [l]))
                    continue
                nou = ist[3]
                if '{ULTIM}' in nou:
                    seg = re.split(r'(?=\(20\d\d-\d\d-\d\d \d\d:\d\d\) )', l)
                    nou = nou.replace('{ULTIM}', seg[-1].strip() if len(seg) > 1 else '—')
                jurnal.append((cmd, 'istorie', ist[2], 'în loc, un rând scurt', [l]))
                iesire.append(nou)
                continue
            if l.startswith(FRAGMENT) and not re.search(r'2026-12-(2\d|3\d)|\b(2\d|3\d) dec', l[len(FRAGMENT):]):
                jurnal.append((cmd, 'istorie', 'rezultatul rămas la jumătate de frază (8–15 dec)', 'în loc, trimiterea la arhive', [l]))
                iesire.append(FRAGMENT_NOU)
                continue
            nou, mutate = scurteaza_rezultat(l)
            if mutate:
                jurnal.append((cmd, 'rezultat', (f'{len(mutate)} intrări mai vechi' if len(mutate) > 1 else 'o intrare mai veche'), 'rămâne cea mai nouă a fiecărui proiect', mutate))
                iesire.append(nou)
                continue
        iesire.append(l)
    return '\n'.join(iesire), jurnal


def lista_de_la_sfarsit(jurnal, sha):
    r = ['', '## Mutate pe 24 dec 2026 (întregi în `arhiva/2026-12-24/COMENZI.md`; nimic șters)',
         f'Copia întreagă a fișierului de dinainte (SHA-256 `{sha[:16]}…`). Comenzile rămân deschise; au plecat doar rândurile de mai jos.']
    pe_cmd = {}
    for cmd, fel, ce, dece, _ in jurnal:
        pe_cmd.setdefault(cmd, []).append(f'{ce} — {dece}' if fel != 'rezultat' else f'rezultatele: {ce} ({dece})')
    for cmd in sorted(pe_cmd, key=lambda c: -int(c[2:])):
        r.append(f'- **{cmd}** · ' + '; '.join(pe_cmd[cmd]))
    return '\n'.join(r)


def antet(text):
    marca = '**Curățenie 22 dec 2026:**'
    rand = ('**Curățenie 24 dec 2026:** rezultatele mai vechi (rămâne cea mai nouă intrare a fiecărui proiect), notele centrului '
            'răspunse și câteva rânduri de istorie s-au mutat întregi în `arhiva/2026-12-24/COMENZI.md` (lista la sfârșit; nimic șters).')
    if rand in text:
        return text
    i = text.find(marca)
    if i < 0:
        return text
    j = text.find('\n', i)
    return text[:j] + '\n\n' + rand + text[j:]


def construieste(text):
    sha = hashlib.sha256(text.encode('utf-8')).hexdigest()
    nou, jurnal = scurteaza(text)
    nou = antet(nou).rstrip('\n') + '\n' + lista_de_la_sfarsit(jurnal, sha) + '\n'
    return nou, jurnal, sha


def stari(text):
    return [l for l in text.split('\n') if l.startswith('### C-') or l.startswith('- stare:') or l.startswith('- data:')]


def note_protejate(text):
    out, cmd = [], None
    for l in text.split('\n'):
        if l.startswith('### C-'):
            cmd = l[4:].split(' · ')[0]
        if cmd in PROTEJATE and l.startswith('- **notă centru'):
            out.append(l)
    return out


def verifica(vechi, nou, jurnal):
    ok = True
    def rap(cond, txt):
        nonlocal ok
        ok &= cond
        print(('  DA  ' if cond else '  NU  ') + txt)
    rap(stari(vechi) == stari(nou), 'titlurile, `- data:` și `- stare:` neschimbate (%d rânduri)' % len(stari(vechi)))
    rap(note_protejate(vechi) == note_protejate(nou), 'notele centrului de la C-205, C-210, C-211 întregi (%d)' % len(note_protejate(vechi)))
    lipsa = [b for *_, bs in jurnal for b in bs if b not in vechi]
    rap(not lipsa, 'fiecare bucată mutată se găsește întocmai în copia din arhivă (%d bucăți)' % sum(len(j[4]) for j in jurnal))
    pastrat = all(l in vechi or l.startswith('- rezultat:') or l.startswith('- kronos:') or l.startswith('- **kronos:**')
                  or l.startswith('**Curățenie 24') or l.startswith('## Mutate') or l.startswith('- **C-') or l.startswith('Copia întreagă')
                  for l in nou.split('\n') if l)
    rap(pastrat, 'niciun rând nou afară de rezultatele scurtate, cele 3 rânduri scurte și lista de la sfârșit')
    kb = len(nou.encode('utf-8'))
    rap(kb < 80 * 1024, f'mărimea: {len(vechi.encode())} → {kb} octeți ({kb / 1024:.1f} KiB; limita 80 KiB)')
    print(f'  rânduri: {vechi.count(chr(10))} → {nou.count(chr(10))}')
    return ok


def main():
    if not os.path.exists('COMENZI.md'):
        sys.exit('Rulează din rădăcina hub-ului.')
    if '--verifica' in sys.argv:
        if not os.path.exists(ARH):
            sys.exit(f'Lipsește {ARH}.')
        vechi = open(ARH, encoding='utf-8').read()
        asteptat, jurnal, _ = construieste(vechi)
        nou = open('COMENZI.md', encoding='utf-8').read()
        print('COMENZI.md = scurtarea copiei din arhivă:', 'DA' if nou == asteptat else 'NU (s-a schimbat ceva după --aplica)')
        sys.exit(0 if verifica(vechi, nou, jurnal) and nou == asteptat else 1)
    vechi = open('COMENZI.md', encoding='utf-8').read()
    nou, jurnal, sha = construieste(vechi)
    for cmd, fel, ce, dece, bs in jurnal:
        print(f'  {cmd:6} {fel:9} {ce} — {dece} ({sum(len(b.encode()) for b in bs)} octeți)')
    bun = verifica(vechi, nou, jurnal)
    if '--aplica' not in sys.argv:
        open(os.path.join(AICI, 'COMENZI.md'), 'w', encoding='utf-8').write(nou)
        print('Scris doar', os.path.join(AICI, 'COMENZI.md'), '(nimic schimbat în hub).')
        sys.exit(0 if bun else 1)
    if not bun:
        sys.exit('Verificarea n-a trecut: nu aplic nimic.')
    os.makedirs(ARH_DIR, exist_ok=True)
    if os.path.exists(ARH):
        if hashlib.sha256(open(ARH, 'rb').read()).hexdigest() != sha:
            sys.exit(f'{ARH} există și e alt fișier: nu suprascriu arhiva.')
    else:
        open(ARH, 'w', encoding='utf-8').write(vechi)
    if hashlib.sha256(open(ARH, 'rb').read()).hexdigest() != sha:
        sys.exit('Copia din arhivă nu e identică: nu aplic.')
    open('COMENZI.md', 'w', encoding='utf-8').write(nou)
    print(f'Aplicat: {ARH} (copie întreagă, SHA-256 {sha[:16]}…) + COMENZI.md scurtat.')


if __name__ == '__main__':
    main()
