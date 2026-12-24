#!/usr/bin/env python3
"""am-treaba <sesiune> — are sesiunea de lucru la pornire? (C-213, U1; e25-revizie-hub, 24 dec 2026). Scris de noi.

Program fără model: citește doar hub-ul (fișierele și istoria git) și tipărește
    TREABA: <motivele>          (ieșirea 0)
    NIMIC[: <de ce>]            (ieșirea 1)
Nu pornește sesiuni, nu schimbă orare, nu scrie nimic, nu atinge chei.

Motivele (fiecare față de ULTIMUL COMMIT AL SESIUNII, recunoscut după începutul mesajului `<id>:` sau după autor):
  nota      — rânduri noi scrise de altcineva în fișierele de ordine ale sesiunii (`echipa-25/<id>/SARCINA.md`,
              `<dosar>/COADA.md`, `CLAUDE.md`, `PLAN.md`) sau în comenzile ei din `COMENZI.md` (antetul `### C-… · <id> …`;
              rândurile `- stare:` / `- rezultat:` nu se socotesc: le scriu proiectele);
  posta     — un mesaj din `posta/<id>.md` încă `nou` / `livrat` / `nelivrat`, sau rânduri noi în `posta/grup.md`;
  predare   — un rând nou `PREDARE → <id>` (sau numele ei: „OS”, „Kronos” …) în starea altei sesiuni;
  semn      — semnul `in-lucru` e `ocupat` și părăsit (peste 3 h): lucru început și neterminat;
  stare     — (Echipa 25) `stare/<id>.md` nu începe cu `GATA` / `OPRIT`: mai sunt pași;
  pas       — (proiecte) semnul e `liber`, iar „următorul pas” are o bucată (între „;”) care nu e o așteptare
              („aștept …”, „așteaptă …”, „niciunul”, „după …”);
  trecere   — semnul `liber` cere „o trecere la N ore” și au trecut N ore de la `terminat`;
NIMIC și când semnul e `ocupat` și proaspăt (altă pornire lucrează) — sesiunea ar ieși oricum (REGULI §4 p. 2).
Starea `GATA` se crede doar dacă după ea nu e niciun commit al sesiunii și semnul nu e `ocupat` (nota centrului 18:01).

Folosire (din rădăcina hub-ului sau cu --hub):
  am-treaba e25-sim-c                  # acum
  am-treaba --toate                    # toate sesiunile, un rând fiecare
  am-treaba e25-sim-c --la "2026-12-24 15:39"   # cum arăta hub-ul atunci (pentru probe pe istorie)
  am-treaba e25-sim-c --detalii        # și rândurile noi (primele 3 de fiecare motiv)
"""
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

RO = timezone(timedelta(hours=2))  # 23–28 dec: ora de iarnă a României (UTC+2); fără zoneinfo, ca să meargă oriunde
FMT = '%Y-%m-%d %H:%M'

# Sesiunile: dosarul cu ordinele, felul, prefixele commit-urilor proprii, autorii proprii, numele din „PREDARE → …”.
E25 = ['e25-pachete', 'e25-note', 'e25-cercetas', 'e25-revizie-os', 'e25-revizie-motor', 'e25-revizie-hub',
       'e25-sim-a', 'e25-sim-b', 'e25-integrator', 'e25-memoria', 'e25-sim-c', 'e25-sim-d']
