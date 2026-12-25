# MARTOR (Python), 25 dec 2026: numara cartile in engleza din catalogul Gutenberg care trec regula celor 70 de ani (HOTARARI, textele vechi).
# Folosire: python3 -I numara_en.py pg_catalog.csv   (catalogul: https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv)
import csv, re, sys, collections
c = collections.Counter(); roluri = collections.Counter(); ani_lansare = collections.Counter()
with open(sys.argv[1], newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if r['Type'] != 'Text': c['nu-text'] += 1; continue
        if r['Language'].strip() != 'en': c['alta-limba-sau-mai-multe'] += 1; continue
        c['en'] += 1
        a = [x.strip() for x in r['Authors'].split(';') if x.strip()]
        if not a: c['fara-nume'] += 1; continue
        if all(re.match(r'^(Anonymous|Various|Unknown)', x) for x in a): c['anonim-sau-diversi'] += 1; continue
        stare = 'trece'; trad = False
        for x in a:
            rol = re.findall(r'\[([^\]]+)\]', x); [roluri.update([y]) for y in rol]
            if 'Translator' in rol: trad = True
            if re.match(r'^(Anonymous|Various|Unknown)', x) or 'Illustrator' in rol: continue   # ca alege_pg.py: desenatorii nu conteaza
            m = re.search(r'(?:(\d{1,4})\??\s*(BCE)?\s*|,\s*)-\s*(\d{1,4})\??\s*(BCE)?', x)
            if m:
                moarte = -int(m.group(3)) if m.group(4) else int(m.group(3))
                if moarte > 1955: stare = 'mort-dupa-1955'; break
                continue
            m2 = re.search(r'(\d{1,4})\s*(BCE)?\s*-\s*(\[|$)', x)
            if m2: stare = 'in-viata-sau-moarte-nescrisa' if stare == 'trece' else stare; continue
            if re.search(r'active|fl\.|century', x): stare = 'doar-activ' if stare == 'trece' else stare; continue
            stare = 'fara-ani' if stare == 'trece' else stare
        c['autori:' + stare] += 1
        if trad: c['cu-traducator:' + stare] += 1
        if stare == 'trece':
            ani_lansare[r['Issued'] > '2022-12-31'] += 1
            if r['Issued'] <= '2022-12-31': c['TRECE-si-pus-pana-la-2022'] += 1
            if r['Issued'] <= '2022-12-31' and trad: c['TRECE-si-pus-pana-la-2022-cu-traducator'] += 1
print(dict(c)); print('lansate pe Gutenberg din 2023 incoace, printre cele care trec:', ani_lansare[True], 'inainte:', ani_lansare[False])
print('roluri:', roluri.most_common(8))
