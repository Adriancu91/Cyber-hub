#!/usr/bin/env python3
"""ritm — maneta cu trei trepte pentru orarul sesiunilor din cloud (C-213, U3; e25-revizie-hub, 24 dec 2026). Scris de noi.

  ritm                 # tabelul: fiecare sesiune, orarul de azi și cele trei trepte, cu pornirile pe zi
  ritm economic        # ce ar avea de schimbat CENTRUL ca să treacă pe treapta „economic” (sarcina, ID-ul, orarul nou)
  ritm normal | plin
  ritm --md            # tabelul în Markdown (pentru centru/RITM.md)
Unealta NU schimbă nimic: nu pornește sesiuni, nu atinge orare, nu știe chei. Doar tipărește. Schimbarea o face centrul
(și doar după hotărârea lui Adrian: orarul nu se schimbă până luni 28 dec — `studiu/2026-12-24_economia/PLAN.md`).
Verifică doar că fiecare ID de sarcină de aici apare scris în hub (altfel îl semnalează: s-ar putea să fie greșit).
"""
import os
import re
import subprocess
import sys

TZ = 'CRON_TZ=Europe/Bucharest '
KRONOS_3H = '2,5,8,11,14,17,20,23'
# sesiunea, ID-ul sarcinii programate, minutul, orarul de azi (în ore între porniri), treptele (economic, normal, plin),
# de unde e orarul de azi. „0” = oprită. Ore: 1, 2, 3, 4, 6, 8, 12 (se împart exact în 24).
S = [
    ('cyber-universe', 'trig_013Cz8UqeQ5pTGWmwtzpacJb', 35, 1, (1, 1, 1), 'DECIZII r. 21; minutul din commit-uri'),
    ('kronos', 'trig_012SAxoeV5CX1vCdUpAzCvbT', 15, 1, (3, 3, 1), 'echipa-25/PLAN.md (din 24 dec 07:43)'),
    ('cyber-gpu', 'trig_01CGHouV7JD5VqEn1ujYTBu4', 5, 1, (3, 2, 1), 'echipa-25/PLAN.md, orarul vechi'),
    ('navigator', 'trig_01DdKocQAZmcixrxf31zHxeD', 17, 1, (6, 3, 1), 'echipa-25/PLAN.md, orarul vechi'),
    ('examene', 'trig_017EZSgnh9EQkZWS7CcqwqCY', 23, 1, (4, 2, 1), 'echipa-25/PLAN.md, orarul vechi'),
    ('suita-os', 'trig_01UMGkuX6n3VEVAP4MSdZrAq', 47, 1, (8, 4, 1), 'echipa-25/PLAN.md, orarul vechi'),
    ('telecomanda', 'trig_01KeJzmcjtXW9fdABHFytynV', 34, 1, (4, 2, 1), 'centru/PREDARE.md; PLAN (rărită la 2 h la închidere)'),
    ('biblioteca', 'trig_01TbTAU8Fx7GezyzgpmPLkBM', 33, 1, (4, 2, 1), 'centru/PREDARE.md (C-212)'),
] + [(s, t, m, 1, (3, 2, 1), 'echipa-25/PLAN.md (până luni 28 dec 20:00)') for s, t, m in (
    ('e25-pachete', 'trig_01KiFfMGzgFPfLh3w2t7Cq3b', 2), ('e25-note', 'trig_017w6mHBYbYfTnH7ndM9dMJc', 9),
    ('e25-cercetas', 'trig_01Rs7ZrwqXx5WEotmz4wr7wp', 13), ('e25-revizie-os', 'trig_016ufNkn3R86ZUpsixmktDGL', 27),
    ('e25-revizie-motor', 'trig_01YcSZuvMX7WzoXrganzPBr6', 31), ('e25-revizie-hub', 'trig_01JMHusDnXsAcFxoct3DxDCy', 39),
    ('e25-sim-a', 'trig_01RvP727YjSiWoHKnvmN8dYg', 43), ('e25-sim-b', 'trig_018aFnoVNy567W3sWPorvpjb', 51),
    ('e25-integrator', 'trig_0187HKLbo7twyFfoEENAaxoy', 55), ('e25-memoria', 'trig_01NVu7LSL4ZR1gziwAqDVXjc', 20),
    ('e25-sim-c', 'trig_01PwAhP53f7SRaMSUf3FY7Ub', 29), ('e25-sim-d', 'trig_01X7tvTjnpTattMr9heiU5sz', 45))]
