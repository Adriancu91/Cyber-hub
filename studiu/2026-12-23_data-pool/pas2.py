import numpy as np, scipy.sparse as sp, pickle, json, re, time, unicodedata, random, sys, ast
from sklearn.feature_extraction.text import CountVectorizer
T0=time.time()
SUF=sys.argv[1] if len(sys.argv)>1 else ''
X=sp.load_npz(f'data/X{SUF}.npz').tocsr(); titles,vocab=pickle.load(open(f'data/meta{SUF}.pkl','rb')); docs=pickle.load(open('data/docs.pkl','rb'))
N,V=X.shape
def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
tmap={}
for i,t in enumerate(titles): tmap.setdefault(norm(t),i)
df=np.asarray((X>0).sum(0)).ravel(); idf=np.log(1+(N-df+0.5)/(df+0.5)).astype(np.float32)
stop=df>0.10*N
dl=np.asarray(X.sum(1)).ravel(); avg=dl.mean(); k1,b=1.2,0.75
Xc=X.tocoo(); w=idf[Xc.col]*Xc.data*(k1+1)/(Xc.data+k1*(1-b+b*dl[Xc.row]/avg))
W=sp.csr_matrix((w.astype(np.float32),(Xc.row,Xc.col)),shape=(N,V)); Wt=W.T.tocsr()
ns=(~stop).astype(np.float32); Wn=W@sp.diags(ns)           # pasaj -> cuvinte (fara cuvintele goale)
rs=np.asarray(Wn.sum(1)).ravel(); rs[rs==0]=1; Wn=sp.diags(1/rs)@Wn; Wn=Wn.tocsr()
qv=CountVectorizer(lowercase=True, strip_accents='unicode', token_pattern=r'\b[a-z0-9]{1,6}', vocabulary=vocab, binary=True, dtype=np.float32)
inv=[None]*V
for k,v in vocab.items(): inv[v]=k
def qmat(qs):
    Q=qv.transform(qs).tocsr(); return (Q@sp.diags(ns)).tocsr()
def topk_rows(D,k):
    idx=np.argpartition(-D,k,axis=1)[:,:k]; val=np.take_along_axis(D,idx,1); o=np.argsort(-val,1)
    return np.take_along_axis(idx,o,1), np.take_along_axis(val,o,1)
def sparse_top(M,k):   # pastreaza primele k pe rand intr-o matrice rara
    M=M.tocsr(); rows=[];cols=[];vals=[]
    for i in range(M.shape[0]):
        s,e=M.indptr[i],M.indptr[i+1]; d=M.data[s:e]; c=M.indices[s:e]
        if len(d)>k: j=np.argpartition(-d,k)[:k]; d=d[j]; c=c[j]
        t=d.sum()
        if t>0: rows+= [i]*len(d); cols+=list(c); vals+=list(d/t)
    return sp.csr_matrix((vals,(rows,cols)),shape=M.shape,dtype=np.float32)
def run(qs, mode='bm25', E=None, gamma=1.0, beta=0.3, alpha=0.5, rounds=2, M=30, K=10, B=100, top=3):
    out=[]
    for s in range(0,len(qs),B):
        Q=qmat(qs[s:s+B]); nq=np.asarray(Q.sum(1)).ravel(); nq[nq==0]=1
        Q0=Q if E is None else (Q+gamma*(Q@E)).tocsr()
        S0=(Q0@Wt).toarray(); S=S0
        if mode=='flux':
            m0=S0.max(1,keepdims=True); m0[m0==0]=1
            for r in range(rounds):
                idx,val=topk_rows(S,M); val=np.maximum(val,0); val=val/np.maximum(val.sum(1,keepdims=True),1e-9)
                P=sp.csr_matrix((val.ravel(),(np.repeat(np.arange(len(idx)),M),idx.ravel())),shape=(len(idx),N))
                Wd=sparse_top(P@Wn,K)                               # apa ajunge din pasaje in cuvinte; sortare, raman primele K
                Q2=(Q0+sp.diags(beta*nq)@Wd).tocsr()
                S1=(Q2@Wt).toarray(); m1=S1.max(1,keepdims=True); m1[m1==0]=1
                S=(1-alpha)*S0/m0+alpha*S1/m1                         # amortizare
        idx,_=topk_rows(S,top); out.append(idx)
    return np.vstack(out)
