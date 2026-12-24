"""Scrie src/tabele_limba.rs (trigramele de litere ale românei și englezei, cu log-probabilitățile la mie) și
vectori/limba_tabele.json (de unde vin: depozitul, commitul, licența, SHA-256, numărători). Textul nu intră în hub.
Rulare: python3 -I unelte/fa_tabele_limba.py DOSAR_UD
Sursele (CC BY-SA 4.0, text scris de oameni): Universal Dependencies UD_Romanian-RRT și UD_English-EWT, doar `# text =`
din împărțirea `train` (dev / test rămân pentru alegerea pragului și pentru probă)."""
import hashlib, json, math, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import limba_martor as L

SURSE = {"ro": ("UD_Romanian-RRT", "ro_rrt-ud-train.conllu"), "en": ("UD_English-EWT", "en_ewt-ud-train.conllu")}

def propozitii(cale):
    with open(cale, encoding="utf-8") as f:
        return [l[len("# text = "):].rstrip("\n") for l in f if l.startswith("# text = ")]

def main():
    ud = sys.argv[1]
    nr = {}
    meta = {}
    for lb, (dep, fis) in SURSE.items():
        cale = os.path.join(ud, dep, fis)
        c = {}
        for p in propozitii(cale):
            for g in L.trigrame(p):
                c[g] = c.get(g, 0) + 1
        nr[lb] = c
        meta[lb] = {"depozit": "https://github.com/UniversalDependencies/" + dep,
                    "commit": subprocess.run(["git", "-C", os.path.join(ud, dep), "rev-parse", "HEAD"],
                                             capture_output=True, text=True).stdout.strip(),
                    "fisier": fis, "licenta": "CC BY-SA 4.0",
                    "sha256": hashlib.sha256(open(cale, "rb").read()).hexdigest(),
                    "propozitii": len(propozitii(cale)), "trigrame": sum(c.values()), "trigrame_diferite": len(c)}
    chei = sorted(g for g in set(nr["ro"]) | set(nr["en"]) if nr["ro"].get(g, 0) + nr["en"].get(g, 0) >= L.MIN_NUMAR)
    V = len(chei) + 1
    val = {}
    nev = {}
    for lb in ("ro", "en"):
        N = sum(nr[lb].values())
        val[lb] = [round(1000 * math.log((nr[lb].get(g, 0) + 0.5) / (N + 0.5 * V))) for g in chei]
        nev[lb] = round(1000 * math.log(0.5 / (N + 0.5 * V)))
    out = ["// Generat de unelte/fa_tabele_limba.py din UD_Romanian-RRT și UD_English-EWT (CC BY-SA 4.0; vezi",
           "// vectori/limba_tabele.json). Doar numărători de câte trei litere, nu text. Nu se scrie de mână.", "",
           f"pub const N: usize = {len(chei)};",
           f"pub const NEVAZUT_RO: i16 = {nev['ro']};", f"pub const NEVAZUT_EN: i16 = {nev['en']};"]
    s = "".join(chei)
    out.append("pub const CHEI: &str = " + json.dumps(s, ensure_ascii=False) + ";")
    for lb in ("ro", "en"):
        out.append(f"pub const {lb.upper()}: [i16; N] = [")
        for i in range(0, len(chei), 20):
            out.append("    " + ", ".join(str(x) for x in val[lb][i:i + 20]) + ",")
        out.append("];")
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    open(os.path.join(dest, "src", "tabele_limba.rs"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    meta["tabel"] = {"trigrame_pastrate": len(chei), "prag_numar": L.MIN_NUMAR, "nevazut_ro": nev["ro"], "nevazut_en": nev["en"]}
    json.dump(meta, open(os.path.join(dest, "vectori", "limba_tabele.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(meta["tabel"], os.path.getsize(os.path.join(dest, "src", "tabele_limba.rs")))

main()
