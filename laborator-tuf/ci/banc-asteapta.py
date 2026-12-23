#!/usr/bin/env python3
"""The bench waits while the board candidate is built (Adrian's decision of 23 Dec 22:05, the centre's order of 22:06:
power-saver for good, the bench on 8 slots, the candidate built alone). Called by candidat-ceas.sh:
  banc-asteapta.py stop    SIGSTOP to every process under the CI loop (ci-tuf.sh itself waits for them), at a moment when
                           none of them holds the `ports` lock (else the candidate's tests on fixed ports would wait for
                           a frozen holder); tries again every 3 s, up to 10 minutes
  banc-asteapta.py cont    SIGCONT to the same tree
Nothing is killed; the relay, the Dispatcher, the sessions and the candidate are not under the loop and are not touched.
"""
import os, signal, sys, time
from pathlib import Path
def procs():
    out = {}
    for d in Path("/proc").iterdir():
        if d.name.isdigit():
            try:
                st = (d/"stat").read_text(); pp = int(st[st.rindex(")")+2:].split()[1])
                cmd = (d/"cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
            except Exception: continue
            out[int(d.name)] = (pp, cmd)
    return out
def tree():
    P = procs()
    roots = [p for p, (_, c) in P.items() if c.strip() == "bash " + str(Path.home()) + "/proiecte/cyber-hub/laborator-tuf/ci/ci-tuf.sh"]
    out, todo = set(), list(roots)
    while todo:
        x = todo.pop()
        for p, (pp, _) in P.items():
            if pp == x and p not in out: out.add(p); todo.append(p)
    return out
def holds_ports(pids):
    for p in pids:
        try:
            for fd in os.listdir(f"/proc/{p}/fd"):
                if os.readlink(f"/proc/{p}/fd/{fd}").endswith("ports.lock"): return p
        except OSError: pass
    return None
sig = signal.SIGSTOP if sys.argv[1] == "stop" else signal.SIGCONT
for attempt in range(200):
    t = tree()
    for _ in range(2):
        for p in tree():
            try: os.kill(p, sig)
            except OSError: pass
    if sig == signal.SIGCONT: print("reluat", len(t)); break
    h = holds_ports(tree())
    # A process of the bench with the lock file open is taken as holding it (the tests open it only to hold it).
    if h is None: print("inghetat", len(tree()), "procese, nimeni nu tine portul"); break
    for p in tree():
        try: os.kill(p, signal.SIGCONT)
        except OSError: pass
    time.sleep(3)
else:
    print("nu am gasit o clipa fara portul tinut; bancul merge mai departe")
