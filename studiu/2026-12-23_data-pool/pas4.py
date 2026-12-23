import sys; sys.argv=['x','3','7']
src=open('/home/claude/sim/cod/pas3.py').read().split("# tevi cuvant -> pasaj")[0].replace("sys.argv=['x','3','7']","")
exec(src)
T2=time.time(); rnd=random.Random(11)
# ---------- A2: acelasi subiect, alta intrebare (sablon)
fa=list(facts); rnd.shuffle(fa); h=len(fa)//2; seen,unseen=fa[:h],fa[h:]
def learn_pipes(S):
    idx=run([x[0] for x in S],mode='bm25'); Q=qmat([x[0] for x in S]); cnt=collections.Counter(); na_=collections.Counter()
    for i,x in enumerate(S):
        A=Q.indices[Q.indptr[i]:Q.indptr[i+1]]
        for a in A: na_[a]+=1
        if x[1] in idx[i]:
            for a in A: cnt[(a,x[1])]+=1
    r=[];c=[];v=[]
    for (a,d),k in cnt.items(): r.append(a);c.append(d);v.append(k/na_[a])
    return sp.csr_matrix((v,(r,c)),shape=(V,N),dtype=np.float32)
def run_pipes(qs,Pm,lam,top=3,B=100):
    out=[]
    for s in range(0,len(qs),B):
        Q=qmat(qs[s:s+B]); S0=(Q@Wt).toarray(); m0=S0.max(1,keepdims=True); m0[m0==0]=1
        idx,_=topk_rows(S0/m0+lam*(Q@Pm).toarray(),top); out.append(idx)
    return np.vstack(out)
Pm=learn_pipes(seen)
par=lambda S:[('Ce poți să-mi spui despre '+x[4]+'?',x[1]) for x in S]
def sc(idx,S): n=len(S); return f'{100*sum(1 for r,x in zip(idx,S) if x[1] in r)/n:.1f} % primele 3, {100*sum(1 for r,x in zip(idx,S) if x[1]==r[0])/n:.1f} % locul 1'
for nume,S in (('subiecte VAZUTE la invatare',par(seen)),('subiecte NEVAZUTE',par(unseen))):
    qs=[q for q,_ in S]
    print(f'A2. {nume} (n={len(S)}), intrebare noua: simpla {sc(run(qs,mode="bm25"),S)} | cu tevile spre date {sc(run_pipes(qs,Pm,0.5),S)}',flush=True)
# ---------- B2: flux pe relatii (pasajul X pomeneste titlul lui Y), cu invatarea lui "cand"
tok=re.compile(r'[a-z0-9]+')
def mentions(d,lim=40):
    w=tok.findall(norm(docs[d])); out=[]; seen_=set()
    for n_ in (4,3,2,1):
        for i in range(len(w)-n_+1):
            t=' '.join(w[i:i+n_])
            if len(t)>=4 and t in tmap:
                y=tmap[t]
                if y!=d and y not in seen_: seen_.add(y); out.append(y)
    return out[:lim]
mc={}
def run_rel(qs,mu_fn,top=3,M=5,B=100):
    out=[]
    for s in range(0,len(qs),B):
        Q=qmat(qs[s:s+B]); S0=(Q@Wt).toarray(); m0=S0.max(1,keepdims=True); m0[m0==0]=1; S=S0/m0
        idx,val=topk_rows(S,M); val=np.maximum(val,0); val=val/np.maximum(val.sum(1,keepdims=True),1e-9)
        for i in range(len(idx)):
            mu=mu_fn(Q,i)
            if mu<=0: continue
            fl=collections.Counter()
            for d,wt in zip(idx[i],val[i]):
                if d not in mc: mc[d]=mentions(d)
                for y in mc[d]: fl[y]+=wt
            for y,f in fl.items(): S[i,y]+=mu*f
        ti,_=topk_rows(S,top); out.append(ti)
    return np.vstack(out)
SAB={'comuna':'Ce populație are comuna din care face parte {x}?','judet':'Care este reședința județului în care se află {x}?','tara':'Care este capitala țării în care se află {x}?','regiune':'Care este cel mai mare oraș din regiunea în care se află {x}?'}
hop=[]
for q,g,k,t,subj in facts:
    for tk,sab in SAB.items():
        if tk in t.lower():
            for key in k:
                kk=norm(str(key)); g2=None
                for c in (kk,'comuna '+kk if tk=='comuna' else kk,'judetul '+kk if tk=='judet' else kk,kk.replace('comuna ','').replace('judetul ','').strip()):
                    if c in tmap and tmap[c]!=g: g2=tmap[c]; break
                if g2 is not None: hop.append((sab.format(x=subj),g2,k,tk,subj,g)); break
            break
rnd.shuffle(hop); h1,h2=hop[:len(hop)//2],hop[len(hop)//2:]; one_tr,one_te=seen,unseen
def pct(idx,S): return 100*sum(1 for r,x in zip(idx,S) if x[1] in r)/len(S)
fix=lambda mu:(lambda Q,i:mu)
best=None
for mu in (0.5,1,2,4):
    a=pct(run_rel([x[0] for x in h1],fix(mu)),h1); b=pct(run_rel([x[0] for x in one_tr],fix(mu)),one_tr)
    print(f'   reglaj mu={mu}: doi pasi {a:.1f} % | obisnuite {b:.1f} %',flush=True)
    if best is None or a>best[0]: best=(a,mu)
MU=best[1]
# invatarea lui "cand": pentru fiecare cuvant, de cate ori raspunsul bun a venit DOAR prin relatie
g_num=collections.Counter(); g_den=collections.Counter()
def learn_when(S,hopq):
    qs=[x[0] for x in S]; i0=run(qs,mode='bm25'); i1=run_rel(qs,fix(MU)); Q=qmat(qs)
    for i,x in enumerate(S):
        A=Q.indices[Q.indptr[i]:Q.indptr[i+1]]; d0=x[1] in i0[i]; d1=x[1] in i1[i]
        for a in A:
            g_den[a]+=1
            if d1 and not d0: g_num[a]+=1        # relatia a adus raspunsul: teava "foloseste relatiile" se largeste
            if d0 and not d1: g_num[a]-=1        # relatia a stricat: se ingusteaza
learn_when(h1,True); learn_when(one_tr,False)
def mu_learn(Q,i):
    A=Q.indices[Q.indptr[i]:Q.indptr[i+1]]; v=[g_num[a]/g_den[a] for a in A if g_den[a]>=3]
    return MU*max(0.0,max(v)) if v else 0.0
for nume,S in (('DOI PASI, tinute deoparte',h2),('OBISNUITE, tinute deoparte',one_te)):
    qs=[x[0] for x in S]
    print(f'B2. {nume} (n={len(S)}): simpla {pct(run(qs,mode="bm25"),S):.1f} % | flux pe relatii, mereu {pct(run_rel(qs,fix(MU)),S):.1f} % | flux + invatat cand {pct(run_rel(qs,mu_learn),S):.1f} %',flush=True)
top=sorted(((g_num[a]/g_den[a],inv[a],g_den[a]) for a in g_den if g_den[a]>=3),reverse=True)[:8]
print('cuvintele care au invatat sa ceara al doilea pas:',', '.join(f'{w}({v:.2f})' for v,w,_ in top)); print('timp',round(time.time()-T2),'s')
