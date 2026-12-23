#!/usr/bin/env python3
"""SIMULARE pe procesor (e25-revizie-os, zona 9): `fs::bucati::write_safe` + `recover` la o oprire bruscă.

Scris de noi, de la zero, după ordinea scrierilor citită în `kernel/src/fs/bucati.rs` (`write_safe_parts`, `recover`)
și `kernel/src/fs/fat32.rs` (`create`/`add_entry`, `write`, `rename`, `remove`), depozitul cyber-universe, `main`
la `6a08c8b1`. Nu e codul OS-ului și nu rulează pe placă: e un model mic al stării de pe disc (intrările din dosar,
lanțurile din FAT, ce versiune e în clustere), cu o scriere = o schimbare a unui sector.

Două feluri de disc:
  - „în ordine”: tot ce s-a scris înainte de tăiere e pe disc;
  - „cache volatil”: ce era înainte de ultima golire (flush) e pe disc; din scrierile de după ea, oricare submulțime.
Rulare: python3 -I model_scriere_sigura.py   (fără dependențe; ieșirea e în rezultat_model_scriere_sigura.txt)
"""
from itertools import combinations

P, OLD, NEW = "punct.ck", "punct.ck.vechi", "punct.ck.nou"
C_OLD, C_NEW = 1, 2


def start():
    # path -> (primul cluster, mărime); alloc: clusterul e ocupat în FAT; data: ce versiune e în cluster
    return {"ent": {P: (C_OLD, 100)}, "alloc": {C_OLD: True}, "data": {C_OLD: "VECHE"}}


def op_set(name, val):
    def f(s):
        s["ent"][name] = val
    return f


def op_del(name):
    def f(s):
        s["ent"].pop(name, None)
    return f


def op_alloc(c, on):
    def f(s):
        s["alloc"][c] = on
    return f


def op_data(c, what):
    def f(s):
        s["data"][c] = what
    return f


# Ferestrele dintre goliri (write_safe_parts, după `recover` curat), în ordinea din cod.
WINDOWS = [
    [  # create(new) + write(new) ; apoi flush(new)
        ("creez intrarea .nou (cluster 0, marime 0)", op_set(NEW, (0, 0))),
        ("alloc_run: lantul nou in FAT", op_alloc(C_NEW, True)),
        ("datele noi in clustere", op_data(C_NEW, "NOUA")),
        ("update_entry .nou (cluster, marime)", op_set(NEW, (C_NEW, 100))),
    ],
    [  # rename(path -> .vechi), rename(.nou -> path) ; apoi flush(path)
        ("rename 1: add_entry .vechi (marime 0)", op_set(OLD, (C_OLD, 0))),
        ("rename 1: update_entry .vechi", op_set(OLD, (C_OLD, 100))),
        ("rename 1: E5 pe intrarea path", op_del(P)),
        ("rename 2: add_entry path (marime 0)", op_set(P, (C_NEW, 0))),
        ("rename 2: update_entry path", op_set(P, (C_NEW, 100))),
        ("rename 2: E5 pe intrarea .nou", op_del(NEW)),
    ],
    [  # remove(.vechi) ; apoi flush(path)
        ("remove .vechi: E5 pe intrare", op_del(OLD)),
        ("remove .vechi: lantul eliberat in FAT", op_alloc(C_OLD, False)),
    ],
]


def remove(s, name):
    c, _ = s["ent"].pop(name)
    if c != 0:
        s["alloc"][c] = False  # free_chain: tot lantul primului cluster


def recover(s):
    has = lambda n: n in s["ent"]
    if has(OLD):
        if has(P):
            remove(s, OLD)
        else:
            s["ent"][P] = s["ent"].pop(OLD)
    if has(NEW):
        remove(s, NEW)


def verdict(s):
    if P not in s["ent"]:
        return "LIPSESTE (nicio versiune)"
    c, size = s["ent"][P]
    if c == 0 or size == 0:
        return "GOL (marime 0; nicio versiune)"
    if not s["alloc"].get(c, False):
        return "ARATA SPRE CLUSTERE ELIBERATE (nicio versiune; se va amesteca)"
    return "versiunea " + s["data"][c]


def apply(ops):
    s = start()
    for _, f in ops:
        f(s)
    return s


def in_order():
    flat = [w for win in WINDOWS for w in win]
    rows = []
    for k in range(len(flat) + 1):
        s = apply(flat[:k])
        recover(s)
        after = flat[k - 1][0] if k else "(inainte de prima scriere)"
        rows.append((k, after, verdict(s)))
    return rows


def volatile():
    counts = {}
    done = []
    for win in WINDOWS:
        for k in range(1, len(win) + 1):
            prefix = win[:k]
            for r in range(len(prefix) + 1):
                for sub in combinations(range(len(prefix)), r):
                    s = apply(done + [prefix[i] for i in sub])
                    recover(s)
                    v = verdict(s)
                    counts[v] = counts.get(v, 0) + 1
        done += win
    return counts


def main():
    out = ["SIMULARE pe procesor: write_safe + recover la o oprire brusca (model scris de noi; main 6a08c8b1)", ""]
    out.append("1. Disc care scrie in ordine: taiere dupa fiecare scriere, apoi recover")
    bad = 0
    for k, after, v in in_order():
        mark = "" if v.startswith("versiunea") else "   <-- PIERDERE"
        bad += 0 if v.startswith("versiunea") else 1
        out.append(f"  {k:2d} dupa: {after:45s} -> {v}{mark}")
    out.append(f"  cazuri fara nicio versiune buna: {bad}")
    out.append("")
    out.append("2. Disc cu cache volatil (orice submultime a scrierilor de dupa ultima golire), apoi recover")
    counts = volatile()
    total = sum(counts.values())
    for v, n in sorted(counts.items(), key=lambda x: -x[1]):
        out.append(f"  {n:4d} / {total}  {v}")
    text = "\n".join(out) + "\n"
    print(text, end="")
    with open("rezultat_model_scriere_sigura.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
