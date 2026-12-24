# e25-memoria, SIM-G2: măsurile (aceleași funcții ca simG_mas.py, scrise de noi) pe răspunsurile din simG2_gen.py.
#   python3 simG2_mas.py --date /home/claude/sim-v4k --iesiri ../rezultate/simG2/iesiri --rez ../rezultate/simG2 --set reglaj [--vocab 4096]
# (a) cea mai lungă bucată identică cu textul numărat A și câte răspunsuri au una de peste 12 simboluri;
# (b) câte răspunsuri au o bucată de 4 simboluri de 3 ori la rând; (c) potrivirea primelor 8 cu continuarea adevărată.
import argparse, glob, json, os
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--iesiri", required=True)
p.add_argument("--rez", required=True)
p.add_argument("--set", required=True)
p.add_argument("--vocab", type=int, default=4096)
a = p.parse_args()

A = np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16)
AB = A.astype("<u2").tobytes()


def in_A(bucata):
    """Apare șirul de simboluri identic (aliniat la simbol) în A? Căutare exactă în octeți."""
    pat = bucata.astype("<u2").tobytes()
    i = AB.find(pat)
    while i != -1 and i % 2:
        i = AB.find(pat, i + 1)
    return i != -1


def cea_mai_lunga(g):
    """Cea mai lungă bucată consecutivă din g care apare în A (în simboluri). Exact: lungimea crește doar
    cât se găsește o bucată mai lungă cu o unitate (dacă o bucată de L + 1 e în A, și toate bucățile ei sunt)."""
    L, n = 0, len(g)
    for s in range(n):
        while s + L < n and in_A(g[s:s + L + 1]):
            L += 1
        if s + L >= n:
            break
    return L


def repetari(g):
    bucla = np.zeros(len(g), bool)
    for i in range(len(g) - 11):
        if np.array_equal(g[i:i + 4], g[i + 4:i + 8]) and np.array_equal(g[i:i + 4], g[i + 8:i + 12]):
            bucla[i:i + 12] = True
    return bool(bucla.any()), float(bucla.mean())


def masoara(G, Y):
    lungi = [cea_mai_lunga(g) for g in G]
    rep = [repetari(g) for g in G]
    p8 = (G[:, :8] == Y[:, :8]).sum(1)
    pref = [int(np.argmin(np.r_[r, False])) for r in (G[:, :8] == Y[:, :8])]  # câte de la început, la rând
    return {"a1_media_celei_mai_lungi": float(np.mean(lungi)), "a2_raspunsuri_peste_12": int(sum(l > 12 for l in lungi)),
            "a_mediana": float(np.median(lungi)), "a_max": int(max(lungi)),
            "b_raspunsuri_cu_repetari": int(sum(r for r, _ in rep)),
            "b_parte_simboluri_in_bucle": float(np.mean([f for _, f in rep])),
            "c_potrivite_din_8": float(p8.mean()), "c_inceput_potrivit_exact": float(np.mean(pref)),
            "lungimi": lungi}


Y = np.load(os.path.join(a.iesiri, "adevarat-%s.npy" % a.set))
out = os.path.join(a.rez, "masuri-%s-v%d.json" % (a.set, a.vocab))
rez = json.load(open(out)) if os.path.exists(out) else {}
if "adevarat" not in rez:
    mm = masoara(Y, Y)
    for k in ("c_potrivite_din_8", "c_inceput_potrivit_exact"):
        mm.pop(k)
    rez["adevarat"] = mm
for f in sorted(glob.glob(os.path.join(a.iesiri, "%s-v%d-s*.npy" % (a.set, a.vocab)))):
    e = os.path.basename(f)[:-4]
    if e in rez:
        continue
    G = np.load(f)
    rez[e] = masoara(G, Y)
    print(e, {k: v for k, v in rez[e].items() if k != "lungimi"}, flush=True)
    json.dump(rez, open(out, "w"), indent=0)
json.dump(rez, open(out, "w"), indent=0)
