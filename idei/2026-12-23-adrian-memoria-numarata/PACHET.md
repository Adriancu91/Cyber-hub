# PACHET pentru proiectul de implementare Kronos: „Memoria numărată”
Pregătit în proiectul de studii „Studii idei plan”, 23 dec 2026. Fișierul acesta e întreg: se poate lipi ca atare.

## 0. Pe scurt (de citit întâi)
- **Ce e:** procesorul numără, o singură dată, ce simboluri urmează de obicei după fiecare șir scurt de simboluri (1–6), într-un text mult mai mare decât poate citi placa. Tabelul stă în RAM. La fiecare pas, Kronos primește la intrare, înainte de stratul 1, o sumă ponderată a rândurilor din **propria lui matrice de cuvinte** (cap legat). Ponderile sunt simbolurile care urmează des. Pe placă **nu se adaugă niciun parametru mare**: doar câte un număr (o pondere) pentru fiecare lungime de șir.
- **De unde vine:** COUNT (Magnusson, Smith, Koh, oct 2026, arXiv 2610.20456, CC BY, cod: github.com/IanMagnusson/COUNT). **Adăugat de noi:** (1) tabelul scos la întâmplare la antrenare, ca Kronos să meargă și fără el; (2) tabel pe subiect ales automat; (3) „fără propria apariție” la antrenare. Pe (3) l-am descoperit în simulare.
- **Starea:** a trecut toate pragurile **pe un model mic (2 × 128) pe procesor**. **NU e încă dovedit la mărimea lui Kronos.** Primul pas din implementare (§5, pasul 1) este tocmai această verificare, tot pe procesor, fără placă.
- **Ce se potrivește cu regulile Kronos:** fără alt AI (e doar numărare de text); Kronos funcționează și fără tabel (regula lui Adrian din 23 dec, 07:56); nu dublează C-210 (acolo e starea optimizatorului în RAM, aici e cunoașterea în RAM, iar cele două se adună); intră la pârghia **A** din Programul ×10.

## 1. Rezultatele (MĂSURATE în simulare, 23 dec; pragurile scrise înainte)
Date: textele românești din Universal Dependencies (amestec, medical, vechi). Modelul citește o treime (~450 mii de simboluri), iar tabelul numără tot (~1,35 mil.). Proba e pe texte nevăzute. Modelul: forma Kronos micșorată (poziții învățate, LayerNorm, GELU, cap legat, AdamW), 2 × 128, vocabular 4.096, 800 de pași. Măsura e în biți pe octet, unde mai puțin e mai bine. Linia de bază are 2,653, iar zgomotul între rulări e de ~±1 %.

| Varianta | cu tabel | rulat FĂRĂ tabel |
|---|---|---|
| fără tabel (2 rulări) | 2,653 | — |
| tabel din tot textul (2 rulări) | 2,063 (−22,2 %) | 3,12 (+17,7 %) — devine dependent |
| + tabel scos în 30 % din loturi | 2,075 (−21,8 %) | **2,478 (−6,6 %)** — merge și fără, chiar mai bine |
| + tabel pe subiect (ales corect în 81–99 % din cazuri) | **2,050 (−22,7 %)** | **2,420 (−8,8 %)** |
| „fără propria apariție” | **1,943 (−26,7 %)** | 3,093 (dependent; nerulat încă cu scoaterea la întâmplare) |
| K = 4 / șiruri ≤ 3 / ≤ 8 / scos 15 % / scos 50 % | −21,6 / −22,8 / −21,9 / −22,4 / −17,1 % | 2,975 / 3,248 / 3,143 / 2,522 / 2,493 |

- **Viteza de învățare:** modelul cu tabel ajunge la nota finală a liniei de bază în **≥ 4 ori mai puțini pași** (cu 30 % scos, de 2 ori).
- **Costul (MĂSURAT pe procesor):** +7 % timp pe pas; numărarea 6 s pentru 1,35 mil. simboluri; tabelul are 517 MB (≤ 6, K = 16, netăiat) sau 117 MB (≤ 3, aceeași notă).
- **Trafic spre placă (DEDUS):** 576 octeți pe poziție (K = 16, ≤ 6) sau 144 (K = 4). La un pas Kronos de ~12 mii de poziții (PRESUPUS), asta înseamnă ~1,8–7 MB, adică ~0,1 % din pasul de 273 ms, la o magistrală PRESUPUSĂ de 25 GB/s.
- **Proba cu Haiku** (cel mai mic model Claude, indiciile date ca text): fără câștig pe total (20, 20 față de 24, 16 din 60). Ajută unde modelul nu știe (texte vechi), încurcă unde știe. **Nu e o dovadă pentru Kronos**, doar un argument pentru ponderea învățată și scoaterea la întâmplare.

