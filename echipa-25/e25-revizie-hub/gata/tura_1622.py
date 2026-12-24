#!/usr/bin/env python3
"""Tura de la 16:22 (nota centrului din SARCINA.md, 24 dec 2026) — e25-revizie-hub. Scris de noi.

Patru părți, fiecare cu copia întreagă ÎNTÂI (verificată la octet), apoi versiunea scurtă. Nimic șters:
  comenzi    COMENZI.md: rândurile `- în vigoare:` de la C-205 și C-210 primesc ce mai e valabil din notele care pleacă
             (o propoziție la capăt, cu data notei); apoi regula pragului (`prag_comenzi.py`: rămân ultimele 3 note)
             — copia: arhiva/<azi>/COMENZI-<HHMM>.md (fișierul de DINAINTE de orice schimbare).
  coada      placa/COADA.md: jurnalul din 22 și 23 dec pleacă întreg în arhiva/<azi>/COADA-<HHMM>.md (cu tot fișierul);
             „Acum” rescris după rândurile 15:49–16:31 ale jurnalului.
  predare    centru/PREDARE.md: rândurile strânse (vezi gata/TURA-1622.md §3) — copia: arhiva/<azi>/PREDARE-<HHMM>.md.
  biblioteca `biblioteca` în REGULI.md §1 și §3 și în ACUM.md („Proiectele, un rând fiecare”). Doar rânduri adăugate.

Fiecare rând vechi se caută EXACT (cu amprenta lui); dacă centrul l-a schimbat între timp, partea aceea e SĂRITĂ
și scrie de ce (nimic ghicit). Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/tura_1622.py                      # doar arată
  python3 echipa-25/e25-revizie-hub/gata/tura_1622.py --aplica             # scrie (fără commit)
  python3 echipa-25/e25-revizie-hub/gata/tura_1622.py --aplica --doar coada,predare
"""
import hashlib
import importlib.util
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone

AICI = os.path.dirname(os.path.abspath(__file__))
B = lambda s: len(s.encode('utf-8'))
H = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:12]
ACUM = datetime.now(timezone(timedelta(hours=2)))
ZI, ORA = f'{ACUM:%Y-%m-%d}', f'{ACUM:%H%M}'
APLICA = '--aplica' in sys.argv
DOAR = set(sys.argv[sys.argv.index('--doar') + 1].split(',')) if '--doar' in sys.argv else {'comenzi', 'coada', 'predare', 'biblioteca'}
FACUTE = []


def citeste(p):
    return open(p, encoding='utf-8').read()


def copie(p, nume):
    """Copia întreagă în arhiva/<azi>/<nume>-<HHMM>.md, verificată la octet. Întoarce calea."""
    arh = f'arhiva/{ZI}/{nume}-{ORA}.md'
    if APLICA:
        os.makedirs(os.path.dirname(arh), exist_ok=True)
        if os.path.exists(arh):
            sys.exit(f'{arh} există deja: mă opresc (rulează din nou peste un minut).')
        shutil.copy2(p, arh)
        if open(arh, 'rb').read() != open(p, 'rb').read():
            sys.exit(f'{arh}: copia nu e identică: mă opresc înainte să scurtez.')
    return arh


def schimba(linii, amprenta, noi):
    """Înlocuiește rândul cu amprenta dată (unic) cu lista `noi`. Întoarce True dacă l-a găsit."""
    poz = [i for i, l in enumerate(linii) if H(l) == amprenta]
    if len(poz) != 1:
        return False
    linii[poz[0]:poz[0] + 1] = noi
    return True


