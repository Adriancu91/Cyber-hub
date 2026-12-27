"""Trecerea 42 (e25-revizie-os): modele pe procesor pentru P6-636 (OS 84701ee, biblioteca Cyber-GPU 367721c).
Scrise de noi, dupa codul citit (nefinit.rs r. 773-880; attn_fold.rs first_inside / finish_folded; gpu_i14.rs r. 18617-18650).
SIMULARE pe procesor: nimic pe placa, nimic in QEMU.
(A) regula cheii G (resumed_with_grow) pe punctele reale de pe disc si pe cele pe care le va scrie noaptea;
(B) first_inside + scutirea 0x708 fata de vechea bucla (cb9f0e6), pe date intamplatoare."""
import random, struct

CEIL, FLOOR, GMIN, GMAX, GDEF = 16384, 1, 100, 2000, 2000

def grow_key(k):
    if k is None: return None
    v = int(k)
    if not (GMIN <= v <= GMAX): raise ValueError("cheia garda_creste nu e in 100...2000")
    return v

def resumed(g_row, scale, good, redos):
    s = CEIL if scale is None else int(scale)
    if s < FLOOR or s > CEIL or (s & (s - 1)): raise ValueError("scara nu e putere a lui 2")
    gd = 0 if good is None else int(good)
    if s < CEIL and gd >= g_row: raise ValueError("garda_buni >= G sub plafon")
    return s

def resumed_with_grow(g_row, scale, good, redos, grow):
    key = grow_key(grow)
    s = resumed(g_row, scale, good, redos)
    if key is not None and key != g_row: return "REFUZAT (alt G)"
    if key is None and s < CEIL and g_row != GDEF: return "REFUZAT (fara cheie, sub plafon)"
    return "PRIMIT"

def os_line(grow, g_row, scale):  # gpu_i14.rs: at_ceiling = scara lipsa sau "16384"; grow_key_line
    at_ceiling = scale is None or scale.strip() == str(CEIL)
    try: k = grow_key(grow)
    except ValueError: return "NU"
    ok = (k == g_row) if k is not None else (at_ceiling or g_row == GDEF)
    return "DA" if ok else "NU"

cases = [
    # (eticheta, G-ul randului, cheile punctului: scara, garda_buni, garda_refaceri, garda_creste, asteptat)
    ("copia 88.000 (cand-801k, fara chei) + --garda-creste 250 (proba fab92af, dupa R40-1)", 250, (None, None, None, None), "PRIMIT"),
    ("punct.ck 117.064 (noaptea 2: scara 16384, buni 20775, refaceri 3, fara G) + G 250", 250, ("16384", "20775", "3", None), "PRIMIT"),
    ("punct.ck 117.064 + randul fara --garda-creste (G 2000)", 2000, ("16384", "20775", "3", None), "PRIMIT"),
    ("punct scris de noaptea cu G 250, la plafon, reluat cu G 250 (a doua pornire, aceeasi lista)", 250, ("16384", "40", "3", "250"), "PRIMIT"),
    ("acelasi punct, sub plafon (8192, buni 100), reluat cu G 250", 250, ("8192", "100", "4", "250"), "PRIMIT"),
    ("punct G 250 reluat de un rand scris de mana fara --garda-creste (CGQ-1)", 2000, ("16384", "40", "3", "250"), "REFUZAT (alt G)"),
    ("punct scris pe 84701ee cu paza fara --garda-creste (cheia 2000) reluat cu G 250", 250, ("16384", "500", "0", "2000"), "REFUZAT (alt G)"),
    ("punct vechi fara cheie G sub plafon (8192, buni 120) reluat cu G 250", 250, ("8192", "120", "1", None), "REFUZAT (fara cheie, sub plafon)"),
    ("punct G 250 sub plafon cu buni 260 >= G (nu se poate scrie asa) reluat cu G 250", 250, ("8192", "260", "1", "250"), "EROARE"),
]
ok_all = True
for name, g, (sc, gd, rd, gr), want in cases:
    try: got = resumed_with_grow(g, sc, gd, rd, gr)
    except ValueError: got = "EROARE"
    line = os_line(gr, g, sc)
    agree = (line == "DA") == (got == "PRIMIT") or got == "EROARE"
    ok = got == want and agree
    ok_all &= ok
    print(f"{'DA' if ok else 'NU'}  (A) {name}: {got}; randul din raport `garda_creste ...: {line}`")

def le64(b, i): return struct.unpack_from("<Q", b, i)[0]

def old(zone, co, size, ours, inside):
    i = 0
    while i + 8 <= size:
        if inside(le64(zone, co + i)) and not (ours and i == 0x708): return True
        i += 4
    return False

def first_inside(b, inside):
    n4 = len(b) // 4
    for j in range(n4 - 1):
        if inside(le64(b, 4 * j)): return 4 * j
    return None

def new(zone, co, size, ours, inside):
    i = first_inside(zone[co:co + size], inside)
    if i is None: return False
    return (not (ours and i == 0x708)) or first_inside(zone[co + 0x70c:co + size], inside) is not None

def make_inside(zones, zb):
    zs = sorted(zones)
    if not zs: return lambda x: False
    lo, hi = zs[0], zs[-1] + zb
    import bisect
    def f(x):
        if x < lo or x >= hi: return False
        i = bisect.bisect_right(zs, x)
        return i > 0 and x - zs[i - 1] < zb
    return f

rnd = random.Random(42)
bad = 0; N = 20000
for t in range(N):
    zb = rnd.choice([0x100, 0x1000, 0x40000])
    zones = [rnd.randrange(0x1000, 0x100000) & ~0xff for _ in range(rnd.randrange(0, 6))]
    ins_old = lambda x, zones=zones, zb=zb: any(p <= x < p + zb for p in zones)
    ins_new = make_inside(zones, zb)
    size = rnd.choice([rnd.randrange(0, 64), 0x700, 0x710, 0x714, 0x800, rnd.randrange(0x700, 0x900)])
    co = rnd.randrange(0, 16) * 4
    zone = bytearray(rnd.getrandbits(8) for _ in range(co + size + 8))
    # plant zone pointers at random 4-byte offsets, often at 0x708 (the folded program's own p)
    for _ in range(rnd.randrange(0, 3)):
        if zones and size >= 8:
            off = rnd.choice([0x708, rnd.randrange(0, (size - 8) // 4 + 1) * 4]) if size >= 0x710 else rnd.randrange(0, (size - 8) // 4 + 1) * 4
            struct.pack_into("<Q", zone, co + off, rnd.choice(zones) + rnd.randrange(0, zb))
    ours = rnd.random() < 0.6
    x = rnd.randrange(0, 0x200000)
    if ins_old(x) != ins_new(x): bad += 1
    if old(zone, co, size, ours, ins_old) != new(zone, co, size, ours, ins_new): bad += 1
print(f"{'DA' if bad == 0 else 'NU'}  (B) first_inside + scutirea 0x708 + cautarea binara = vechea bucla: {N} incercari, {bad} deosebiri")
ok_all &= bad == 0
print("TOATE DA" if ok_all else "CEVA NU")
