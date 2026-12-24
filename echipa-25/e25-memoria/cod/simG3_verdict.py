# e25-memoria, SIM-G3: verdictul după pragurile scrise dinainte în simG3/PREDICTIE.md. Scris de noi.
#   python3 simG3_verdict.py ../rezultate ../rezultate/simG3/verdict.json
# Citește: simG3/lam.json (α, λ, notele), simG/masuri.json și simG2/masuri-proba-v4096.json (B0, brațe vechi verificate),
# simG3/<model>/masuri-proba-v4096.json (generările noi).
import json, os, sys

R = sys.argv[1]
MAS = ["a1_media_celei_mai_lungi", "a2_raspunsuri_peste_12", "b_raspunsuri_cu_repetari", "c_potrivite_din_8"]
NUMARARI = {"a2_raspunsuri_peste_12", "b_raspunsuri_cu_repetari"}
A1, A2, B = MAS[0], MAS[1], MAS[2]
lam = json.load(open(os.path.join(R, "simG3", "lam.json")))
mG = json.load(open(os.path.join(R, "simG", "masuri.json")))
mG2 = json.load(open(os.path.join(R, "simG2", "masuri-proba-v4096.json")))
mN = {n: json.load(open(os.path.join(R, "simG3", n, "masuri-proba-v4096.json"))) for n in ("B0", "M4x2", "M8")}


def e(n, s, brat, mod, t=1):
    l = lam[n]["lambda"]
    if n == "B0":
        if brat in ("oprit", "a34b"):
            return mG["s%d-%s-%s-t%d" % (s, brat, mod, t)]
        if brat == "c3" and mod == "T0.8":
            return mG2["proba-v4096-s%d-c3-T0.8-t1" % s]
    k = "proba-v4096-s%d-%s-%s-t%d" % (s, brat, mod, t)
    if brat != "oprit" and l != 0.4:
        k += "-lam%g" % l
    return mN[n][k]


rez = {"note": {}, "modele": {}, "raspuns": {}}
b0 = [lam["B0"]["seminte"][s]["proba_bpb"] for s in ("1", "2")]
z_nota = abs(b0[0] - b0[1])
for n in ("B0", "M4x2", "M8"):
    x = [lam[n]["seminte"][s]["proba_bpb"] for s in ("1", "2")]
    med = sum(x) / 2
    mai_bun = n != "B0" and all(x[i] < b0[i] for i in range(2)) and (sum(b0) / 2 - med) > 2 * z_nota
    rez["note"][n] = {"proba_bpb": x, "medie": med, "alfa": lam[n]["alfa"], "lambda": lam[n]["lambda"],
                      "castig_scor": [lam[n]["seminte"][s]["castig"] for s in ("1", "2")],
                      "mai_bun_decat_B0": mai_bun if n != "B0" else None, "2x_zgomot_nota_B0": 2 * z_nota}
for n in ("B0", "M4x2", "M8"):
    rn = {}
    for mod in ("argmax", "T0.8"):
        r = {"zgomot": {}, "medii": {}, "verdict": {}}
        for k in MAS:
            z = abs(e(n, 1, "oprit", mod)[k] - e(n, 2, "oprit", mod)[k])
            if mod != "argmax":
                z = max(z, abs(e(n, 1, "oprit", mod, 1)[k] - e(n, 1, "oprit", mod, 2)[k]))
            if k in NUMARARI:
                z = max(z, 1)
            r["zgomot"][k] = z
        for br in ("oprit", "a34b", "c3"):
            r["medii"][br] = {k: (e(n, 1, br, mod)[k] + e(n, 2, br, mod)[k]) / 2 for k in MAS}
            r["medii"][br]["pe_seminte"] = {k: [e(n, 1, br, mod)[k], e(n, 2, br, mod)[k]] for k in MAS}
        o = r["medii"]["oprit"]
        for br in ("a34b", "c3"):
            c = r["medii"][br]
            v, strica = {}, []
            for k in (A1, A2):
                d = c[k] - o[k]
                rel = d / o[k] if o[k] > 0 else None
                pt = (rel is not None and rel > 1 / 3) or (rel is None and d > 0)
                pz = d > 2 * r["zgomot"][k]
                st = "strica" if pt and pz else ("nedovedit" if pt else "nu strica")
                if st == "strica":
                    strica.append(k)
                v[k] = {"oprit": o[k], "cu_memoria": c[k], "diferenta": d, "relativ": rel, "2x_zgomot": 2 * r["zgomot"][k], "judecata": st}
            d = c[B] - o[B]
            st = "strica" if d > 2 * r["zgomot"][B] else "nu strica"
            if st == "strica":
                strica.append(B)
            v[B] = {"oprit": o[B], "cu_memoria": c[B], "diferenta": d, "2x_zgomot": 2 * r["zgomot"][B], "judecata": st}
            nedov = any(x["judecata"] == "nedovedit" for x in v.values())
            v["VERDICT"] = ("STRICA (" + ", ".join(strica) + ")") if strica else ("NU STRICA" + (" (nedovedit)" if nedov else ""))
            r["verdict"][br] = v
        r["copiere_in_plus_a34b"] = {"da1": r["medii"]["a34b"][A1] / o[A1] - 1, "da2": r["medii"]["a34b"][A2] - o[A2]}
        rn[mod] = r
    rez["modele"][n] = rn
# răspunsul la întrebare, pragul 2 din PREDICTIE
for n in ("M4x2", "M8"):
    rez["raspuns"][n] = {}
    if not rez["note"][n]["mai_bun_decat_B0"]:
        rez["raspuns"][n]["nota"] = "nu e mai bun decât B0: nu intră în răspuns"
    for mod in ("argmax", "T0.8"):
        b = rez["modele"]["B0"][mod]["copiere_in_plus_a34b"]
        m = rez["modele"][n][mod]["copiere_in_plus_a34b"]
        vM = rez["modele"][n][mod]["verdict"]["a34b"]["VERDICT"]
        if mod == "T0.8" and b["da1"] <= 1 / 3:
            j = "rămâne „nu strică”" if vM.startswith("NU") else "trece în „strică”"
        elif m["da1"] <= 0.5 * b["da1"] and m["da2"] <= 0.5 * b["da2"]:
            j = "SCADE CU MODELUL"
        elif m["da1"] >= 0.8 * b["da1"] or m["da2"] >= 0.8 * b["da2"]:
            j = "NU SCADE"
        else:
            j = "SCADE PUȚIN"
        rez["raspuns"][n][mod] = {"B0": b, n: m, "verdict_1": vM, "judecata": j}
json.dump(rez, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for n in rez["note"]:
    print(n, rez["note"][n])
for n in rez["modele"]:
    for mod in rez["modele"][n]:
        for br, v in rez["modele"][n][mod]["verdict"].items():
            print(n, mod, br, v["VERDICT"], round(v[A1]["cu_memoria"], 2), v[A2]["cu_memoria"], v[B]["cu_memoria"])
print(json.dumps(rez["raspuns"], ensure_ascii=False, indent=1))