**Rezerva cea mai importantă:** modelul simulat e mic și slab, iar pentru el statistica ajută enorm. La Kronos (98 M), câștigul va fi mai mic. La COUNT, pe modele de 60 M–1 mld., câștigul a fost echivalent cu +46–89 % calcul, adică câteva procente la notă, nu 22 %. **Nu promitem nicio cifră pentru Kronos până la pasul 1.**

## 2. Cum funcționează, exact (pentru motorul KGR1)
Pentru fiecare poziție t și fiecare lungime de șir h = 1..H:
1. Istoria = ultimele h simboluri până la t, inclusiv. Se caută în tabelul de lungime h. Dacă istoria a fost văzută de cel puțin `thr` ori (2 în simulare), ia primele K simboluri următoare `w_k` și frecvențele lor `p_k = număr(istorie, w_k) / număr(istorie)`.
2. **La antrenare, „fără propria apariție”:** dacă `w_k` e chiar simbolul-țintă de la t+1, `număr(istorie, w_k) −= 1` și `număr(istorie) −= 1`. Dacă rămâne sub `thr`, se lasă gol.
3. `f_t = Σ_h g_h · Σ_k p_{h,k} · E[w_{h,k}]`, unde E e matricea de cuvinte (aceeași cu ieșirea, cap legat), iar `g_h` e o pondere învățată pentru fiecare h, pornită de la 1.
4. `x_t = E[simbol_t] + P[t] + f_t`, apoi restul modelului rămâne neschimbat.
5. **La antrenare, scoaterea la întâmplare:** pentru 30 % din secvențele din lot, `f = 0`.
6. **Pe subiect (opțional):** un al doilea set de H tabele, numărate doar pe subiectul ales pentru document. Alegerea se face pe procesor, după propoziția de dinainte (în simulare, cu un clasificator pe frecvențe de cuvinte; la Kronos, cu rezerva Data Pool). Contribuie cu propriile ponderi `g`.
- Pe placă se trimit, pentru fiecare poziție, doar `H × K` numere de simbol (int32) și `H × K` ponderi (fp16). Pe placă e o singură operație: o sumă ponderată de rânduri. În PyTorch e `F.embedding_bag(..., per_sample_weights=..., mode='sum')`. Gradientul curge în E și în `g`.
- Căutările sunt deterministe și depind doar de text, deci **se pot face dinainte**, pe procesor, pentru loturile următoare, în paralel cu pasul plăcii.

## 3. Pașii de implementare (în ordine, fiecare cu pragul lui scris dinainte)
1. **Verificarea la scară, pe procesor (fără placă).** Același cod (§6), pe 2–3 mărimi de model (de ex. 2 × 128, 4 × 256, 6 × 384), pe textul Kronos, cu combinația „fără propria apariție + scos 30 %”. **Prag propus:** câștigul la cel mai mare model ≥ 2 %, iar modelul fără tabel nu e mai rău cu mai mult de 1 % decât linia de bază. Dacă pragul pică, ideea se oprește aici.
2. **Tabelul mare (cu „da”-ul lui Adrian pentru descărcare, P4):** FineWeb-2 `ron_Latn` (81,3 GB, ODC-By) + textul Kronos. Se numără pe procesor. Se taie ca la COUNT (prag pe istorie, prag pe șir, K), țintind ~10–20 GB în RAM. **Se trece prin verificarea de scurgeri** (`scurgeri_fineweb`): niciun text de examen în tabel.
3. **Motorul (Cyber-GPU + OS):** în KGR1 se adaugă intrarea `(id[n,H,K], w[n,H,K])` și suma de la intrare, plus gradientul spre E și `g`. Cu tabelul lipsă, totul trebuie să fie identic la bit cu Kronos de azi (o probă de „pas de aur”).
4. **Pregătirea loturilor pe procesor:** căutarea și „fără propria apariție” se fac pentru lotul următor în timp ce placa lucrează la cel curent.
5. **Prima antrenare cu tabel, cu „da”-ul lui Adrian:** față de linia de bază curată (Programul ×10, pasul 4), aceleași ore de placă. Se notează cu tabel **și fără tabel**, pe examenele obișnuite.
6. **Pe subiect, cu rezerva Data Pool:** separat, după pasul 5, câte o schimbare pe rând.

