"""Martorul lui `unelte/curata_mic` (doar Python standard; sesiunea biblioteca, 25 dec 2026). Rulare:
   python3 -I martor_mic.py <wikibooks|wikivoyage|wikinews> <arhiva.xml> <plin.jsonl> <wt.jsonl> <prefix>
Da <prefix>.jsonl si <prefix>.afara.tsv; pe arhivele din 1 dec 2026 iese la octet ca programul Rust."""
import sys, json, re, collections
proiect, xmlf, plinf, wtf, outp = sys.argv[1:6]
# 1. timestamps din XML
ts = {}
cur = None
with open(xmlf, encoding='utf-8') as f:
    st = 0
    for line in f:
        s = line.strip()
        if s == '<page>': st = 1; pid = None; t = None
        elif st == 1 and s.startswith('<id>') and pid is None: pid = s[4:-5]
        elif st >= 1 and s.startswith('<timestamp>'): t = s[11:-12]
        elif s == '</page>':
            if pid is not None and t is not None: ts[pid] = t
            st = 0
WT = {}
for l in open(wtf, encoding='utf-8'):
    d = json.loads(l); WT[d['id']] = d['text']
SED = str.maketrans({'\u015f':'\u0219','\u015e':'\u0218','\u0163':'\u021b','\u0162':'\u021a'})
CUV = re.compile(r'\S+')
def litere(s): return sum(1 for c in s if c.isalpha())
def titluri(wt):
    m = {}
    for ln in wt.split('\n'):
        ln = ln.strip()
        mm = re.match(r'^(=+)\s*(.*?)\s*(=+)$', ln)
        if mm and len(mm.group(1)) >= 2:
            lv = min(len(mm.group(1)), len(mm.group(3)))
            name = mm.group(2).strip().strip("'").strip()
            if name and name not in m: m[name] = lv
    return m
def categorii(wt):
    return set(x.strip() for x in re.findall(r'\[\[\s*(?:[Cc]ategorie|[Cc]ategory)\s*:\s*([^\]|]+)', wt))
LUNI = ['ianuarie','februarie','martie','aprilie','mai','iunie','iulie','august','septembrie','octombrie','noiembrie','decembrie']
def data_stire(wt):
    m = re.search(r'\{\{\s*[Bb]yline\s*\|([^}]*)\}\}', wt)
    if m:
        for part in m.group(1).split('|'):
            k, _, v = part.partition('=')
            if k.strip() == 'dată':
                v = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', v).strip()
                v = ' '.join(v.split())
                if v: return v, 'byline'
    m = re.search(r"'''([^'\n]{4,60})'''", wt[:600])
    if m:
        v = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', m.group(1)).strip()
        if any(l in v.lower() for l in LUNI) and re.search(r'\b(19|20)\d\d\b', v): return v, 'gras'
    return None, None
GRUP = ['custodi','divor','alien','minor','copil','cedo','legii 272','cod civil','pensia de întreținere']
RO = {'și','în','de','la','cu','este','pe','care','din','nu','o','un','se','sunt','sau','mai','ca','pentru'}
EN = {'the','and','of','to','is','that','for','with','are','this','it','be','by','or','as','from'}
DATE_PERSONALE = {'Ion Cîrnaț'}
SECT = {'legături externe','link-uri','linkuri','legături','surse','sursă','sursa','referințe','note','bibliografie','vezi și','vezi si','vezi','links','legături web','legături utile','legături externe/linkuri web','legături externe / referințe','știri înrudite','a se vedea și','vezi de asemenea'}
def curata(text, wt, titlu):
    text = text.translate(SED)
    cats = set(c.translate(SED) for c in categorii(wt))
    T = {k.translate(SED): v for k, v in titluri(wt).items()}
    n = collections.Counter()
    # PAGENAME: primul […] din primul rand, daca wikitext-ul are {{PAGENAME}} la inceput
    if '{{PAGENAME}}' in wt:
        a, b, c = text.partition('\n')
        if '[…]' in a: text = a.replace('[…]', titlu, 1) + b + c; n['pagename'] += 1
    out = []
    for ln in text.split('\n'):
        s = ln.rstrip()
        if s and s == s.lstrip() and (s in cats or (s.startswith('[…]') and s[3:] in cats)): n['categorie'] += 1; continue
        st = s.strip()
        if (re.match(r'^https?://\S+$', st) or re.match(r'^[a-z][a-z-]*:[A-Z][^\s:]*:\S', st)) and len(st.split()) <= 8: n['interwiki'] += 1; continue
        if st and (st.startswith('←') or st.startswith('<<') or st.endswith('→') or st.endswith('>>') or st.endswith('↑')): n['nav'] += 1; continue
        if re.search(r'\d{1,2} [A-Za-zăâîșțĂÂÎȘȚ]+\.? \d{4} \d\d:\d\d \(UTC\)\s*$', st): n['semnatura'] += 1; continue
        if st == '[…]': n['gaura_singura'] += 1; continue
        if re.match(r'^\[(Imagine|Fișier|File|Image):', st): n['rest_imagine'] += 1; continue
        if re.match(r'^[^\[\]]{1,40}\]$', st): n['rest_legatura'] += 1; continue
        if re.match(r'^(\.\.\.|…)\s*(vezi )?toate\b', st): n['nav'] += 1; continue
        if proiect == 'wikivoyage' and (('<' in st or '>' in st) and len(st.split()) <= 15 or (st.startswith('<') and st.endswith('>'))): n['loc_gol_sablon'] += 1; continue
        out.append(ln)
    lines = out
    # sectiunile de trimiteri
    out = []; taie = 0
    for ln in lines:
        st = ln.strip()
        if st in T:
            L = T[st]
            if taie and L <= taie: taie = 0
            if not taie and st.lower().rstrip(':').strip() in SECT: taie = L; n['sectiune_trimiteri'] += 1; continue
        if taie: continue
        out.append(ln)
    lines = out
    keep = [True]*len(lines); state = 0
    for i in range(len(lines)-1, -1, -1):
        s = lines[i].strip()
        if s == '': continue
        if s in T:
            L = T[s]
            if state == -1 or (state > 0 and state > L): state = L
            else: keep[i] = False; n['titlu_gol'] += 1
        elif s.endswith(':') and len(s.split()) <= 3:
            if state != -1: keep[i] = False; n['eticheta_goala'] += 1
        else: state = -1
    lines = [l for l, k in zip(lines, keep) if k]
    t = '\n'.join(lines)
    t = re.sub(r'\n{3,}', '\n\n', t).strip('\n')
    return t, n
