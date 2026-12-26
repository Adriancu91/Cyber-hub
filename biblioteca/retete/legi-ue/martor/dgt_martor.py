"""Martorul lui `unelte/dgt_acquis` (regulile DA0-DA4, `rafturi/legi.md` §10), doar Python standard.
python3 -I dgt_martor.py data.ro.txt data.a1.txt IESIRE [--persoane]  ->  aceleasi trei fisiere ca programul."""
import json, os, sys

MIN = 100
TIPARE = ["data nașterii", "data nasterii", "locul nașterii", "locul nasterii", "pașaport", "pasaport",
          "privind numirea", "de numire a"]

def cauta(t):
    return t.lower().replace("ş", "ș").replace("ţ", "ț")

def main(ro, a1, out, pers):
    os.makedirs(out, exist_ok=True)
    R = open(ro, encoding="utf-8", newline="\n").read().split("\n")
    A = open(a1, encoding="utf-8", newline="\n").read().split("\n")
    # ca BufRead::lines: ultimul "\n" nu face un rand gol in plus
    if R and R[-1] == "": R.pop()
    if A and A[-1] == "": A.pop()
    if len(R) != len(A):
        sys.exit("DA0")
    docs, vazute, n = [], {}, {"goale": 0, "fara": 0, "reluate": 0}
    cur = None
    for a, r in zip(A, R):
        a, r = a.rstrip("\r"), r.rstrip("\r")
        if cur is None or cur[0] != a:
            if cur is not None:
                if cur[2]: docs.append((cur[1], cur[2]))
                else: n["fara"] += 1
            k = vazute.get(a, 0) + 1
            vazute[a] = k
            if k > 1: n["reluate"] += 1
            cur = (a, a if k == 1 else f"{a}~{k}", [])
        if r.strip() == "": n["goale"] += 1
        else: cur[2].append(r)
    if cur is not None:
        if cur[2]: docs.append((cur[1], cur[2]))
        else: n["fara"] += 1
    sc = scr = cs = pp = ca = 0
    with open(f"{out}/docs.jsonl", "w", encoding="utf-8", newline="\n") as fd, \
         open(f"{out}/afara.tsv", "w", encoding="utf-8", newline="\n") as fa:
        for i, p in docs:
            t = "\n".join(p); c = len(t.split())
            m = tip = None
            if c < MIN: m = "SCURT"
            elif pers:
                tip = next((x for x in TIPARE if x in cauta(t)), None)
                if tip: m = "PERSOANE"
            if m:
                if m == "SCURT": sc += 1
                else: pp += 1
                ca += c
                fa.write(f"{i}\t{m}\t{c}\t{tip or ''}\n")
            else:
                scr += 1; cs += c
                fd.write(json.dumps({"id": i, "paragrafe": len(p), "cuvinte": c, "text": t}, ensure_ascii=False,
                                    separators=(",", ":")) + "\n")
    j = ("{\n" f" \"program\": \"dgt_acquis 0.1.0{' --persoane' if pers else ''}\",\n \"randuri\": {len(R)},\n"
         f" \"randuri_ro_goale\": {n['goale']},\n \"documente_fara_ro\": {n['fara']},\n \"reluate\": {n['reluate']},\n"
         f" \"documente_scrise\": {scr},\n \"cuvinte_scrise\": {cs},\n \"afara_SCURT\": {sc},\n"
         f" \"afara_PERSOANE\": {pp},\n \"cuvinte_afara\": {ca}\n}}\n")
    open(f"{out}/numaratori.json", "w", encoding="utf-8", newline="\n").write(j)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--persoane" in sys.argv[4:])
