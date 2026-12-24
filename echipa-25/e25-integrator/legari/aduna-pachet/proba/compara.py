"""Compares the rows of `antrenare aduna-pachet` in QEMU with those of `aduna_pachet` (e25-pachete) on Linux.

    python3 -I compara.py <serial-aduna-pachet.log> <folder with the Linux outputs>

The Linux outputs are `<case>.txt` (bun, forma, fara-start, nelistat, suma, nan, vechi-stricat, plin, in-vechi), made by
running `aduna_pachet` on the folders of `fa_perechi` with the same arguments as the scenario's commands (in that order,
the second `bun` = the output already there is skipped). The OS prints without diacritics, so the Linux rows are made plain
the same way; paths differ (/disk/... in QEMU, relative on Linux) and are replaced by <cale>.
"""
import re
import sys

TR = {'ă': 'a', 'â': 'a', 'Ă': 'A', 'Â': 'A', 'î': 'i', 'Î': 'I', 'ș': 's', 'ş': 's', 'Ș': 'S', 'Ş': 'S', 'ț': 't', 'ţ': 't',
      'Ț': 'T', 'Ţ': 'T', '„': '"', '”': '"', '“': '"', '×': 'x', '…': '...', '–': '-', '—': '-', '↔': '<->', '≥': '>=',
      '≤': '<=', '→': '->'}
CASES = ['bun', None, 'forma', 'fara-start', 'nelistat', 'suma', 'nan', 'vechi-stricat', 'plin', 'in-vechi']
P = 'antrenare aduna-pachet:   '


def plain(s):
    return ''.join(TR.get(c, c if c.isascii() else '?') for c in s)


def norm(r):
    return re.sub(r'\S*(aduna|iesire|ref)/\S*', '<cale>', r.strip())


def main():
    serial = open(sys.argv[1], errors='replace').read().split('cyber> ')[1:]
    same = rows = 0
    for name, blk in zip(CASES, serial):
        if name is None:
            continue
        a = [norm(l[len(P):]) for l in blk.split('\n') if l.startswith(P) and not l[len(P):].startswith('copiat')]
        b = [norm(plain(l)[2:]) for l in open(f'{sys.argv[2]}/{name}.txt').read().split('\n')
             if re.match(r'  (bun|REFUZ|ATEN|nou |vechi |\()', l)]
        ok = a == b
        same += ok
        rows += len(b)
        print(name, len(a), len(b), 'LA FEL' if ok else 'DIFERIT')
        for x, y in zip(a, b):
            if x != y:
                print('  OS :', x, '\n  LIN:', y)
    print(f'{same} / {len([c for c in CASES if c])} cazuri, {rows} randuri')
    sys.exit(0 if same == len([c for c in CASES if c]) else 1)


main()
