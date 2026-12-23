import sys; sys.argv=['x','3','7']
src=open('/home/claude/sim/cod/pas2.py').read().split("# ---- reglaj")[0]
exec(src)
import collections, random
T1=time.time()
# ---------- A: subiecte vazute, alta intrebare
facts=[]
for e in raw:
    if e.get('fel')!='chat_fapt': continue
    k=e['cheie'] if isinstance(e['cheie'],list) else [e['cheie']]; g=gold_of(e.get('subiect',''),k)
    if g is not None: facts.append((e['intrebare'],g,k,e.get('tip',''),e['subiect']))
by=collections.defaultdict(list)
for f in facts: by[f[1]].append(f)
multi=[v for v in by.values() if len({x[3] for x in v})>=2]
print('subiecte cu >=2 intrebari de feluri diferite:',len(multi),'din',len(by),flush=True)
rnd=random.Random(5); trA=[];teA=[]
for v in multi:
    v=sorted(v,key=lambda x:x[3]); rnd.shuffle(v); a=v[0]; b=next(x for x in v[1:] if x[3]!=a[3]); trA.append(a); teA.append(b)
single=[v[0] for v in by.values() if len(v)==1]
def scor(idx,S): return sum(1 for row,x in zip(idx,S) if x[1] in row), sum(1 for row,x in zip(idx,S) if x[1]==row[0])
# tevi cuvant -> pasaj, invatate din raspunsurile bune
def learn_pipes(S):
    idx=run([x[0] for x in S],mode='bm25'); Q=qmat([x[0] for x in S]); cnt=collections.Counter(); na_=collections.Counter()
    for i,x in enumerate(S):
        A=Q.indices[Q.indptr[i]:Q.indptr[i+1]]
        for a in A: na_[a]+=1
        if x[1] in idx[i]:                      # doar ce a dus la raspuns bun se intareste
            for a in A: cnt[(a,x[1])]+=1
    rows=[];cols=[];vals=[]
    for (a,d),c in cnt.items(): rows.append(a);cols.append(d);vals.append(c/na_[a])   # teava dintr-un cuvant isi imparte apa
    return sp.csr_matrix((vals,(rows,cols)),shape=(V,N),dtype=np.float32)
def run_pipes(qs,Pm,lam,top=3,B=100):
    out=[]
    for s in range(0,len(qs),B):
        Q=qmat(qs[s:s+B]); S0=(Q@Wt).toarray(); m0=S0.max(1,keepdims=True); m0[m0==0]=1
        S=S0/m0+lam*(Q@Pm).toarray()
        idx,_=topk_rows(S,top); out.append(idx)
    return np.vstack(out)
Pm=learn_pipes(trA+single[:len(single)//2])
print('tevi cuvant->pasaj invatate:',Pm.nnz,flush=True)
i0=run([x[0] for x in teA],mode='bm25'); a0=scor(i0,teA); n=len(teA)
print(f'A. subiecte VAZUTE, alta intrebare (n={n}): cautarea simpla {100*a0[0]/n:.1f} % in primele 3, locul 1 {100*a0[1]/n:.1f} %',flush=True)
for lam in (0.5,1.0):
    i1=run_pipes([x[0] for x in teA],Pm,lam); a1=scor(i1,teA)
    print(f'   cu tevile spre date (lam={lam}): {100*a1[0]/n:.1f} % in primele 3, locul 1 {100*a1[1]/n:.1f} %',flush=True)
un=single[len(single)//2:]; n2=len(un); j0=scor(run([x[0] for x in un],mode='bm25'),un)
for lam in (0.5,1.0):
    j1=scor(run_pipes([x[0] for x in un],Pm,lam),un)
    print(f'   subiecte NEVAZUTE (n={n2}): simpla {100*j0[0]/n2:.1f} % -> cu tevi (lam={lam}) {100*j1[0]/n2:.1f} %',flush=True)
# ---------- B: doi pasi
SAB={'comuna':'Ce populație are comuna din care face parte {x}?','judet':'Care este reședința județului în care se află {x}?','tara':'Care este capitala țării în care se află {x}?','regizor':'În ce an s-a născut regizorul filmului {x}?','regiune':'Care este cel mai mare oraș din regiunea în care se află {x}?'}
tipuri=collections.Counter(f[3] for f in facts); print('feluri de fapte:',dict(tipuri.most_common(12)),flush=True)
hop=[]
for q,g,k,t,subj in facts:
    for tk,sab in SAB.items():
        if tk in t.lower():
            for key in k:
                kk=norm(str(key))
                cands=[kk]+[c for c in (kk.replace('comuna ','').replace('judetul ','').strip(),) if c!=kk]
                g2=None
                for c in cands:
                    if c in tmap: g2=tmap[c]; break
                    if tk=='comuna' and ('comuna '+c) in tmap: g2=tmap['comuna '+c]; break
                    if tk=='judet' and ('judetul '+c) in tmap: g2=tmap['judetul '+c]; break
                if g2 is not None and g2!=g: hop.append((sab.format(x=subj),g2,[],tk,subj,g)); break
            break
print('intrebari in doi pasi construite:',len(hop),dict(collections.Counter(h[3] for h in hop)),flush=True)
if len(hop)>=40:
    rnd.shuffle(hop); h1,h2=hop[:len(hop)//2],hop[len(hop)//2:]
    def ev2(S,**kw):
        idx=run([x[0] for x in S],**kw); return 100*sum(1 for row,x in zip(idx,S) if x[1] in row)/len(S), 100*sum(1 for row,x in zip(idx,S) if x[5] in row)/len(S)
    b0=ev2(h1,mode='bm25'); best=None
    for rounds in (1,2,3):
        for beta in (0.4,1.0,2.0):
            for K in (10,25):
                v=ev2(h1,mode='flux',rounds=rounds,beta=beta,K=K,M=5)
                if best is None or v[0]>best[0]: best=(v[0],rounds,beta,K)
    print(f'B. reglaj pe jumatatea 1 (n={len(h1)}): simpla {b0[0]:.1f} % ; cel mai bun flux {best[0]:.1f} % (treceri={best[1]}, beta={best[2]}, K={best[3]})',flush=True)
    t0=ev2(h2,mode='bm25'); t1=ev2(h2,mode='flux',rounds=best[1],beta=best[2],K=best[3],M=5)
    print(f'B. jumatatea TINUTA DEOPARTE (n={len(h2)}): articolul din pasul 2 in primele 3 — simpla {t0[0]:.1f} % ; fluxul {t1[0]:.1f} %   (articolul din pasul 1 gasit: simpla {t0[1]:.1f} %, flux {t1[1]:.1f} %)',flush=True)
print('timp',round(time.time()-T1),'s')
