# Proba A-1: materialul pentru "acelasi Kronos, cu lista scurta si fara ea".
# Iese un fisier jsonl: intrebarea, raspunsul bun, cheile, lista scurta (cautare simpla), lista cu tevile invatate, pasaje la intamplare (control).
import sys; sys.argv=['x','3','7']
src=open('/home/claude/sim/cod/pas3.py').read().split("# tevi cuvant -> pasaj")[0].replace("sys.argv=['x','3','7']","")
exec(src)
import json, hashlib
rawf=[e for e in raw if e.get('fel')=='chat_fapt']
F=[]
for e in rawf:
    k=e['cheie'] if isinstance(e['cheie'],list) else [e['cheie']]; g=gold_of(e.get('subiect',''),k)
    if g is not None: F.append((e,g))
rnd=random.Random(31); rnd.shuffle(F); h=len(F)//2; seen,unseen=F[:h],F[h:]
# tevi cuvant -> cuvant? aici folosim varianta cea mai buna din proba 1: tevi invatate cuvant->pasaj nu se pot pe subiecte nevazute;
# de aceea lista "invatata" = cautarea simpla + tevile cuvant->cuvant invatate pe jumatatea vazuta (aceeasi regula ca in pas2).
def bm(qs): return run(qs,mode='bm25')
idx_s=bm([e['intrebare'] for e,_ in unseen])
try:
    Wl=invata([(e['intrebare'],g) for e,g in seen]); idx_l=run([e['intrebare'] for e,_ in unseen],mode='tevi',W=Wl)
except Exception as ex:
    print('fara lista invatata:',repr(ex)[:200]); idx_l=None
def pas(d,lim=300):
    t=docs[d]; t=t if isinstance(t,str) else ' '.join(t)
    return t[:lim].rsplit(' ',1)[0] if len(t)>lim else t
N_=len(docs); out=[]; hit1=hit3=0; hl3=0
for i,(e,g) in enumerate(unseen):
    r=[int(x) for x in idx_s[i][:3]]; hit1+=(r[0]==g); hit3+=(g in r)
    rr=[]
    while len(rr)<3:
        d=rnd.randrange(N_)
        if d!=g and d not in r: rr.append(d)
    o={'id':e['id'],'tip':e.get('tip',''),'intrebare':e['intrebare'],'raspuns':e['raspuns'],'cheie':e['cheie'],
       'lista':[pas(d) for d in r],'lista_are_pasajul_bun':g in r,'pasajul_bun_pe_locul_1':r[0]==g,
       'control_intamplare':[pas(d) for d in rr],'pasajul_bun':pas(g)}
    if idx_l is not None:
        l=[int(x) for x in idx_l[i][:3]]; o['lista_invatata']=[pas(d) for d in l]; o['lista_invatata_are_pasajul_bun']=g in l; hl3+=(g in l)
    out.append(o)
p='/home/claude/sim/proba3_intrebari.jsonl'
with open(p,'w') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
n=len(out); print('intrebari:',n,'| lista simpla: pasajul bun in primele 3',f'{100*hit3/n:.1f} %','locul 1',f'{100*hit1/n:.1f} %','| invatata primele 3',f'{100*hl3/n:.1f} %' if idx_l is not None else '-')
print('octeti',len(open(p,'rb').read()),'sha256',hashlib.sha256(open(p,'rb').read()).hexdigest())
print(json.dumps(out[0],ensure_ascii=False)[:1500])