# ---------------------------------------------------------------- 1. COMENZI.md
ADAOS = {
    'C-210': (
        ' **Adăugat la tura 16:22 (din notele care pleacă):** brațul B: lista de lucru '
        '`echipa-25/e25-revizie-motor/DRUMUL-B.md`, drumul W (Kronos mărește în Windows, B pornește cu `--start-pachet`), '
        'notarea la 16 straturi în două rânduri de coadă (notele 08:17, 08:54); forma de memorie a lui B se alege din calcul, '
        'cu Cyber-GPU (11:42); ordinea OS: M-1 cu rânduri „pe parcurs” → brațul B (L2, L5) → legările (13:32). '
        '**M-1 / M-2 / V4** stau în `placa/coada-os-amanate.md` și se reiau doar după o „CERERE DE PROBĂ” cu rândurile și ceasul, '
        'fără Telecomandă legată (11:42, 12:57; cererea nouă e în `stare/cyber-universe.md`). '
        '**`run desface`** nu intră separat pe lista albă a modului automat, ci odată cu legarea, în commitul cu scenariul QEMU '
        '(`DECIZII.md` 24 dec 13:32, nota 13:32). Reparațiile R4-1, R4-2 din `echipa-25/e25-revizie-os/reparatii-4/` '
        'și legarea `note-ec1` (08:54): după starea sesiunii OS.'
    ),
    'C-205': (
        ' **Adăugat la tura 16:22 (din notele care pleacă):** **L12** (pasul 1 în ceasul rețetei) rămâne cum e la A și la B '
        'până după B (nota 08:54, acordul Kronos 09:20). **Pachetul B pe drumul W** îl face Kronos în Windows (S232); '
        'regula „B față de A2” e scrisă de Kronos în S232 (`plan/coada.md`, 10:20). **Memoria numărată:** legarea abia după '
        'S234 (SIM-G pe modelul mare) și numai cu hotărârea lui Adrian (nota 14:05). **Wikipedia nouă și discuțiile** '
        '(rularea de pe TUF, preliminară) rămân pe TUF până la „da”-ul lui Adrian (nota 15:13). Ce a preluat Kronos din notele '
        '12:58, 14:05, 14:41 e în `plan/coada.md` al lui (S231, S233, S234, S235).'
    ),
}
MARCA = 'Adăugat la tura 16:22'


def parte_comenzi():
    F = 'COMENZI.md'
    t = citeste(F)
    spec = importlib.util.spec_from_file_location('prag', os.path.join(AICI, 'prag_comenzi.py'))
    prag = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prag)
    linii = t.split('\n')
    for cid, ad in ADAOS.items():
        cap = next((i for i, l in enumerate(linii) if l.startswith(f'### {cid} ')), None)
        sf = next((i for i in range(cap + 1, len(linii)) if linii[i].startswith(('### ', '## '))), len(linii)) if cap is not None else None
        iv = [i for i in range(cap, sf) if linii[i].startswith('- în vigoare:')] if cap is not None else []
        if len(iv) != 1:
            print(f'  SĂRIT {cid}: nu găsesc un singur rând `- în vigoare:`')
            continue
        if MARCA in linii[iv[0]]:
            print(f'  SĂRIT {cid}: adaosul e deja pus')
            continue
        linii[iv[0]] += ad
        print(f'  {cid}: rândul `- în vigoare:` {B(linii[iv[0]]) - B(ad)} → {B(linii[iv[0]])} octeți')
    t2 = '\n'.join(linii)
    if t2 == t and not any(prag.taie(x)[1] for x in prag.bucati(t)[1]):
        print('  COMENZI.md: nimic de schimbat (niciun adaos, nicio notă de mutat)')
        return
    arh = copie(F, 'COMENZI')
    antet, secs = prag.bucati(t2)
    noi, plecate = [], 0
    for s in secs:
        r = prag.taie(s)
        if r[1]:
            ls, pleaca = r
            date = [prag.NOTA.match(ls[i]).group(1) for i in pleaca]
            rand = (f'- note mai vechi ale centrului ({len(pleaca)}, {date[0]} – {date[-1]}): întregi în `{arh}` '
                    '(pragul de 8.000 de octeți, `REGULI.md` §3; ce mai era valabil e în `- în vigoare:`)')
            s = '\n'.join(rand if i == pleaca[0] else l for i, l in enumerate(ls) if i == pleaca[0] or i not in pleaca)
            print(f'  {s.split(chr(10), 1)[0][:40]}: pleacă {len(pleaca)} note ({date[0][11:]} – {date[-1][11:]})')
            plecate += len(pleaca)
        noi.append(s)
    nou = antet + ''.join(noi)
    # paza: tot ce pleacă e în copie (fiecare notă plecată e un rând întreg din fișierul de dinainte)
    vechi = set(t.split('\n'))
    plecat = [l for l in t2.split('\n') if l not in set(nou.split('\n'))]
    assert all(l in vechi or MARCA in l for l in plecat), 'NU: pleacă un rând care nu e în copie'
    print(f'  COMENZI.md: {B(t)} → {B(nou)} octeți; {plecate} note mutate; copia `{arh}`')
    if APLICA:
        open(F, 'w', encoding='utf-8').write(nou)
    FACUTE.append(('comenzi', arh, B(t), B(nou)))


