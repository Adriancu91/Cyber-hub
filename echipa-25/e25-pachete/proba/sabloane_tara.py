# plin v13 (SEMNE.md §13.1 d): ce afișează șabloanele-țară cu cod (`{{FRA}}`, `{{SWE}}`, `{{ROU}}` …), citit din
# paginile publice „Format:XXX” ale arhivei rowiki-20261201-pages-articles-multistream.xml.bz2 (CC BY-SA 4.0 + GFDL).
# Unealtă de date, rulată o dată (ca plin_date.py):
#   python3 sabloane_tara.py <arhiva.xml.bz2> inventar   → numărătorile felurilor de corp (pentru SEMNE.md)
#   python3 sabloane_tara.py <arhiva.xml.bz2> rust > ../pachet_kronos/src/plin_tari_cod.rs
# Fiecare pagină „Format:” cu numele din 3 majuscule A–Z se pune într-unul din felurile de mai jos, după corpul ei
# (partea care se include). Ce nu se potrivește exact cu un fel cunoscut rămâne „necunoscut” și nu se desface.
import bz2, re, sys, collections, xml.etree.ElementTree as ET
ns_ = '{http://www.mediawiki.org/xml/export-0.11/}'
sab, red = {}, {}
for ev, el in ET.iterparse(bz2.open(sys.argv[1]), events=('end',)):
    if el.tag != ns_ + 'page':
        continue
    if el.findtext(ns_ + 'ns') == '10':
        t = el.findtext(ns_ + 'title')[len('Format:'):]
        tx = el.find(ns_ + 'revision/' + ns_ + 'text')
        tx = (tx.text or '') if tx is not None else ''
        m = re.match(r'\s*#(redirect|redirecționare)\s*\[\[\s*(?:Format|Template)\s*:\s*([^\]|#]+)', tx, re.I)
        if m:
            red[t] = m.group(2).strip().replace('_', ' ')
        else:
            sab[t] = tx
    el.clear()
def tinta(n):
    for _ in range(6):
        if n in red:
            n = red[n]
    return n
def corp(x):
    x = re.sub(r'<noinclude>.*?(</noinclude>|$)', '', x, flags=re.S)
    m = re.findall(r'<onlyinclude>(.*?)</onlyinclude>', x, flags=re.S)
    if m:
        x = ''.join(m)
    x = re.sub(r'<!--.*?-->', '', x, flags=re.S)
    return x.replace('<includeonly>', '').replace('</includeonly>', '').strip()
COD = re.compile(r'[A-Z]{3}$')
coduri = sorted(t for t in set(sab) | set(red) if COD.match(t))
corpuri = {}
for c in coduri:
    z = tinta(c)
    corpuri[c] = (z, corp(sab.get(z, '')) if z in sab else None)
if sys.argv[2] == 'inventar':
    print('pagini cu nume de 3 majuscule:', len(coduri), '(redirecționări:', sum(1 for c in coduri if c in red), ')')
    forme = collections.Counter()
    for c, (z, b) in corpuri.items():
        if b is None:
            forme['tinta lipsă'] += 1
            continue
        f = re.sub(r'\b[A-Z]{3}\b', 'XXX', b)
        f = re.sub(r'\[\[[^\]|]*\|', '[[…|', f)
        f = re.sub(r'\[\[[^\]|]*\]\]', '[[…]]', f)
        f = re.sub(r'(Fișier|File|Imagine|Image):[^|\]]*', 'F:…', f)
        forme[f[:160]] += 1
    for f, n in forme.most_common(60):
        print(n, repr(f))
    for c in sys.argv[3:]:
        print('---', c, corpuri.get(c))
# ---- felurile (regulile noastre, scrise după ce am citit corpurile; SEMNE.md §14) ----
IMG = re.compile(r'\[\[\s*(?:Fișier|Fişier|File|Imagine|Image)\s*:[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]', re.I)
def alt_imagine(b):
    # textul alternativ al imaginii steagului: ultimul parametru care nu e o opțiune de imagine
    m = IMG.search(b)
    if not m:
        return None
    ps = [p.strip() for p in m.group(0)[2:-2].split('|')[1:]]
    opt = re.compile(r'^(\d+\s*(x\d+)?\s*px|x\d+px|border|left|right|center|centru|none|frameless|thumb|mini|upright.*|link=.*|alt=.*)$', re.I)
    ps = [p for p in ps if p and not opt.match(p.replace(' ', '')) and not opt.match(p)]
    return ps[-1] if ps else None
