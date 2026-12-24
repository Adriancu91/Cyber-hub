#!/usr/bin/env python3
"""Trecerea prin stare/*.md (runda a șasea, e25-revizie-hub, 24 dec 2026). Scris de noi. Nu schimbă nimic.

Arată două feluri de capcane:
  VIITOR  — ora din `Actualizat` (sau din primele 3 rânduri) e mai târzie decât commitul care a scris-o (> 2 min):
            sesiunea a estimat ora în loc s-o ia din `TZ=Europe/Bucharest date`; la fel pentru `liber · terminat` din in-lucru;
            „încă în viitor” = ora scrisă e mai târzie chiar decât ora de acum.
  SEMN    — (runda a șaptea) semnul e `ocupat`, lucrul ține de peste 2 ore și nici `început`, nici ultimul `reînnoit`
            nu e din ultima oră (`echipa-25/REGULI.md` §1 p. 2); îl ține doar paza de 75 de minute, dacă face commit des.
  GATA+   — `stare/<id>.md` are `GATA` sus, dar sesiunea lucrează: semnul e `ocupat`, sau a făcut commit în dosarul ei
            după ultima stare, sau `SARCINA.md` are o notă a centrului mai nouă decât starea (atunci e doar „de lucru”).
Din rădăcina hub-ului:  python3 echipa-25/e25-revizie-hub/gata/verifica_stari.py
Ca buton al centrului:  centru/unelte/verifica-stari   (scriptul copiat în centru/unelte/verifica_stari.py; gata/BUTOANE.md)
Ieșirea 1 = cel puțin o capcană VIITOR, SEMN sau GATA+ cu semnul ocupat.
"""
import glob
import os
import re
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

DATA = re.compile(r'(\d{4}-\d\d-\d\d)[ ,·T]+(\d\d:\d\d)')
FMT = '%Y-%m-%d %H:%M'


def git(*a):
    return subprocess.run(('git',) + a, capture_output=True, text=True).stdout.strip()


def commit_ora(cale, *fara):
    """Ora României (fără secunde) a ultimului commit care a atins calea (fără căile din `fara`)."""
    s = git('log', '-1', '--format=%ct', '--', cale, *[f':!{x}' for x in fara])
    if not s:
        return None
    return datetime.fromtimestamp(int(s), ZoneInfo('Europe/Bucharest')).replace(tzinfo=None, second=0)


def ora_scrisa(text, cuvant=None):
    linii = text.split('\n')[:3]
    for l in linii:
        if cuvant and cuvant not in l:
            continue
        m = DATA.search(l)
        if m:
            return datetime.strptime(f'{m.group(1)} {m.group(2)}', FMT)
    return None


def acum():
    return datetime.now(ZoneInfo('Europe/Bucharest')).replace(tzinfo=None, second=0, microsecond=0)


def viitor(a, c):
    return f' — încă în viitor (acum e {acum():%H:%M})' if a > acum() else ''


def semn_vechi(semn):
    """Textul capcanei SEMN, sau '' (început > 2 h și ultima oră scrisă, început sau reînnoit, > 60 min)."""
    if not semn.startswith('ocupat'):
        return ''
    ore = {}
    for cuv in ('început', 'reînnoit'):
        for m in re.finditer(cuv + r'\s+(\d{4}-\d\d-\d\d \d\d:\d\d)', semn):
            ore[cuv] = datetime.strptime(m.group(1), FMT)
    if 'început' not in ore:
        return ''
    ultima = max(ore.values())
    lung, tacut = (acum() - ore['început']).total_seconds() / 60, (acum() - ultima).total_seconds() / 60
    if lung > 120 and tacut > 60:
        felul = f'ultimul `reînnoit` {ore["reînnoit"]:%H:%M}' if 'reînnoit' in ore else 'fără `reînnoit`'
        return f'`ocupat` din {ore["început"]:%H:%M} ({lung / 60:.1f} h), {felul}'
    return ''


def main():
    if not os.path.isdir('stare'):
        sys.exit('Rulează din rădăcina hub-ului.')
    rau = 0
    for f in sorted(glob.glob('stare/*.md')):
        idp = os.path.basename(f)[:-3]
        if idp.startswith('_'):
            continue
        t = open(f, encoding='utf-8').read()
        c = commit_ora(f)
        a = ora_scrisa(t, 'Actualizat') or ora_scrisa(t)
        if a and c and (a - c).total_seconds() > 120:
            print(f'VIITOR  {f}: scrie {a:%H:%M}, commitul e de la {c:%H:%M} (+{(a - c).total_seconds() / 60:.0f} min){viitor(a, c)}')
            rau += 1
        il = f'in-lucru/{idp}.md'
        semn = open(il, encoding='utf-8').read().strip() if os.path.exists(il) else ''
        if semn.startswith('liber'):
            ti, ci = ora_scrisa(semn, 'terminat'), commit_ora(il)
            if ti and ci and (ti - ci).total_seconds() > 120:
                print(f'VIITOR  {il}: „terminat {ti:%H:%M}”, commitul e de la {ci:%H:%M} (+{(ti - ci).total_seconds() / 60:.0f} min){viitor(ti, ci)}')
                rau += 1
        if (sv := semn_vechi(semn)):
            dupa = commit_ora(f'echipa-25/{idp}') or commit_ora(f)
            print(f'SEMN    {il}: {sv}; ultimul commit al sesiunii {dupa:%H:%M}' if dupa else f'SEMN    {il}: {sv}')
            rau += 1
        if not t.startswith('GATA'):
            continue
        dosar = f'echipa-25/{idp}'
        lucru = commit_ora(dosar, f'{dosar}/SARCINA.md') if os.path.isdir(dosar) else None
        sar = f'{dosar}/SARCINA.md'
        note = re.findall(r'Nota centrului, (\d{4}-\d\d-\d\d \d\d:\d\d)', open(sar, encoding='utf-8').read()) if os.path.exists(sar) else []
        nota = datetime.strptime(note[-1], FMT) if note else None
        if semn.startswith('ocupat'):
            print(f'GATA+   {f}: `GATA` sus, dar semnul e `ocupat` ({semn[:60]}…) — sesiunea lucrează')
            rau += 1
        elif lucru and c and lucru > c:
            print(f'GATA+   {f}: `GATA` sus, dar dosarul are commit la {lucru:%H:%M}, după starea de la {c:%H:%M}')
        elif nota and c and nota > c:
            print(f'notă    {f}: `GATA`, dar `SARCINA.md` are o notă nouă ({nota:%H:%M}, după starea de la {c:%H:%M}): de lucru la următoarea pornire')
    print(f'{rau} capcane' if rau else 'nicio capcană')
    sys.exit(1 if rau else 0)


if __name__ == '__main__':
    main()
