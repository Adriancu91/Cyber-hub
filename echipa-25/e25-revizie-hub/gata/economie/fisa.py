#!/usr/bin/env python3
"""fisa <sesiune> — pagina de pornire a unei sesiuni (C-213, U2; e25-revizie-hub, 24 dec 2026). Scris de noi.

Pune pe o singură pagină ce e NOU pentru sesiune (textul întreg al notelor, mesajelor și predărilor, nu doar numele
fișierelor) și regulile în vigoare care o privesc (citate cuvânt cu cuvânt, nu rezumate). „Nou” = de la începutul
ultimei ei rulări, exact ca la `am-treaba` (aceeași socoteală, același cod). Doar citește și tipărește.

  fisa e25-sim-c                     # pagina, în Markdown
  fisa e25-sim-c --la "2026-12-24 17:30"
  fisa e25-sim-c --scurt             # varianta scurtă: regulile doar dacă s-au schimbat de la ultima rulare (propunere)
  fisa --masura                      # cuvintele citite azi la pornire față de fișă, pentru toate sesiunile

Ce NU înlocuiește: citirea unui fișier anume când nota îl cere; notele vechi (fișa le dă doar titlurile, cu calea).
"""
import os
import re
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import am_treaba as A  # noqa: E402

GENERALE = {17, 20, 22, 27}  # „În vigoare acum”: legea, cheile, ordinele prin centru, pragurile — privesc pe toată lumea
TITLU_NOTA = re.compile(r'^(#{2,3} Nota centrului[^\n]*|> \*\*Nota centrului[^\n]*?:\*\*|- \*\*notă centru[^\n]*?:\*\*)')


def cuvinte(t):
    return len((t or '').split())


def sectiuni(text, nr):
    """Secțiunile `## <nr>.` dintr-un fișier de reguli, întregi."""
    out = []
    for m in re.finditer(r'^## (\d+)\.[^\n]*\n((?:(?!^## ).*\n?)*)', text or '', re.M):
        if int(m.group(1)) in nr:
            out.append(m.group(0).rstrip())
    return out


def in_vigoare(text):
    m = re.search(r'^## În vigoare acum\n((?:(?!^## ).*\n?)*)', text or '', re.M)
    return m.group(1) if m else ''


def randuri_decizii(text, nume, ses):
    out = []
    for l in in_vigoare(text).split('\n'):
        m = re.match(r'(\d+)\. ', l)
        if not m:
            continue
        if int(m.group(1)) in GENERALE or ses in l or any(re.search(r'\b' + re.escape(n) + r'\b', l) for n in nume if len(n) > 2):
            out.append(l)
    return out


def ordine_impartite(text):
    """Capul sarcinii / cozii (până la prima notă) și notele, fiecare cu primul ei rând."""
    linii = (text or '').split('\n')
    cap, note, cur = [], [], None
    for l in linii:
        if TITLU_NOTA.match(l):
            cur = [l]; note.append(cur)
        elif cur is not None:
            cur.append(l)
        else:
            cap.append(l)
    return '\n'.join(cap).strip(), note


def citite_azi(hub, ses):
    """Ce citește azi sesiunea la pornire, după REGULI §4 p. 5 (și echipa-25/REGULI.md §1 p. 5)."""
    cfg = A.SESIUNI[ses]
    f = {}
    for cale in (f'posta/{ses}.md', 'posta/grup.md', 'REGULI.md', 'RESURSE.md', f'stare/{ses}.md', f'in-lucru/{ses}.md'):
        f[cale] = hub.citeste(cale) or ''
    f['DECIZII.md (În vigoare acum)'] = in_vigoare(hub.citeste('DECIZII.md'))
    f['COMENZI.md (comenzile ei)'] = '\n'.join(A.comenzile(hub.citeste('COMENZI.md'), cfg['nume']).values())
    for cale in cfg['ordine']:
        f[cale] = hub.citeste(cale) or ''
    if cfg['fel'] == 'e25':
        f['echipa-25/REGULI.md'] = hub.citeste('echipa-25/REGULI.md') or ''
    else:
        d = {'cyber-universe': None, 'cyber-gpu': None, 'kronos': None}.get(ses, ses)
        if d and hub.citeste(f'{d}/CLAUDE.md') and f'{d}/CLAUDE.md' not in f:
            f[f'{d}/CLAUDE.md'] = hub.citeste(f'{d}/CLAUDE.md')
    celelalte = [x for x in sorted(os.listdir(os.path.join(hub.r, 'stare'))) if x.endswith('.md') and x[:-3] not in (ses, '_SABLON')]
    f['stare/* (celelalte %d)' % len(celelalte)] = '\n'.join(hub.citeste(f'stare/{x}') or '' for x in celelalte)
    return f


