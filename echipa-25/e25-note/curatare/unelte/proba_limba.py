"""§4: alegerea pragului „altceva” pe `dev` și proba pe `test` (UD, CC BY-SA 4.0 / CC BY 4.0; textul rămâne în afara
hub-ului, în hub intră doar cifrele). Rulare: python3 -I unelte/proba_limba.py DOSAR_UD (dev|test) [PRAG_MII]"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import limba_martor as L

UD = {"ro": "UD_Romanian-RRT/ro_rrt", "en": "UD_English-EWT/en_ewt", "fr": "UD_French-GSD/fr_gsd",
      "de": "UD_German-GSD/de_gsd", "es": "UD_Spanish-AnCora/es_ancora", "pt": "UD_Portuguese-Bosque/pt_bosque",
      "tr": "UD_Turkish-BOUN/tr_boun"}
LIC = {"ro": "CC BY-SA 4.0", "en": "CC BY-SA 4.0", "fr": "CC BY-SA 4.0", "de": "CC BY-SA 4.0", "es": "CC BY 4.0",
       "pt": "CC BY-SA 4.0", "tr": "CC BY-SA 4.0"}

def bucati(ud, lb, impartire, k):
    with open(os.path.join(ud, UD[lb] + f"-ud-{impartire}.conllu"), encoding="utf-8") as f:
        ps = [l[9:].rstrip("\n") for l in f if l.startswith("# text = ")]
    return [" ".join(ps[i:i + k]) for i in range(0, len(ps) - k + 1, k)]

def main():
    ud, imp = sys.argv[1], sys.argv[2]
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vectori")
    if imp == "dev":
        rez = {}
        for lb in UD:
            for k in (1, 3):
                for t in bucati(ud, lb, "dev", k):
                    r = L.ghiceste(t, prag_mii=-10 ** 9)
                    if r["limba"] == "scurt":
                        continue
                    m = max(r["ro_mii"], r["en_mii"]) if r["limba"] in ("ro", "en") else None
                    rez.setdefault((lb, k), []).append((r["limba"], m))
        best = None
        for T in range(-9000, -1000, 25):
            err = tot = 0
            for (lb, k), v in rez.items():
                for g, m in v:
                    tot += 1
                    v_ = g if m >= T else "altceva"
                    err += (v_ != lb) if lb in ("ro", "en") else (v_ != "altceva")
            if best is None or err < best[1]:
                best = (T, err, tot)
        out = {"impartire": "dev", "prag_ales_mii": best[0], "greseli_dev": best[1], "probe_dev": best[2],
               "licente": LIC}
        json.dump(out, open(os.path.join(dest, "limba_prag.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(out)
    else:
        T = int(sys.argv[3])
        out = {"impartire": "test", "prag_mii": T, "licente": LIC, "rezultate": {}}
        for lb in UD:
            for k in (1, 3):
                c = {}
                for t in bucati(ud, lb, "test", k):
                    g = L.ghiceste(t, prag_mii=T)["limba"]
                    c[g] = c.get(g, 0) + 1
                out["rezultate"][f"{lb}_{k}_propozitii"] = dict(sorted(c.items()))
        json.dump(out, open(os.path.join(dest, "limba_proba.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        for k, v in out["rezultate"].items():
            print(k, v)

main()
