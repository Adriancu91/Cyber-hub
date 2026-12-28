#!/usr/bin/env python3
"""masura.py — scrie MASURA.md (e25-economie-citire, pasul 1). Scris de noi. Doar citește hub-ul.
Folosește lista de fișiere din centru/unelte/fisa.py (citite_azi = REGULI §4 p. 5) și mărimea fișei.
  python3 echipa-25/e25-economie-citire/masura.py <hub> [dosarul cu clonele de citire]"""
import os, sys, subprocess
hub_dir = os.path.abspath(sys.argv[1]); clone = sys.argv[2] if len(sys.argv) > 2 else None
sys.path.insert(0, os.path.join(hub_dir, 'centru/unelte'))
import am_treaba as A, fisa as F
hub = A.Hub(hub_dir, None)
B = lambda t: len((t or '').encode('utf-8'))
# pornirile pe zi: orarul din centru/PREDARE.md („25 dec 11:04 — ORAR NOU”)
ORAR = [('cyber-universe', 24, 'din oră în oră'), ('laborator-tuf', 24, 'sesiune lungă: `git pull` + note cel puțin o dată pe oră (REGULI §4) — probabil'),
        ('cyber-gpu', 12, 'la 2 h'), ('kronos', 12, 'la 2 h'), ('e25-revizie-os', 8, 'la 3 h'), ('e25-revizie-motor', 8, 'la 3 h'),
        ('biblioteca', 6, 'la 4 h'), ('navigator', 4, 'la 6 h'), ('examene', 4, 'la 6 h'), ('telecomanda', 4, 'la 6 h'), ('suita-os', 3, 'la 8 h')]
REPO = {'cyber-universe': 'ro-cyber-universe/CLAUDE.md', 'kronos': 'ro-cyberspace/CLAUDE.md'}
rand, detalii = [], []
for ses, n, cum in ORAR:
    f = {k: B(v) for k, v in F.citite_azi(hub, ses).items()}
    if clone and ses in REPO and os.path.exists(os.path.join(clone, REPO[ses])):
        f['CLAUDE.md din depozitul proiectului'] = os.path.getsize(os.path.join(clone, REPO[ses]))
    larg = sum(f.values())
    fis = B(F.fisa(hub, ses)) + sum(v for k, v in f.items() if 'CLAUDE.md' in k)
    rand.append((ses, n, cum, larg, fis)); detalii.append((ses, f))
# centrul: nu e în fisa.py; fișierele din centru/PREDARE.md („citită PRIMA”, „rulează centru/unelte/stare”)
st = subprocess.run(['bash', os.path.join(hub_dir, 'centru/unelte/stare')], capture_output=True, cwd=hub_dir).stdout
fc = {'centru/PREDARE.md': os.path.getsize(os.path.join(hub_dir, 'centru/PREDARE.md')), 'ieșirea `centru/unelte/stare`': len(st),
      'ACUM.md': os.path.getsize(os.path.join(hub_dir, 'ACUM.md')), 'DECIZII.md (În vigoare acum)': B(F.in_vigoare(hub.citeste('DECIZII.md')))}
rand.append(('centrul', 11, 'treziri: ~2 h ziua, ~3 h noaptea (probabil)', sum(fc.values()), sum(fc.values()))); detalii.append(('centrul', fc))
rand.sort(key=lambda r: -r[3] * r[1])
s = lambda b: f'{b:,}'.replace(',', '.')
o = ['# MASURA — cât costă citirea de la pornire (e25-economie-citire, pasul 1)', '',
     f'Făcută de `masura.py` pe hub `{hub.log[0][0][:8]}`, {hub.acum:%Y-%m-%d %H:%M} (ora României). **Citire de fișiere, nu rulare pe placă.** Simboluri ≈ octeți / 3 (regula din sarcină).', '',
     '**Două feluri de pornire:** „pe larg” = lista din `REGULI.md` §4 p. 5 (poșta, regulile, „În vigoare acum”, resursele, comenzile ei, coada / sarcina, stările tuturor celorlalți); „cu fișa” = `centru/unelte/fisa.py <ID>` + `CLAUDE.md` al proiectului. Regula de azi cere fișa; „pe larg” e ce se plătește când fișa dă eroare sau sesiunea citește tot.', '',
     '| sesiunea | porniri / zi | pe larg: octeți | pe larg: simboluri | pe larg × zi (simboluri) | cu fișa: octeți | cu fișa × zi (simboluri) |', '|---|---:|---:|---:|---:|---:|---:|']
tl = tf = 0
for ses, n, cum, larg, fis in rand:
    o.append(f'| {ses} | {n} | {s(larg)} | {s(larg // 3)} | {s(larg // 3 * n)} | {s(fis)} | {s(fis // 3 * n)} |'); tl += larg // 3 * n; tf += fis // 3 * n
o += [f'| **TOTAL pe zi** | {sum(r[1] for r in rand)} | | | **{s(tl)}** | | **{s(tf)}** |', '',
      '**Cum se citește tabelul:** e plafonul — socotește că fiecare pornire din orar are treabă. O pornire oprită de poarta `am_treaba.py` („NIMIC”) nu citește nimic din acestea. Pornirile pe zi vin din orarul scris în `centru/PREDARE.md` (25 dec 11:04); la Laborator și la centru sunt „probabil”, nu „sigur” (nu au orar fix scris).', '',
      '**Ce nu e măsurat aici:** textul de pornire al fiecărei sesiuni (stă în programarea ei, nu în hub); `CLAUDE.md` din `cyber-gpu` (nu l-am găsit pe ramura clonată); ce citește fiecare sesiune din depozitul ei de cod; `posta/centru.md` (' + s(os.path.getsize(os.path.join(hub_dir, 'posta/centru.md'))) + ' octeți — dacă centrul o citește întreagă, e cel mai scump fișier din hub; probabil citește doar necititele, prin `centru/unelte/posta`).', '',
      '## Fișierele mari din hub (octeți · simboluri)', '']
for c in ('DECIZII.md', 'COMENZI.md', 'biblioteca/COADA.md', 'placa/COADA.md', 'centru/PREDARE.md', 'REGULI.md', 'PLAN-OS.md', 'posta/centru.md', 'posta/laborator-tuf.md'):
    b = os.path.getsize(os.path.join(hub_dir, c)); o.append(f'- `{c}`: {s(b)} · {s(b // 3)}')
o += ['', '## Pe fișiere, pentru fiecare sesiune (pornirea „pe larg”; octeți · simboluri)', '']
for ses, f in detalii:
    o.append(f'**{ses}** — ' + '; '.join(f'`{k}` {s(v)} · {s(v // 3)}' for k, v in sorted(f.items(), key=lambda x: -x[1]) if v) + '.'); o.append('')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'MASURA.md'), 'w').write('\n'.join(o))
print('\n'.join(o[:24]))