def keyhit(idx,keys):
    h=0
    for row,ks in zip(idx,keys):
        ks=[norm(str(k)) for k in ks if str(k).strip()]
        if ks and any(all(k in norm(docs[d]) for k in ks) for d in row): h+=1
    return h
def score(idx,gold,keys):
    a=sum(1 for row,g in zip(idx,gold) if g in row); a1=sum(1 for row,g in zip(idx,gold) if g==row[0])
    return a, a1, keyhit(idx,keys)
# ---- intrebarile
import collections
pref=collections.defaultdict(list)
for i,t in enumerate(titles):
    n_=norm(t); pref[re.split(r',| \(',n_)[0].strip()].append(i)
def gold_of(subj,keys):
    s=norm(subj)
    if s in tmap and all(norm(str(k)) in norm(docs[tmap[s]]) for k in keys): return tmap[s]
    c=[i for i in pref.get(s,[]) if all(norm(str(k)) in norm(docs[i]) for k in keys)]
    if len(c)==1: return c[0]
    return tmap.get(s) if s in tmap and not c else None
raw=[json.loads(l) for l in open('/home/claude/cyberspace/docs/conversatie/ec1/conv_tinut_deoparte.jsonl',encoding='utf-8')]
ec=[]
for e in raw:
    if e.get('fel')!='chat_fapt': continue
    k=e['cheie'] if isinstance(e['cheie'],list) else [e['cheie']]; g=gold_of(e.get('subiect',''),k)
    if g is not None: ec.append((e['intrebare'],g,k,e.get('tip','')))
print('ec1 fapte cu articol gasit:',len(ec),'din 600',flush=True)
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 2216
random.Random(SEED).shuffle(ec); half=len(ec)//2; tr,te=ec[:half],ec[half:]
tn=json.load(open('/home/claude/cyberspace/docs/conversatie/examen_tipuri_noi.json',encoding='utf-8'))
tn=[v for v in tn.values() if isinstance(v,list) and v and isinstance(v[0],dict) and 'intrebare' in v[0]][0]
def kl(c):
    try: c=ast.literal_eval(c) if isinstance(c,str) and c.startswith('[') else c
    except Exception: pass
    return c if isinstance(c,list) else [c]
tn=[(e['intrebare'],gold_of(e['subiect'],[]),kl(e.get('cheie',e.get('raspuns',''))),e.get('tip','')) for e in tn]; tn=[x for x in tn if x[1] is not None]
print('tipuri noi cu articol gasit:',len(tn),flush=True)
REZ={}
def ev(name,S,**kw):
    idx=run([q for q,_,_,_ in S],**kw); a,a1,k=score(idx,[g for _,g,_,_ in S],[k for _,_,k,_ in S]); n=len(S)
    REZ[name]=(round(100*a/n,1),round(100*a1/n,1),round(100*k/n,1),n)
    print(f'{name:38s} articol in primele 3: {a:4d}/{n} = {100*a/n:5.1f} % | pe locul 1: {100*a1/n:5.1f} % | cheia in primele 3: {100*k/n:5.1f} %',flush=True); return a,idx
orac=sum(1 for q,g,k,_ in te if all(norm(str(x)) in norm(docs[g]) for x in k))
print(f'plafon: cheia e in pasajul bun la {orac}/{len(te)} = {100*orac/len(te):.1f} % din intrebarile nevazute',flush=True)
ev('V0 cautarea simpla (nevazute)',te,mode='bm25'); print('  timp',round(time.time()-T0),'s',flush=True)
# ---- reglaj pe o bucata din ANTRENARE (nu pe nevazute)
nd=len(tr)//4; dev=tr[-nd:]; best=None
for rounds in (1,2):
    for beta in (0.15,0.4):
        a,_=ev(f'  reglaj flux r={rounds} beta={beta}',dev,mode='flux',rounds=rounds,beta=beta)
        if best is None or a>best[0]: best=(a,rounds,beta)
a0,_=ev('  reglaj: cautarea simpla pe aceeasi bucata',dev,mode='bm25')
_,R,BETA=best; print('ales: rounds',R,'beta',BETA,flush=True)
ev('V1 fluxul fara invatare (nevazute)',te,mode='flux',rounds=R,beta=BETA); print('  timp',round(time.time()-T0),'s',flush=True)
ev('V0 cautarea simpla (tipuri noi)',tn,mode='bm25'); ev('V1 fluxul fara invatare (tipuri noi)',tn,mode='flux',rounds=R,beta=BETA)
# ---- invatarea in graf: tevi cuvant -> cuvant, din teste
from collections import Counter
pos=Counter(); neg=Counter(); na=Counter(); gb=Counter(); ng=0
def terms_doc(d): 
    r=X.indices[X.indptr[d]:X.indptr[d+1]]; return [t for t in r if not stop[t]]
