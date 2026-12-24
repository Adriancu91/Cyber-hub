#!/usr/bin/env python3
"""Tura de la 18:01 (nota centrului din SARCINA.md, 24 dec 2026) — e25-revizie-hub. Scris de noi.

Părțile (fiecare cu copia întreagă ÎNTÂI, verificată la octet, apoi forma nouă; nimic șters):
  decizii  DECIZII.md: 11 rânduri din 19–23 dec care nu mai sunt în vigoare (făcute o dată, înlocuite sau anulate)
           pleacă întregi în arhiva/<azi>/DECIZII-<HHMM>.md; „În vigoare acum” și toate celelalte rânduri rămân la octet;
           sub „Istoria 8–18 dec” intră un rând cu orele rândurilor mutate (ca o trimitere „de la 20:43” să se găsească).
  probe    studiu/2026-12-23_programul-x10/PROBE-1.md: rândurile 1–66 (pre-înregistrarea + M-1, G-1, G-1a) la octet;
           „Ce a ieșit” primește un cuprins; rezultatele pe pârghii merg în PROBE-1-A / -M / -R / -E / -UNELTE.md
           (rândurile întregi, aceeași ordine); pe placă rămân aici. Un rând necunoscut (adăugat după 18:50) rămâne aici.
  posta    centru/unelte/posta: lista „GATA” crede `GATA` doar fără semn `ocupat` și fără commit al sesiunii după stare.
  control  centru/unelte/control: un `ocupat` vechi, dar cu commit al sesiunii în ultimele 75 de minute = „lucrează,
           semn nereînnoit” (nu „căzută?”); o oră din semn mai târzie decât acum = „oră din viitor”.
  reguli   echipa-25/REGULI.md: §1 p. 4 (scoți `GATA` în commitul semnului) și §5 (orele din `date`, chiar atunci).

Fiecare rând vechi se caută după amprenta lui de la 18:50 (`tura_1801.amprente.json`): dacă l-ai schimbat între timp,
partea e SĂRITĂ și scrie de ce (nimic ghicit). Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/tura_1801.py                      # doar arată
  python3 echipa-25/e25-revizie-hub/gata/tura_1801.py --aplica             # scrie (fără commit)
  python3 echipa-25/e25-revizie-hub/gata/tura_1801.py --aplica --doar decizii,probe
"""
import hashlib
import json
import os
import shutil
import sys
import unicodedata
from datetime import datetime, timedelta, timezone

AICI = os.path.dirname(os.path.abspath(__file__))
H = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:16]
ACUM = datetime.now(timezone(timedelta(hours=2)))
ZI, ORA = f'{ACUM:%Y-%m-%d}', f'{ACUM:%H%M}'
APLICA = '--aplica' in sys.argv
TOATE = ['decizii', 'probe', 'posta', 'control', 'reguli']
DOAR = sys.argv[sys.argv.index('--doar') + 1].split(',') if '--doar' in sys.argv else TOATE
AMP = json.load(open(os.path.join(AICI, 'tura_1801.amprente.json'), encoding='utf-8'))
RAPORT = []


def spune(s):
    RAPORT.append(s)
    print(s)


def citeste(p):
    return open(p, encoding='utf-8').read()


def scrie(p, text):
    if APLICA:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)


def copie(p, nume):
    """Copia întreagă în arhiva/<azi>/<nume>-<HHMM>.md, verificată la octet."""
    arh = f'arhiva/{ZI}/{nume}-{ORA}.md'
    if APLICA:
        os.makedirs(os.path.dirname(arh), exist_ok=True)
        if os.path.exists(arh):
            sys.exit(f'{arh} există deja: mă opresc (rulează din nou peste un minut).')
        shutil.copy2(p, arh)
        if open(arh, 'rb').read() != open(p, 'rb').read():
            sys.exit(f'{arh}: copia nu e identică: mă opresc înainte să schimb ceva.')
    return arh