TREPTE = ('economic', 'normal', 'plin')
DE_CE = {
    'cyber-universe': 'OS-ul nu se încetinește (planul C-213, „Ce NU se încetinește”)',
    'kronos': 'supraveghetorul: antrenarea merge pe placă oricum; 3 h = orarul vechi, aprobat pentru după 28 dec',
}


def cron(sesiune, minut, ore):
    if ore == 0:
        return '(oprită)'
    if ore == 1:
        return f'{TZ}{minut} * * * *'
    if sesiune == 'kronos' and ore == 3:
        return f'{TZ}{minut} {KRONOS_3H} * * *'
    return f'{TZ}{minut} */{ore} * * *'


def pe_zi(ore):
    return 0 if ore == 0 else 24 // ore


def verifica_id(hub):
    txt = subprocess.run(['git', '-C', hub, 'grep', '-h', '-o', r'trig_[A-Za-z0-9]\+', 'HEAD', '--', '*.md'],
                         capture_output=True, text=True).stdout
    vazute = set(re.findall(r'trig_[A-Za-z0-9]+', txt))
    return [s for s, t, *_ in S if t not in vazute]


def main(a):
    hub = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip() or '.'
    lipsa = verifica_id(hub)
    if lipsa:
        print('!! ID-uri de sarcină negăsite în hub (de verificat): ' + ', '.join(lipsa))
    if a and a[0] in TREPTE:
        k = TREPTE.index(a[0])
        print(f'Treapta „{a[0]}” — ce ar avea de schimbat centrul (update_trigger, câmpul cron_expression); nimic schimbat de unealtă:')
        n = 0
        for s, t, m, azi, tr, _src in S:
            if tr[k] != azi:
                n += 1
                print(f'  {s:18} {t}  {cron(s, m, azi)}  →  {cron(s, m, tr[k])}')
        print(f'  ({n} schimbări; pornirile pe zi: {sum(pe_zi(x[3]) for x in S)} → {sum(pe_zi(x[4][k]) for x in S)}; '
              'centrul și Laboratorul TUF nu sunt în tabel: centrul își pune singur trezirile, Laboratorul îl trezește Dispecerul)')
        return 0
    md = '--md' in a
    cap = ['sesiunea', 'ID', 'azi', 'economic', 'normal', 'plin', 'de unde e orarul de azi']
    if md:
        print('# Ritmul sesiunilor din cloud — cele trei trepte (C-213, U3)\n')
        print('Scris de `ritm --md` (`echipa-25/e25-revizie-hub/gata/economie/ritm.py`). Orele: ora României, minutul fiecărei '
              'sarcini rămâne cel de azi. Schimbarea o face doar centrul, după hotărârea de luni 28 dec (`studiu/2026-12-24_economia/PLAN.md`).\n')
        print('| ' + ' | '.join(cap) + ' |')
        print('|' + '---|' * len(cap))
    else:
        print(f"{'sesiunea':18} {'azi':>6} {'econ.':>6} {'normal':>6} {'plin':>6}  ID")
    for s, t, m, azi, tr, src in S:
        def f(o):
            return 'oprită' if o == 0 else f'{o} h'
        if md:
            print(f'| `{s}` | `{t}` | {f(azi)} (:{m:02d}) | {f(tr[0])} | {f(tr[1])} | {f(tr[2])} | {src}' +
                  (f'; {DE_CE[s]}' if s in DE_CE else '') + ' |')
        else:
            print(f'{s:18} {f(azi):>6} {f(tr[0]):>6} {f(tr[1]):>6} {f(tr[2]):>6}  {t}')
    tot = [sum(pe_zi(x[3]) for x in S)] + [sum(pe_zi(x[4][k]) for x in S) for k in range(3)]
    if md:
        print(f'| **porniri pe zi** | | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** | |')
    else:
        print(f"{'porniri pe zi':18} {tot[0]:6} {tot[1]:6} {tot[2]:6} {tot[3]:6}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
