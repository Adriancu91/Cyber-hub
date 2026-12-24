"""The cases of the OS scenario `note-r4`, taken from the vectors of e25-note (invented data, Python's own answers).

    python3 -I fa_cazuri.py <hub> <OS clone>

Writes, in the OS clone: tests/disk/note-r4/nr4/<case>/... (the files of each case, as the vector gives them),
tests/disk/note-r4/nr4/cazuri.txt (one line per case: name, the exit code Python gave, the arguments with the paths
under /disk/nr4/<case>/) and tests/note-r4/asteptat.json (what Python wrote and printed). Taken: the first cases of
each kind, in the order of the vector files (r4_noteaza_1, r4_scurgeri_1, r4_parquet_1), N good and M refused; cases the
crate marks as its own limit ("limita") are left out.
"""
import json, os, sys

hub, osdir = sys.argv[1], sys.argv[2]
vec = os.path.join(hub, "echipa-25/e25-note/vectori")
take = [("r4_noteaza_1.json", 10, 5), ("r4_scurgeri_1.json", 11, 4), ("r4_parquet_1.json", 7, 3)]
disk = os.path.join(osdir, "tests/disk/note-r4/nr4")
os.makedirs(disk, exist_ok=True)
lines, want = [], {}
for name, n_ok, n_bad in take:
    j = json.load(open(os.path.join(vec, name), encoding="utf-8"))
    ok = bad = 0
    for c in j["cazuri"]:
        if c.get("limita") in (True, "True"):
            continue
        py = c["python"]
        good = py["iesire"] == 0
        if (good and ok >= n_ok) or (not good and bad >= n_bad):
            continue
        a = c["argv"]
        if "--iesire" not in a or "--dest" not in a:
            continue
        ok, bad = ok + good, bad + (not good)
        case = c["nume"]
        root = "/disk/nr4/" + case
        for path, v in c["fisiere"].items():
            p = os.path.join(disk, case, path)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            b = v["t"].encode("utf-8") if "t" in v else bytes.fromhex(v["h"])
            open(p, "wb").write(b)
        args = []
        for i, x in enumerate(a):
            path_arg = i > 0 and a[i - 1] in ("--dest", "--raspunsuri", "--excluse", "--iesire") or (
                "--antrenare" in a and a.index("--antrenare") < i and not x.startswith("--")
                and all(not y.startswith("--") for y in a[a.index("--antrenare") + 1:i]))
            args.append(root + "/" + x if path_arg else x)
        os.makedirs(os.path.join(disk, case), exist_ok=True)
        code = 0 if good else 1
        lines.append("\t".join([case, str(code), c["program"]] + args))
        want[case] = {"program": c["program"], "cod": code, "iesire": a[a.index("--iesire") + 1],
                      "fisier": py["fisier"], "ecran": py["ecran"], "mesaj": None if good else py["iesire"]}
open(os.path.join(disk, "cazuri.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
os.makedirs(os.path.join(osdir, "tests/note-r4"), exist_ok=True)
json.dump(want, open(os.path.join(osdir, "tests/note-r4/asteptat.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
print(len(lines), "cazuri;", sum(v["cod"] == 0 for v in want.values()), "bune")