## 4. Riscuri
- Câștigul scade cu mărimea modelului. Pasul 1 măsoară cât.
- Tabelul mare cere descărcarea și loc pe disc. Tăierea lui schimbă câștigul (la COUNT, cu cât e mai mare tabelul, cu atât e mai bine).
- Scurgerile: un tabel numărat din web poate conține întrebări de examen. Trebuie verificat ca la date.
- Fără scoaterea la întâmplare, Kronos devine dependent de tabel (măsurat: +18 % mai rău fără el). **Scoaterea la întâmplare e obligatorie.**
- „Fără propria apariție” + scoaterea la întâmplare împreună încă nu e rulat.
- Motorul trebuie schimbat. Sub 1 % din pas e un calcul, nu o măsurătoare pe placă.
- Tabelul pe subiect a fost probat doar cu 3 subiecte și cu o alegere simplă. Câștigul (+1,2 %) poate veni parțial doar din „două tabele în loc de unul”.

## 5. Ce nu e în pachet
- „Țevile care învață” (legăturile din tabel întărite de rezultate): neprobate.
- Șirurile fără limită de lungime (tablou de sufixe): neprobate. În simulare, ≤ 3 a fost la fel de bun ca ≤ 8, la textul puțin.

## 6. Codul simulării (Python + PyTorch, rulează pe procesor)
Fișierele sunt și în `idei/sim-memoria-numarata/cod/`, iar rezultatele brute în `idei/sim-memoria-numarata/rezultate/`. Pornire: `prep.py` (nu descarcă nimic; citește textele UD din `~/date_ud`, clonate din `github.com/UniversalDependencies/UD_Romanian-RRT`, `-SiMoNERo`, `-Nonstandard`), apoi `antrenare.py --nume X --pasi 800 <rândul din coada2.txt>`.

### numara.py (tabelul)
```python
# Tabelul numarat (COUNT-like): istorie de lungime h -> top-K simboluri urmatoare
import numpy as np
P=np.uint64(1000003); M=np.uint64((1<<61)-1)
def hashes(ids,h):
    """hash-ul istoriei de lungime h care se termina la pozitia i (inclusiv); -1 daca nu exista"""
    n=len(ids); H=np.zeros(n,dtype=np.uint64); ok=np.zeros(n,bool)
    x=ids.astype(np.uint64)+np.uint64(1)
    acc=np.zeros(n,dtype=np.uint64)
    for j in range(h):
        sh=np.zeros(n,dtype=np.uint64); sh[j:]=x[:n-j] if j>0 else x
        acc=acc*P+sh
    acc=acc*np.uint64(31)+np.uint64(h)
    ok[h-1:]=True
    return acc,ok
class Tabel:
    def __init__(self,ids,H,K,thr=2):
        self.H=H;self.K=K;self.thr=thr;self.ord=[]
        nxt=ids[1:]
        for h in range(1,H+1):
            hs,ok=hashes(ids,h); hs=hs[:-1]; ok=ok[:-1]
            hs=hs[ok]; nx=nxt[ok].astype(np.uint64)
            pair=np.stack([hs,nx],1)
            up,cnt=np.unique(pair,axis=0,return_counts=True)
            # totaluri pe istorie
            uh,start,tot=np.unique(up[:,0],return_index=True,return_counts=False),None,None
            uh,inv=np.unique(up[:,0],return_inverse=True)
            tot=np.bincount(inv,weights=cnt).astype(np.int64)
            keep=tot>=thr
            # sortare pe istorie, apoi numar descrescator
            o=np.lexsort((-cnt,inv)); up=up[o];cnt=cnt[o];inv=inv[o]
            first=np.searchsorted(inv,np.arange(len(uh)))
            rank=np.arange(len(inv))-first[inv]
            sel=(rank<K)&keep[inv]
            topi=np.full((len(uh),K),-1,np.int32); topc=np.zeros((len(uh),K),np.float32)
            topi[inv[sel],rank[sel]]=up[sel,1].astype(np.int32); topc[inv[sel],rank[sel]]=cnt[sel]
            # tabel de perechi pentru scoaterea propriei aparitii
            self.ord.append(dict(uh=uh,tot=tot,keep=keep,topi=topi,topc=topc))
    def nbytes(self):
        return sum(d['uh'].nbytes+d['tot'].nbytes+d['topi'].nbytes+d['topc'].nbytes//2 for d in self.ord)
    def cauta(self,ids,tinte=None):
        """intoarce idx [n,H,K] int32 si ponderi [n,H,K] float16; tinte!=None => scoate propria aparitie (leave-one-out)"""
        n=len(ids);H=self.H;K=self.K
        I=np.full((n,H,K),0,np.int32);W=np.zeros((n,H,K),np.float32)
        for h in range(1,H+1):
            d=self.ord[h-1]; hs,ok=hashes(ids,h)
            pos=np.searchsorted(d['uh'],hs); pos=np.minimum(pos,len(d['uh'])-1)
            found=ok&(d['uh'][pos]==hs)
            found&=d['keep'][pos]
            r=np.where(found)[0]; p=pos[r]
            ti=d['topi'][p]; tc=d['topc'][p].copy(); tot=d['tot'][p].astype(np.float32)
            if tinte is not None:
                m=(ti==tinte[r][:,None]); tc[m]-=1; tot=tot-1
            tot=np.maximum(tot,1)
            w=np.where(ti>=0,tc/tot[:,None],0).astype(np.float32)
            w[tot<self.thr-1+1e-9]=0
            I[r,h-1]=np.maximum(ti,0); W[r,h-1]=np.maximum(w,0)
        return I,W.astype(np.float16)
```

