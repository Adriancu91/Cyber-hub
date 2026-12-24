#!/usr/bin/env python3
"""Scrie gata/PARTEA-4.md: partea 4 aplicată pe o copie a hub-ului de acum + diferența întreagă (`diff -u`) pe fiecare fișier.
Scris de noi (e25-revizie-hub, 24 dec 2026). Nu schimbă nimic în hub: lucrează într-un `git worktree` temporar, pe care îl șterge.

Din rădăcina hub-ului:  python3 echipa-25/e25-revizie-hub/gata/face_partea4.py [--fara 4.2,5.3]
Dacă centrul a schimbat fișierele între timp, se rulează din nou și PARTEA-4.md arată diferența pe forma nouă.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

AICI = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.join(AICI, 'propuneri.py')


def sh(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def main():
    if not os.path.exists('COMENZI.md'):
        sys.exit('Rulează din rădăcina hub-ului.')
    extra = sys.argv[1:]
    baza = sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()
    murdar = sh('git', 'status', '--porcelain', '--untracked-files=no', '--', '.', ':!echipa-25/e25-revizie-hub').stdout.strip()
    tmp = tempfile.mkdtemp(prefix='partea4-')
    wt, orig = os.path.join(tmp, 'wt'), os.path.join(tmp, 'orig')
    r = sh('git', 'worktree', 'add', '-q', '--detach', wt, 'HEAD')
    if r.returncode:
        sys.exit(r.stderr)
    try:
        shutil.copytree(wt, orig, ignore=shutil.ignore_patterns('.git'))
        log = sh(sys.executable, PROP, '--aplica', *extra, cwd=wt).stdout
        linii = log.splitlines()
        puse = [l.split('pus: ')[1].split(' (')[0] for l in linii if l.startswith('  pus: ')]
        mutate = [re.match(r'  mutat: (\S+) → (\S+)', l).groups() for l in linii if l.startswith('  mutat: ')]
        numere = {m.group(1): m.groups()[1:] for l in linii if (m := re.match(r'  (\S+): (\d+) → (\d+) rânduri; pleacă (\d+), vin (\d+)', l))}
        prop = {}
        for l in linii:
            if (m := re.match(r'  DA\s+(\S+)\s+(\S+)\s', l)):
                prop.setdefault(m.group(2), []).append(m.group(1))
        sarite = [l.strip() for l in linii if l.startswith('  SĂRIT')]
        o = ['# Partea 4 — diferența întreagă, fișier cu fișier (e25-revizie-hub)', '',
             f'Făcută de `gata/face_partea4.py` pe hub-ul de la commit-ul `{baza}`' + (' (cu schimbări necomise în copia de lucru: nu sunt în diferență)' if murdar else '') +
             f'{" cu " + " ".join(extra) if extra else ""}. Copia: un `git worktree` temporar, șters la sfârșit; în hub nu s-a schimbat nimic.', '',
             '**Cum o pui (din rădăcina hub-ului):**', '```',
             f'python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica{" " + " ".join(extra) if extra else ""}      # copiile întregi întâi (arhiva/2026-12-24/partea-4/), apoi schimbările',
             'git add -A -- ' + ' '.join(sorted(set(puse) | {a for a, b in mutate} | {b for a, b in mutate})) + ' arhiva/2026-12-24/partea-4',
             'git commit -m "centru: partea 4 a reviziei hub-ului (e25-revizie-hub, gata/PARTEA-4.md)"', '```',
             '- Fără unele propuneri: `--fara 4.2,5.3` (și la `face_partea4.py`, ca să vezi diferența fără ele). Doar unele: `--doar 3.5,3.5b`.',
             '- O înlocuire se face doar dacă textul vechi apare **exact o dată** în fișierul de azi; un fișier întreg se pune doar dacă e **exact** cel citit de mine (SHA-256). Altfel propunerea se sare și se spune („SĂRIT”).',
             '- Verificarea după: `git diff HEAD~1 --stat` trebuie să arate exact fișierele din tabelul de mai jos; `python3 centru/unelte/control` trebuie să meargă (atinge rândul semnului).', '']
        if sarite:
            o += ['**Sărite pe forma de acum:**'] + [f'- {s}' for s in sarite] + ['']
        o += ['## Ce se schimbă', '', '| Fișier | Propunerile | Rânduri înainte → după | Pleacă / vin |', '|---|---|---|---|']
        for f in puse:
            a, b, p, v = numere.get(f, ('?',) * 4)
            o.append(f'| `{f}` | {", ".join(sorted(set(prop.get(f, []))))} | {a} → {b} | {p} / {v} |')
        for a, b in mutate:
            ha = hashlib.sha256(open(os.path.join(orig, a), 'rb').read()).hexdigest()
            hb = hashlib.sha256(open(os.path.join(wt, b), 'rb').read()).hexdigest()
            o.append(f'| `{a}` → `{b}` | {", ".join(sorted(set(prop.get(a, []))))} | mutat întreg | {"identic la octet" if ha == hb else "DIFERIT!"} |')
        o += ['', 'Ce înseamnă fiecare număr de propunere și de ce: `gata/CITESTE.md` (partea 4) și `gata/RUNDA-5.md` (cele noi: 3.5b, 5.2–5.4, rândul 21).', '',
              '## Diferențele (`diff -u`, forma de azi → forma propusă)', '']
        for f in puse:
            d = sh('diff', '-u', '--label', 'a/' + f, '--label', 'b/' + f, os.path.join(orig, f), os.path.join(wt, f)).stdout
            o += [f'### `{f}`', '', '```diff', d.rstrip('\n'), '```', '']
        o += ['### Fișierele mutate întregi (conținutul nu se schimbă)', '']
        o += [f'- `{a}` → `{b}`' for a, b in mutate]
        open(os.path.join(AICI, 'PARTEA-4.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
        print(f'scris: gata/PARTEA-4.md ({len(puse)} fișiere schimbate, {len(mutate)} mutate, {len(sarite)} sărite; baza {baza})')
    finally:
        sh('git', 'worktree', 'remove', '--force', wt)
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
