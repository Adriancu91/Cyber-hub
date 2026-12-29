#!/usr/bin/env python3
"""Martorul curățării `curia-ro` v2 (regulile CC0–CC9 din `retete/curia-ro/RETETA.md` §5).

Scris de sesiunea `biblioteca`, 29 dec 2026, după forma fișierelor văzute în proba de 40 (sămânța 2026122908).
Doar Python standard. Cuvintele = bucăți despărțite de spațiu, tab, CR, LF (ca în celelalte unelte ale bibliotecii). Folosire:  curata_curia.py <dosar cu <celex>.html> <alese-v1.tsv> <iesire.jsonl> [oprite.txt]
Tipărește numărătorile pe stderr (forma, motivele, cuvintele). Unealta Rust `unelte/curia_text` trebuie să dea același
fișier, la octet.
"""
import json, os, re, sys

PRAG_CUVINTE = 200  # CC7


def entitati(s):
    # CC1: doar entitățile întâlnite în formele păstrate + cele numerice
    def num(m):
        g = m.group(1)
        try:
            v = int(g[1:], 16) if g[0] in 'xX' else int(g)
            return chr(v)
        except (ValueError, OverflowError):
            return m.group(0)
    s = re.sub(r'&#([xX][0-9a-fA-F]+|[0-9]+);', num, s)
    for a, b in (('&lt;', '<'), ('&gt;', '>'), ('&quot;', '"'), ('&apos;', "'"), ('&nbsp;', '\u00a0'), ('&amp;', '&')):
        s = s.replace(a, b)
    return s


ALB = ' \t\r\n\u00a0\u2009\u202f'


def curat_par(h):
    # CC1 + CC5: etichetele scoase, entitățile desfăcute, albul strâns într-un spațiu, capetele tăiate
    h = re.sub(r'<br\s*/?>', ' ', h)
    h = re.sub(r'<[^>]*>', '', h)
    h = entitati(h)
    out, sp = [], False
    for c in h:
        if c in ALB:
            sp = True
        else:
            if sp and out:
                out.append(' ')
            sp = False
            out.append(c)
    return ''.join(out)


def virgula(s):  # CC6
    return s.replace('ş', 'ș').replace('ţ', 'ț').replace('Ş', 'Ș').replace('Ţ', 'Ț')


PAR = re.compile(r'<p(\s[^>]*)?>(.*?)</p>', re.S)


def forma(t):
    if 'class="listNotice"' in t:
        if '<a name="MO"/>' in t:
            return 'F2'
        if '<a name="OP"/>' in t:
            return 'F4'
        return 'SUMAR'
    if 'fmx2xhtml' in t and 'class="count"' in t:
        return 'F1'
    if 'C01Introduction' in t or 'C02MotClenumerote' in t:
        return 'SUMAR'
    return 'NECUNOSCUT'


NOTA = re.compile(r'^\(([0-9]{1,3})\)(?: ?[–-]| ?\.?\Z)')


def paragrafe_f1(t):
    # CC2: de la primul punct numerotat; CC3: până la semnături / note; CC4: trimiterile la note scoase
    a = t.find('<p class="count" id="point1"')
    ends = [k for k in (t.find('<div class="signaturecase"'), t.find('<hr class="note"'), t.find('</body>')) if k >= 0]
    b = min(ends) if ends else len(t)
    if a < 0 or a >= b:
        return []
    corp = t[a:b]
    # CC4b: „(nota)” între paranteze se scoate cu tot cu paranteze și cu albul dinainte; apoi restul semnelor
    corp = re.sub(r'[ \t\r\n\u00a0]*\([ \t\r\n\u00a0]*<span class="note">(?:(?!</span>).)*</span>[ \t\r\n\u00a0]*\)', '', corp,
                  flags=re.S)
    corp = re.sub(r'<span class="note">.*?</span>', '', corp, flags=re.S)
    out, pref = [], None
    for m in PAR.finditer(corp):
        atr = m.group(1) or ''
        x = curat_par(m.group(2))
        if 'class="count' in atr:
            pref = x if pref is None else pref + ' ' + x
            continue
        if not x:
            continue
        if pref is not None:
            if pref:
                x = pref + ' ' + x
            pref = None
        out.append(x)
    if pref:
        out.append(pref)
    return out


