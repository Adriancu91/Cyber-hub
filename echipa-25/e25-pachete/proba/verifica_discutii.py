"""Proba (a) a lui `discutii` (DISCUTII.md §4): rulat în dosarul cu paginile `Wikipedia:*.wiki` (wikitext-ul paginilor
din cele 5 fluxuri, scos cu ElementTree) și cu `iesire/fire.jsonl`; caută în ieșire datele de semnătură, legăturile spre
utilizatori, șabloanele, textele goale și numele culese din legăturile spre utilizatori ale paginilor. Scrie doar
numărători și exemple scurte pe ecran (nimic în hub)."""
import json, re, glob, sys
nume=set()
for f in glob.glob('Wikipedia:*.wiki'):
    t=open(f).read()
    for m in re.finditer(r'\[\[:?(?:Utilizator|User|Discuție utilizator|Discuţie utilizator|Discuție Utilizator|User talk|Special:Contribuții|Special:Contributions|Special:Contribuţii)[:/]([^|\]#/]+)', t, re.I):
        n=m.group(1).strip().replace('_',' ')
        if len(n)>=3: nume.add(n)
fire=[json.loads(l) for l in open('iesire/fire.jsonl')]
texte=[]
for f in fire:
    texte.append(('Q',f['id'],f['intrebare']))
    for r in f['raspunsuri']: texte.append(('R',f['id'],r['text']))
ts=re.compile(r'\d{1,2} \w+ \d{4} \d{1,2}:\d{2} \([A-Z]{2,5}\)')
cnt={'data':0,'utilizator':0,'sablon':0,'gol':0,'nume':0}
ex=[]
for k,i,t in texte:
    if ts.search(t): cnt['data']+=1; ex.append(('data',i,ts.search(t).group()))
    if re.search(r'utilizator:|user:|contribu', t, re.I): cnt['utilizator']+=1; ex.append(('util',i,t[:120]))
    if '{{' in t or '}}' in t: cnt['sablon']+=1; ex.append(('sablon',i,t[:120]))
    if not t.strip(): cnt['gol']+=1
    g=[n for n in nume if re.search(r'(?<!\w)'+re.escape(n)+r'(?!\w)', t)]
    if g: cnt['nume']+=1; ex.append(('nume',i,g))
print(len(nume),'nume;', len(texte),'replici (cu intrebarile);', cnt)
for e in ex[:40]: print(e)