### antrenare.py (modelul, variantele, măsurătorile)
```python
import sys,os,json,time,pickle,math,argparse,numpy as np,torch,torch.nn as nn,torch.nn.functional as F
sys.path.insert(0,os.path.expanduser('~/sim')); from numara import Tabel
a=argparse.ArgumentParser()
a.add_argument('--nume');a.add_argument('--tabel',default='nu')  # nu | citit | tot | subiect
a.add_argument('--H',type=int,default=6);a.add_argument('--K',type=int,default=16)
a.add_argument('--scos',type=float,default=0.0);a.add_argument('--loo',type=int,default=0)
a.add_argument('--pasi',type=int,default=1500);a.add_argument('--seed',type=int,default=1)
a.add_argument('--fractie',type=float,default=0.33)
g=a.parse_args(); torch.set_num_threads(1); torch.manual_seed(g.seed); np.random.seed(g.seed)
D=pickle.load(open(os.path.expanduser('~/sim/ids.pkl'),'rb')); V=4096; EOT=0
doms=['rrt','med','vechi']
# textul citit de model: prima fractie din fiecare domeniu; tabelul: tot textul de antrenare
citit={k:D[(k,'train')][0][:int(len(D[(k,'train')][0])*g.fractie)] for k in doms}
tr_ids=np.concatenate([citit[k] for k in doms]); tr_dom=np.concatenate([np.full(len(citit[k]),i) for i,k in enumerate(doms)])
t0=time.time(); T=None; TS=None
if g.tabel=='citit': T=Tabel(tr_ids,g.H,g.K)
elif g.tabel in('tot','subiect'): T=Tabel(np.concatenate([D[(k,'train')][0] for k in doms]),g.H,g.K)
if g.tabel=='subiect': TS={i:Tabel(D[(k,'train')][0],g.H,g.K) for i,k in enumerate(doms)}
t_tabel=time.time()-t0
# alegerea subiectului: clasificator pe unigrame dupa propozitia de dinainte (bibliotecarul)
def alege_subiect(ids):
    cnts=[np.bincount(D[(k,'train')][0],minlength=V)+1. for k in doms]; lp=np.stack([np.log(c/c.sum()) for c in cnts])
    ends=np.where(ids==EOT)[0]; out=np.zeros(len(ids),int); prev=None; s=0
    for e in ends:
        if prev is not None: out[s:e+1]=int(np.argmax(lp[:,ids[prev[0]:prev[1]]].sum(1)))
        prev=(s,e); s=e+1
    return out
def feats(ids,tinte=None):
    if T is None: return None
    I,W=T.cauta(ids,tinte if g.loo else None)
    if TS is not None:
        sub=alege_subiect(ids); I2=np.zeros_like(I);W2=np.zeros_like(W)
        for i in range(3):
            m=sub==i
            if m.any(): a_,b_=TS[i].cauta(ids,tinte if g.loo else None); I2[m]=a_[m];W2[m]=b_[m]
        I=np.concatenate([I,I2],1);W=np.concatenate([W,W2],1)
        return I,W,sub
    return I,W,None
t0=time.time()
trF=feats(tr_ids,np.append(tr_ids[1:],0))
dev={k:D[(k,'dev')] for k in doms}; devF={k:feats(dev[k][0]) for k in doms}
t_cautare=time.time()-t0
nH=0 if T is None else (g.H*(2 if TS is not None else 1))
subacc=None
if TS is not None:
    subacc={k:float((devF[k][2]==i).mean()) for i,k in enumerate(doms)}
class Bloc(nn.Module):
    def __init__(s,E,nh):
        super().__init__(); s.l1=nn.LayerNorm(E); s.at=nn.MultiheadAttention(E,nh,batch_first=True); s.l2=nn.LayerNorm(E)
        s.ff=nn.Sequential(nn.Linear(E,4*E),nn.GELU(),nn.Linear(4*E,E))
    def forward(s,x,mask):
        h=s.l1(x); x=x+s.at(h,h,h,attn_mask=mask,need_weights=False)[0]; return x+s.ff(s.l2(x))
class Model(nn.Module):
    def __init__(s,E=128,L=2,C=128):
        super().__init__(); s.emb=nn.Embedding(V,E); s.pos=nn.Embedding(C,E); s.bl=nn.ModuleList([Bloc(E,4) for _ in range(L)]); s.lf=nn.LayerNorm(E)
        s.poarta=nn.Parameter(torch.ones(max(nH,1)))  # o pondere pe ordine (cate un numar; fara parametri mari noi)
        s.C=C; nn.init.normal_(s.emb.weight,std=0.02)
    def forward(s,x,I=None,W=None):
        B,C=x.shape; h=s.emb(x)+s.pos(torch.arange(C))[None]
        if I is not None:
            # suma ponderata a randurilor din matricea de iesire (cap legat), ca la COUNT; fara parametri mari noi
            w=(W.float()*s.poarta[None,None,:,None]).reshape(B*C,-1)
            h=h+F.embedding_bag(I.reshape(B*C,-1),s.emb.weight,per_sample_weights=w,mode='sum').view(B,C,-1)
        mask=torch.triu(torch.full((C,C),float('-inf')),1)
        for b in s.bl: h=b(h,mask)
        return s.lf(h)@s.emb.weight.T
m=Model(); opt=torch.optim.AdamW(m.parameters(),lr=3e-3,weight_decay=0.1,betas=(0.9,0.95))
C=128;B=32
def lot(ids,F_,n):
    st=np.random.randint(0,len(ids)-C-1,n); idx=st[:,None]+np.arange(C)[None]
    x=torch.from_numpy(ids[idx].astype(np.int64)); y=torch.from_numpy(ids[idx+1].astype(np.int64))
    if F_ is None: return x,y,None,None
    return x,y,torch.from_numpy(F_[0][idx].astype(np.int64)),torch.from_numpy(F_[1][idx])
@torch.no_grad()
def evalueaza(cu_tabel=True):
    m.eval(); r={}
    for k in doms:
        ids,nb=dev[k]; n=(len(ids)-1)//C; tot=0.
        for i in range(0,n,64):
            j=np.arange(i,min(i+64,n))*C; idx=j[:,None]+np.arange(C)[None]
            x=torch.from_numpy(ids[idx].astype(np.int64)); y=torch.from_numpy(ids[idx+1].astype(np.int64))
            if devF[k] is not None and cu_tabel:
                I=torch.from_numpy(devF[k][0][idx].astype(np.int64)); W=torch.from_numpy(devF[k][1][idx])
            else: I=W=None
            tot+=F.cross_entropy(m(x,I,W).view(-1,V),y.view(-1),reduction='sum').item()
        ntok=n*C; r[k]=tot/math.log(2)/(nb*ntok/len(ids))
    m.train(); r['medie']=float(np.mean([r[k] for k in doms])); return r
curba=[];t_pasi=0.
for p in range(1,g.pasi+1):
    lr=3e-3*min(1,p/100)*(0.1+0.9*0.5*(1+math.cos(math.pi*min(1,p/g.pasi))))
    for gr in opt.param_groups: gr['lr']=lr
    x,y,I,W=lot(tr_ids,trF,B)
    if I is not None and g.scos>0:
        keepm=(torch.rand(B)>=g.scos).to(W.dtype); W=W*keepm[:,None,None,None]
    t0=time.time(); loss=F.cross_entropy(m(x,I,W).view(-1,V),y.view(-1)); opt.zero_grad(); loss.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.0); opt.step(); t_pasi+=time.time()-t0
    if p%200==0 or p==g.pasi: e=evalueaza(); curba.append((p,e['medie'],loss.item())); print(g.nume,p,round(e['medie'],4),round(loss.item(),3),flush=True)
fin=evalueaza(True); fara=evalueaza(False) if T is not None else fin
oct_pas=0 if T is None else B*C*nH*g.K*(4+2)
res=dict(nume=g.nume,args=vars(g),final=fin,fara_tabel=fara,curba=curba,s_pe_pas=t_pasi/g.pasi,simb_pe_s=B*C*g.pasi/t_pasi,
  tabel_MB=(0 if T is None else (T.nbytes()+(sum(t.nbytes() for t in TS.values()) if TS else 0))/1e6),t_numarare_s=t_tabel,t_cautare_s=t_cautare,
  simb_cautate=len(tr_ids)+sum(len(dev[k][0]) for k in doms),octeti_pe_pas=oct_pas,acuratete_subiect=subacc,
  parametri=sum(p.numel() for p in m.parameters()),simb_citite=len(tr_ids),simb_numarate=(0 if T is None else (len(tr_ids) if g.tabel=='citit' else sum(len(D[(k,'train')][0]) for k in doms))))
os.makedirs(os.path.expanduser('~/sim/rez'),exist_ok=True); json.dump(res,open(os.path.expanduser(f'~/sim/rez/{g.nume}.json'),'w'),indent=1)
print('GATA',g.nume,json.dumps(fin),'fara',json.dumps(fara),'s/pas',round(res['s_pe_pas'],4))
```