SESIUNI = {
    'cyber-universe': dict(fel='proiect', ordine=['PLAN-OS.md'], nume=['cyber-universe', 'OS', 'sesiunea OS']),
    'cyber-gpu': dict(fel='proiect', ordine=[], nume=['cyber-gpu', 'Cyber-GPU']),
    'kronos': dict(fel='supraveghetor', ordine=[], nume=['kronos', 'Kronos'], autori=['Claude (supraveghetor)']),
    'laborator-tuf': dict(fel='proiect', ordine=['laborator-tuf/COADA-UNELTE.md'], nume=['laborator-tuf', 'Laborator', 'laboratorul'],
                          prefixe=['laborator-tuf', 'lab', 'laborator'], autori=['Laborator TUF']),
    'navigator': dict(fel='proiect', ordine=['navigator/COADA.md', 'navigator/CLAUDE.md'], nume=['navigator', 'Navigator']),
    'examene': dict(fel='proiect', ordine=['examene/COADA.md', 'examene/CLAUDE.md'], nume=['examene', 'Examene']),
    'suita-os': dict(fel='proiect', ordine=['suita-os/COADA.md', 'suita-os/CLAUDE.md'], nume=['suita-os', 'Suita']),
    'telecomanda': dict(fel='proiect', ordine=['telecomanda/COADA.md', 'telecomanda/CLAUDE.md', 'telecomanda/PLAN.md'],
                        nume=['telecomanda', 'Telecomanda']),
    'biblioteca': dict(fel='proiect', ordine=['biblioteca/COADA.md', 'biblioteca/CLAUDE.md', 'biblioteca/PLAN.md'],
                       nume=['biblioteca', 'Biblioteca']),
}
for _s in E25:
    SESIUNI[_s] = dict(fel='e25', ordine=[f'echipa-25/{_s}/SARCINA.md'], nume=[_s])
NU_E_NOTA = re.compile(r'^\s*-\s*(stare|rezultat)\s*:')
ASTEPTARE = re.compile(r'^\s*(aștept|astept|niciunul|nimic|după |dupa |—|-\s*$|$)|aștept|așteaptă|astept', re.I)
# rânduri din comenzi care nu sunt note: starea unui proiect (`- **kronos:** …`) și trimiterile la arhivă după mutări
def nu_e_nota(l):
    if NU_E_NOTA.match(l) or l.startswith('### '):
        return True
    m = re.match(r'\s*-\s*\*\*([\w -]+?)(\s*\(.*?\))?:\*\*', l)
    if m and not re.search(r'not[ăa]|centr', m.group(1), re.I):
        return True
    return 'arhiva/20' in l and not re.search(r'not[ăa] centru|nota centrului', l, re.I)
DATA = re.compile(r'(\d{4}-\d\d-\d\d)[ ,·T]+(\d\d:\d\d)')


