import json, math, os, sys
import numpy as np, torch
sys.path.insert(0, "/home/claude/run/e25-sim-a/cod")
from model import Model
from bpe import Codor
torch.set_num_threads(2)
D="/home/claude/sim-v4k"; W=129
cod=Codor(json.load(open(D+"/contopiri.json"))); lung=np.array([len(b) for b in cod.octeti],float)
sim=np.fromfile(D+"/proba.bin",dtype=np.uint16); nw=sim.size//W
idx=np.arange(nw*W).reshape(nw,W)[:,1:].reshape(-1); octe=lung[sim[idx]].sum()
pt=np.fromfile("/home/claude/g2/lucru/pt-proba-v4096.f64",dtype="<f8")[idx]
out={}
for s in (1,2):
    m=Model(vocab=4096); m.load_state_dict(torch.load("/home/claude/m1/v4096-s%d.pt"%s)); m.eval()
    x=torch.from_numpy(sim[:nw*W].astype(np.int64)).view(-1,W); pm=[]
    with torch.no_grad():
        for j in range(0,x.size(0),32):
            b=x[j:j+32]; pm.append(torch.softmax(m(b[:,:-1]).double(),-1).gather(-1,b[:,1:].unsqueeze(-1)).squeeze(-1).reshape(-1))
    pm=torch.cat(pm).numpy()
    f=lambda q: float(-np.log(q).sum()/math.log(2)/octe)
    o=f(pm); r={"oprit":o}
    for lam in (0.07,0.4):
        r["lam%g"%lam]=f((1-lam)*pm+lam*pt)/o-1
    out["s%d"%s]=r; print(s,r,flush=True)
json.dump(out,open(sys.argv[1],"w"),indent=1)
