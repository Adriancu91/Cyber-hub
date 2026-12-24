# e25-memoria, SIM-G: verificarea măsurii (a) față de un oracol independent (dispersie pe ferestre + confirmare exactă). Scris de noi.
import sys, time, numpy as np
sys.argv=['x','--date','/home/claude/sim-v4k','--iesiri','/nonexist','--rez','/nonexist']
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simG_mas.py')).read().split('Y = np.load')[0]
exec(src)
proba=np.fromfile('/home/claude/sim-v4k/proba.bin',dtype=np.uint16)
rng=np.random.default_rng(0)
# oracol prin mulțimi de n-grame (fără căutare în octeți), pe 30 de bucăți
def oracol(g):
    # verificare directă: pentru fiecare lungime n, există o bucată de n din g în A? (numpy, hash pe ferestre)
    best=0
    for n in range(1,len(g)+1):
        Wg=np.lib.stride_tricks.sliding_window_view(g,n)
        WA=np.lib.stride_tricks.sliding_window_view(A,n)
        base=np.uint64(1000003)
        def hs(Wm):
            h=np.zeros(Wm.shape[0],np.uint64)
            for j in range(n): h=h*base+Wm[:,j].astype(np.uint64)
            return h
        hg=hs(Wg); ha=hs(WA)
        hit=np.isin(hg,ha)
        ok=False
        for i in np.nonzero(hit)[0]:
            # confirmare exactă
            cand=np.nonzero(ha==hg[i])[0]
            if any(np.array_equal(WA[c],Wg[i]) for c in cand[:50]): ok=True;break
        if not ok: break
        best=n
    return best
t=time.time(); bad=0
for k in range(12):
    s=int(rng.integers(0,proba.size-96)); g=proba[s:s+96]
    if k%3==0: # bucată din A, ca să existe potriviri lungi
        s2=int(rng.integers(0,A.size-40)); g=np.r_[proba[s:s+30],A[s2:s2+40],proba[s+70:s+96]].astype(np.uint16)
    x=cea_mai_lunga(g); y=oracol(g)
    print(x,y); bad+= x!=y
print('diferite',bad,'sec',time.time()-t)