class Hub:
    """Hub-ul văzut la un moment dat: fișierele dintr-un commit și istoria de până la el."""

    def __init__(self, radacina, la=None):
        self.r = radacina
        self._show, self._atinge = {}, {}
        self.log = []  # (hash, ct, autor, subiect), cel mai nou întâi
        out = self.git('log', '--format=%H%x09%ct%x09%an%x09%s', 'HEAD')
        for l in out.split('\n'):
            p = l.split('\t', 3)
            if len(p) == 4:
                self.log.append((p[0], int(p[1]), p[2], p[3]))
        self.poz = {h: i for i, (h, *_r) in enumerate(self.log)}
        if la is None:
            self.i0, self.acum, self.rev = 0, datetime.now(RO), None  # None = copia de lucru
        else:
            t = la.timestamp()
            self.i0 = next((i for i, c in enumerate(self.log) if c[1] <= t), len(self.log) - 1)
            self.acum, self.rev = la, self.log[self.i0][0]

    def muta(self, la):
        """Același hub, văzut la altă oră (proba pe istorie refolosește citirile deja făcute)."""
        t = la.timestamp()
        self.i0 = next((i for i, c in enumerate(self.log) if c[1] <= t), len(self.log) - 1)
        self.acum, self.rev = la, self.log[self.i0][0]

    def git(self, *a):
        return subprocess.run(('git', '-C', self.r) + a, capture_output=True, text=True).stdout

    def citeste(self, cale, rev='ACUM'):
        rev = self.rev if rev == 'ACUM' else rev
        k = (rev, cale)
        if k not in self._show:
            if rev is None:
                try:
                    self._show[k] = open(os.path.join(self.r, cale), encoding='utf-8').read()
                except OSError:
                    self._show[k] = None
            else:
                r = subprocess.run(('git', '-C', self.r, 'show', f'{rev}:{cale}'), capture_output=True)
                self._show[k] = r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None
        return self._show[k]

    def atinge(self, cale):
        """Commit-urile (hash) care au schimbat fișierul."""
        if cale not in self._atinge:
            self._atinge[cale] = set(self.git('log', '--format=%H', 'HEAD', '--', cale).split())
        return self._atinge[cale]

    def al_ei(self, ses, c):
        cfg = SESIUNI[ses]
        pre = [ses] + cfg.get('prefixe', [])
        subj = c[3]
        if 'trimis automat' in subj:  # rapoartele puse de OS-ul de pe placă sub numele proiectului: nu sunt pornirea sesiunii
            return False
        return any(subj.startswith(p + ':') or subj.startswith(p + ' #') for p in pre) or c[2] in cfg.get('autori', [])

    def inceputul_rularii(self, ses, ib):
        """Commitul care a pus ultimul `ocupat` (trecerea liber → ocupat) — de acolo se socotesc notele „noi”.
        O notă venită cât sesiunea lucra poate să nu fi fost citită (23 dec 21:39 la e25-sim-b, 24 dec 11:16 la e25-sim-c);
        cu baza la începutul rulării, pornirea următoare o vede. Fără semn: ultimul commit al sesiunii."""
        cale = f'in-lucru/{ses}.md'
        if not re.match(r'(ocupat|lucrez|liber)', (self.citeste(cale) or '').lstrip()):
            return ib  # semn în alt format (Laboratorul TUF): baza rămâne ultimul commit
        at = self.atinge(cale)
        idx = [i for i in range(self.i0, len(self.log)) if self.log[i][0] in at]
        for k, i in enumerate(idx):
            t = (self.citeste(cale, self.log[i][0]) or '').lstrip()
            if t.startswith('liber') and 'văzut' in t and self.al_ei(ses, self.log[i]):
                return i  # regula propusă: o pornire TREABA care n-a găsit nimic scrie `liber · văzut …` (vezi U1.md)
            if not re.match(r'(ocupat|lucrez)', t):
                continue
            vechi = (self.citeste(cale, self.log[idx[k + 1]][0]) or '').lstrip() if k + 1 < len(idx) else ''
            if not re.match(r'(ocupat|lucrez)', vechi):
                return i  # (o rulare lungă, cu `reînnoit`, poate ține peste 6 h: e25-sim-c, 24 dec 09:xx → 17:18)
        return ib

    def ultimul_al_ei(self, ses):
        for i in range(self.i0, len(self.log)):
            if self.al_ei(ses, self.log[i]):
                return i
        return None

    def schimbat_de_altii(self, ses, cale, i_baza):
        """Între ultimul commit al sesiunii și acum, a schimbat altcineva fișierul?"""
        at = self.atinge(cale)
        capat = len(self.log) if i_baza is None else i_baza
        return [self.log[i] for i in range(self.i0, capat) if self.log[i][0] in at and not self.al_ei(ses, self.log[i])]


def randuri_noi(vechi, nou, filtru=None):
    vechi = set((vechi or '').split('\n'))
    return [l for l in (nou or '').split('\n') if l.strip() and l not in vechi and (filtru is None or filtru(l))]


def comenzile(text, nume):
    """Secțiunile `### C-…` din COMENZI.md al căror antet o pomenește pe sesiune (sau „toate”)."""
    out = {}
    for m in re.finditer(r'^### (C-\d+)( · [^\n]*)\n((?:(?!^### |^## ).*\n?)*)', text or '', re.M):
        antet = m.group(2).split(' · ')[1] if m.group(2).count(' · ') >= 1 else ''
        ids = [x.strip() for x in re.split(r'[,()+]', antet)]
        if any(n in ids for n in nume) or 'toate' in ids or any(i.startswith('toate') for i in ids):
            out[m.group(1)] = m.group(0)
    return out


def clauze(t):
    """„a; b (c; d); altfel e” → [a, b (c; d), altfel e]: se taie doar la „;” din afara parantezelor."""
    out, ad, cur = [], 0, ''
    for ch in t:
        ad += (ch == '(') - (ch == ')')
        if ch == ';' and ad <= 0:
            out.append(cur.strip()); cur = ''
        else:
            cur += ch
    out.append(cur.strip())
    return [c for c in out if c]