def paragrafe_f24(t, ancora):
    a = t.find(ancora)
    corp = t[a + len(ancora):]
    pars = [x for x in (curat_par(m.group(2)) for m in PAR.finditer(corp)) if x]
    # CC2b: cuprinsul de la început („Cuprins”, apoi titlurile, până la a doua apariție a primului titlu)
    if len(pars) > 1 and pars[0] == 'Cuprins':
        j = next((j for j in range(2, len(pars)) if pars[j] == pars[1]), None)
        pars = pars[j:] if j is not None else pars[1:]
    # CC4: notele de la sfârșit, „(n) – …” (n = 1, 2, 3 … la rând, până la capăt) și semnele lor „…cuvânt(n)”
    k = len(pars)
    while k > 0 and NOTA.match(pars[k - 1]):
        k -= 1
    note = pars[k:]
    nums = [int(NOTA.match(p).group(1)) for p in note]
    if note and nums == list(range(nums[0], nums[0] + len(nums))):
        pars = pars[:k]
        bune = set(str(n) for n in nums)
        def scoate(p):
            return re.sub(r'(?<=[^ (])\(([0-9]{1,3})\)(?: (?=[.,;:)]))?',
                          lambda m: '' if m.group(1) in bune else m.group(0), p)
        pars = [scoate(p) for p in pars]
    return pars


ONOR = {'domnul', 'domnului', 'domnii', 'domnilor', 'doamna', 'doamnei', 'doamnele', 'doamnelor', 'dl', 'dna',
        'domnișoara', 'domnișoarei', 'herr', 'frau', 'mr', 'mrs', 'ms'}


def nume_om(text):
    """CC9: (nume întregi, doar inițiale) după un cuvânt de politețe. Cuvintele = bucăți despărțite de spațiu;
    semnele , ; : ( ) „ ” « » de la capete se taie; „dl.” / „dna.” = „dl” / „dna”."""
    w = [x.strip(',;:()„”«»"') for x in re.split('[ \t\r\n]+', text) if x]
    plin = initiale = 0
    for i, x in enumerate(w):
        if x.lower().rstrip('.') not in ONOR:
            continue
        j, ini = i + 1, False
        while j < len(w) and len(w[j]) == 2 and w[j][0].isupper() and w[j][1] == '.':
            j, ini = j + 1, True
        if j < len(w):
            y = w[j]
            if len(y) >= 2 and y[0].isupper() and y[1].isalpha() and y[1].islower():
                plin += 1
                continue
            if len(y) == 1 and y.isupper():
                ini = True
        if ini:
            initiale += 1
    return plin, initiale


def cuvinte(s):
    return len([x for x in re.split('[ \t\r\n]+', s) if x])


def main():
    dosar, lista, iesire = sys.argv[1:4]
    oprite = set()
    if len(sys.argv) > 4:
        oprite = {l.strip() for l in open(sys.argv[4], encoding='utf-8') if l.strip()}
    rows = [l.rstrip('\n').split('\t') for l in open(lista, encoding='utf-8')][1:]
    num = {}
    cuv = 0
    with open(iesire, 'w', encoding='utf-8', newline='\n') as f:
        for celex, fel, an, _fo, _u in rows:
            p = os.path.join(dosar, celex + '.html')
            if not os.path.exists(p):
                continue
            if celex in oprite:  # CC8
                num['OPRIT_ROBOTS'] = num.get('OPRIT_ROBOTS', 0) + 1
                continue
            try:
                t = open(p, encoding='utf-8').read()
            except UnicodeDecodeError:
                num['CODARE'] = num.get('CODARE', 0) + 1
                continue
            fm = forma(t)
            if fm == 'F1':
                if '<p class="count" id="point1"' not in t:
                    num['FARA_PUNCT1'] = num.get('FARA_PUNCT1', 0) + 1
                    continue
                pars = paragrafe_f1(t)
            elif fm == 'F2':
                pars = paragrafe_f24(t, '<a name="MO"/>')
            elif fm == 'F4':
                pars = paragrafe_f24(t, '<a name="OP"/>')
            else:
                num[fm] = num.get(fm, 0) + 1
                continue
            text = virgula('\n'.join(pars))
            n = cuvinte(text)
            if n < PRAG_CUVINTE:
                num['SCURT'] = num.get('SCURT', 0) + 1
                continue
            plin, ini = nume_om(text)
            if plin:
                num['NUME_OM'] = num.get('NUME_OM', 0) + 1
                continue
            if ini:
                num['CU_INITIALE'] = num.get('CU_INITIALE', 0) + 1
            num['PASTRAT_' + fm] = num.get('PASTRAT_' + fm, 0) + 1
            cuv += n
            f.write(json.dumps({'id': celex, 'fel': fel, 'an': int(an), 'forma': fm, 'cuvinte': n, 'text': text},
                               ensure_ascii=False) + '\n')
    for k in sorted(num):
        print(k, num[k], file=sys.stderr)
    print('CUVINTE', cuv, file=sys.stderr)


if __name__ == '__main__':
    main()
