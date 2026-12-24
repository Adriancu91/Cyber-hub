# Martor (doar pentru proba a doua, B5/I24): curatarea-martor + regulile 1-8 din rafturi/discutii.md par. 3,
# cu regula 5 schimbata dupa I24 (centrul, 22:07). Scris de sesiunea biblioteca, 24 dec 2026. Python standard.
import re,html,json,random,sys
TS=r'\d{1,2}:\d{2}, \d{1,2} [A-Z][a-z]+ \d{4} \(UTC\)'
USR=r'\[\[(?:User|User talk|Special:Contributions)(?:/|:)([^\]|/#]+)[^\]]*\]\]'
MED=re.compile(r"\b(mg|milligrams?|dose|doses|dosage|overdos\w*|prescri\w+|medication\w*|my doctor|your doctor|"
               r"pills?|tablets?|ibuprofen|paracetamol|acetaminophen|aspirin|opioid\w*|antibiotic\w*|antidepressant\w*)\b",re.I)
QUOTE_INTRO=re.compile(r'\b(says|said|writes|wrote|states|reads)\s*:\s*$',re.I)
def words(s): return len(re.findall(r"[A-Za-z0-9']+",s))
def users(t): return set(u.strip().replace('_',' ') for u in re.findall(USR,t))
def baza(b,desk,stat):
    b=re.sub(r'<!--.*?-->','',b,flags=re.S)
    b=re.sub(r'<small[^>]*>.*?</small>','',b,flags=re.S)
    # R5 (I24): citate lungi in <blockquote>/{{quote}}/{{talkquote}}/{{tq}} -> scoase daca > 2 propozitii sau > 50 de cuvinte
    def q(m):
        s=m.group(0); inner=re.sub(r'<[^>]+>|\{\{[^|]*\||\}\}','',s)
        n=len(re.findall(r'[.!?](\s|$)',inner))
        if words(inner)>50 or n>2: stat['citat']+=1; stat['citat_cuv']+=words(inner); return ' '
        return inner
    b=re.sub(r'<blockquote>.*?</blockquote>',q,b,flags=re.S|re.I)
    b=re.sub(r'\{\{\s*(?:quote|talkquote|tq|quotation|blockquote|cquote)\s*\|[^{}]*\}\}',q,b,flags=re.I)
    # R1: semnatura cu tot ce urmeaza pana la capatul randului
    b=re.sub(r'[-–—~ ]*\[\[(?:User|User talk|Special:Contributions)[^\n]*','',b)
    b=re.sub(r'[^\n]*'+TS+r'[^\n]*',lambda m: re.sub(r'\s*\S*\s*\(?'+TS+r'.*$','',m.group(0)),b)
    b=re.sub(r'\{\{[^{}]*\}\}','',b); b=re.sub(r'\{\{[^{}]*\}\}','',b)
    b=re.sub(r'\[\[(?:File|Image|Category):[^\]]*\]\]','',b,flags=re.I)
    b=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',b)
    b=re.sub(r'\[https?://\S+ ([^\]]+)\]',r'\1',b)
    b=re.sub(r'\[https?://\S+\]','[link]',b)
    b=re.sub(r'\[?https?://\S+','',b)          # R3: legaturi rupte / goale
    b=re.sub(r'<[^>]+>','',b)
    b=re.sub(r"'''?","",b)
    lines=b.split('\n'); out=[]; i=0
    while i<len(lines):
        L=lines[i]
        if L.startswith(' ') and desk!='Computing':   # R4: blocuri cu spatiu in fata (desene, cod)
            stat['bloc']+=1
            while i<len(lines) and lines[i].startswith(' '): i+=1
            continue
        s=L.strip(' :*#')
        s=re.sub(r'^(←|\+|--|—)\s*','',s)
        if re.fullmatch(r'(Anonymous|anon)[ ,.]*.*\d{4}.*',s,re.I): i+=1; continue  # R1
        # R5 (I24): paragraf-citat intre ghilimele de peste 50 de cuvinte, sau dupa "says:" pe randul dinainte
        if (re.fullmatch(r'["“].{0,}["”]\.?',s) and words(s)>50) or (out and QUOTE_INTRO.search(out[-1]) and words(s)>50):
            stat['citat']+=1; stat['citat_cuv']+=words(s); i+=1; continue
        out.append(L); i+=1
    return '\n'.join(x for x in out if x.strip())
def fire(page):
    t=html.unescape(page)
    U=users(t)
    parts=re.split(r'(?m)^==([^=].*?)==\s*$',t)
    res=[]
    for k in range(1,len(parts)-1,2):
        res.append((parts[k].strip(),parts[k+1]))
    return U,res
def judeca(title,body,desk,U):
    stat={'citat':0,'citat_cuv':0,'bloc':0}
    spk=users(body); n_sig=len(re.findall(TS,body))
    c=baza(body,desk,stat)
    # R2: rand de un singur cuvant = nume din semnatura -> scos; numele ramase in fraza -> <NUME>
    ls=[l for l in c.split('\n') if l.strip(' :*#') not in U]
    c='\n'.join(ls); nume=0
    for u in sorted(U,key=len,reverse=True):
        if len(u)>=3 and re.search(r'\b'+re.escape(u)+r'\b',c):
            nume+=len(re.findall(r'\b'+re.escape(u)+r'\b',c)); c=re.sub(r'\b'+re.escape(u)+r'\b','<NUME>',c)
    motiv=[]
    blocks=[l for l in c.split('\n') if l.strip()]
    first=blocks[0] if blocks else ''
    if len(spk)<2 and n_sig<2: motiv.append('R8-un-vorbitor')
    if not any(words(l)>20 for l in blocks[1:]): motiv.append('R8-fara-raspuns-lung')
    if words(first)<8 or ('[link]' in first and words(first)<15): motiv.append('R6-RUPT')
    if desk in ('Science','Humanities','Miscellaneous') and MED.search(c): motiv.append('R7-medical')
    if stat['citat'] and (words(c)<60 or stat['citat_cuv']>words(c)): motiv.append('R5-fara-inteles')
    return c,motiv,stat,nume
if __name__=='__main__':
    S=json.load(open(sys.argv[1])); allt=[]
    for title,page in S.items():
        desk=title.split('/')[2]; U,fs=fire(page)
        for i,(h,b) in enumerate(fs,1): allt.append((title,desk,i,h,b,U))
    print('fire in pagini:',len(allt),file=sys.stderr)
    rez=[]
    for title,desk,i,h,b,U in allt:
        c,m,st,nu=judeca(h,b,desk,U); rez.append((title,i,h,c,m,st,nu))
    keep=[r for r in rez if not r[4]]
    from collections import Counter
    print('opriti de reguli:',Counter(x for r in rez for x in r[4]),file=sys.stderr)
    print('trec:',len(keep),'cuvinte',sum(words(r[3]) for r in keep),file=sys.stderr)
    print('citate scoase:',sum(r[5]['citat'] for r in rez),'blocuri:',sum(r[5]['bloc'] for r in rez),
          'nume inlocuite:',sum(r[6] for r in rez),file=sys.stderr)
    random.seed(20261225); pick=random.sample(keep,min(30,len(keep)))
    json.dump([dict(pagina=r[0],sectiune=r[1],titlu=r[2],text=r[3],citate=r[5]['citat'],nume=r[6]) for r in pick],
              open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
    json.dump([dict(pagina=r[0],sectiune=r[1],motiv=r[4],citate=r[5]['citat']) for r in rez],open(sys.argv[2]+'.toate','w'))
