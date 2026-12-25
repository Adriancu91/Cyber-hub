# martor de PROBA (nu reteta): scris de sesiunea biblioteca, 25 dec 2026. Foloseste pdftotext (poppler) doar ca unealta de masurare in afara hub-ului.
# Regulile FA0-FA11 sunt descrise in biblioteca/rafturi/manuale.md §7. O reteta adevarata ar cere un cititor PDF al nostru (Rust), dupa Î42.
# martor de proba v2 (nu reteta): PDF -> pdftotext (fara -layout) -> paragrafe; regulile FA0-FA10
import sys, re, json, subprocess, collections, string
NUMPAG = re.compile(r'^([ivxlc]+|\d+-\d+|\d+|[A-Z]-\d+)$')
FIG = re.compile(r'^(Figure|Table)\s+[A-Z]?\d+-\d+[A-Za-z]?\.')
FINAL = re.compile(r'[.:?!;)"”’]$')
def pagini(pdf):
    return subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
def e_titlu(l):
    # FA3: rand scurt fara semn de sfarsit = titlu de sectiune / rest de desen
    if not (len(l) < 70 and not FINAL.search(l) and len(l.split()) <= 9): return False
    mici = {'of','and','the','to','in','a','an','for','on','with','or','at','by','vs','from','into'}
    w = [x for x in l.split() if x.lower() not in mici]
    return bool(w) and sum(1 for x in w if x[:1].isupper() or not x[:1].isalpha()) / len(w) >= 0.6
def e_desen(l):
    # FA4: rand de desen/tabel: putine litere mici
    lit = sum(c.isalpha() for c in l); mici = sum(c.islower() for c in l)
    return lit == 0 or (len(l) > 3 and mici / max(1, lit) < 0.5)
def main(pdf, nume):
    pg = pagini(pdf)
    cnt = collections.Counter()
    for p in pg:
        for l in set(x.strip() for x in p.split('\n') if x.strip()):
            if len(l) < 90: cnt[l] += 1
    rep = {l for l, c in cnt.items() if c >= max(3, len(pg) * 0.2)}   # FA1 antete/subsoluri
    words = collections.Counter(re.findall(r"[a-z]+", ' '.join(pg).lower()))
    s = collections.Counter(); blocuri = []  # (pagina, text)
    glosar = False
    for i, p in enumerate(pg):
        ls = [l.strip() for l in p.split('\n')]
        if any(l in ('Glossary', 'Index', 'GLOSSARY', 'INDEX') for l in ls[:6]): glosar = True   # FA2 glosar/index
        if glosar and any(re.match(r'^Chapter \d+', l) for l in ls[:6]): glosar = False
        if glosar: s['FA2-glosar-index'] += 1; continue
        if sum(1 for l in ls if re.search(r'\.{5,}|\s\d+-\d+(,\s*\d+-\d+)+$', l)) >= 5: s['FA2-cuprins'] += 1; continue
        cur = []; incaptie = False; coada = False; ultim = ''
        def inchide():
            nonlocal cur
            if cur: blocuri.append((i + 1, cur)); cur = []
        for l in ls:
            if not l:
                inchide()
                if incaptie: coada = not FINAL.search(ultim)   # FA5b legenda neterminata: continuarea ei e tot legenda
                incaptie = False; continue
            if l in rep or NUMPAG.match(l): s['FA1-antet'] += 1; continue
            if re.match(r'^(\d{1,2}\.|[•▪–-])$', l): s['FA1-marcaj'] += 1; continue
            if FIG.match(l): inchide(); incaptie = True; coada = False; ultim = l; s['FA5-legenda'] += 1; continue
            if incaptie: ultim = l; continue
            if coada:
                if not cur and l[:1].islower(): incaptie = True; ultim = l; s['FA5-legenda'] += 1; continue
                coada = False
            if e_desen(l): s['FA4-desen'] += 1; continue
            if e_titlu(l) and (not cur or FINAL.search(cur[-1])): inchide(); s['FA3-titlu'] += 1; continue
            if re.match(r'^[A-Z][A-Za-z\-/ ]{2,40}—', l): inchide()   # FA6 definitie de pe margine = paragraf aparte
            cur.append(l)
        inchide()
    # FA7: paragraf rupt intre pagini: fara semn de sfarsit + urmatorul incepe cu litera mica
    uniti = []; deschis = None   # FA7: un bloc care incepe cu litera mica continua ultimul paragraf neterminat
    for pgn, b in blocuri:
        t = '\n'.join(b)
        if t[:1].islower():
            if deschis is not None and pgn - uniti[deschis][0] <= 1:
                uniti[deschis] = (uniti[deschis][0], uniti[deschis][1] + '\n' + t); s['FA7-unit'] += 1
                if FINAL.search(t): deschis = None
            else: s['FA7-ciot'] += 1
            continue
        uniti.append((pgn, t))
        deschis = None if FINAL.search(t) else len(uniti) - 1
    out = []
    for pgn, t in uniti:
        # FA8 cuvinte rupte la capat de rand: "straight-\nand" -> pastreaza cratima doar daca formele exista in carte
        t = re.sub(r'(\w+)-\n(\w+)', lambda m: (m.group(1) + m.group(2)) if (m.group(1) + m.group(2)).lower() in words else m.group(0).replace('\n', ''), t)
        t = re.sub(r'\s*\n\s*', ' ', t).strip()
        t = re.sub(r'\s*\[(Figures?|Tables?)\s+[^\]]{1,40}\]', '', t)      # FA9 trimiteri [Figure x-y]
        # FA10 litera cazuta (font): "fl ght" -> "flight" daca forma unita exista in carte si bucatile nu
        def lit(m):
            a, b = m.group(1), m.group(2)
            if words.get(a.lower(), 0) >= 2 or words.get(b.lower(), 0) >= 2: return m.group(0)
            for c in string.ascii_lowercase:
                if words.get((a + c + b).lower(), 0) >= 2: s['FA10-litera'] += 1; return a + c + b
            return m.group(0)
        t = re.sub(r'\b([A-Za-z]{2,}) ([a-z]{1,6})\b', lit, t)
        w = len(t.split())
        if w < 20 or not FINAL.search(t): s['FA0-scurt'] += 1; continue
        if sum(1 for x in t.split() if any(c.isdigit() for c in x)) / w > 0.25: s['FA11-tabel'] += 1; continue   # FA11 rest de tabel
        out.append({'carte': nume, 'pagina': pgn, 'text': t})
    return out, s
if __name__ == '__main__':
    tot = []
    for a in sys.argv[1:]:
        nume, pdf = a.split('=')
        o, s = main(pdf, nume)
        print(nume, 'paragrafe', len(o), 'cuvinte', sum(len(x['text'].split()) for x in o), dict(s), file=sys.stderr)
        tot += o
    for x in tot: print(json.dumps(x, ensure_ascii=False))