def build_E(minc=3,lift=0.15,cap=10):
    rows=[];cols=[];vals=[]; per={}
    for (a,b),c in pos.items():
        if c<minc: continue
        p=(c-neg.get((a,b),0))/na[a]; base=gb[b]/max(ng,1)
        if p-base>lift: per.setdefault(a,[]).append((p-base,b))
    for a,l in per.items():
        l=sorted(l,reverse=True)[:cap]; t=sum(x for x,_ in l); 
        for x,b_ in l: rows.append(a);cols.append(b_);vals.append(x/max(t,1.0))
    return sp.csr_matrix((vals,(rows,cols)),shape=(V,V),dtype=np.float32), per
def learn(chunk,E,gamma):
    global ng
    idx=run([q for q,_,_,_ in chunk],mode='flux',rounds=R,beta=BETA,E=E,gamma=gamma)
    Q=qmat([q for q,_,_,_ in chunk])
    for i,(q,g,k,_) in enumerate(chunk):
        A=Q.indices[Q.indptr[i]:Q.indptr[i+1]]; Bg=set(terms_doc(g)); ng+=1
        for b_ in Bg: gb[b_]+=1
        for a in A:
            na[a]+=1
            for b_ in Bg:
                if b_!=a: pos[(a,b_)]+=1          # intareste / adauga: teava de la cuvantul intrebarii la cuvintele pasajului bun
        if g not in idx[i]:                        # gresit: slabeste tevile spre pasajul gresit de pe locul 1
            Bw=set(terms_doc(idx[i][0]))-Bg
            for a in A:
                for b_ in Bw: neg[(a,b_)]+=1
GAMMA=1.0; E=None; st=(len(tr)-nd)//3; chunks=[tr[i*st:(i+1)*st] for i in range(3)]+[dev]
for r,ch in enumerate(chunks,1):
    for key in list(pos): pos[key]*=0.97          # uitarea
    learn(ch,E,GAMMA); E,per=build_E()
    a,_=ev(f'V2 dupa {sum(len(c) for c in chunks[:r])} de teste (nevazute)',te,mode='flux',rounds=R,beta=BETA,E=E,gamma=GAMMA)
    print('   tevi invatate:',E.nnz,'| timp',round(time.time()-T0),'s',flush=True)
g_=[g for _,g,_,_ in te]; i0=run([q for q,_,_,_ in te],mode='bm25'); i2=run([q for q,_,_,_ in te],mode='flux',rounds=R,beta=BETA,E=E,gamma=GAMMA)
castig=sum(1 for a,b_,g in zip(i0,i2,g_) if g not in a and g in b_); pierd=sum(1 for a,b_,g in zip(i0,i2,g_) if g in a and g not in b_)
c1=sum(1 for a,b_,g in zip(i0,i2,g_) if g!=a[0] and g==b_[0]); p1=sum(1 for a,b_,g in zip(i0,i2,g_) if g==a[0] and g!=b_[0])
print(f'PERECHI V2 fata de V0 (nevazute): primele 3: castigate {castig}, pierdute {pierd} | locul 1: castigate {c1}, pierdute {p1}',flush=True)
ev('V2 invatarea, fara flux (nevazute)',te,mode='bm25',E=E,gamma=GAMMA)
ev('V2 flux + invatare (tipuri noi)',tn,mode='flux',rounds=R,beta=BETA,E=E,gamma=GAMMA)
print('--- cele mai confirmate tevi (de la -> spre):')
srt=sorted(per.items(), key=lambda kv:-na[kv[0]])[:14]
for a,l in srt: print(f'  {inv[a]:8s} (in {na[a]} teste) -> '+', '.join(f'{inv[b_]}' for _,b_ in sorted(l,reverse=True)[:6]))
pickle.dump((E,per),open('data/E.pkl','wb'))

REZ['perechi']=(castig,pierd,c1,p1); json.dump(REZ,open(f'data/rez{SUF}_{SEED}.json','w'),ensure_ascii=False)