# ---------------------------------------------------------------- 2. placa/COADA.md
ACUM_NOU = [
    '## Acum (24 dec, 16:46 — după rândurile de jos 15:49–16:31 și `centru/PREDARE.md` 16:46; scris de e25-revizie-hub, de verificat de centru)',
    '| Cine | Lucrarea | Stare |',
    '|---|---|---|',
    '| Kronos (Windows) | pe procesor: S236 (lotul căderii), apoi S231 / S234 / S235 (`plan/coada.md` al lui Kronos) | „WINDOWS LIBER PENTRU KRONOS” la 16:31 (C-205) |',
    '| OS + Cyber-GPU | A2: NaN la pasul 90.290, de două ori la fel (15:27, 16:24) → **nevalidă, fără verdict** (regula Kronos, 16:20); unde apare numărul nefinit + paza (C-210, 16:27) | coada din hub `OPRITA`; punctul 88.000 neatins și de lăsat așa |',
    '| OS | seara: DP (r), (b), (m), (a) pe `cand-801p`, apoi M-1 / M-2 cu rânduri „pe parcurs” (`ceas 120`, fără Telecomandă legată); V4 în `placa/coada-os-amanate.md` | doar după ce `e25-revizie-os` și `e25-revizie-motor` spun că rândurile nu ating punctul 88.000 (PREDARE 16:46) |',
    '| Kronos + Cyber-GPU | **brațul B** (16 × 768, regula A / B) | după lămurirea NaN-ului lui A2 (C-205, C-210) |',
    '| OS + telecomanda | ecranul viu merge pe workstation (10:30, C-189 / C-211); controlul de departe | nimic pe workstation cât rulează o antrenare |',
    '',
    'Pe stick: `cand-801k` (`36dee32`; verificat 15:56). Pe Kingston: OS 1.9 (`cand-795b`) + firmware + Kronos (neschimbat din 22 dec). Coada OS: următorul rând **Q-27**. Urgența: următorul rând **15** (14 făcut la 15:54). Pornirile pe placă din 24 dec și din noaptea 24 → 25: aprobate dinainte, cu marginile lor (Adrian 16:30, `DECIZII.md`).',
]


def parte_coada():
    F = 'placa/COADA.md'
    t = citeste(F)
    L = t.split('\n')
    try:
        a = next(i for i, l in enumerate(L) if l.startswith('## Acum'))
        b = next(i for i, l in enumerate(L) if l.startswith('## Jurnalul plăcii'))
    except StopIteration:
        print('  SĂRIT coada: nu găsesc „## Acum” / „## Jurnalul plăcii”')
        return
    vechi_jurnal = [i for i in range(b + 1, len(L)) if re.match(r'- 2026-12-2[23] ', L[i])]
    r3 = next((i for i, l in enumerate(L[:6]) if l.startswith('Istoria până la 8 dec')), None)
    if r3 is None or H(L[r3]) != AMP['coada_r3']:
        print('  SĂRIT coada: rândul „Istoria până la 8 dec …” s-a schimbat')
        return
    arh = copie(F, 'COADA')
    L2 = list(L)
    L2[r3] = L[r3] + f' **Jurnalul 22–23 dec ({len(vechi_jurnal)} de rânduri) și „Acum” de la 07:50: întregi în `{arh}`.**'
    L2 = L2[:a] + ACUM_NOU + [''] + L2[b:]
    L2 = [l for l in L2 if not re.match(r'- 2026-12-2[23] ', l)]
    nou = '\n'.join(L2)
    plecat = [l for l in L if l not in set(L2)]
    assert all(l in t.split('\n') for l in plecat)
    print(f'  placa/COADA.md: {len(L) - 1} → {len(L2) - 1} rânduri (limita 80); pleacă {len(vechi_jurnal)} rânduri de jurnal (22–23 dec) + „Acum” vechi; copia `{arh}`')
    if APLICA:
        open(F, 'w', encoding='utf-8').write(nou)
    FACUTE.append(('coada', arh, len(L) - 1, len(L2) - 1))