def fara_diacritice(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


# ---------------------------------------------------------------- 1. DECIZII.md
def decizii():
    p = 'DECIZII.md'
    text = citeste(p)
    L = text.split('\n')
    try:
        noi = next(i for i, l in enumerate(L) if l.startswith('## Decizii noi'))
        ist = next(i for i in range(noi, len(L)) if L[i].startswith('Istoria 8–18 dec'))
    except StopIteration:
        return spune('decizii: SĂRIT — nu găsesc „## Decizii noi” sau rândul „Istoria 8–18 dec”.')
    if any(l.startswith('Rânduri mutate la ') for l in L):
        return spune('decizii: nimic de făcut (rândul „Rânduri mutate la …” e deja în fișier).')
    pleaca, ore = [], []
    for cheie, a in AMP['decizii'].items():
        poz = [i for i, l in enumerate(L) if l.startswith(cheie)]
        if len(poz) != 1 or poz[0] < noi:
            return spune(f'decizii: SĂRIT — rândul „{cheie}” apare de {len(poz)} ori (sau sus): nu ghicesc.')
        if H(L[poz[0]]) != a['h']:
            return spune(f'decizii: SĂRIT — rândul „{cheie}” s-a schimbat după 18:50: îl refac.')
        pleaca.append(poz[0])
        ore.append(cheie[2:18].replace('2026-12-', '').replace(' ', ' dec ', 1).lstrip('0'))
    for i in pleaca:  # paza OS-ului: cuvintele pe care le caută `ciclu.rs` nu pleacă niciodată
        f = fara_diacritice(L[i])
        if 'ciclu-test activat' in f or 'viteza maxima' in f:
            return spune(f'decizii: SĂRIT — rândul {i + 1} are cuvintele căutate de OS: rămâne.')
    arh = copie(p, 'DECIZII')
    rand = (f'Rânduri mutate la {ZI} {ORA[:2]}:{ORA[2:]}, întregi, în `{arh}` (nu mai erau în vigoare: făcute o dată, '
            f'înlocuite sau anulate; de ce, rând cu rând: `echipa-25/e25-revizie-hub/gata/TURA-1801.md` §1): '
            + '; '.join(ore) + '.')
    nou = [l for i, l in enumerate(L) if i not in set(pleaca)]
    nou.insert(nou.index(L[ist]) + 1, rand)
    # verificări: tot ce rămâne e identic și în aceeași ordine; ce pleacă e întreg în copie
    ramase = [l for l in nou if l != rand]
    assert ramase == [l for i, l in enumerate(L) if i not in set(pleaca)]
    assert all(L[i] in text for i in pleaca)
    vechi_noi, nou_noi = len(L) - noi - 1, len(nou) - nou.index(L[noi]) - 1
    scrie(p, '\n'.join(nou))
    spune(f'decizii: {len(pleaca)} rânduri mutate · „noi” {vechi_noi} → {nou_noi} rânduri · fișierul '
          f'{len(text.encode())} → {len(chr(10).join(nou).encode())} octeți · copia: {arh}')


# ---------------------------------------------------------------- 2. PROBE-1.md
GRUPE = {
    'A': ('pârghia A — RAM-ul și procesorul ajută placa',
          'vecinii din RAM, „memoria numărată”, rezerva de fapte, cititul unui pasaj dat'),
    'M': ('pârghia M (și G-1) — un Kronos mai mare: felurile de mărire', 'mărit din mers, SIM-2, SIM-2b, SIM-5'),
    'R': ('pârghia R — rețete', 'textul repetat, nopțile, ferestrele noi, răcirea, paritatea rețetei'),
    'E': ('pârghia E — calcule evitate', 'harta greutății, ieșirea ieftină, straturile sărite'),
    'UNELTE': ('unelte și date (numere, nu câștig)', 'pachete, Parquet, notarea fără Python, datele noi, citirea'),
}
CAI_SCURTE = {'M': ' Calea scurtă `sim2/` e `echipa-25/e25-sim-a/sim2/` (ca în rândul de deasupra ei din original).',
              'E': ' Calea scurtă `sim4/` e `echipa-25/e25-sim-b/sim4/` (ca în rândul de deasupra ei din original).',
              'A': ' Calea scurtă `sim3b/` e `echipa-25/e25-sim-b/sim3b/`.'}


def probe():
    d = 'studiu/2026-12-23_programul-x10'
    p = f'{d}/PROBE-1.md'
    text = citeste(p)
    L = text.split('\n')
    a = AMP['probe']
    if any(os.path.exists(f'{d}/PROBE-1-{g}.md') for g in GRUPE):
        return spune('probe: nimic de făcut (fișierele PROBE-1-<pârghie>.md există deja).')
    if hashlib.sha1('\n'.join(L[:66]).encode()).hexdigest()[:16] != a['pre_inregistrare_1_66'] or H(L[66]) != a['titlu67']:
        return spune('probe: SĂRIT — rândurile 1–67 s-au schimbat după 18:50 (pre-înregistrarea sau titlul simulărilor).')
    grup, necunoscute = {g: [] for g in list(GRUPE) + ['aici']}, []
    for l in L[67:]:
        r = a['randuri'].get(H(l))
        if r:
            grup[r['grup']].append(l)
        elif l.strip():
            necunoscute.append(l)
    lipsa = len(a['randuri']) - sum(len(v) for v in grup.values())
    if lipsa:
        return spune(f'probe: SĂRIT — {lipsa} rânduri cunoscute nu mai sunt la fel: nu ghicesc.')
    arh = copie(p, 'PROBE-1')
    cuprins = ['', f'**Cuprins** (împărțit la {ZI} {ORA[:2]}:{ORA[2:]}, pe pârghiile din `PROGRAM.md` §3; rândurile mutate sunt '
                   f'întregi, în aceeași ordine; copia de dinainte: `{arh}`). **Un rezultat nou se scrie jos în fișierul '
                   'pârghiei lui; ce rulează pe placă — aici.**',
               '| Unde | Ce | Rânduri |', '|---|---|---|',
               f'| aici, mai jos | probele pre-înregistrate (M-1, G-1, A-1) și tot ce a rulat pe placă (brațul A, A2), cu citirile de cod despre placă | {sum(1 for l in L[53:66] if l.strip()) + len(grup["aici"]) + len(necunoscute)} |']
    cuprins += [f'| `PROBE-1-{g}.md` | {t} — {c} | {len(grup[g])} |' for g, (t, c) in GRUPE.items()]
    titlu_placa = ('**Pe placă și citiri de cod despre placă (24 dec)** — rândurile au stat până la împărțire sub titlul '
                   'simulărilor de mai jos (acum în fișierele pârghiilor):')
    nou = L[:53] + cuprins + L[53:66] + [titlu_placa] + grup['aici'] + necunoscute
    if L[-1] == '':
        nou.append('')
    fisiere = {p: '\n'.join(nou)}
    for g, (t, c) in GRUPE.items():
        cap = [f'# Programul ×10 — ce a ieșit · {t}', '',
               f'Partea din „Ce a ieșit” a `PROBE-1.md` pentru {t.split(" — ")[0]} ({c}). Pre-înregistrarea și pragurile: '
               f'în `PROBE-1.md`, neschimbate. Mutat la {ZI} {ORA[:2]}:{ORA[2:]}, rândurile întregi, în ordinea de acolo; '
               f'copia de dinainte: `{arh}`. Un rezultat nou al pârghiei se scrie jos.' + CAI_SCURTE.get(g, ''), '',
               L[66]]
        fisiere[f'{d}/PROBE-1-{g}.md'] = '\n'.join(cap + grup[g]) + '\n'
    # verificare: fiecare rând nevid al fișierului de dinainte e în exact un fișier nou (titlul 67 în fiecare pârghie)
    tot = [l for t in fisiere.values() for l in t.split('\n') if l.strip()]
    for l in L:
        if l.strip() and l != L[66] and tot.count(l) < 1:
            sys.exit(f'probe: rândul „{l[:60]}” s-ar pierde: mă opresc.')
    for f, t in fisiere.items():
        scrie(f, t)
        spune(f'probe: {f} · {len(t.encode())} octeți · {t.count(chr(10))} rânduri')
    spune(f'probe: PROBE-1.md {len(text.encode())} → {len(fisiere[p].encode())} octeți; necunoscute rămase aici: '
          f'{len(necunoscute)} · copia: {arh}')


# ---------------------------------------------------------------- 3. centru/unelte/posta
POSTA_VECHI = ('grep -l "^OPRIT\\|OPRIT:" stare/e25-*.md 2>/dev/null | head -8; grep -l "^GATA" stare/e25-*.md 2>/dev/null | head -8\n')
POSTA_NOU = r'''grep -l "^OPRIT\|OPRIT:" stare/e25-*.md 2>/dev/null | head -8
# `GATA` se crede doar dacă semnul nu e `ocupat` și nu există commit al sesiunii (în dosarul ei) după starea ei (tura 18:01)
for f in $(grep -l "^GATA" stare/e25-*.md 2>/dev/null); do
  id=$(basename "$f" .md); s=$(git log -1 --format=%ct -- "$f"); semn=$(head -1 "in-lucru/$id.md" 2>/dev/null)
  c=$(git log -1 --format=%ct -- "echipa-25/$id" ":!echipa-25/$id/SARCINA.md"); n=$(git log -1 --format=%ct -- "echipa-25/$id/SARCINA.md")
  if [[ "$semn" == ocupat* ]]; then echo "$f — NU e GATA: lucrează (${semn:0:70})"
  elif [ -n "$c" ] && [ -n "$s" ] && [ "$c" -gt "$s" ]; then echo "$f — NU e GATA: commit în dosarul ei după stare ($(( ($(date +%s) - c) / 60 )) min)"
  elif [ -n "$n" ] && [ -n "$s" ] && [ "$n" -gt "$s" ]; then echo "$f — GATA, dar SARCINA.md are o notă mai nouă: de lucru la pornire"
  else echo "$f"; fi
done | head -12
'''


def posta():
    p = 'centru/unelte/posta'
    t = citeste(p)
    if POSTA_NOU in t:
        return spune('posta: nimic de făcut (schimbarea e deja pusă).')
    if t.count(POSTA_VECHI) != 1:
        return spune('posta: SĂRIT — rândul „OPRIT / GATA” s-a schimbat după 18:50: îl refac.')
    scrie(p, t.replace(POSTA_VECHI, POSTA_NOU))
    spune('posta: lista GATA verifică semnul, commitul din dosar și nota nouă (1 rând → 9)')


# ---------------------------------------------------------------- 4. centru/unelte/control
CONTROL_VECHI = ("        if h > 3: bad.append(f'{n}: „ocupat” de {h:.1f} h — sesiune căzută? notă la comanda ei')\n"
                 "        else: info.append(f'{n}: lucrează de {h:.1f} h · {t[:90]}')\n")
CONTROL_NOU = (
    "        rc2, o2 = sh(f'git log -1 --format=%ct -- echipa-25/{n} stare/{n}.md jurnal/{n}.md \":!echipa-25/{n}/SARCINA.md\"')  # tura 18:01\n"
    "        vc = (time.time() - int(o2)) / 60 if o2.isdigit() else None\n"
    "        if h < -0.05: info.append(f'{n}: ora din semn e în VIITOR cu {-h*60:.0f} min (scrisă din socoteală, nu din `date`) · {t[:70]}')\n"
    "        elif h > 3 and n.startswith('e25-') and vc is not None and vc < 75: info.append(f'{n}: lucrează (commit acum {vc:.0f} min), dar semnul e nereînnoit de {h:.1f} h — echipa-25/REGULI.md §1 p. 2')\n"
    "        elif h > 3: bad.append(f'{n}: „ocupat” de {h:.1f} h — sesiune căzută? notă la comanda ei')\n"
    "        else: info.append(f'{n}: lucrează de {h:.1f} h · {t[:90]}')\n")


def control():
    p = 'centru/unelte/control'
    t = citeste(p)
    if CONTROL_NOU in t:
        return spune('control: nimic de făcut (schimbarea e deja pusă).')
    if t.count(CONTROL_VECHI) != 1:
        return spune('control: SĂRIT — rândurile „ocupat de … h” s-au schimbat după 18:50: le refac.')
    scrie(p, t.replace(CONTROL_VECHI, CONTROL_NOU))
    spune('control: `ocupat` vechi cu commit recent = „lucrează, semn nereînnoit”; ora din viitor arătată (2 rânduri → 6)')


# ---------------------------------------------------------------- 5. echipa-25/REGULI.md
REGULI = [
    ('4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push.',
     '4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push. '
     '**Dacă pornești pe o notă nouă și `stare/<ID>.md` are sus `GATA`, scoți `GATA` în același commit cu semnul** '
     '(altfel uneltele centrului te arată „gata” cât lucrezi).'),
    ('- 1–2 rânduri în `jurnal/<ID>.md`. `in-lucru/<ID>.md` → `liber · terminat AAAA-LL-ZZ HH:MM · următorul pas: …`.',
     '- 1–2 rânduri în `jurnal/<ID>.md`. `in-lucru/<ID>.md` → `liber · terminat AAAA-LL-ZZ HH:MM · următorul pas: …`.\n'
     '- **Orice oră scrisă în hub** (`Actualizat`, `început`, `reînnoit`, `terminat`, rândurile din jurnal și din poștă) '
     'e luată din `TZ=Europe/Bucharest date` chiar înaintea commitului, nu socotită dinainte: o oră din viitor ascunde '
     'o sesiune căzută și strică ordinea rândurilor.'),
]


def reguli():
    p = 'echipa-25/REGULI.md'
    t = citeste(p)
    if all(nou in t for _, nou in REGULI):
        return spune('reguli: nimic de făcut (rândurile sunt deja puse).')
    for vechi, nou in REGULI:
        if nou in t:
            continue
        if t.count(vechi) != 1:
            return spune(f'reguli: SĂRIT — „{vechi[:50]}…” s-a schimbat după 18:50: îl refac.')
        t = t.replace(vechi, nou)
    scrie(p, t)
    spune(f'reguli: §1 p. 4 + §5 (+1 rând) · {t.count(chr(10))} rânduri')


for parte in TOATE:
    if parte in DOAR:
        globals()[parte]()
print('APLICAT (fără commit).' if APLICA else 'Doar arătat — nimic scris. Cu --aplica scrie.')