### prep.py (tokenizerul și datele)
```python
import sys, os, numpy as np, pickle
from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders
D=os.path.expanduser('~/date_ud')
dom={'rrt':'UD_Romanian-RRT/ro_rrt','med':'UD_Romanian-SiMoNERo/ro_simonero','vechi':'UD_Romanian-Nonstandard/ro_nonstandard'}
txt={}
for k,p in dom.items():
    for sp in ['train','dev']:
        txt[(k,sp)]=open(f'{D}/{p}-ud-{sp}.txt',encoding='utf8').read().splitlines()
tok=Tokenizer(models.BPE())
tok.pre_tokenizer=pre_tokenizers.ByteLevel(add_prefix_space=False)
tok.decoder=decoders.ByteLevel()
tr=trainers.BpeTrainer(vocab_size=4096,special_tokens=['<eot>'],initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
alltrain=[s for k in dom for s in txt[(k,'train')]]
tok.train_from_iterator(alltrain,tr)
tok.save(os.path.expanduser('~/sim/tok.json'))
EOT=tok.token_to_id('<eot>')
out={}
for (k,sp),lines in txt.items():
    ids=[];doc=[];nbytes=0
    for i,s in enumerate(lines):
        e=tok.encode(s).ids+[EOT]
        ids+=e; nbytes+=len((s+'\n').encode())
    out[(k,sp)]=(np.array(ids,dtype=np.int32),nbytes)
    print(k,sp,len(ids),nbytes)
pickle.dump(out,open(os.path.expanduser('~/sim/ids.pkl'),'wb'))
```

### coada2.txt (variantele rulate, 800 de pași fiecare)
```
V0_s1 --tabel nu --seed 1
V2_s1 --tabel tot --H 6 --K 16 --seed 1
V1 --tabel citit --H 6 --K 16
V3_scos30 --tabel tot --H 6 --K 16 --scos 0.3
V4_subiect --tabel subiect --H 6 --K 16 --scos 0.3
V5_loo --tabel tot --H 6 --K 16 --loo 1
V0_s2 --tabel nu --seed 2
V2_s2 --tabel tot --H 6 --K 16 --seed 2
R_K4 --tabel tot --H 6 --K 4
R_H3 --tabel tot --H 3 --K 16
R_H8 --tabel tot --H 8 --K 16
R_scos15 --tabel tot --H 6 --K 16 --scos 0.15
R_scos50 --tabel tot --H 6 --K 16 --scos 0.5
```
