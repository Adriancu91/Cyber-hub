# T71 / RO71-1: model on the processor of kronos-antrenare's run() (P6-695) against the kernel's terminals (term.rs):
# each term_open starts a shell thread that lives until the window ends (close_owned); a command answers after
# `slow_ms`. Old code: one term_open per read; new code (RO71-1.diff): one shell kept, `pending` after a cut wait.
WAIT_MS = 180_000
PROMPT = "cyber> "

class Kernel:
    def __init__(s, slow_ms): s.slow, s.terms, s.now = slow_ms, {}, 0
    def open(s):
        i = len(s.terms) + 1
        s.terms[i] = {"out": PROMPT, "queue": [], "busy_until": None, "running": 0}
        return i
    def write(s, i, cmd):
        s.terms[i]["queue"].append(cmd)
    def step(s, ms):
        s.now += ms
        for t in s.terms.values():
            if t["busy_until"] is None and t["queue"]:
                t["queue"].pop(0); t["busy_until"] = s.now + s.slow
            if t["busy_until"] is not None and s.now >= t["busy_until"]:
                t["out"] += "antrenare punct-513: rand\n" + PROMPT; t["busy_until"] = None
    def read(s, i):
        o = s.terms[i]["out"]; s.terms[i]["out"] = ""; return o
    def reading_now(s): return sum(1 for t in s.terms.values() if t["busy_until"] is not None)

def run_old(k, cmd):
    i = k.open(); seen = ""
    for _ in range(500):
        seen += k.read(i)
        if seen.endswith(PROMPT): break
        k.step(10)
    k.write(i, cmd); out, waited, peak = "", 0, 0
    while True:
        out += k.read(i)
        if out.endswith(PROMPT): return ("ok", peak)
        if waited >= WAIT_MS: return ("err", peak)
        k.step(20); waited += 20; peak = max(peak, k.reading_now())

def run_new(k, sh, cmd):
    if sh["id"] <= 0:
        sh["id"] = k.open(); sh["pending"] = False; seen = ""
        for _ in range(500):
            seen += k.read(sh["id"])
            if seen.endswith(PROMPT): break
            k.step(10)
    if not sh["pending"]:
        k.write(sh["id"], cmd); sh["pending"] = True
    out, waited, peak = "", 0, 0
    while True:
        out += k.read(sh["id"])
        if out.endswith(PROMPT): sh["pending"] = False; return ("ok", peak)
        if waited >= WAIT_MS: return ("err", peak)
        k.step(20); waited += 20; peak = max(peak, k.reading_now())

fails = 0
for slow, presses in [(15_000, 5), (250_000, 3)]:
    k = Kernel(slow); res = [run_old(k, "antrenare punct-513") for _ in range(presses)]
    old = (len(k.terms), max(p for _, p in res), [r for r, _ in res])
    k = Kernel(slow); sh = {"id": 0, "pending": False}; res = [run_new(k, sh, "antrenare punct-513") for _ in range(presses)]
    new = (len(k.terms), max(p for _, p in res), [r for r, _ in res])
    print(f"citire {slow/1000:.0f} s, {presses} citiri (prima + r): VECHI shell-uri {old[0]}, citiri deodata {old[1]}, {old[2]} | NOU shell-uri {new[0]}, citiri deodata {new[1]}, {new[2]}")
    if new[0] != 1 or new[1] > 1: fails += 1
    if presses > 1 and old[0] == 1: fails += 1   # the model must show the defect on today's code
print("TOATE TREC" if fails == 0 else f"PICA {fails}")
