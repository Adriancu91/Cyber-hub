# e25-memoria, SIM-G: verdictul după pragul scris dinainte în simG/PREDICTIE.md. Scris de noi.
#   python3 simG_verdict.py ../rezultate/simG/masuri.json ../rezultate/simG/verdict.json
import json, sys

m = json.load(open(sys.argv[1]))
MOD = {"argmax": "argmax", "T0.8": "T0.8"}
MAS = ["a1_media_celei_mai_lungi", "a2_raspunsuri_peste_12", "a_mediana", "a_max", "b_raspunsuri_cu_repetari",
       "b_parte_simboluri_in_bucle", "c_potrivite_din_8", "c_inceput_potrivit_exact"]
NUMARARI = {"a2_raspunsuri_peste_12", "b_raspunsuri_cu_repetari"}


def e(s, tab, mod, st=1):
    return m["s%d-%s-%s-t%d" % (s, tab, mod, st)]


rez = {"adevarat": {k: m["adevarat"][k] for k in MAS[:6]}, "moduri": {}}
for mod in MOD:
    r = {"zgomot": {}, "medii": {}, "verdict": {}}
    for k in MAS:
        z = abs(e(1, "oprit", mod)[k] - e(2, "oprit", mod)[k])
        if mod != "argmax":
            z = max(z, abs(e(1, "oprit", mod, 1)[k] - e(1, "oprit", mod, 2)[k]))
        if k in NUMARARI:
            z = max(z, 1)
        r["zgomot"][k] = z
    for tab in ("oprit", "v1", "a34b"):
        r["medii"][tab] = {k: (e(1, tab, mod)[k] + e(2, tab, mod)[k]) / 2 for k in MAS}
        r["medii"][tab]["pe_seminte"] = {k: [e(1, tab, mod)[k], e(2, tab, mod)[k]] for k in MAS}
    o = r["medii"]["oprit"]
    for tab in ("v1", "a34b"):
        c = r["medii"][tab]
        v = {}
        strica = []
        for k in ("a1_media_celei_mai_lungi", "a2_raspunsuri_peste_12"):
            d = c[k] - o[k]
            rel = d / o[k] if o[k] > 0 else None
            peste_treime = (rel is not None and rel > 1 / 3) or (rel is None and d > 0)
            peste_zgomot = d > 2 * r["zgomot"][k]
            if peste_treime and peste_zgomot:
                st = "strica"
                strica.append(k)
            elif peste_treime:
                st = "nedovedit"
            else:
                st = "nu strica"
            v[k] = {"oprit": o[k], "cu_memoria": c[k], "diferenta": d, "relativ": rel,
                    "2x_zgomot": 2 * r["zgomot"][k], "judecata": st}
        k = "b_raspunsuri_cu_repetari"
        d = c[k] - o[k]
        st = "strica" if d > 2 * r["zgomot"][k] else "nu strica"
        if st == "strica":
            strica.append(k)
        v[k] = {"oprit": o[k], "cu_memoria": c[k], "diferenta": d, "2x_zgomot": 2 * r["zgomot"][k], "judecata": st}
        nedov = any(x["judecata"] == "nedovedit" for x in v.values())
        v["VERDICT"] = ("STRICA (" + ", ".join(strica) + ")") if strica else ("NU STRICA" + (" (o creștere de peste o treime, dar sub 2 × zgomotul: nedovedit)" if nedov else ""))
        r["verdict"][tab] = v
    rez["moduri"][mod] = r
json.dump(rez, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for mod in rez["moduri"]:
    for tab, v in rez["moduri"][mod]["verdict"].items():
        print(mod, tab, v["VERDICT"])
