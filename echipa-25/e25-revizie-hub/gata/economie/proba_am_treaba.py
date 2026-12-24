#!/usr/bin/env python3
"""Proba lui `am-treaba` pe istoria hub-ului (C-213, U1; e25-revizie-hub, 24 dec 2026). Scris de noi. Nu schimbă nimic.

Pentru fiecare sesiune din cloud și fiecare pornire după orarul ei din ultimele N ore (implicit 72):
  - întreabă `am-treaba` cum arăta hub-ul la pornire (+1 minut, cât ține `git pull`);
  - adevărul = sesiunea a făcut cel puțin un commit al ei între pornirea asta și următoarea.
Tabelul: TREABA+lucrat (corect), TREABA+nimic (pornire în plus), NIMIC-ocupat (altă pornire lucra: ar fi ieșit oricum),
NIMIC+nimic (economie), NIMIC+lucrat = RATAT (lista lor, una câte una, cu commit-urile).
Orarul de pe 21–24 dec e scris mai jos, din `echipa-25/PLAN.md`, `centru/PREDARE.md` și `centru/SABLOANE.md`
(minutul fiecărei sarcini programate); trezirile date de centru cu mâna nu sunt în orar — commit-urile lor cad în fereastra
pornirii de dinainte, deci proba le socotește „lucrat” acolo (e mai aspru pentru unealtă, nu mai blând).
Folosire: python3 proba_am_treaba.py [--hub DIR] [--ore 72] [--pana "2026-12-24 19:40"] [--sesiune ID] [--cu-vazut]
  --cu-vazut: „ce-ar fi fost” cu regula propusă în U1.md: o pornire TREABA care n-a găsit nimic scrie `liber · văzut <ora>`
              în semn, iar notele de până atunci nu mai sunt „noi” (proba mută baza sesiunii la ora aceea, fără să scrie nimic).
"""
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import am_treaba as A  # noqa: E402

RO = A.RO
hub_vazut = False


def d(s):
    return datetime.strptime(s, A.FMT).replace(tzinfo=RO)


VAL2 = d('2026-12-24 07:38')   # valul 2 și orarul de oră în oră pentru Kronos / Suita (24 dec 07:22–07:43)
E25_1 = d('2026-12-23 16:51')  # Echipa 25 pornită; Navigator / Cyber-GPU / Examene trec din oră în oră
# sesiunea: (minutul, [(de la, pas în ore, ore permise sau None)])
ORAR = {
    'cyber-universe': (35, [(d('2026-12-01 00:00'), 1, None)]),
    'cyber-gpu': (5, [(d('2026-12-01 00:00'), 2, None), (E25_1, 1, None)]),
    'navigator': (17, [(d('2026-12-01 00:00'), 3, None), (E25_1, 1, None)]),
    'examene': (23, [(d('2026-12-01 00:00'), 2, None), (E25_1, 1, None)]),
    'suita-os': (47, [(d('2026-12-01 00:00'), 4, None), (E25_1, 2, None), (VAL2, 1, None)]),
    'kronos': (15, [(d('2026-12-01 00:00'), 1, {2, 5, 8, 11, 14, 17, 20, 23}), (VAL2, 1, None)]),
    'telecomanda': (34, [(d('2026-12-24 02:28'), 1, None)]),
    'biblioteca': (33, [(d('2026-12-24 15:31'), 1, None)]),
}
for s, m in (('e25-pachete', 2), ('e25-note', 9), ('e25-cercetas', 13), ('e25-revizie-os', 27), ('e25-revizie-motor', 31),
             ('e25-revizie-hub', 39), ('e25-sim-a', 43), ('e25-sim-b', 51)):
    ORAR[s] = (m, [(E25_1, 1, None)])
for s, m in (('e25-integrator', 55), ('e25-memoria', 20), ('e25-sim-c', 29), ('e25-sim-d', 45)):
    ORAR[s] = (m, [(VAL2, 1, None)])


def porniri(ses, de_la, pana):
    minut, trepte = ORAR[ses]
    out, t = [], de_la.replace(minute=minut, second=0, microsecond=0)
    if t < de_la:
        t += timedelta(hours=1)
    while t <= pana:
        treapta = [x for x in trepte if x[0] <= t]
        if treapta:
            start, pas, ore = treapta[-1]
            if ore is not None:
                ok = t.hour in ore
            elif pas == 1:
                ok = True
            else:  # „*/2”, „*/3”, „*/4” în cron: orele divizibile cu pasul
                ok = t.hour % pas == 0
            if ok:
                out.append(t)
        t += timedelta(hours=1)
    return out


