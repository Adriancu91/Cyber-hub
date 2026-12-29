# Calculatorul pornit de sistem (model de referinta, Python). Vede singur o socoteala in intrebare si da rezultatul exact.
# Nu foloseste modelul. De rescris in Rust in user/src/bin/kronos.rs (inainte de ask_prompt). Fara eval(): doar numere si + - * /.
import re
from fractions import Fraction
CUV = [(r'\bplus\b', '+'), (r'\bminus\b', '-'), (r'\bori\b', '*'), (r'\bînmulțit cu\b', '*'), (r'\binmultit cu\b', '*'),
       (r'\bîmpărțit la\b', '/'), (r'\bimpartit la\b', '/'), (r'[x×·]', '*'), (r'[:÷]', '/'), (r'[−–]', '-')]
NUM = r'\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?'          # 1.250,5 sau 1250,5 sau 1250
EXPR = re.compile(rf'(?<![\w,.])-?\s*(?:{NUM})(?:\s*[-+*/]\s*(?:{NUM}))+(?![\w])')
def _nr(s): return Fraction(s.replace('.', '').replace(',', '.'))
def _scrie(q):
    if q.denominator == 1: s = str(q.numerator)
    else:
        s = f'{float(q):.6f}'.rstrip('0').rstrip('.').replace('.', ',')
    return s
def socoteste(e):
    tok = re.findall(rf'{NUM}|[-+*/]', e.replace(' ', ''))
    if tok and tok[0] == '-': tok = ['0'] + tok
    val = [_nr(t) if t not in '+-*/' else t for t in tok]
    i = 1                                                    # intai * si /
    while i < len(val) - 1:
        if val[i] in ('*', '/'):
            if val[i] == '/' and val[i + 1] == 0: return None
            r = val[i - 1] * val[i + 1] if val[i] == '*' else val[i - 1] / val[i + 1]
            val[i - 1:i + 2] = [r]
        else: i += 2
    r = val[0]
    for j in range(1, len(val) - 1, 2): r = r + val[j + 1] if val[j] == '+' else r - val[j + 1]
    return r
def calculator(intrebare):
    """Intoarce (expresia, rezultatul ca text) sau None daca nu e o socoteala in intrebare."""
    t = intrebare
    for a, b in CUV:
        t = re.sub(rf'(?<=\d)\s*{a}\s*(?=\d)', f' {b} ', t, flags=re.I)
    m = EXPR.search(t)
    if not m: return None
    e = m.group(0).strip()
    if re.fullmatch(r'\d+(?:-\d+){2,}', e) or re.search(r'(?<![\d,.])0\d', e): return None   # data, telefon, cod
    cerut = re.search(r'\bc[âa]t(?:\s+(?:face|fac|e|este|d[ăa]|r[ăa]m[âa]ne))?\b|calcul|socot|=\s*\??\s*$', intrebare, flags=re.I)
    singur = re.fullmatch(r'[\s?=.!]*' + re.escape(e) + r'[\s?=.!]*', t.strip())
    if not (cerut or singur): return None                    # un interval (1918-1920), o data, un dosar 11/1957 nu sunt socoteli
    r = socoteste(e)
    return None if r is None else (m.group(0).strip(), _scrie(r))
if __name__ == '__main__':
    import random
    probe = [('Cât face 957 − 377?', '580'), ('cat fac 12 ori 12', '144'), ('Cât e 1.250,5 + 49,5?', '1300'), ('Cât face 7 împărțit la 2?', '3,5'),
             ('2 + 3 * 4', '14'), ('Echipa a jucat în 1956-1964 în ligă.', None), ('dosar 11/1957', None), ('Am 3 mere și 2 pere.', None), ('Pe 5 ianuarie 2027 pornim.', None), ('Kronos are 16 straturi.', None),
             ('10 : 0', None), ('Telefon 0721-555-123?', None), ('Azi e 2026-12-29.', None), ('Războiul din 1914-1918 a durat mult.', None), ('Cât face 1918-1914?', '4'), ('versiunea 3.8 e bună', None), ('100 - 30 - 20', '50')]
    ok = 0
    for q, bun in probe:
        r = calculator(q); got = r[1] if r else None; ok += got == bun
        print('DA ' if got == bun else 'NU ', repr(q), '->', r)
    rg = random.Random(1); gres = 0
    for _ in range(20000):
        a, b = rg.randint(0, 99999), rg.randint(1, 9999); op = rg.choice('+-*')
        forma = rg.choice(['Cât face {a} {o} {b}?', 'Calculează: {a}{o}{b}', '{a} {o} {b} =', 'Dacă am {a} {o} {b}, cât rămâne?'])
        lipit = '{a}{o}{b}' in forma                           # cuvintele (plus, ori) nu se scriu lipite de numere
        o = {'+': rg.choice(['+'] if lipit else ['+', 'plus']), '-': rg.choice(['-', '−'] if lipit else ['-', '−', 'minus']), '*': rg.choice(['*', 'x'] if lipit else ['*', 'ori', 'x'])}[op]
        r = calculator(forma.format(a=a, b=b, o=o))
        bun = {'+': a + b, '-': a - b, '*': a * b}[op]
        gres += (r is None or r[1] != str(bun))
    print(f'lista scurta: {ok}/{len(probe)} ; socoteli facute de program: {20000 - gres}/20000 corecte')