def ora_semn(t):
    m = (re.findall(r'(?:început|reînnoit)\s+(\d{4}-\d\d-\d\d \d\d:\d\d)', t) or DATA.findall(t)[:1] and
         [' '.join(DATA.findall(t)[0])] or [None])[-1]
    return datetime.strptime(m, FMT).replace(tzinfo=RO) if m else None


def judeca(hub, ses):
    cfg = SESIUNI[ses]
    motive, iu = [], hub.ultimul_al_ei(ses)
    t_baza = hub.log[iu][1] if iu is not None else 0  # ultimul commit al ei (paza de 75 de minute)
    ib = hub.inceputul_rularii(ses, iu) if iu is not None else None
    if ses in getattr(hub, 'vazut', {}):  # doar în probă: „ce-ar fi fost cu regula văzut”
        j = next((i for i in range(hub.i0, len(hub.log)) if hub.log[i][1] <= hub.vazut[ses]), None)
        if j is not None and (ib is None or j < ib):
            ib = j
    baza = hub.log[ib][0] if ib is not None else None
    det = []

    def noi_in(cale, filtru=None):
        if not hub.schimbat_de_altii(ses, cale, ib):
            return []
        return randuri_noi(hub.citeste(cale, baza) if baza else '', hub.citeste(cale), filtru)

    # semnul in-lucru
    semn = (hub.citeste(f'in-lucru/{ses}.md') or '').split('\n')[0].strip()
    if re.match(r'(ocupat|lucrez)\b', semn):
        t = ora_semn(semn)
        varsta = (hub.acum - t).total_seconds() / 3600 if t else 99
        commit_recent = iu is not None and (hub.acum.timestamp() - t_baza) < 75 * 60
        if varsta < 3 or (cfg['fel'] == 'e25' and commit_recent):
            return 'NIMIC', [f'altă pornire lucrează (semn {"de acum %.1f h" % varsta if t else "fără oră"}'
                             + (', commit de acum %d min' % ((hub.acum.timestamp() - t_baza) // 60) if commit_recent else '') + ')'], []
        motive.append(f'semn: `ocupat` părăsit de {varsta:.1f} h — lucru început și neterminat')
    # trecerile periodice cerute în sarcină („o trecere la 2–3 ore”): scrise în semnul `liber` de sesiunea însăși
    mt = re.search(r'trecere\s+(?:la|din|o dată la)\s+(\d+)', semn)
    if semn.startswith('liber') and mt:
        t = ora_semn(semn)
        if t and (hub.acum - t).total_seconds() / 3600 >= int(mt.group(1)):
            motive.append(f'trecere: semnul cere o trecere la {mt.group(1)} h, ultima acum {(hub.acum - t).total_seconds() / 3600:.1f} h')
    # notele centrului
    for cale in cfg['ordine']:
        n = noi_in(cale)
        if n:
            motive.append(f'nota: {len(n)} rânduri noi în {cale}')
            det += n[:3]
    if hub.schimbat_de_altii(ses, 'COMENZI.md', ib):
        vechi = comenzile(hub.citeste('COMENZI.md', baza) if baza else '', cfg['nume'])
        for c, txt in comenzile(hub.citeste('COMENZI.md'), cfg['nume']).items():
            n = randuri_noi(vechi.get(c, ''), txt, lambda l: not nu_e_nota(l))
            if n:
                motive.append(f'nota: {len(n)} rânduri noi la {c} (COMENZI.md)')
                det += n[:3]
    # poșta
    p = hub.citeste(f'posta/{ses}.md') or ''
    necitite = [l for l in p.split('\n') if re.search(r'\*\*(nou|livrat|nelivrat)\b', l)]
    if necitite:
        motive.append(f'posta: {len(necitite)} mesaje necitite în posta/{ses}.md')
        det += necitite[:3]
    g = noi_in('posta/grup.md', lambda l: l.startswith('- M-'))
    if g:
        motive.append(f'posta: {len(g)} mesaje noi în posta/grup.md')
        det += g[:3]
    # predările către ea
    tinta = re.compile(r'PREDARE\s*→\s*([^:\n]{0,120})')
    for f in sorted(os.listdir(os.path.join(hub.r, 'stare'))) if hub.rev is None else \
            [l.split('/')[-1] for l in hub.git('ls-tree', '--name-only', hub.rev, 'stare/').split()]:
        if not f.endswith('.md') or f[:-3] in (ses, '_SABLON'):
            continue
        cale = f'stare/{f}'

        def e_pentru_ea(l):
            m = tinta.search(l)
            if not m:
                return False
            cuv = re.split(r'[\s,/;()`]+', m.group(1))
            return any(n in cuv for n in cfg['nume']) or ses in m.group(1)
        n = noi_in(cale, e_pentru_ea)
        if n:
            motive.append(f'predare: {len(n)} rânduri `PREDARE → {ses}` noi în {cale}')
            det += n[:3]
    # pașii rămași
    st = (hub.citeste(f'stare/{ses}.md') or '').lstrip().split('\n')[0].strip()
    if cfg['fel'] == 'e25':
        if not re.match(r'(GATA|OPRIT)', st):
            motive.append('stare: nu începe cu GATA / OPRIT — mai sunt pași')
        elif st.startswith('GATA') and iu is not None:
            ist = hub.atinge(f'stare/{ses}.md')
            i_st = next((i for i in range(hub.i0, len(hub.log)) if hub.log[i][0] in ist), None)
            dupa = [hub.log[i][0] for i in range(iu, i_st if i_st is not None else iu) if hub.al_ei(ses, hub.log[i])]
            # commit-urile de după GATA care ating doar semnul sau jurnalul sunt sfârșitul obișnuit al sesiunii
            lucru = [h for h in dupa if set(hub.git('show', '--name-only', '--format=', h).split())
                     - {f'in-lucru/{ses}.md', f'jurnal/{ses}.md'}]
            if lucru:
                motive.append(f'stare: `GATA`, dar sesiunea a mai lucrat după ea ({len(lucru)} commit-uri) — nu se crede')
    elif cfg['fel'] == 'proiect' and semn.startswith('liber'):
        m = re.search(r'următorul pas:\s*(.*)', semn)
        if m:
            libere = [c for c in clauze(m.group(1)) if not ASTEPTARE.search(c)]
            if libere:
                motive.append(f'pas: „{libere[0][:90]}”')
    elif cfg['fel'] == 'supraveghetor':
        motive.append('supraveghetor fără semn: trecerile lui se judecă după rezultate, nu după hub (nu-l opresc)')
    return ('TREABA' if motive else 'NIMIC'), motive, det


def main(a):
    hub_dir, la, toate, detalii, ses = None, None, False, False, None
    i = 0
    while i < len(a):
        if a[i] == '--hub':
            hub_dir = a[i + 1]; i += 1
        elif a[i] == '--la':
            la = datetime.strptime(a[i + 1], FMT).replace(tzinfo=RO); i += 1
        elif a[i] == '--toate':
            toate = True
        elif a[i] == '--detalii':
            detalii = True
        elif a[i] in ('-h', '--help'):
            print(__doc__); return 0
        else:
            ses = a[i]
        i += 1
    if hub_dir is None:
        hub_dir = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip() or '.'
    hub = Hub(hub_dir, la)
    lista = sorted(SESIUNI) if toate else [ses]
    if not toate and ses not in SESIUNI:
        print(f'sesiune necunoscută: {ses!r}; știu: ' + ', '.join(sorted(SESIUNI)), file=sys.stderr)
        return 2
    rc = 1
    for s in lista:
        v, motive, det = judeca(hub, s)
        rc = 0 if v == 'TREABA' else rc
        pre = f'{s:18} ' if toate else ''
        print(pre + v + (': ' + '; '.join(motive) if motive else ''))
        if detalii:
            for d in det:
                print('    · ' + d[:160])
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
