#!/usr/bin/env python3
"""The bench waits while the board candidate is built (Adrian's decision of 23 Dec 22:05, the centre's order of 22:06:
power-saver for good, the bench on 8 slots, the candidate built alone). Called by candidat-ceas.sh:
  banc-asteapta.py stop    SIGSTOP to the bench's launchers only (see `schedulers`): the tests already running end
                           by themselves (a few minutes at most) and free their slots and the `ports` lock
  banc-asteapta.py cont    SIGCONT to every process under the CI loop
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
def schedulers():
    """The bench's own launchers (the copies of tools/candidat.sh under the CI loop): stopped, they start no new test and
    no new build, while the tests already running finish within their own time limits. Freezing those tests too (the
    first version, 23 Dec 22:34) made 7 of them fail on time when they went on: their clock had kept going."""
    P = procs()
    # Only the launcher itself, not its subshells: a subshell runs one test and may hold the `ports` lock; frozen as it
    # was about to exit (24 Dec 15:44), it kept the lock and the board candidate waited for it for 1 h 40 min.
    return [p for p in tree() if "/tools/candidat.sh" in P.get(p, (0, ""))[1]
            and "/tools/candidat.sh" not in P.get(P[p][0], (0, ""))[1]]


sig = signal.SIGSTOP if sys.argv[1] == "stop" else signal.SIGCONT
pids = schedulers() if sig == signal.SIGSTOP else list(tree())
for _ in range(2):
    for p in (schedulers() if sig == signal.SIGSTOP else tree()):
        try:
            os.kill(p, sig)
        except OSError:
            pass
print(("bancul nu mai porneste teste noi" if sig == signal.SIGSTOP else "reluat"), len(pids), "procese")