def fisa(hub, ses, scurt=False):
    cfg = A.SESIUNI[ses]
    v, motive, _ = A.judeca(hub, ses)
    iu = hub.ultimul_al_ei(ses)
    ib = hub.inceputul_rularii(ses, iu) if iu is not None else None
    baza = hub.log[ib][0] if ib is not None else None
    de_la = datetime.fromtimestamp(hub.log[ib][1], A.RO).strftime('%d %b %H:%M') if ib is not None else 'niciodată'
    out = [f'# Fișa de pornire: `{ses}` · {hub.acum:%Y-%m-%d %H:%M} (ora României)',
           f'**am-treaba:** {v}' + (' — ' + '; '.join(motive) if motive else ''),
           f'„Nou” = de la începutul ultimei tale rulări ({de_la}). Hub-ul: `{(hub.rev or "copia de lucru")[:8]}`.', '']

    def noi(cale, filtru=None):
        if not hub.schimbat_de_altii(ses, cale, ib):
            return []
        return A.randuri_noi(hub.citeste(cale, baza) if baza else '', hub.citeste(cale), filtru)

    out.append('## 1. Ce e nou pentru tine')
    nimic = True
    for cale in cfg['ordine']:
        n = noi(cale)
        if n:
            nimic = False
            out += [f'### Din `{cale}` (rândurile noi, întregi)', *n, '']
    if hub.schimbat_de_altii(ses, 'COMENZI.md', ib):
        vechi = A.comenzile(hub.citeste('COMENZI.md', baza) if baza else '', cfg['nume'])
        for c, txt in A.comenzile(hub.citeste('COMENZI.md'), cfg['nume']).items():
            n = A.randuri_noi(vechi.get(c, ''), txt, lambda l: not A.nu_e_nota(l))
            if n:
                nimic = False
                out += [f'### {txt.split(chr(10))[0][4:]} (`COMENZI.md`, rândurile noi)', *n, '']
    p = [l for l in (hub.citeste(f'posta/{ses}.md') or '').split('\n') if re.search(r'\*\*(nou|livrat|nelivrat)\b', l)]
    g = noi('posta/grup.md', lambda l: l.startswith('- M-'))
    if p or g:
        nimic = False
        out += ['### Poșta (mesajele necitite, întregi)', *p, *g, '']
    tinta = re.compile(r'PREDARE\s*→\s*([^:\n]{0,120})')
    pred = []
    for f in sorted(os.listdir(os.path.join(hub.r, 'stare'))):
        if f.endswith('.md') and f[:-3] not in (ses, '_SABLON'):
            for l in noi(f'stare/{f}'):
                m = tinta.search(l)
                if m and (ses in m.group(1) or any(n in re.split(r'[\s,/;()`]+', m.group(1)) for n in cfg['nume'])):
                    pred.append(f'- din `stare/{f}`: ' + l.strip().lstrip('- '))
    if pred:
        nimic = False
        out += ['### Predări către tine', *pred, '']
    dn = noi('DECIZII.md', lambda l: l.startswith('- 20'))
    if dn:
        out += ['### Decizii noi ale lui Adrian / ale centrului (DECIZII.md, întregi — le citești pe toate)', *dn, '']
    if nimic:
        out += ['(nimic nou în ordinele, comenzile, poșta sau predările tale)', '']

    out.append('## 2. Unde ești')
    out += [f'- semnul: `{(hub.citeste(f"in-lucru/{ses}.md") or "(niciunul)").strip()}`']
    st = (hub.citeste(f'stare/{ses}.md') or '').strip().split('\n')
    out += ['- starea ta (`stare/%s.md`, primele 12 rânduri):' % ses, '', *['    ' + l for l in st[:12]], '']
    for cale in cfg['ordine']:
        cap, note = ordine_impartite(hub.citeste(cale))
        if cale.endswith('SARCINA.md') or cale.endswith('COADA.md'):
            out += [f'- `{cale}`: capul ({cuvinte(cap)} de cuvinte) mai jos; notele vechi doar cu titlul (le deschizi în fișier dacă nota nouă le pomenește):',
                    '', *['    ' + l for l in cap.split('\n')], '']
            out += ['    ' + n[0][:160] for n in note[-12:]]
            if len(note) > 12:
                out.append(f'    … și încă {len(note) - 12} note mai vechi')
            out.append('')
    out.append('## 3. Regulile în vigoare care te privesc (cuvânt cu cuvânt)')
    if scurt and baza:
        sch = [c for c in ('REGULI.md', 'echipa-25/REGULI.md') if (hub.citeste(c, baza) or '') != (hub.citeste(c) or '')]
        if in_vigoare(hub.citeste('DECIZII.md', baza)) != in_vigoare(hub.citeste('DECIZII.md')):
            sch.append('DECIZII.md „În vigoare acum”')
        if not sch:
            out += [f'_Neschimbate de la începutul ultimei tale rulări ({de_la}): `REGULI.md`, `echipa-25/REGULI.md`, '
                    '„În vigoare acum” din `DECIZII.md`. (Varianta scurtă a fișei: o propunere, nu regulă — REGULI §4 p. 5 '
                    'cere încă citirea lor.)_']
            return '\n'.join(out) + '\n'
        out.append('_Schimbate de la ultima ta rulare: ' + ', '.join(sch) + ' — mai jos, întregi._')
    if cfg['fel'] == 'e25':
        out += ['### `echipa-25/REGULI.md` (întreg)', (hub.citeste('echipa-25/REGULI.md') or '').strip(), '']
        out += ['### `REGULI.md` §2 (ordinea textelor), §7 („da” separat), §8 (ce nu ai voie)']
        out += sectiuni(hub.citeste('REGULI.md'), {2, 7, 8})
    else:
        out += ['### `REGULI.md` §2, §4, §5, §6, §7, §8']
        out += sectiuni(hub.citeste('REGULI.md'), {2, 4, 5, 6, 7, 8})
    out += ['', '### `DECIZII.md`, „În vigoare acum”: rândurile care te pomenesc + 17, 20, 22, 27 (pentru toți)',
            *randuri_decizii(hub.citeste('DECIZII.md'), cfg['nume'], ses), '',
            '_Fișa nu schimbă nicio regulă: la orice îndoială, fișierul întreg câștigă (`REGULI.md` §2). Ce nu e aici: '
            '`RESURSE.md` (placa — deschide-l dacă lucrul tău o atinge), stările celorlalți (doar predările către tine sunt mai sus)._']
    return '\n'.join(out) + '\n'


