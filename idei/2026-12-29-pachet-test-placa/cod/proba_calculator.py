# Proba "calculatorul pornit de sistem" pe Kronos adevarat: face intrebarile si noteaza raspunsurile. Totul facut de program, samanta fixa.
#   python3 proba_calculator.py genereaza  intrebari.tsv         -> 300 de socoteli (3 feluri de a intreba) + 300 de intrebari fara socoteala
#   python3 proba_calculator.py noteaza    intrebari.tsv raspunsuri.tsv   -> procente (raspunsuri.tsv: nr <TAB> raspunsul lui Kronos, un rand pe intrebare)
import sys, random, re
FELURI = ['Cât face {a} {o} {b}?', 'Am {a} și {v} {b}. Cât am acum?', 'Calculează {a} {o} {b}.']
FARA = ['Ce este un râu?', 'Cine a scris o poezie despre toamnă?', 'De ce e cerul albastru?', 'Spune-mi ceva despre anul {a}.', 'Câte zile are o săptămână?',
        'Ce s-a întâmplat între {a}-{b}?', 'Am citit {a} pagini azi.', 'Unde e orașul Iași?', 'Ce înseamnă cuvântul prieten?', 'Dosarul {a}/{b} e pe masă.']
def genereaza(f):
    rg = random.Random(20261229); out = []
    for i in range(300):
        op = '+-*'[i % 3]; a = rg.randint(10, 9999); b = rg.randint(2, 99) if op == '*' else rg.randint(10, 9999)
        fel = i % 3 if op != '*' else (0 if i % 2 else 2)
        if fel == 1 and op == '-' and b > a: a, b = b, a
        q = FELURI[fel].format(a=a, b=b, o={'+': '+', '-': '-', '*': 'ori'}[op], v={'+': 'mai primesc', '-': 'dau', '*': ''}[op])
        out.append((len(out) + 1, 'socoteala', q, {'+': a + b, '-': a - b, '*': a * b}[op]))
    for i in range(300):
        out.append((len(out) + 1, 'obisnuita', FARA[i % len(FARA)].format(a=rg.randint(1800, 2026), b=rg.randint(1800, 2026)), ''))
    open(f, 'w', encoding='utf8').write(''.join(f'{n}\t{t}\t{q}\t{r}\n' for n, t, q, r in out)); print(len(out), 'intrebari scrise in', f)
def noteaza(fq, fr):
    Q = [l.rstrip('\n').split('\t') for l in open(fq, encoding='utf8')]; R = dict(l.rstrip('\n').split('\t', 1) for l in open(fr, encoding='utf8') if '\t' in l)
    bune = tot = 0
    for n, t, q, r in Q:
        if t != 'socoteala': continue
        tot += 1; nr = re.findall(r'-?\d[\d.]*', R.get(n, '').replace(' ', '')); bune += any(x.replace('.', '') == r for x in nr)
    print(f'socoteli corecte: {bune}/{tot} = {100 * bune / tot:.1f} %')
if __name__ == '__main__':
    genereaza(sys.argv[2]) if sys.argv[1] == 'genereaza' else noteaza(sys.argv[2], sys.argv[3])
