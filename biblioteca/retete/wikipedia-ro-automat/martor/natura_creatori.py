# Martor (doar Python standard, doar pentru proba; nu e reteta). Scris de sesiunea biblioteca, 25 dec 2026.
# Intrebarea centrului (25 dec 00:15): cioturile Natura 2000 cu "suprafata de ," sunt articole "create automat" (I13)?
# Ce face: (1) alege 10 bucati bz2 la intamplare (samanta 20261225) din arhiva rowiki-20261201, partea
# p3000001p3420611, dintre bucatile cu primul id intre 3.095.000 si 3.250.000 (seria Natura); (2) citeste jurnalul de
# creare a paginilor (pages-logging5 si 6, doar randurile <type>create</type>: titlu, ora, cont); (3) pentru fiecare
# articol din bucati spune: are o categorie "Natura 2000 in ...", are o categorie "... create automat", contul care l-a
# creat se termina in "bot", are sablonul {{dim|...}} imediat dupa "suprafata de" (ce se pierde la desfacere).
# Nu pastreaza nicio pagina in hub; in hub vin doar numaratorile. Numele conturilor nu se scriu nicaieri.
# Rulare: python3 -I natura_creatori.py <dosar>   (in dosar: indexul bzcat-uit ca idx3.txt, create5.tsv, create6.tsv)
import re, sys, random, subprocess, time, collections
D = sys.argv[1].rstrip('/') + '/'
U = 'https://dumps.wikimedia.org/rowiki/20261201/rowiki-20261201-pages-articles-multistream1.xml-p3000001p3420611.bz2'
rows = [l.rstrip('\n').split(':', 2) for l in open(D + 'idx3.txt', encoding='utf-8')]
offs = sorted({int(o) for o, i, t in rows}); first = {}
for o, i, t in rows: first.setdefault(int(o), int(i))
nxt = {o: offs[k + 1] for k, o in enumerate(offs[:-1])}
cand = [o for o in offs if 3095000 <= first[o] <= 3250000]
random.seed(20261225); pick = random.sample(cand, 10)
x = ''
for o in pick:
    subprocess.run(['curl', '-s', '-m', '60', '-r', '%d-%d' % (o, nxt[o] - 1), '-o', D + 't.bz2', U]); time.sleep(2)
    x += subprocess.run(['bzcat', D + 't.bz2'], capture_output=True, text=True).stdout
cr = {}
for f in ('create5.tsv', 'create6.tsv'):
    for l in open(D + f, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) == 3: cr.setdefault(p[0], (p[1][:7], p[2]))
pages = [p for p in re.findall(r'<page>(.*?)</page>', x, re.S) if '<ns>0</ns>' in p and '<redirect' not in p]
tab = collections.Counter(); luni = collections.Counter(); dim = 0
for p in pages:
    t = re.search(r'<title>(.*?)</title>', p).group(1).replace('&amp;', '&')
    luna, cont = cr.get(t, ('?', '?'))
    n2k = bool(re.search(r'\[\[Categorie:Natura 2000 în', p))
    cine = 'bot' if cont.lower().endswith('bot') else ('?' if cont == '?' else 'om')
    tab[(('natura' if n2k else 'altele'), cine, 'create automat' in p)] += 1
    if n2k:
        luni[luna] += 1
        if re.search(r'suprafață de \{\{dim', p): dim += 1
print('bucati:', pick); print('articole:', len(pages))
for k, v in sorted(tab.items()): print(k, v)
print('Natura, luna crearii:', sorted(luni.items())); print('Natura cu {{dim}} dupa "suprafata de":', dim)
