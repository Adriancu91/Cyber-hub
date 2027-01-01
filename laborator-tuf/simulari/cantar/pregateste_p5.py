# P-5 (C-221): Romanian text for the small optimizer-state test. Written from scratch.
# Reads the public Wikipedia RO article file (CC BY-SA 4.0), keeps articles without holes,
# puts every 50th article (by id) in the held-out set, and writes raw UTF-8 bytes.
#   python3 -I pregateste_p5.py ARTICOLE.jsonl OUTDIR
import hashlib, json, sys

src, out = sys.argv[1], sys.argv[2]
INV, VAL = 20_000_000, 2_000_000
inv, val = bytearray(), bytearray()
seen = 0
with open(src, encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        seen += 1
        if d.get("goluri", 0) or not d.get("text"):
            continue
        b = (d["text"].strip() + "\n\n").encode("utf-8")
        if int(hashlib.sha256(str(d["id"]).encode()).hexdigest()[:8], 16) % 50 == 0:
            if len(val) < VAL:
                val += b
        elif len(inv) < INV:
            inv += b
        if len(inv) >= INV and len(val) >= VAL:
            break
man = {"sursa": src.rsplit("/", 1)[-1], "sursa_randuri_citite": seen}
for name, buf in (("inv", inv), ("val", val)):
    open(f"{out}/{name}.bin", "wb").write(buf)
    man[name] = {"octeti": len(buf), "sha256": hashlib.sha256(buf).hexdigest()}
json.dump(man, open(f"{out}/MANIFEST.json", "w"), indent=1)
print(json.dumps(man))
