# Turns the shelf slices (jsonl, field "text") into raw UTF-8 bytes, texts separated by a 0 byte.
# wikisource part 0 -> wikisource.bin, part 1 -> martor-amestecat.bin (shuffled later by the trainer).
import json, sys, os
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
def write(name, texts):
    b = b"\0".join(t.encode("utf-8") for t in texts)
    open(os.path.join(dst, name + ".bin"), "wb").write(b)
    print(name, len(texts), len(b))
for nm in ["wikisource", "dgt-acquis", "europarl", "dgt-tm-2012", "eltec", "busola"]:
    parts = {}
    for line in open(os.path.join(src, nm + ".jsonl"), encoding="utf-8"):
        r = json.loads(line)
        parts.setdefault(r.get("parte", 0), []).append(r["text"])
    if nm == "wikisource":
        write("wikisource", parts[0]); write("martor-amestecat", parts[1])
    else:
        assert list(parts) == [0], (nm, list(parts))
        write(nm, parts[0])