# ---------------------------------------------------------------- 3. centru/PREDARE.md
def parte_predare():
    F = 'centru/PREDARE.md'
    t = citeste(F)
    L = t.split('\n')
    ok = True
    reg = [
        ('A2 RULEAZĂ (r.14) → procedura generală de după o antrenare',
         '- **A2 RULEAZĂ: Q-25 pe `cand-801k`', AMP['a2'],
         ['- **După o antrenare și notele ei (procedura):** pasul din raport → `centru/unelte/coada <candidat>` cu `ceas 20` / '
          '`antrenare model-pe-stick <pas>` → `centru/unelte/nota urgenta` → Windows: `D:\\kgr-din-os\\model_513_pas_<pas>.kgr` → '
          '`C:\\Kronos\\cyber-test\\kgr-din-os\\`, suma în nota C-205 + „WINDOWS LIBER PENTRU KRONOS”. Pragurile lui A2 (pașii valabili, '
          'româna „aduce” / „strică”): pre-înregistrarea Kronos și `echipa-25/e25-revizie-motor/NOAPTEA-A2.md`.']),
        ('După Q-26 (r.15) → strâns în rândul de mai sus', '- **După Q-26:**', AMP['dupa'], []),
        ('Dimineața (r.16) → doar regula listei tăiate + unde stau M-1 / M-2 / V4',
         '- **Dimineața, de ținut minte:**', AMP['dimineata'],
         ['- **La o listă tăiată de ceas:** `D:\\auto\\teste.txt` + `in-lucru.txt` rămân pe stick și NU se ating — OS-ul o închide '
          'singur la pornirea următoare (INTRERUPT) și, cu `ramai`, merge mai departe cu coada; două `ESUAT` la rând opresc coada '
          '(de aceea rândul scurt `hw` înaintea antrenării). M-1 (Q-23, 24 dec dimineața) a fost oprit de ceas fără rânduri; '
          'M-2 și V4 în `placa/coada-os-amanate.md`; cererea nouă, cu rânduri „pe parcurs”: `stare/cyber-universe.md`.']),
        ('Noaptea 23 → 24 GATA (r.24) → pleacă (e în `placa/COADA.md` 03:34–06:27 și în PROBE-1)',
         '- **Noaptea 23 → 24 (M-A', AMP['noaptea'], []),
        ('Lecția 22 dec (r.45–46) → un rând', '- 15 commituri ale centrului', AMP['lectie1'],
         ['- 15 commituri ale centrului n-au ajuns în hub (pull-ul eșua în tăcere; erorile ascunse cu `2>/dev/null`). De acum: '
          '**niciodată `2>/dev/null` pe git**; `git pull --rebase` (pus implicit), iar după fiecare push `git status -sb` = fără „ahead”. '
          'Butoanele strigă „PULL/PUSH EȘUAT”.']),
        ('Lecția (r.46) → strâns în rândul de mai sus', '- De acum: **niciodată', AMP['lectie2'], []),
        ('Stickul (r.54): `cand-801n` → `cand-801k` (placa/COADA.md 11:57 și 15:56)',
         '- Stick = `D:` pe workstation', AMP['stick'],
         ['- Stick = `D:` pe workstation: `D:\\BOOT\\kernel`, `D:\\BOOT\\initrd.tar`, `D:\\VERSIUNE`, `D:\\auto\\teste.txt`, rapoarte '
          '`D:\\auto\\raport-*`. Pe stick acum: `cand-801k` (OS `36dee32`; A2 a pornit pe el la 24 dec 11:43; verificat 15:56). '
          '`cand-801n` (`1017dd3`) a fost al probelor de dimineață.']),
        ('Urgența (r.59): următorul 14 → 15 (`live/urgenta.md`: 14 făcut la 15:54)',
         '- Repornire de urgență din OS', AMP['urgenta'],
         ['- Repornire de urgență din OS: rând nou în `live/urgenta.md` (următorul: **15**; 14 folosit pe 24 dec la 15:54).']),
    ]
    if 'comenzi' in DOAR:
        reg.append(('Biblioteca (r.19): „COMENZI.md e la 85 KB: de trecut prin prag_comenzi” → făcut',
                    '- **BIBLIOTECA LUI KRONOS', AMP['biblioteca'],
                    [None]))  # se face mai jos: doar propoziția despre COMENZI se schimbă
    L2 = list(L)
    for et, pref, amp, noi in reg:
        poz = [i for i, l in enumerate(L2) if l.startswith(pref)]
        if len(poz) != 1 or H(L2[poz[0]]) != amp:
            print(f'  SĂRIT predare: „{et}” — rândul s-a schimbat de la 16:41 (nimic din PREDARE nu se scrie)')
            ok = False
            break
        if noi == [None]:
            vechi = '`COMENZI.md` e la 85 KB: de trecut prin `prag_comenzi` la următoarea trecere a `e25-revizie-hub`.'
            noi = [L2[poz[0]].replace(vechi, f'`COMENZI.md` trecut prin `prag_comenzi` (24 dec, tura 16:22; copia întreagă în `arhiva/{ZI}/`).')]
        L2[poz[0]:poz[0] + 1] = noi
        print(f'  {et}')
    if not ok:
        return
    arh = copie(F, 'PREDARE')
    nou = '\n'.join(L2)
    print(f'  centru/PREDARE.md: {len(L) - 1} → {len(L2) - 1} rânduri (limita 60); copia `{arh}`')
    if APLICA:
        open(F, 'w', encoding='utf-8').write(nou)
    FACUTE.append(('predare', arh, len(L) - 1, len(L2) - 1))