def main(a):
    hub_dir, ore, pana, doar = None, 72, None, None
    global hub_vazut
    i = 0
    while i < len(a):
        if a[i] == '--hub':
            hub_dir = a[i + 1]; i += 1
        elif a[i] == '--ore':
            ore = int(a[i + 1]); i += 1
        elif a[i] == '--pana':
            pana = d(a[i + 1]); i += 1
        elif a[i] == '--cu-vazut':
            hub_vazut = True
        elif a[i] == '--sesiune':
            doar = a[i + 1]; i += 1
        i += 1
    hub_dir = hub_dir or os.getcwd()
    hub = A.Hub(hub_dir)
    hub.vazut = {}
    pana = pana or datetime.fromtimestamp(hub.log[0][1], RO)
    de_la = pana - timedelta(hours=ore)
    tot = dict(corect=0, plus=0, ocupat=0, economie=0, ratat=0, n=0)
    ratate = []
    print(f'Proba am-treaba: {de_la:%d %b %H:%M} → {pana:%d %b %H:%M} (ora României), hub {hub.log[0][0][:8]}')
    print(f"{'sesiunea':18} {'porniri':>7} {'TREABA+lucrat':>13} {'TREABA+nimic':>12} {'NIMIC-ocupat':>12} {'NIMIC+nimic':>11} {'RATATE':>6}")
    for ses in sorted(ORAR):
        if doar and ses != doar:
            continue
        p = porniri(ses, de_la, pana + timedelta(hours=12))  # și pornirile de după capăt, ca să închidă ultima fereastră
        # nu socotim pornirile dinaintea primului commit al sesiunii (sarcina nu exista încă)
        prim = min((c[1] for c in hub.log if hub.al_ei(ses, c)), default=None)
        if prim is None:
            continue
        p = [t for t in p if t.timestamp() >= prim - 3600]
        r = dict(corect=0, plus=0, ocupat=0, economie=0, ratat=0)
        for k, t in enumerate(p):
            if t > pana:
                break
            urm = p[k + 1] if k + 1 < len(p) else pana + timedelta(hours=12)
            hub.muta(t + timedelta(minutes=1))
            v, motive, _ = A.judeca(hub, ses)
            ale_ei = [c for c in hub.log if t.timestamp() <= c[1] < urm.timestamp() and hub.al_ei(ses, c)]
            if v == 'TREABA':
                r['corect' if ale_ei else 'plus'] += 1
                if not ale_ei and hub_vazut:  # regula propusă: pornirea fără nimic scrie `liber · văzut <ora>`
                    hub.vazut[ses] = (t + timedelta(minutes=5)).timestamp()
            elif motive and motive[0].startswith('altă pornire'):
                r['ocupat'] += 1
            elif ale_ei:
                r['ratat'] += 1
                ratate.append((ses, t, ale_ei))
            else:
                r['economie'] += 1
        n = len([t for t in p if t <= pana])
        for k in r:
            tot[k] += r[k]
        tot['n'] += n
        print(f"{ses:18} {n:7} {r['corect']:13} {r['plus']:12} {r['ocupat']:12} {r['economie']:11} {r['ratat']:6}")
    print(f"{'TOTAL':18} {tot['n']:7} {tot['corect']:13} {tot['plus']:12} {tot['ocupat']:12} {tot['economie']:11} {tot['ratat']:6}")
    nimic = tot['ocupat'] + tot['economie']
    if tot['n']:
        print(f"Porniri care ar fi fost NIMIC: {nimic} din {tot['n']} ({100 * nimic / tot['n']:.0f} %); "
              f"dintre ele, {tot['economie']} fără niciun semn ocupat.")
    print(f"RATATE (NIMIC, dar sesiunea a lucrat): {len(ratate)}")
    for ses, t, cc in ratate:
        print(f"  - {ses} pornirea {t:%d %b %H:%M}: {len(cc)} commit-uri, primul {datetime.fromtimestamp(cc[-1][1], RO):%H:%M} „{cc[-1][3][:110]}”")
    return 1 if ratate else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
