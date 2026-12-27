# plin v5 (nota centrului 25 dec 17:17): scrie src/plin_date.rs din paginile publice „Format:” ale arhivei
# rowiki-20261201-pages-articles-multistream.xml.bz2 (CC BY-SA 4.0 + GFDL). Unealtă de date, rulată o dată:
#   python3 plin_date.py <arhiva.xml.bz2> > ../pachet_kronos/src/plin_date.rs
# Ia (1) corpul (partea care se include) al câtorva șabloane-piesă de tabel, alese de noi după numărătoare
# (casetele de succesiune, tabelele comunelor, RAN, medaliile), și (2) din paginile „Country data …” doar
# perechea nume → `alias` (numele țării afișat ca text alternativ al steagului), cu redirecționările.
import bz2, re, sys, xml.etree.ElementTree as ET
ALESE = [  # fără ÎnceputTabelRAN / SfârșitTabelRAN și Handball table start / end: rândurile lor vin din alte șabloane
        'S-start', 'S-end', 'S-bef', 'S-aft', 'S-ttl', 'S-new', 'S-inc', 'S-vac', 'S-non', 'S-break', 'S-tul',
         'S-off', 'S-ppo', 'S-hon', 'S-legal', 'S-dip', 'S-pre', 'S-mil', 'S-aca', 'S-gov', 'S-culture', 'S-ach',
         'S-sports', 'S-sta', 'S-civ', 'S-other', 'S-rel', 'S-reg', 'S-roy', 'S-par', 'S-prec',
         'Casetă succesiune', 'Cutie succesiune', 'Început casetă', 'Sfârșit casetă',
         "Début tableau des communes d'un canton français", 'End',
         'MedalTop', 'MedalBottom', 'MedalGold', 'MedalSilver', 'MedalBronze', 'OlimpicTop', 'OlimpicBottom',
         'MMA record start', 'International goals header',
         'Sfârșit tabel localități', 'Officeholder table end',
         'AchievementTable',  # v7 (eșantionul v4, „fără cap”): capul tabelelor de rezultate ale sportivilor
         # v17 (SEMNE.md §18): tabelele deschise de un șablon care nu era piesă (rândurile scrise de mână după el ieșeau
         # ca marcaj `||`); doar cele fără `#expr` / `#ifexpr` și fără HTML
         'Tabel cast', 'Awards table', 'Fb cl header', 'Fb cl footer', 'International goals collapsed header',
         'ÎnceputTabelRamsar', 'Monarhi - table header', 'Tabel standard', 'Filmography table begin']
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
    return x.replace('<includeonly>', '').replace('</includeonly>', '').strip('\n')
def rs(s):
    assert '"###' not in s
    return 'r###"' + s + '"###'
print('//! Date pentru `plin v5` (nota centrului 25 dec 17:17), scrise de `../proba/plin_date.py` din paginile publice')
print('//! „Format:” ale arhivei `rowiki-20261201-pages-articles-multistream.xml.bz2` (CC BY-SA 4.0 + GFDL, ca date).')
print('//! Nu e cod: (1) corpul câtorva șabloane-piesă de tabel, (2) numele țării (`alias`) din paginile „Country data …”.')
print('//! Nu se scrie de mână; se refac rulând unealta pe arhivă.\n')
piese = []
for n in ALESE:
    b = sab.get(tinta(n))
    if b is None:
        continue
    piese.append((n, corp(b)))
# v15 (SEMNE.md §16): listele planetelor minore (1.150 de pagini). Din aceste trei pagini luăm doar partea de tabel: fraza
# de navigare cu {{PAGENAME}}, căsuța de căutare, navigatorul (cere #expr) și categoria puse de șablon nu sunt text de articol
TAIATE = [
    ('Lista planetelor minore/header1', lambda x: x[x.index('\n{|') + 1:]),
    ('Lista planetelor minore/Ajutor', lambda x: re.match(r'\s*(\{\{Lista planetelor minore/footer\}\})', x).group(1)),
    ('Lista planetelor minore/footer', lambda x: x),
]
for n, taie in TAIATE:
    piese.append((n, taie(corp(sab[tinta(n)]))))
alias = {a: tinta(a) for a in red if tinta(a) in [p[0] for p in piese]}
print('/// (numele șablonului, corpul inclus); numele cu prima literă mare, ca la [`crate::plin::nume`]')
print('pub const PIESE: &[(&str, &str)] = &[')
for n, b in piese:
    print('    (%s, %s),' % (rs(n), rs(b)))
print('];\n')
print('/// redirecționări spre șabloanele din [`PIESE`] (nume → țintă)')
print('pub const PIESE_ALIAS: &[(&str, &str)] = &[')
for a in sorted(alias):
    if a != alias[a]:
        print('    (%s, %s),' % (rs(a), rs(alias[a])))
print('];\n')
tari = {}
for t, x in sab.items():
    if t.startswith('Country data '):
        m = re.search(r'\|\s*alias\s*=\s*([^\n|{}\[\]<]*)\n', x)
        if m and m.group(1).strip():
            tari[t[len('Country data '):]] = m.group(1).strip()
for t in red:
    if t.startswith('Country data '):
        z = tinta(t)
        if z.startswith('Country data ') and z[len('Country data '):] in tari:
            tari.setdefault(t[len('Country data '):], tari[z[len('Country data '):]])
# (3) numele șabloanelor care scriu rânduri de tabel (corpul începe cu `|-`, `|` sau `!`) și nu sunt printre piese:
# un tabel făcut din piese care le are înăuntru nu se poate desface întreg fără ele, deci rămâne ca la v4
randuri = set()
for t, x in sab.items():
    b = corp(x).strip()
    if (b.startswith('|') or b.startswith('!')) and t not in [p[0] for p in piese]:
        randuri.add(t)
for t in red:
    if tinta(t) in randuri:
        randuri.add(t)
print('/// șabloanele care scriu rânduri de tabel și nu sunt în [`PIESE`], sortate după octeți')
print('pub const RANDURI: &[&str] = &[')
for k in sorted(randuri, key=lambda s: s.encode()):
    print('    %s,' % rs(k))
print('];\n')
print('/// „Country data <cheie>” → `alias` (numele țării), sortat după cheie (octeți), pentru căutarea binară')
print('pub const TARI: &[(&str, &str)] = &[')
for k in sorted(tari, key=lambda s: s.encode()):
    print('    (%s, %s),' % (rs(k), rs(tari[k])))
print('];')
print('%d piese, %d redirecționări de piese, %d șabloane de rânduri, %d chei de țară' % (len(piese), len(alias), len(randuri), len(tari)), file=sys.stderr)
