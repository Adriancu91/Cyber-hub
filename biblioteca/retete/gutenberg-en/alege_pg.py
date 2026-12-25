# MARTOR (Python), rulat o singura data peste catalogul pg_catalog.csv; lista ramasa e fixa in RETETA-RATIUNE.md.
# Folosire: python3 -I alege_pg.py pg_catalog.csv > alese.tsv
# martor: alegerea cartilor Gutenberg pentru raftul "rationament si planificare (en, vechi)"
import csv,re,sys
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8')))
SUBJ=re.compile(r'^(Logic\b|Reasoning\b|Judgment \(Logic\)|Induction \(Logic\)|Thought and thinking\b|Critical thinking\b|Problem solving\b|Decision making\b|Puzzles\b|Mathematical recreations\b|Management\b|Industrial management\b)')
BAD=re.compile(r'fiction|Drama|Theosophy|Religious aspects',re.I)
PRAG=1955
ales=[];afara=[]
for r in rows:
    if r['Language']!='en' or r['Type']!='Text': continue
    ss=[s.strip() for s in r['Subjects'].split(';')]
    if not any(SUBJ.match(s) and not BAD.search(s) for s in ss): continue
    if all(BAD.search(s) for s in ss if SUBJ.match(s)): continue
    pers=[p.strip() for p in r['Authors'].split(';') if p.strip()]
    motiv=None
    if not pers: motiv='fara-autor'
    for p in pers:
        if 'Illustrator' in p: continue
        if p.startswith('Anonymous'): motiv='anonim'; break
        m=re.search(r'(\d{3,4})\??(?: BCE)?-(\d{3,4})?\??( BCE)?',p)
        if not m: motiv='fara-ani:'+p[:40]; break
        if m.group(2) is None: motiv='moarte-necunoscuta:'+p[:40]; break
        d=int(m.group(2)); 
        if m.group(3): d=-d
        if d>PRAG: motiv='mort-dupa-1955:'+p[:40]; break
    if motiv is None and r['Issued']>'2022-12-31': motiv='pus-dupa-2022:'+r['Issued']
    (afara if motiv else ales).append((r['Text#'],r['Title'].replace('\n',' ')[:70],motiv))
for a in ales: print('ALES',a[0],a[1],sep='\t')
for a in afara: print('AFARA',a[0],a[1],a[2],sep='\t')
print(len(ales),len(afara),file=sys.stderr)
