#!/usr/bin/env python3
"""sablon — umple un șablon al centrului (C-213, U4; e25-revizie-hub, 24 dec 2026). Scris de noi. Doar tipărește.

  sablon trezire ora=19:39 fel=ORDIN titlu="foaia pentru enciclopedie e schimbată, reiei citirea" \
         nota="laborator-tuf/COADA-UNELTE.md, nota de sus (19:38)" raspuns="posta/centru.md"
  sablon nota ora="2026-12-24 19:04" titlu=… de_ce=… temei=… fa=… sosire=…   [nu=…]
  sablon rezultat titlu=… data=… …          sablon registru ora=… cine=… ora_lui=… vorbele=… la=… aplicat=…
  sablon --campuri trezire                  # ce câmpuri cere
  sablon --masura                           # mesajele de azi din posta/*.md față de aceleași scrise cu șablonul

Paza (aceeași ca a Dispecerului, ca mesajul să nu fie refuzat): trezirea ≤ 1.500 de caractere; nicio înșiruire care arată a
cheie, sumă SHA-256 sau adresă de rețea — se trimite la fișierul din hub care o are. La orice câmp lipsă: lista lor, ieșirea 2.
Șabloanele: `sabloane/trezire.txt`, `nota.md`, `rezultat.md`, `registru.txt` (rândurile cu „#” de sus sunt doar explicații).
"""
import json
import os
import re
import sys

AICI = os.path.dirname(os.path.abspath(__file__))
FISIERE = {'trezire': 'trezire.txt', 'nota': 'nota.md', 'rezultat': 'rezultat.md', 'registru': 'registru.txt'}
OPTIONALE = {'fa': ('fa_txt', ' Fă: {}.'), 'nu': ('nu_txt', '**Nu faci:** {}\n'), 'inlocuieste': ('inlocuieste_txt', ' Înlocuiește: {}.')}
PAZA = [(re.compile(r'\b[0-9a-f]{32,}\b', re.I), 'sumă / cheie în hex'),
        (re.compile(r'\b(ghp|gho|github_pat|sk|xox[bp])[-_][A-Za-z0-9_]{8,}'), 'cheie'),
        (re.compile(r'-----BEGIN'), 'cheie'),
        (re.compile(r'\b\d{1,3}(\.\d{1,3}){3}\b'), 'adresă de rețea')]


def dosar():
    """`sabloane/` lângă program (în `gata/economie/`) sau `centru/sabloane/` (după mutarea în `centru/unelte/`)."""
    for d in (os.path.join(AICI, 'sabloane'), os.path.join(AICI, '..', 'sabloane')):
        if os.path.isdir(d):
            return d
    raise SystemExit('nu găsesc dosarul sabloane/')


def corp(nume):
    return ''.join(l for l in open(os.path.join(dosar(), FISIERE[nume]), encoding='utf-8') if not l.startswith('# '))


def campuri(nume):
    return sorted(set(re.findall(r'\{(\w+)\}', corp(nume))))


def umple(nume, val):
    v = dict(val)
    for k, (dest, forma) in OPTIONALE.items():
        if dest in campuri(nume):
            v[dest] = forma.format(v.pop(k)) if v.get(k) else ''
    lipsa = [c for c in campuri(nume) if c not in v]
    if lipsa:
        raise KeyError('lipsesc câmpurile: ' + ', '.join(lipsa))
    text = corp(nume).format(**v).strip() + '\n'
    probleme = [f for r, f in PAZA if r.search(text)]
    if nume == 'trezire' and len(text) > 1500:
        probleme.append(f'{len(text)} de caractere (limita Dispecerului: 1.500)')
    return text, probleme


def masura():
    """Mesajele centrului din posta/*.md, față de cele trei exemple rescrise cu șablonul (sabloane/exemple.json)."""
    import subprocess
    hub = subprocess.run(['git', '-C', AICI, 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
    reale = {}
    for f in sorted(os.listdir(os.path.join(hub, 'posta'))):
        for l in open(os.path.join(hub, 'posta', f), encoding='utf-8'):
            m = re.match(r'- (M-\d+) · [^·]+ · centru → [^·]+ · [^·]+ · [^·]+ · (.*)', l)
            if m:
                reale[f'{f[:-3]}/{m.group(1)}'] = m.group(2)
    n = [len(t.split()) for t in reale.values()]
    print(f'Mesajele centrului în posta/*.md: {len(n)}, în medie {sum(n) / len(n):.0f} de cuvinte '
          f'(cel mai scurt {min(n)}, cel mai lung {max(n)}).')
    ex = json.load(open(os.path.join(dosar(), 'exemple.json'), encoding='utf-8'))
    tot_r = tot_s = 0
    for e in ex:
        t, pb = umple('trezire', e['campuri'])
        r = len(reale.get(e['mesaj'], '').split())
        s = len(t.split())
        tot_r += r; tot_s += s
        print(f"  {e['mesaj']}: {r} de cuvinte azi → {s} cu șablonul ({r / max(s, 1):.1f} ori){'  !! ' + '; '.join(pb) if pb else ''}")
        print('     ' + t.strip())
    print(f'Cele {len(ex)} exemple: {tot_r} → {tot_s} cuvinte, de {tot_r / max(tot_s, 1):.1f} ori mai scurte '
          f'(pragul din plan: de cel puțin 3 ori). Media tuturor mesajelor față de media exemplelor: '
          f'{sum(n) / len(n):.0f} → {tot_s / len(ex):.0f}.')


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__); return 0
    if a[0] == '--masura':
        masura(); return 0
    if a[0] == '--campuri':
        print(' '.join(campuri(a[1])) + '   (opționale: ' + ', '.join(k for k, (d, _f) in OPTIONALE.items() if d in campuri(a[1])) + ')')
        return 0
    if a[0] not in FISIERE:
        print('șabloane: ' + ', '.join(FISIERE), file=sys.stderr); return 2
    val = dict(x.split('=', 1) for x in a[1:] if '=' in x)
    try:
        text, pb = umple(a[0], val)
    except KeyError as e:
        print(e.args[0], file=sys.stderr); return 2
    sys.stdout.write(text)
    print(f'# {len(text.split())} de cuvinte, {len(text)} de caractere' + ('; !! ' + '; '.join(pb) if pb else ''), file=sys.stderr)
    return 1 if pb else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