FLAGICON = re.compile(r'\{\{\s*(?:flagicon|flag icon|steagicon)\s*\|[^{}]*\}\}', re.I)
def camp(x, k):
    m = re.search(r'\|\s*' + k + r'\s*=\s*([^\n|{}\[\]<]*)\n', x)
    return m.group(1).strip() if m and m.group(1).strip() else None
def nume_tara(cheie):
    # ce scrie `drapelțară/core`: `shortname alias`, altfel `alias` din „Country data <cheie>”
    x = sab.get(tinta('Country data ' + cheie))
    if x is None:
        return None
    return camp(x, 'shortname alias') or camp(x, 'alias')
def fel(b):
    """(fel, text): 'nume' = afișează (steagul și) numele (text = eticheta legăturii sau textul simplu de după steag);
    'drapeltara' / 'drapel' = trece prin acele șabloane (text = ce afișează ele); None = necunoscut (rămâne ca azi)"""
    if b.lstrip().startswith('#'):
        return None
    nimg = len(IMG.findall(b)) + len(FLAGICON.findall(b))
    # apelul e fără parametri: `{{{x|implicit}}}` afișează implicitul; un parametru fără implicit → necunoscut
    b = re.sub(r'\{\{\{[^{}|]*\|([^{}]*)\}\}\}', r'\1', b)
    if '{{{' in b:
        return None
    r = FLAGICON.sub('', IMG.sub('', b)).replace('&nbsp;', ' ').strip()
    m = re.fullmatch(r'\[\[\s*([^\[\]|#:]+?)\s*(?:\|\s*([^\[\]|]+?)\s*)?\]\]', r)
    if m and nimg <= 1:
        return ('nume', m.group(2) or m.group(1))
    if nimg == 1 and re.fullmatch(r"[^\W\d_][\w .'’-]*", r):
        return ('nume', r)
    m = re.fullmatch(r'\{\{\s*(drapelțară|drapelţară)\s*\|\s*([^{}|=]+?)\s*\}\}', r, re.I)
    if m and nimg == 0:
        n = nume_tara(m.group(2))
        return ('drapeltara', n) if n else None
    m = re.fullmatch(r'\{\{\s*(drapel|flag)\s*\|\s*([^{}|=]+?)\s*\}\}', r, re.I)
    if m and nimg == 0:
        return ('drapel', m.group(2))
    return None
if sys.argv[2] == 'clase':
    for n in ('Drapelțară/core', 'Drapel/core'):
        print('===', n, repr(corp(sab.get(tinta(n), ''))[:900]))
    cnt = collections.Counter()
    for c, (z, b) in corpuri.items():
        f = fel(b) if b is not None else None
        cnt[f[0] if f else None] += 1
        print(c, z, f if f else ('NECUNOSCUT', (b or '')[:120]), sep='\t')
    print(cnt, file=sys.stderr)
if sys.argv[2] == 'rust':
    print('//! Date pentru `plin v13` (`../SEMNE.md` §14), scrise de `../proba/sabloane_tara.py` din paginile publice „Format:”')
    print('//! cu nume din 3 majuscule ale arhivei `rowiki-20261201-pages-articles-multistream.xml.bz2` (CC BY-SA 4.0 + GFDL, ca date).')
    print('//! Nu e cod: codul șablonului → numele afișat de pagină. Nu se scrie de mână; se reface rulând unealta pe arhivă.\n')
    print('/// (codul, numele afișat), sortat după cod (octeți), pentru căutarea binară')
    print('pub const TARI_COD: &[(&str, &str)] = &[')
    cnt = collections.Counter()
    for c in sorted(corpuri, key=lambda s: s.encode()):
        z, b = corpuri[c]
        f = fel(b) if b is not None else None
        cnt[f[0] if f else None] += 1
        if f:
            assert '"###' not in f[1]
            print('    ("%s", r###"%s"###),' % (c, f[1]))
    print('];')
    print(cnt, file=sys.stderr)
