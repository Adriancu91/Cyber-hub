# MARTOR (Python), 25 dec 2026: pune pe rafturi cartile Gutenberg in engleza care trec regula celor 70 de ani si taietura 2022,
# dupa clasa de biblioteca (LoCC) si subiectele (LCSH) din catalogul lor, cu potrivirea din biblioteca/potrivire/gutenberg_en.tsv.
# Folosire: python3 -I rafturi_en.py pg_catalog.csv gutenberg_en.tsv [lista.tsv]
#   tipareste numaratorile pe raft; daca e dat lista.tsv, scrie acolo "Text#<TAB>raft<TAB>anul-mortii-celui-mai-tarziu" (fara titluri, fara text).
# O clasa de doua litere fara rand in potrivire se ia dupa prima litera (sistemul LoCC e ierarhic), afara de P*.
# Regula de trecere (oamenii cartii, taietura) e aceeasi ca in numara_en.py; o carte trece doar daca acolo e "TRECE-si-pus-pana-la-2022".
import csv, re, sys, collections

LIMBI = {'PB', 'PC', 'PD', 'PF', 'PM', 'P', 'PE'}          # clase de limba, nu de literatura
SCRIS_NU = ('fiction', '-- history', '-- sources', '-- anecdotes', '-- humor')   # proba 2: scrisorile Paston (izvoare istorice), anecdote
TRADUSE = {'PA', 'PG', 'PH', 'PJ', 'PK', 'PL', 'PQ', 'PT'}  # literaturi din alte limbi: in engleza sunt traduceri

def oameni(autori):
    """('trece'|motiv, are_traducator, anul_mortii_maxim) — ca numara_en.py."""
    a = [x.strip() for x in autori.split(';') if x.strip()]
    if not a: return 'fara-nume', False, None
    if all(re.match(r'^(Anonymous|Various|Unknown)', x) for x in a): return 'anonim-sau-diversi', False, None
    stare, trad, maxim = 'trece', False, None
    for x in a:
        rol = re.findall(r'\[([^\]]+)\]', x)
        if 'Translator' in rol: trad = True
        if re.match(r'^(Anonymous|Various|Unknown)', x) or 'Illustrator' in rol: continue
        m = re.search(r'(?:(\d{1,4})\??\s*(BCE)?\s*|,\s*)-\s*(\d{1,4})\??\s*(BCE)?', x)
        if m:
            moarte = -int(m.group(3)) if m.group(4) else int(m.group(3))
            if moarte > 1955: return 'mort-dupa-1955', trad, None
            maxim = moarte if maxim is None else max(maxim, moarte)
            continue
        if re.search(r'(\d{1,4})\s*(BCE)?\s*-\s*(\[|$)', x): stare = 'in-viata-sau-moarte-nescrisa' if stare == 'trece' else stare; continue
        if re.search(r'active|fl\.|century', x): stare = 'doar-activ' if stare == 'trece' else stare; continue
        stare = 'fara-ani' if stare == 'trece' else stare
    return stare, trad, maxim

def citeste_potrivirea(cale):
    reguli = collections.defaultdict(list); clase = {}
    for linie in open(cale, encoding='utf-8'):
        if linie.startswith('#') or not linie.strip(): continue
        raft, fel, val = linie.rstrip('\n').split('\t')
        if fel == 'clasa': clase.setdefault(val, raft)
        else: reguli[fel].append((raft, val.lower()))
    return reguli, clase

def raftul(r, reguli, clase, trad):
    subiecte = [s.strip().lower() for s in r['Subjects'].split(';') if s.strip()]
    def cauta(fel):
        for raft, val in reguli[fel]:
            if fel == 'scris':                                # treapta 7: subiectul incepe cu valoarea, fara romane
                if any(s.startswith(val) and not any(z in s for z in SCRIS_NU) for s in subiecte): return raft
            elif any(val in s for s in subiecte): return raft
        return None
    for fel in ('afara', 'semn'):
        x = cauta(fel)
        if x: return x
    loc = [x.strip() for x in r['LoCC'].split(';') if x.strip()]
    if not trad and (any(c in TRADUSE for c in loc[:1]) or any('translations into english' in s for s in subiecte)):
        return 'AFARA-traducator-nescris'                   # HOTARARI, e25-p 3: traducere fara traducator scris -> afara
    x = cauta('scris')
    if x: return x
    for c in loc:
        if c not in clase and c[:1] in clase and not c.startswith('P'): c = c[:1]   # subclasa nescrisa -> clasa ei (DA -> D, HV -> H)
        if c in clase:
            raft = clase[c]
            if c in LIMBI - {'P', 'PE'} and not any('language' in s for s in subiecte):   # PB-PM au si literaturi mici (proba 11: Mistral)
                c, raft = 'PH', 't11-literatura-tradusa'
                if not trad: return 'AFARA-traducator-nescris'
            if c.startswith('P') and c not in LIMBI:          # literatura: forma, dupa subiect
                forma = cauta('forma')
                if forma == 't11-literatura-copii' or forma == 't11-jocuri-umor': return forma
                baza = 't11-literatura-tradusa' if raft == 't11-literatura-tradusa' else 't11-literatura'
                if forma: return baza + forma[len('t11-literatura'):]
                return baza + ('-proza' if c == 'PZ' else '-alte')
            return raft
    return 'FARA-raft' if loc else 'FARA-clasa'

def main():
    reguli, clase = citeste_potrivirea(sys.argv[2])
    num = collections.Counter(); lista = []
    with open(sys.argv[1], newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['Type'] != 'Text' or r['Language'].strip() != 'en': continue
            stare, trad, maxim = oameni(r['Authors'])
            if stare != 'trece' or r['Issued'] > '2022-12-31': continue
            raft = raftul(r, reguli, clase, trad)
            num[raft] += 1; num['TOTAL'] += 1
            lista.append((int(r['Text#']), raft, '' if maxim is None else str(maxim)))
    for k in sorted(num): print(f'{k}\t{num[k]}')
    if len(sys.argv) > 3:
        with open(sys.argv[3], 'w', encoding='utf-8') as o:
            for t in sorted(lista): o.write('\t'.join(map(str, t)) + '\n')

main()
