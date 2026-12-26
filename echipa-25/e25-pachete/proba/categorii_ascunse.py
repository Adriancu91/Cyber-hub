# plin v9 (nota centrului 26 dec 07:07, punctul 2: „categoriile ascunse: scoate-le pe toate”): scrie src/plin_ascunse.rs
# din paginile publice „Categorie:” și „Format:” ale arhivei rowiki-20261201-pages-articles-multistream.xml.bz2
# (CC BY-SA 4.0 + GFDL). Unealtă de date, rulată o dată:
#   python3 categorii_ascunse.py <arhiva.xml.bz2> > ../pachet_kronos/src/plin_ascunse.rs
# O categorie e ascunsă dacă pagina ei are __HIDDENCAT__ sau include (direct) un format care o ascunde: cele care au
# __HIDDENCAT__ necondiționat (Categorie ascunsă, Tracking category), redirecționările spre ele, formatele care le includ
# necondiționat (Categorie cioturi, CategorieIC …, găsite pe rând), și Categorie Wikipedia / Wikipedia category cu
# hidden=da/yes. Scris de noi.
import bz2, html, re, sys, xml.etree.ElementTree as ET
ns_ = '{http://www.mediawiki.org/xml/export-0.11/}'
def nume(x):
    x = ' '.join(x.replace('_', ' ').split())
    return x[:1].upper() + x[1:]
inc = re.compile(r'(?<!\{)\{\{(?!\{)\s*(?:Format:|Template:)?([^{}|\n]+?)\s*(\||\}\})')
red_re = re.compile(r'\s*#\s*(redirect\w*|redirecționare)\s*\[\[\s*(?:Format|Template)\s*:\s*([^\]|#]+)', re.I)
tpl, cat = {}, {}
for ev, el in ET.iterparse(bz2.open(sys.argv[1]), events=('end',)):
    if el.tag != ns_ + 'page':
        continue
    ns = el.findtext(ns_ + 'ns')
    if ns in ('10', '14'):
        t = el.findtext(ns_ + 'title').split(':', 1)[1]
        tx = el.find(ns_ + 'revision/' + ns_ + 'text')
        tx = html.unescape((tx.text or '') if tx is not None else '')
        (tpl if ns == '10' else cat)[nume(t)] = tx
    el.clear()
H = {'Categorie ascunsă', 'Tracking category'}
COND = {'Categorie Wikipedia', 'Wikipedia category'}
schimbat = True
while schimbat:  # redirecționările (și redirecționările spre redirecționări)
    schimbat = False
    for t, x in tpl.items():
        m = red_re.match(x)
        if m and t not in H | COND and nume(m.group(2)) in H | COND:
            (H if nume(m.group(2)) in H else COND).add(t)
            schimbat = True
while True:  # formatele care includ necondiționat un format care ascunde (în afara lui <noinclude>)
    nou = set()
    for t, x in tpl.items():
        if t in H or red_re.match(x):
            continue
        y = re.sub(r'<noinclude>.*?(</noinclude>|$)', '', x, flags=re.S)
        if any(nume(m.group(1)) in H for m in inc.finditer(y)):
            # doar includerea pe nivelul de sus (nu într-un {{#if:…}})
            adanc, ok = 0, False
            for m in re.finditer(r'\{\{|\}\}', y):
                if m.group() == '}}':
                    adanc -= 1
                    continue
                if adanc == 0:
                    mm = inc.match(y, m.start())
                    if mm and nume(mm.group(1)) in H:
                        ok = True
                        break
                adanc += 1
            if ok:
                nou.add(t)
    if not nou:
        break
    H |= nou
asc = []
for t, x in cat.items():
    y = re.sub(r'<noinclude>.*?(</noinclude>|$)', '', x, flags=re.S)
    da = '__HIDDENCAT__' in y
    for m in inc.finditer(y):
        n = nume(m.group(1))
        if n in H or (n in COND and re.search(r'hidden\s*=\s*(da|yes|y|true|1)\b', y[m.start():m.start() + 600], re.I)):
            da = True
            break
    if da:
        asc.append(t)
asc.sort()
o = sys.stdout
o.write('//! Date pentru `plin v9` (nota centrului 26 dec 07:07, punctul 2), scrise de `../proba/categorii_ascunse.py` din\n')
o.write('//! paginile publice „Categorie:” și „Format:” ale arhivei `rowiki-20261201-pages-articles-multistream.xml.bz2`\n')
o.write('//! (CC BY-SA 4.0 + GFDL, ca date). Nu e cod: numele categoriilor pe care pagina nu le arată (ascunse), în ordinea\n')
o.write('//! octeților, pentru căutarea înjumătățită. Formatele care ascund: ' + ', '.join(sorted(H)) + '.\n')
o.write('//! Nu se scrie de mână; se reface rulând unealta pe arhivă.\n\n')
o.write('/// Categoriile ascunse (%d), fără prefixul „Categorie:”, cu prima literă mare și spațiile strânse.\n' % len(asc))
o.write('pub const ASCUNSE: &[&str] = &[\n')
for t in asc:
    o.write('    r###"%s"###,\n' % t)
o.write('];\n')
