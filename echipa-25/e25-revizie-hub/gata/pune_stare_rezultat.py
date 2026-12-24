#!/usr/bin/env python3
"""Rândurile scurte `- stare:` / `- rezultat:` la C-210 și C-205 (runda a șaptea, e25-revizie-hub, 24 dec 2026). Scris de noi.

Rândurile le scriu proiectele (`REGULI.md` §3, tabelul); acesta e textul propus, gata scris, pe care centrul îl poate trimite
ca notă sau îl poate pune singur. Paza: un rând se schimbă DOAR dacă în `COMENZI.md` e încă exact cel văzut la propunere
(suma SHA-256 de mai jos); dacă proiectul l-a schimbat între timp, rândul se SARE. Rândul vechi, întreg, merge întâi în
`arhiva/<azi>/COMENZI-stare-rezultat.md` (adăugat la capăt, cu ora), apoi se pune cel scurt. Niciun alt rând nu se atinge.
Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/pune_stare_rezultat.py            # doar arată: mărimile, ce s-ar schimba
  python3 echipa-25/e25-revizie-hub/gata/pune_stare_rezultat.py --aplica
"""
import hashlib
import os
import sys
from datetime import datetime, timedelta, timezone

F = 'COMENZI.md'
B = lambda s: len(s.encode('utf-8'))
H = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()[:16]

NOU = {
 ('C-210', '- stare:'): (
  '- stare: nou · **cyber-gpu:** preluat (2026-12-23 09:14, sesiunea Cyber-GPU 482, `cyber-gpu/docs/COADA.md`); ultima: nota 07:44 '
  'gata (2026-12-24 08:15, sesiunea 495) · **kronos:** preluat (2026-12-23 11:15, supraveghetor, `plan/coada.md`: S221, S223; E-1 '
  'amânată) · **OS:** preluat (2026-12-23 09:40, sesiunea OS, „Coada”); ultima: P6-599 gata (2026-12-24 04:05) · rândul întreg, cu '
  'toate preluările: `arhiva/2026-12-24/COMENZI-stare-rezultat.md`; amănuntele: `stare/cyber-gpu.md`, `stare/cyber-universe.md`, '
  '`stare/kronos.md`'),
 ('C-210', '- rezultat:'): (
  '- rezultat: (rândul întreg: `arhiva/2026-12-24/COMENZI-stare-rezultat.md`; cele mai vechi: `arhiva/2026-12-24/COMENZI.md`; aici, '
  'cea mai nouă a fiecărui proiect, pe scurt) · **Cyber-GPU (2026-12-24 08:15), nota 07:44, CALCUL (T511 1/1, `ec9ead9`):** '
  '16 × 768 pe `cand-801m`: NU (lipsesc ~1 193 MiB); pe `cand-801n` cu `--zone-comune`: LA LIMITĂ (+201 MiB, doar probă scurtă); '
  'ordinea propusă pe placă: M-1, M-2 (doar `cand-801n`), VITEZA nr. 4 (~65–70 min pe `cand-801n`); nimic nou pentru placă — nota '
  'întreagă: `integrare/cyber-gpu/C-210/raspuns_C-210_nota0744_B16.md` · **OS (2026-12-24 04:05):** K2 / K5 în P6-599 (`8be0404`), '
  'QEMU 3 / 3, nimic nou pentru placă · **kronos (2026-12-23 19:15, supraveghetor):** răspunsurile Î4, Î6, Î8 și `REGULI-NOTARE.md` '
  'în `stare/kronos.md`; rândul de noapte = brațul A (`integrare/kronos/ANTRENARI_OS.md` § M-A); S221 (G-1a) rulează'),
 ('C-205', '- rezultat:'): (
  '- rezultat: (istoria: `arhiva/2026-12-22/COMENZI.md`, `arhiva/2026-12-24/COMENZI.md`; rândul întreg de azi: '
  '`arhiva/2026-12-24/COMENZI-stare-rezultat.md`; aici, cea mai nouă a fiecărui proiect, pe scurt) · **kronos (2026-12-23 19:15, '
  'supraveghetor), K-C1 EC-1 (S218):** „conversația crește” — N1 0,2549 ≤ 1,10, N2 46 ≥ 26, N4 155 ≥ 44, paza româna trecută; '
  'mărirea: pre-înregistrarea A / B gata (S222), brațul A în `integrare/kronos/ANTRENARI_OS.md` § M-A · **Cyber-GPU (2026-12-23 '
  '12:25), SIMULARE, oprit implicit:** drumul de mărire pe placă (brațul B) pus împreună, T500 5/5 — nota '
  '`integrare/cyber-gpu/C-210/nota-OS-Kronos_C-210_drumul_marit_pe_placa.md` · **OS (2026-12-23 12:19), Q-17:** „NU TRECE” = doar '
  'regula pornirii de la zero; reparat în P6-588 (`3e52c64` [candidat]); răspunsul întreg în `stare/cyber-universe.md`'),
}
# sumele rândurilor văzute la propunere (hub-ul de la 24 dec 11:40, commitul 65a0a6e60)
VAZUT = {
 ('C-210', '- stare:'): '142485efeae01e93',
 ('C-210', '- rezultat:'): '6827a647833e94ea',
 ('C-205', '- rezultat:'): '4844d307225398b3',
}


