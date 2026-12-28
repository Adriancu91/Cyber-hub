#!/usr/bin/env python3
"""taie.py — face variantele scurte „-nou” (e25-economie-citire, pasul 2). Scris de noi.
Mută un singur bloc de rânduri ÎNTREGI, unul după altul, din fișierul din hub într-un fișier de arhivă și pune în locul lui
un singur rând de trimitere. Niciun alt rând nu e schimbat. Scrie doar în dosarul lui. Se verifică singur:
  nou (fără rândul de trimitere) + mutat, pus la loc = fișierul de început, octet cu octet.
  python3 taie.py <hub>            # face fișierele și verificările
"""
import hashlib, os, subprocess, sys
hub = os.path.abspath(sys.argv[1]); aici = os.path.dirname(os.path.abspath(__file__))
sha = lambda b: hashlib.sha256(b).hexdigest()
commit = subprocess.run(['git', '-C', hub, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
ora = subprocess.run(['date', '+%Y-%m-%d %H:%M'], capture_output=True, text=True, env={**os.environ, 'TZ': 'Europe/Bucharest'}).stdout.strip()
def prim(l, cond, de_la=0):
    for i in range(de_la, len(l)):
        if cond(l[i]):
            return i
    raise SystemExit('nu găsesc reperul')
S = lambda p: (lambda x: x.startswith(p.encode()))
def taie(cale, nume, inceput, sfarsit, ce, risc):
    b = open(os.path.join(hub, cale), 'rb').read(); l = b.splitlines(keepends=True)
    i, j = inceput(l), None
    j = sfarsit(l, i)
    assert 0 < i < j <= len(l)
    mutat = b''.join(l[i:j]); arh = f'arhiva/2026-12-28/{nume}-mutat.md'
    trim = f'- **Istoria mutată pe 28 dec 2026 ({j - i} rânduri, {len(mutat)} octeți):** întreagă în `{arh}` (nimic șters, niciun rând schimbat).\n'.encode()
    nou = b''.join(l[:i]) + trim + b''.join(l[j:])
    open(os.path.join(aici, f'{nume}-nou.md'), 'wb').write(nou); open(os.path.join(aici, f'{nume}-arhiva.md'), 'wb').write(mutat)
    # verificarea: punem blocul la loc
    k = len(b''.join(l[:i])); inapoi = nou[:k] + mutat + nou[k + len(trim):]
    ok = inapoi == b and len(nou) - len(trim) + len(mutat) == len(b)
    v = [f'# VERIFICARE-{nume} — varianta scurtă a `{cale}` (gata de pus; o pune doar stăpânul fișierului)', '',
         f'Făcută de `taie.py` la {ora}, pe hub `{commit}`. **Dacă `{cale}` s-a schimbat între timp, se rulează din nou `python3 echipa-25/e25-economie-citire/taie.py .`** (fișierele se refac pe forma nouă).', '',
         f'- **Ce s-a mutat:** {ce} Rândurile {i + 1}–{j} din fișierul de început ({j - i} rânduri), un singur bloc, întregi.',
         f'- **Primul rând mutat începe cu:** `{l[i][:70].decode("utf-8", "ignore").strip()}`', f'- **Ultimul rând mutat începe cu:** `{l[j - 1][:70].decode("utf-8", "ignore").strip()}`',
         f'- **Socoteala octeților:** început {len(b)} = rămas {len(nou) - len(trim)} + mutat {len(mutat)}. Fișierul nou are {len(nou)} octeți (cei rămași + rândul de trimitere, {len(trim)} octeți). **Scade cu {100 * (len(b) - len(nou)) // len(b)} %** ({(len(b) - len(nou)) // 3} simboluri mai puțin la fiecare citire întreagă).',
         f'- **SHA-256:** început `{sha(b)}` · nou `{sha(nou)}` · mutat `{sha(mutat)}`.',
         f'- **Proba făcută de program** (blocul pus la loc în fișierul nou, fără rândul de trimitere, dă fișierul de început octet cu octet): **{"TRECE" if ok else "NU TRECE"}**.',
         f'- **Cum se pune (stăpânul fișierului, după `REGULI.md` §9):** întâi copia întreagă a `{cale}` în `arhiva/2026-12-28/`, commit separat; apoi `{nume}-arhiva.md` → `{arh}` și `{nume}-nou.md` → `{cale}`.',
         f'- **Cum se verifică de mână:** `wc -c` pe cele trei fișiere (socoteala de mai sus) și `git diff --no-index --stat {cale} echipa-25/e25-economie-citire/{nume}-nou.md` — trebuie să arate doar rânduri scoase și un rând adăugat.',
         f'- **Riscul:** {risc}', '']
    open(os.path.join(aici, f'VERIFICARE-{nume}.md'), 'w').write('\n'.join(v))
    print(f'{cale}: {len(b)} -> {len(nou)} (mutat {len(mutat)}, {j - i} rânduri) proba: {"TRECE" if ok else "NU TRECE"}')
    return ok
ok = True
ok &= taie('DECIZII.md', 'DECIZII', lambda l: prim(l, S('- 20'), prim(l, S('## Decizii noi'))), lambda l, i: prim(l, S('- 2026-12-27'), i),
           'deciziile din 19–26 dec din „Decizii noi”. „În vigoare acum” rămâne sus, neatins; rămân și deciziile din 27–28 dec.',
           'o decizie din 19–26 dec care nu e trecută în „În vigoare acum” nu se mai vede fără arhivă. Înainte de pus: centrul se uită dacă vreo aprobare încă folosită (de ex. cele numite în `centru/PREDARE.md`, „Aprobările în vigoare”: 24 dec 16:30 și 21:21, 25 dec 07:26 / 09:47 / 11:01, 26 dec 20:52) trebuie urcată întâi în „În vigoare acum”.')
ok &= taie('placa/COADA.md', 'placa-COADA', lambda l: prim(l, S('- 20'), prim(l, S('## Jurnalul'))), lambda l, i: prim(l, S('- 2026-12-27'), i),
           'rândurile din jurnalul plăcii de dinainte de 27 dec.',
           'mic: e jurnal, nu loc de ordine (`centru/PREDARE.md`). Tabelul „Acum (24 dec, 16:46 …)” de sus e vechi, dar e al centrului — nu l-am atins.')
ok &= taie('biblioteca/COADA.md', 'biblioteca-COADA', lambda l: prim(l, S('## Notele centrului')) + 1, lambda l, i: prim(l, S('## Nota centrului, 2026-12-27'), i),
           'notele centrului din 24–26 dec (de sub titlul „## Notele centrului” până la nota din 27 dec 11:08). Pașii B0–B9 și notele din 27–28 dec rămân.',
           'mijlociu: notele vechi au hotărâri la întrebările Î9–Î61 care încă sunt valabile; sesiunea `biblioteca` trebuie să știe că le găsește în arhivă (rândul de trimitere o spune). Dacă centrul vrea, lasă pe loc și notele din 25–26 dec.')
def com_i(l):
    return prim(l, S('## Închise pe 23 dec'))
def com_j(l, i):
    j = prim(l, S('### C-'), i)
    assert not any(x.startswith(b'- stare:') for x in l[i:j]), 'blocul ar atinge o comandă'
    return j
ok &= taie('COMENZI.md', 'COMENZI', com_i, com_j,
           'cele două liste de la sfârșit („Închise pe 23 dec” și „Mutate pe 24 dec”) — sunt doar trimiteri la arhivă, nicio comandă. **Nicio comandă nu are azi `- stare: gata` / `închis` pe rândul ei, deci după stare nu e nicio comandă închisă de mutat** (rezultat negativ, vezi `MASURA.md` și `PROPUNERI.md`).',
           'mic: listele spun doar unde sunt lucrurile mutate pe 23–24 dec; aceleași trimiteri sunt și în capul fișierului. Greutatea adevărată a `COMENZI.md` stă în notele centrului de la comenzile deschise — pe acelea nu le-am atins (sarcina: „nicio comandă deschisă atinsă”).')
sys.exit(0 if ok else 1)
