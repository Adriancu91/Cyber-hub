# Trecerea 62 (e25-revizie-os): modelul pe procesor al asezarii partilor unui pas #513 in zona de comenzi de 1 MiB,
# dupa WorkQueue::place (Cyber-GPU e9c4ba4, work_queue.rs) si ordinea din gpu_i14.rs r. 21209-21388 (paza pe doua locuri).
# Scris de noi. Rulare: python3 model_zona_comenzi.py <taietura> (taietura = lansarea lui opt_step; 7633 lansari, parti de 255).
import collections,sys
SIZE=1<<20
cut=int(sys.argv[1]) if len(sys.argv)>1 else 7600
N=7633; split=255
def parts(n):
    out=[];
    while n>0: k=min(n,split); out.append(k); n-=k
    return out
p1=parts(cut); p2=parts(N-cut)
b=lambda n:32+48*n
fl=collections.deque()  # (start,end,id)
def place(by):
    if not fl: return 0
    old,new=fl[0],fl[-1]
    if new[0]>=old[0]:
        if SIZE-new[1]>=by: return new[1]
        if old[0]>=by: return 0
        return None
    return new[1] if old[0]-new[1]>=by else None
def send(tag,n):
    off=place(b(n)); assert off is not None,("noroom",tag)
    fl.append((off,off+b(n),tag)); return off
def wait(tag):
    assert fl[0][2]==tag,("out of order",tag,fl[0][2]); fl.popleft()
log={}
# step1: p1 sent at start
for j,n in enumerate(p1): log[(1,j+1)]=send((1,j+1),n)
for k in range(1,12):
    for j in range(len(p1)): wait((k,j+1))
    for j,n in enumerate(p2): log[(k,len(p1)+j+1)]=send((k,len(p1)+j+1),n)
    for j,n in enumerate(p1): log[(k+1,j+1)]=send((k+1,j+1),n)
    for j in range(len(p2)): wait((k,len(p1)+j+1))
print("p1",len(p1),"p2",len(p2))
wraps=[key for key,v in sorted(log.items()) if v==0]
print("parts at offset 0:",wraps)
for key in [(11,11),(11,12),(11,13),(10,12),(3,12)]: print(key,log[key], log[key]+b(p1[0]))
