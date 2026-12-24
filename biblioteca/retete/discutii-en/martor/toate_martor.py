# Martor pentru comparatia cu programul Rust `unelte/curata_refdesk`: trece TOATE firele paginilor prin
# curata_proba3.judeca + curata_proba4.f10_14 (exact ca curata_proba4.py) si le scrie pe rand, cu motivele.
# Scris de sesiunea biblioteca, 25 dec 2026. Rulare: python3 -I toate_martor.py <pagini.json> <toate.jsonl>
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import curata_proba3 as P3, curata_proba4 as P4
from collections import Counter
S=json.load(open(sys.argv[1])); o=open(sys.argv[2],'w')
for title,page in S.items():
    desk=title.split('/')[2]; U,fs=P3.fire(page)
    for i,(h,b) in enumerate(fs,1):
        c,m,st,nu=P3.judeca(h,b,desk,U)
        stat=Counter(); c=P4.f10_14(c,stat)
        if P4.IP.search(c): m=m+['R10-IP']
        o.write(json.dumps(dict(pagina=title,sectiune=i,titlu=h,motiv=m,nume=nu+stat['nume_f14'],citate=st['citat'],
                                blocuri=st['bloc'],text=c),ensure_ascii=False)+'\n')
