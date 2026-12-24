# e25-memoria, SIM-G2 punctul (2): verdictul la vocabularul 16.384, după simG2/PREDICTIE-V16384.md (cu adaosul). Scris de noi.
#   python3 simG2_verdict16.py ../rezultate/simG2/masuri-proba-v16384.json ../rezultate/simG2/verdict-v16384.json
import json, sys

m = json.load(open(sys.argv[1]))
A1, A2, B = "a1_media_celei_mai_lungi", "a2_raspunsuri_peste_12", "b_raspunsuri_cu_repetari"
MAS = [A1, A2, "a_mediana", "a_max", B, "b_parte_simboluri_in_bucle", "c_potrivite_din_8", "c_inceput_potrivit_exact"]
BRATE = {"argmax": ["a34b", "c2", "c2bk4m1"], "T0.8": ["a34b", "c2"]}


def e(s, b, mod, t=1):
    return m["proba-v16384-s%d-%s-%s-t%d" % (s, b, mod, t)]


out = {"adevarat": {k: m["adevarat"][k] for k in MAS[:6]}, "moduri": {}}
for mod, brate in BRATE.items():
    z = {}
    for k in MAS:
        zz = abs(e(1, "oprit", mod)[k] - e(2, "oprit", mod)[k])
        if mod != "argmax":
            zz = max(zz, abs(e(1, "oprit", mod, 1)[k] - e(1, "oprit", mod, 2)[k]))
        if k in (A2, B):
            zz = max(zz, 1)
        z[k] = zz
    o = {k: (e(1, "oprit", mod)[k] + e(2, "oprit", mod)[k]) / 2 for k in MAS}
    ver = {}
    for br in brate:
        x = [e(s, br, mod) for s in (1, 2)]
        c = {k: (x[0][k] + x[1][k]) / 2 for k in MAS}
        v, strica = {}, []
        for k in (A1, A2):
            d = c[k] - o[k]
            rel = d / o[k] if o[k] > 0 else None
            pt = (rel is not None and rel > 1 / 3) or (rel is None and d > 0)
            pz = d > 2 * z[k]
            st = "strica" if (pt and pz) else ("nedovedit" if pt else "nu strica")
            if st == "strica":
                strica.append(k)
            v[k] = {"oprit": o[k], "cu_memoria": c[k], "pe_seminte": [x[0][k], x[1][k]], "relativ": rel, "2x_zgomot": 2 * z[k], "judecata": st}
        d = c[B] - o[B]
        st = "strica" if d > 2 * z[B] else "nu strica"
        if st == "strica":
            strica.append(B)
        v[B] = {"oprit": o[B], "cu_memoria": c[B], "pe_seminte": [x[0][B], x[1][B]], "2x_zgomot": 2 * z[B], "judecata": st}
        v["c_potrivite_din_8"] = {"oprit": o["c_potrivite_din_8"], "cu_memoria": c["c_potrivite_din_8"]}
        ned = any(isinstance(q, dict) and q.get("judecata") == "nedovedit" for q in v.values())
        v["VERDICT"] = ("STRICA (" + ", ".join(strica) + ")") if strica else ("NU STRICA" + (" (nedovedit la o măsură)" if ned else ""))
        v["tinta_repetari_jos"] = c[B] <= o[B] / 2
        ver[br] = v
    out["moduri"][mod] = {"zgomot": z, "oprit": o, "verdict": ver}
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for mod in out["moduri"]:
    r = out["moduri"][mod]
    print(mod, "oprit", {k[:2]: round(r["oprit"][k], 2) for k in (A1, A2, B)}, "zgomot", {k[:2]: r["zgomot"][k] for k in (A1, A2, B)})
    for br, v in r["verdict"].items():
        print(" ", br, v["VERDICT"], "rep. jos:", v["tinta_repetari_jos"], {k[:2]: round(v[k]["cu_memoria"], 2) for k in (A1, A2, B)})