# ---------------------------------------------------------------- 4. biblioteca în REGULI.md și ACUM.md
REGULI_1 = ('| `biblioteca` | agentul Biblioteca lui Kronos: datele de antrenare scrise de oameni, pe rafturi și pe seturi (C-212) '
            '| cloud, fără placă; în hub, `biblioteca/`; datele mari pe laptopul TUF, aduse de Laborator |')
REGULI_3 = [
    '| `biblioteca/CLAUDE.md`, `biblioteca/PLAN.md`, notele centrului din `biblioteca/COADA.md` | regulile, planul și ordinea agentului Biblioteca (C-212) | centrul | — |',
    '| `biblioteca/` (restul) | catalogul, harta, fișele de verificare, rețetele, manifestele | agentul `biblioteca` | fișier ≤ 1 MB |',
]
ACUM_BIBL = ('- **Biblioteca lui Kronos (nouă, 24 dec):** datele de antrenare scrise de oameni, pe rafturi și pe seturi (C-212); '
             'datele mari stau pe laptopul TUF; ce intră în antrenare hotărăști tu, set cu set.')


def parte_biblioteca():
    R = citeste('REGULI.md').split('\n')
    if any(l.startswith('| `biblioteca`') for l in R):
        print('  SĂRIT REGULI.md §1: rândul `biblioteca` există deja')
    else:
        i = next((k for k, l in enumerate(R) if l.startswith('| `telecomanda` |')), None)
        j = next((k for k, l in enumerate(R) if l.startswith('| `telecomanda/` (restul)')), None)
        if i is None or j is None:
            print('  SĂRIT REGULI.md: nu găsesc rândurile `telecomanda` din §1 / §3')
        else:
            R = R[:i + 1] + [REGULI_1] + R[i + 1:j + 2] + REGULI_3 + R[j + 2:]
            print(f'  REGULI.md: +1 rând în §1 (după `telecomanda`), +2 în §3; {len(R) - 4} → {len(R) - 1} rânduri (limita 130)')
            if APLICA:
                open('REGULI.md', 'w', encoding='utf-8').write('\n'.join(R))
    A = citeste('ACUM.md').split('\n')
    if any('Biblioteca lui Kronos' in l for l in A):
        print('  SĂRIT ACUM.md: rândul există deja')
    else:
        i = next((k for k, l in enumerate(A) if l.startswith('- **Telecomanda')), None)
        if i is None:
            print('  SĂRIT ACUM.md: nu găsesc rândul Telecomenzii')
        else:
            A.insert(i + 1, ACUM_BIBL)
            print(f'  ACUM.md: +1 rând la „Proiectele” (după Telecomanda); {len(A) - 2} → {len(A) - 1} rânduri (limita 40)')
            if APLICA:
                open('ACUM.md', 'w', encoding='utf-8').write('\n'.join(A))
    FACUTE.append(('biblioteca', '-', 0, 0))


# amprentele rândurilor din PREDARE.md, luate pe 24 dec la 16:41 (sha1, primele 12 cifre)
AMP = {}


def main():
    if not os.path.exists('COMENZI.md'):
        sys.exit('Rulează din rădăcina hub-ului.')
    AMP.update(dict(l.split('=') for l in open(os.path.join(AICI, 'tura_1622.amprente')).read().split()))
    for nume, f in (('comenzi', parte_comenzi), ('coada', parte_coada), ('predare', parte_predare), ('biblioteca', parte_biblioteca)):
        if nume in DOAR:
            print(f'[{nume}]')
            f()
    print('scris (fără commit).' if APLICA else '(fără --aplica: nimic scris)')


if __name__ == '__main__':
    main()