def sectiune(t, c):
    i = t.find('### ' + c + ' ')
    j = t.find('\n### ', i + 5)
    return i, (j if j > 0 else len(t))


def main():
    if not os.path.exists(F):
        sys.exit('Rulează din rădăcina hub-ului.')
    aplica = '--aplica' in sys.argv
    t = open(F, encoding='utf-8').read()
    acum = datetime.now(timezone(timedelta(hours=2)))
    arh = f'arhiva/{acum:%Y-%m-%d}/COMENZI-stare-rezultat.md'
    vechi_toate, nou = [], t
    for (c, cap), rand in NOU.items():
        i, j = sectiune(nou, c)
        if i < 0:
            print(f'{c} {cap} SĂRIT: nu găsesc comanda'); continue
        linii = nou[i:j].split('\n')
        k = next((n for n, l in enumerate(linii) if l.startswith(cap)), None)
        if k is None:
            print(f'{c} {cap} SĂRIT: nu găsesc rândul'); continue
        v = linii[k]
        if '--suma' in sys.argv:
            print(f'{c} {cap} suma {H(v)}'); continue
        if H(v) != VAZUT[(c, cap)]:
            print(f'{c} {cap} SĂRIT: rândul s-a schimbat de la propunere (suma {H(v)}); proiectul l-a scris din nou'); continue
        print(f'{c} {cap} {B(v)} → {B(rand)} octeți')
        vechi_toate.append(f'### {c} · {cap} (rândul întreg, mutat {acum:%Y-%m-%d %H:%M})\n\n{v}\n')
        linii[k] = rand
        nou = nou[:i] + '\n'.join(linii) + nou[j:]
    for c in ('C-210', 'C-205'):
        i, j = sectiune(nou, c)
        print(f'{c} întreagă: {B(t[slice(*sectiune(t, c))])} → {B(nou[i:j])} octeți')
    print(f'{F}: {B(t)} → {B(nou)} octeți')
    if aplica and vechi_toate:
        os.makedirs(os.path.dirname(arh), exist_ok=True)
        cap_arh = '' if os.path.exists(arh) else '# COMENZI.md — rândurile `- stare:` / `- rezultat:` întregi, mutate la scurtare\n\n'
        with open(arh, 'a', encoding='utf-8') as f:
            f.write(cap_arh + '\n'.join(vechi_toate) + '\n')
        if not all(x in open(arh, encoding='utf-8').read() for x in vechi_toate):
            sys.exit('Arhiva nu are rândurile întregi: mă opresc înainte să scurtez.')
        open(F, 'w', encoding='utf-8').write(nou)
        print(f'pus: rândurile întregi în {arh}, apoi {F} schimbat ({len(vechi_toate)} rânduri)')


if __name__ == '__main__':
    main()