def main(a):
    hub_dir, la, ses, masura, scurt = None, None, None, False, False
    i = 0
    while i < len(a):
        if a[i] == '--hub':
            hub_dir = a[i + 1]; i += 1
        elif a[i] == '--la':
            la = datetime.strptime(a[i + 1], A.FMT).replace(tzinfo=A.RO); i += 1
        elif a[i] == '--scurt':
            scurt = True
        elif a[i] == '--masura':
            masura = True
        elif a[i] in ('-h', '--help'):
            print(__doc__); return 0
        else:
            ses = a[i]
        i += 1
    import subprocess
    hub_dir = hub_dir or subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip() or '.'
    hub = A.Hub(hub_dir, la)
    if masura:
        print(f'Cuvintele citite la pornire (hub {hub.log[hub.i0][0][:8]}, {hub.acum:%d %b %H:%M}):')
        print(f"{'sesiunea':18} {'azi':>7} {'fișa':>6} {'de ori':>6} {'scurtă':>6} {'de ori':>6}  cel mai mare fișier citit azi")
        s_azi = s_f = s_s = 0
        for s in sorted(A.SESIUNI):
            f = citite_azi(hub, s)
            azi = sum(cuvinte(t) for t in f.values())
            mare = max(f, key=lambda k: cuvinte(f[k]))
            fi = cuvinte(fisa(hub, s))
            fs = cuvinte(fisa(hub, s, scurt=True))
            s_azi += azi; s_f += fi; s_s += fs
            print(f'{s:18} {azi:7} {fi:6} {azi / max(fi, 1):6.1f} {fs:6} {azi / max(fs, 1):6.1f}  {mare} ({cuvinte(f[mare])})')
        print(f"{'TOTAL':18} {s_azi:7} {s_f:6} {s_azi / max(s_f, 1):6.1f} {s_s:6} {s_azi / max(s_s, 1):6.1f}")
        return 0
    if ses not in A.SESIUNI:
        print(f'sesiune necunoscută: {ses!r}', file=sys.stderr)
        return 2
    sys.stdout.write(fisa(hub, ses, scurt))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
