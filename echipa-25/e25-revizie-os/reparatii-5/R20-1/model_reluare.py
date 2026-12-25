#!/usr/bin/env python3
"""Model pe procesor al jurnalului de reluare EC1-3 (user/src/ec1_reluare.rs din legari/note-ec1/legare.diff, e25-integrator).
Scris de e25-revizie-os, de la zero, după logica citită (nu cod copiat): open/take/known/add/flush/write_out.
Proba A: rulări tăiate la întâmplare (și scrieri rupte, octeți stricați) -> rezultatele finale = ale unei rulări fără tăieri.
Proba B (R20-1): motorul se schimbă între două rulări (alt OS pe stick) -> cu cheia de azi (model, manifest, listă, mod) se iau
rezultate ale motorului vechi; cu versiunea motorului în cheie, nu. SIMULARE, nimic din OS nu rulează aici."""
import hashlib, random, struct, sys

MAGIC, HEADER, RECORD = b"EC1RELU1", 32, 16

def fnv(key, place, q, value):
    h = 0xcbf29ce484222325
    for v in (struct.unpack("<Q", key[:8])[0], place, q[0], *q[1], value):
        for b in struct.pack("<Q", v & 0xFFFFFFFFFFFFFFFF):
            h = ((h ^ b) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

class Cut(Exception):
    pass

class Disk:
    def __init__(self): self.files = {}
    def write(self, name, data, budget):  # budget: câți octeți mai ajung pe disc înainte de tăiere (None = toți)
        if budget is not None and budget[0] < len(data):
            self.files[name] += data[:budget[0]]; raise Cut()
        if budget is not None: budget[0] -= len(data)
        self.files[name] += data

class Journal:
    def __init__(self, disk, base, of, budget):
        self.disk, self.base, self.budget = disk, base, budget
        self.key = hashlib.sha256("".join(s + "\n" for s in of).encode()).digest()[:16]
        self.old, self.at, self.count, self.files, self.waiting, self.own, self.off = [], 0, 0, 0, b"", None, False
        while self.name(self.files + 1) in disk.files:
            self.files += 1
            self.take(disk.files[self.name(self.files)])
    def name(self, n): return f"{self.base}{self.key[:4].hex()}-{n}.partial"
    def take(self, d):
        if len(d) < HEADER or d[:8] != MAGIC or d[16:32] != self.key: return
        frm = struct.unpack("<Q", d[8:16])[0]
        if frm > len(self.old): return
        del self.old[frm:]
        body = d[HEADER:]
        for i in range(0, len(body) - len(body) % RECORD, RECORD):
            self.old.append(struct.unpack("<QQ", body[i:i + RECORD]))
    def known(self, q):
        if self.at >= len(self.old): return None
        v, c = self.old[self.at]
        if fnv(self.key, self.at, q, v) != c:
            del self.old[self.at:]; return None
        self.at += 1; self.count += 1; return v
    def add(self, q, v, tick, every):
        c = fnv(self.key, self.count, q, v); self.count += 1
        if self.off: return
        self.waiting += struct.pack("<QQ", v, c)
        if tick % every == 0: self.flush()
    def flush(self):
        if not self.waiting or self.off: return
        if self.own is None:
            n = self.name(self.files + 1); self.disk.files[n] = b""; self.files += 1; self.own = n
            first = self.count - len(self.waiting) // RECORD
            self.disk.write(n, MAGIC + struct.pack("<Q", first) + self.key, self.budget)
        self.disk.write(self.own, self.waiting, self.budget)
        self.waiting = b""

def run(disk, questions, engine, of, budget, every):
    j = Journal(disk, "note.json.", of, budget)
    out = []
    try:
        for t, q in enumerate(questions):
            v = j.known(q)
            if v is None:
                v = engine(q); j.add(q, v, t + 1, every)
            out.append(v)
            if t % 97 == 96: j.flush()          # capătul unei note
        j.flush()
    except Cut:
        return None, j.at
    return out, j.at

def questions(rng, n):
    qs, w = [], [rng.randrange(50)]
    for _ in range(n):
        w = w + [rng.randrange(50)] if rng.random() < 0.8 else [rng.randrange(50)]
        qs.append((0 if rng.random() < 0.85 else 1 + rng.randrange(4), tuple(w[-8:])))
    return qs

def eng(salt):
    return lambda q: int.from_bytes(hashlib.sha256((salt + repr(q)).encode()).digest()[:8], "little")

def proba_a(seed):
    rng = random.Random(seed); qs = questions(rng, 600); e = eng("motor-1"); of = ["model", "manifest", "lista", "cu cache"]
    want = [e(q) for q in qs]; disk = Disk(); taieri = 0
    while True:
        budget = [rng.randrange(0, 6000)] if taieri < 8 else None
        if disk.files and rng.random() < 0.3:            # un octet stricat pe disc
            n = rng.choice(list(disk.files)); d = bytearray(disk.files[n])
            if d: d[rng.randrange(len(d))] ^= 1 << rng.randrange(8); disk.files[n] = bytes(d)
        out, _ = run(disk, qs, e, of, budget, every=rng.choice([1, 5, 30]))
        if out is not None: return out == want
        taieri += 1

def proba_b(seed, cu_motor_in_cheie):
    rng = random.Random(seed); qs = questions(rng, 600); disk = Disk()
    e1, e2 = eng("motor-1"), eng("motor-2")      # kgr.rs schimbat între rulări (alt OS pe stick)
    of = lambda ver: ["model", "manifest", "lista", "cu cache"] + ([ver] if cu_motor_in_cheie else [])
    run(disk, qs, e1, of("kronos os-A"), [3000], every=5)  # prima rulare, tăiată de ceasul listei
    out, resumed = run(disk, qs, e2, of("kronos os-B"), None, every=5)
    want = [e2(q) for q in qs]
    return out == want, resumed, sum(a != b for a, b in zip(out, want))

if __name__ == "__main__":
    ok = sum(proba_a(s) for s in range(300))
    print(f"Proba A (reluari dupa taieri, scrieri rupte, octeti stricati): {ok} / 300 la fel ca rularea fara taieri")
    for flag, nume in ((False, "cheia de azi (model, manifest, lista, mod)"), (True, "cheia + versiunea motorului (R20-1)")):
        r = [proba_b(s, flag) for s in range(50)]
        print(f"Proba B, {nume}: {sum(x[0] for x in r)} / 50 note = motorul nou; rezultate luate din rularea veche, in medie "
              f"{sum(x[1] for x in r) / 50:.0f}; raspunsuri ale motorului vechi in nota, in medie {sum(x[2] for x in r) / 50:.0f}")
    sys.exit(0 if ok == 300 else 1)
