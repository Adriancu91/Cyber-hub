"""T44 - model pe procesor al lui P6-639 (ZERO-ACC), scris de noi dupa citirea codului (OS 7ebab605, gpu_i14.rs
r. 18712-18740 urcarea arenei, 18749-18772 m / v la reluare, 18777-18789 1/(S*n), 18800-18817 verificarea noua,
18819-18830 locul 1 de lot; fill_arena_piece r. 15123-15145; Cyber-GPU 367721c grad_accum.rs r. 55-66).

Placa: VRAM-ul are de la inceput resturi (alt rand din aceeasi pornire, Windows). Scrierile prin fereastra VRAM
(put_bytes pe writer) sunt puse deoparte si ajung pe placa la prima trimitere; urcarea arenei (copy RAM -> VRAM)
scrie bucatile direct. Intrebarea: e `acc` tot 0 la pasul 1, si fara a doua scriere a zerourilor?"""
import random

PAGE, ALIGN = 0x10000, 0x100

def layout(base, plan_bytes, n_params, micro2_extra):
    acc = -(-(base + plan_bytes) // ALIGN) * ALIGN
    end = acc + 4 * n_params
    end2 = (-(-end // 256) * 256 + micro2_extra) if micro2_extra else end
    return acc, end, end2

def run(seed, old, resume, micro2, piece):
    rnd = random.Random(seed)
    va_base_probe, va = 0x10_0000_0000, 0x20_0000_0000 + PAGE * rnd.randrange(1, 64)  # amandoua aliniate la pagina
    plan_bytes, n_params = rnd.randrange(1, 40) * 4096 + 4 * rnd.randrange(0, 900), rnd.randrange(1000, 9000)
    extra = rnd.randrange(1, 8) * 4096 if micro2 else 0
    # arena_bytes din proba (r. 16271-16279): (end - probe.base) rotunjit la pagina
    _, _, end_p = layout(va_base_probe, plan_bytes, n_params, extra)
    arena_bytes = -(-(end_p - va_base_probe) // PAGE) * PAGE
    acc, acc_end, _ = layout(va, plan_bytes, n_params, extra)
    vram = bytearray(rnd.getrandbits(8) for _ in range(arena_bytes + PAGE))  # resturi
    pending = []  # scrierile prin fereastra, in ordine
    m_off, v_off, res = va + 64, va + plan_bytes // 2, va + 256
    w = [(va + 1024, [rnd.random() for _ in range(32)])]
    small = [(va + 3072, bytes(rnd.getrandbits(8) for _ in range(64))), (res, b"\0\0\0\0\0\0\x80\x3f")]
    # (greutatile si urcarile mici stau in plan, inaintea lui acc: plan_bytes >= 4096)
    # 1. urcarea arenei, bucata cu bucata: buf.fill(0) + greutati + urcarile mici (fill_arena_piece), apoi copy
    off = 0
    while off < arena_bytes:
        ln = min(piece, arena_bytes - off)
        buf = bytearray(ln)
        cva, cend = va + off, va + off + ln
        for (a, t) in w:
            for i, x in enumerate(t):
                at = a + 4 * i
                if cva <= at < cend:
                    buf[at - cva:at - cva + 4] = int(x * 1e6).to_bytes(4, "little")
        for (a, b) in small:
            lo, hi = max(cva, a), min(cend, a + len(b))
            if lo < hi:
                buf[lo - cva:hi - cva] = b[lo - a:hi - a]
        vram[off:off + ln] = buf
        off += ln
    # 2. reluarea: m si v prin copy, in plan (inaintea lui acc)
    if resume:
        for a in (m_off, v_off):
            vram[a - va:a - va + 64] = bytes(rnd.getrandbits(8) | 1 for _ in range(64))
    # 3. 1/(S*n) la res + 16, prin fereastra
    pending.append((res + 16, (0.5).hex().encode()[:4]))
    # 4. codul vechi: zerourile lui acc prin fereastra; codul nou: doar verificarea
    if old:
        pending.append((acc, bytes(acc_end - acc)))
    else:
        hits = lambda a, n: a < acc_end and a + n > acc
        in_arena = acc >= va and acc_end <= va + arena_bytes
        if not in_arena or any(hits(a, 4 * len(t)) for a, t in w) or any(hits(a, len(b)) for a, b in small):
            return "REFUZAT"
    # 5. prima trimitere: fereastra golita in ordine
    for a, b in pending:
        vram[a - va:a - va + len(b)] = b
    return "ZERO" if not any(vram[acc - va:acc_end - va]) else "MURDAR"

def main():
    rows = []
    bad = {"vechi": 0, "nou": 0}
    refuz = 0
    n = 0
    for seed in range(400):
        for resume in (False, True):
            for micro2 in (False, True):
                for piece in (4096, 3 * 4096 + 512, 1 << 20):
                    n += 1
                    for old in (True, False):
                        r = run(seed, old, resume, micro2, piece)
                        if r == "MURDAR":
                            bad["vechi" if old else "nou"] += 1
                        if r == "REFUZAT":
                            refuz += 1
    print("T44 ZERO-ACC: %d cazuri (400 de forme x reluare da/nu x adunare-loturi da/nu x 3 marimi de bucata), VRAM cu resturi" % n)
    print("  codul vechi (a doua scriere a zerourilor): acc murdar la pasul 1 in %d" % bad["vechi"])
    print("  P6-639 (fara a doua scriere):             acc murdar la pasul 1 in %d, refuzate %d" % (bad["nou"], refuz))
    # contra-proba: daca urcarea s-ar opri inaintea lui acc, modelul trebuie sa vada MURDAR
    print("  contra-proba (urcarea taiata la inceputul lui acc):", contra())
    ok = bad["vechi"] == 0 and bad["nou"] == 0 and refuz == 0 and contra() == "MURDAR"
    print("TRECE" if ok else "PICA")

def contra():
    rnd = random.Random(7)
    va, plan_bytes, n_params = 0x20_0000_0000, 5 * 4096, 2000
    acc, acc_end, _ = layout(va, plan_bytes, n_params, 0)
    vram = bytearray(rnd.getrandbits(8) | 1 for _ in range(acc_end - va + PAGE))
    vram[:acc - va] = bytes(acc - va)  # doar planul urcat
    return "ZERO" if not any(vram[acc - va:acc_end - va]) else "MURDAR"

main()