afara = []; ies = []; numar = collections.Counter(); vazut = set()
for l in open(plinf, encoding='utf-8'):
    d = json.loads(l); i = d['id']; wt = WT[i]; tit = d['title']
    t = ts.get(i, '')
    if t > '2022-12-31T23:59:59Z': afara.append((i, 'REVIZIE_DUPA_2022')); continue
    if proiect == 'wikibooks':
        wl = wt.lower()
        if (any(g in tit.split('/')[0].lower() for g in GRUP)
                or any(any(g in c.lower() for g in GRUP) for c in categorii(wt))
                or re.search(r'(?i)\bvs\.?\s', tit)
                or any(k in wl for k in ('custodi', 'alienare', 'alienării'))
                or re.search(r'\bcedo\b', wl)):
            afara.append((i, 'GRUP_I17')); continue
        carte = tit.split('/')[0].lower()
        if carte.startswith('pagina principală'): afara.append((i, 'PAGINA_PROIECTULUI')); continue
        if carte.startswith('latex'): afara.append((i, 'COD_PIERDUT')); continue
        if tit in DATE_PERSONALE: afara.append((i, 'DATE_PERSONALE')); continue
        if any(carte.startswith(k) for k in ('medicină', 'artroplastia', 'primul ajutor', 'psihologie clinică', 'numerologie', 'poker', 'feng shui', 'ba zi')):
            afara.append((i, 'DEOPARTE_I45')); continue
    data = None
    if proiect == 'wikinews':
        if 'setimes' in wt.lower(): afara.append((i, 'PRELUARE_SETIMES')); continue
        data, fel = data_stire(wt)
        if data is None: afara.append((i, 'FARA_DATA')); continue
    text, nn = curata(d['text'], wt, tit)
    if proiect == 'wikinews':
        tl = text.lower()
        if re.search(r'\belev', tl) and re.search(r'olimpiad|concurs', tl): afara.append((i, 'MINORI_CONCURS')); continue
        if re.search(r'[\w.-]+@[\w-]+\.[\w.]+', text) or re.search(r'\b0\d{2,3}[-. ]?\d{3}[-. ]?\d{3,4}\b', text): afara.append((i, 'CONTACT')); continue
        if fel == 'byline':
            if text.startswith('[…]'): text = text[3:].lstrip(' '); numar['gaura_byline'] += 1
            if not text.startswith(data): text = data + '\n\n' + text
    cuv = [w.strip('.,;:!?()"„”«»').lower() for w in text.split()]
    ro = sum(1 for w in cuv if w in RO); en = sum(1 for w in cuv if w in EN)
    if en > ro: afara.append((i, 'ALTA_LIMBA')); continue
    if text.count('[…]') >= 5: afara.append((i, 'GAURI')); continue
    bun = sum(litere(ln) for ln in text.split('\n') if len(CUV.findall(ln)) >= 6)
    if bun < 300: afara.append((i, 'SCURT')); continue
    if text in vazut: afara.append((i, 'DUBLURA')); continue
    vazut.add(text)
    numar.update(nn)
    ies.append({'id': i, 'title': tit, 'text': text})
with open(outp + '.jsonl', 'w', encoding='utf-8') as o:
    for d in ies: o.write(json.dumps(d, ensure_ascii=False) + '\n')
with open(outp + '.afara.tsv', 'w', encoding='utf-8') as o:
    for i, m in afara: o.write(i + '\t' + m + '\n')
c = collections.Counter(m for _, m in afara)
print(proiect, 'intrate', len(ies), 'octeti', sum(len(d['text'].encode()) for d in ies), 'cuvinte', sum(len(d['text'].split()) for d in ies), dict(c), dict(numar))
