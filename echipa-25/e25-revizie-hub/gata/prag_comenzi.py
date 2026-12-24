#!/usr/bin/env python3
"""Pragul pe comandă din COMENZI.md (propunerea 3.7, e25-revizie-hub, 24 dec 2026). Scris de noi.

Regula propusă (textul întreg: gata/PARTEA-4.md, „Partea B”):
  * tot fișierul ≤ 80.000 de octeți (`wc -c`); o comandă ≤ 8.000 de octeți; o notă a centrului ≤ 1.500 de octeți;
  * `- stare:` ≤ 800 de octeți și `- rezultat:` ≤ 1.500 (le scriu proiectele: programul doar le arată);
  * când o comandă trece de 8.000: rămân `- data:`, `- stare:`, `- ce:`, rândurile fără dată (ordinele de durată),
    `- rezultat:`, rândul `- în vigoare:` (ordinele și aprobările încă valabile, pe scurt, cu trimitere la `DECIZII.md`
    și la data notei), ultimele 3 note ale centrului și orice notă marcată „în vigoare”
    (`- **notă centru (AAAA-LL-ZZ HH:MM, în vigoare):**`); celelalte note pleacă întregi în arhivă,
    iar în locul lor rămâne un singur rând: `- note mai vechi ale centrului (<n>, <prima>–<ultima>): <arhiva>`.
  * o comandă peste prag fără `- în vigoare:` și fără notă marcată se SARE (nu se ghicește ce e încă ordin).

Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/prag_comenzi.py            # doar raportul: mărimi, ce ar pleca, ce ar rămâne
  python3 echipa-25/e25-revizie-hub/gata/prag_comenzi.py --aplica   # copia întreagă în arhiva/<azi>/COMENZI-<HHMM>.md, apoi mutarea
Ca buton al centrului:  centru/unelte/prag-comenzi [--aplica]   (scriptul copiat în centru/unelte/prag_comenzi.py; gata/BUTOANE.md;
  cu --aplica, butonul face și commit + push)
Ieșirea 1 = ceva peste prag și după regulă (de văzut cu ochii: de obicei `- stare:` sau `- rezultat:` prea lungi).
"""
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone

F = 'COMENZI.md'
PRAG_FISIER, PRAG_COMANDA, PRAG_NOTA, PASTREZ = 80_000, 8_000, 1_500, 3
PRAG_STARE, PRAG_REZULTAT = 800, 1_500  # rândurile scrise de proiecte: le scurtează proiectul, programul doar le arată
NOTA = re.compile(r'^- \*\*notă centru \((\d{4}-\d\d-\d\d \d\d:\d\d)([^)]*)\):\*\*')
B = lambda s: len(s.encode('utf-8'))


def bucati(t):
    """Antetul, apoi fiecare secțiune `### ` sau `## ` (textul întreg, cu rândul gol de la capăt)."""
    parti = re.split(r'(?m)^(?=### |## )', t)
    return parti[0], parti[1:]


def taie(sec):
    """Întoarce (secțiunea nouă, notele plecate) după regulă."""
    if not sec.startswith('### C-') or B(sec) <= PRAG_COMANDA:
        return sec, []
    linii = sec.split('\n')
    note = [i for i, l in enumerate(linii) if NOTA.match(l)]
    pastrate = set(note[-PASTREZ:]) | {i for i in note if 'în vigoare' in NOTA.match(linii[i]).group(2)}
    pleaca = [i for i in note if i not in pastrate]
    if not pleaca:
        return sec, []
    if not any(l.startswith('- în vigoare:') for l in linii) and len(pastrate) == min(PASTREZ, len(note)) and '--fara-marcaje' not in sys.argv:
        return sec, None  # nimic marcat: notele care sunt încă ordine ar pleca; comanda se sare
    return linii, pleaca


def main():
    if not os.path.exists(F):
        sys.exit('Rulează din rădăcina hub-ului.')
    aplica = '--aplica' in sys.argv
    t = open(F, encoding='utf-8').read()
    antet, secs = bucati(t)
    acum = datetime.now(timezone(timedelta(hours=2)))
    arh = f'arhiva/{acum:%Y-%m-%d}/COMENZI-{acum:%H%M}.md'
    noi, plecate, peste = [], 0, []
    print(f'{F}: {B(t)} octeți (pragul {PRAG_FISIER}); {sum(s.startswith("### C-") and '<număr>' not in s[:20] for s in secs)} comenzi')
    for s in secs:
        cap = s.split('\n', 1)[0][:60]
        lungi = [m.group(1) for l in s.split('\n') if (m := NOTA.match(l)) and B(l) > PRAG_NOTA]
        r = taie(s)
        if r[1] is None:
            print(f'  {cap}: {B(s)} octeți — SĂRIT: n-are rândul `- în vigoare:` și nicio notă marcată „în vigoare” '
                  '(scrie-l întâi, ca ordinele și aprobările încă valabile să nu plece; sau --fara-marcaje)')
            r = (s, [])
        if r[1]:
            linii, pleaca = r
            date = [NOTA.match(linii[i]).group(1) for i in pleaca]
            rand = f'- note mai vechi ale centrului ({len(pleaca)}, {date[0]} – {date[-1]}): întregi în `{arh}` (pragul de 8.000 de octeți, `REGULI.md` §3)'
            primul = pleaca[0]
            s2 = '\n'.join(rand if i == primul else l for i, l in enumerate(linii) if i == primul or i not in pleaca)
            print(f'  {cap}: {B(s)} → {B(s2)} octeți; pleacă {len(pleaca)} note ({date[0]} – {date[-1]})')
            plecate += len(pleaca)
            s = s2
        elif s.startswith('### C-'):
            print(f'  {cap}: {B(s)} octeți' + ('' if B(s) <= PRAG_COMANDA else ' — PESTE PRAG și fără note de mutat'))
        if s.startswith('### C-') and B(s) > PRAG_COMANDA:
            mari = sorted(((B(l), l[:24]) for l in s.split('\n') if not NOTA.match(l)), reverse=True)[:2]
            peste.append(f'{cap} ({B(s)} octeți; cele mai lungi rânduri: ' + ', '.join(f'„{n}…” {b}' for b, n in mari) + ')')
        for l in s.split('\n'):
            for cap_r, prag in (('- stare:', PRAG_STARE), ('- rezultat:', PRAG_REZULTAT)):
                if l.startswith(cap_r) and B(l) > prag:
                    print(f'    {cap_r} are {B(l)} octeți (pragul {prag}; îl scurtează proiectul, amănuntele în `stare/<id>.md`)')
        if lungi:
            print(f'    note peste {PRAG_NOTA} octeți (de scris scurt, cu trimitere la un fișier): {", ".join(lungi)}')
        noi.append(s)
    nou = antet + ''.join(noi)
    print(f'după regulă: {B(nou)} octeți; {plecate} note de mutat')
    for p in peste:
        print('  ÎNCĂ PESTE PRAG:', p)
    if aplica and plecate:
        os.makedirs(os.path.dirname(arh), exist_ok=True)
        if os.path.exists(arh):
            sys.exit(f'{arh} există deja: mă opresc.')
        shutil.copy2(F, arh)
        if open(arh, 'rb').read() != t.encode('utf-8'):
            sys.exit('Copia din arhivă nu e identică: mă opresc înainte să scurtez.')
        open(F, 'w', encoding='utf-8').write(nou)
        print(f'pus: copia întreagă în {arh} (identică la octet), apoi {F} scurtat')
    sys.exit(1 if peste or B(nou) > PRAG_FISIER else 0)


if __name__ == '__main__':
    main()
