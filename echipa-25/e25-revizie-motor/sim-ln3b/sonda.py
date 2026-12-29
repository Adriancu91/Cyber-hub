# Sonda sesiunii 62 (e25-revizie-motor): ce instrucțiuni ajung pe drumul „int simbolic”
# (nod construit din NUMELE registrelor, nu din valori) și dacă vreun cuvânt scris în y/mean/rstd depinde de ele.
import sys, collections
import os
CGPU = os.environ.get("CGPU", "../cyber-gpu")  # clona lui Adriancu91/cyber-gpu, ramura g0-g2-fundatie @ 842fcc5
sys.argv = sys.argv[:1]
sys.path.insert(0, CGPU + "/tools/nak")
import compara_ln_fwd as T
hits = collections.Counter()
orig = T.Prog.compute
def compute(self, th, op, args, dsts):
    if not op.startswith(("fadd","fmul","ffma","mufu","fmnmx","frnd","f2i","fsetp","s2r","mov","ldc.b32","r2ur")):
        iv = [self.ival(th, a) if not T.re.fullmatch(r"!?u?p\w+", a) and not a.startswith("LUT") and not a.startswith("[") else a for a in args]
        if any(v is None for v in iv):
            hits[(self.name.split("/")[-1], op)] += 1
    return orig(self, th, op, args, dsts)
T.Prog.compute = compute
T.CZERO = T.const(0); T.CNEGZERO = T.neg(T.CZERO)
A = CGPU + "/tools/nak/out/ln_fwd.sm86.txt"; B = CGPU + "/tools/nak/out2/ln_fwd_q8.sm86.txt"
c = 768
pa = T.run_prog(A, T.clean_lines(A), 256, c, [0, 5])
pb = T.run_prog(B, T.clean_lines(B), 256, c, [0, 5])
print("drum int simbolic:", dict(hits))
# depinde vreun cuvânt scris de un nod "int"?
memo = {}
def has_int(s):
    if not isinstance(s, T.Sym): return False
    if s.i in memo: return memo[s.i]
    t = T.KIND[s.i]
    r = t[0] == "int" or t[0] == "sel" or any(has_int(a) for a in t[1:] if isinstance(a, T.Sym))
    memo[s.i] = r; return r
for nm, p in (("A", pa), ("B", pb)):
    bad = sum(1 for k, v in p.stores.items() if k[0] in (3,4,5) and has_int(v))
    kinds = collections.Counter(T.KIND[v.i][0] for k, v in p.stores.items() if k[0] in (3,4,5) and isinstance(v, T.Sym))
    ops = collections.Counter()
    seen=set()
    def walk(s):
        if not isinstance(s,T.Sym) or s.i in seen: return
        seen.add(s.i); t=T.KIND[s.i]; ops[t[0]]+=1
        for a in t[1:]: walk(a)
    for k,v in p.stores.items():
        if k[0] in (3,4,5): walk(v)
    print(nm, "cuvinte y/mean/rstd care depind de un nod int/sel:", bad, "| rădăcini:", dict(kinds), "| noduri pe drum:", dict(ops))
    print(nm, "toate bufferele scrise:", sorted(collections.Counter(k[0] for k in p.stores).items()))
