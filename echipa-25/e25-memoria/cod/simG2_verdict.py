# e25-memoria, SIM-G2: (1) alegerea frânelor pe reglaj și (2) verdictul pe probă, după simG2/PREDICTIE.md. Scris de noi.
#   python3 simG2_verdict.py alege   ../rezultate/simG2            → alegere-v4096.json
#   python3 simG2_verdict.py verdict ../rezultate/simG2 ../rezultate/simG/masuri.json → verdict-v4096.json
import json, os, sys

CMD, R = sys.argv[1], sys.argv[2]
V = int(os.environ.get("VOCAB", "4096"))
MODURI = ["argmax", "T0.8"]
FRANE = {"a": ["ap0.4", "ap0.8", "at0.3", "at0.5"],
         "b": ["b:k%dm%d" % (k, m) for k in (3, 4) for m in (1, 2, 4, 8)],
         "c": ["c3", "c2"]}
A1, A2, B = "a1_media_celei_mai_lungi", "a2_raspunsuri_peste_12", "b_raspunsuri_cu_repetari"
MAS = [A1, A2, "a_mediana", "a_max", B, "b_parte_simboluri_in_bucle", "c_potrivite_din_8", "c_inceput_potrivit_exact"]


def j(f):
    return json.load(open(os.path.join(R, f)))


def et(st, s, brat, mod, t=1):
    return "%s-v%d-s%d-%s-%s-t%d" % (st, V, s, brat.replace(":", ""), mod, t)


if CMD == "alege":
    mr = j("masuri-reglaj-v%d.json" % V)
    fs = "scor-v%d.json" % V if os.path.exists(os.path.join(R, "scor-v%d.json" % V)) else "scor-v%d-s1.json" % V
    sc = j(fs)["seturi"]["reglaj"]["s1"]
    out = {"reguli": "simG2/PREDICTIE.md, «Alegerea pe reglaj»", "moduri": {}}
    for mod in MODURI:
        o = mr[et("reglaj", 1, "oprit", mod)]
        lim = {A1: 4 / 3 * o[A1], A2: 4 / 3 * o[A2] + 1, B: o[B] + 2}
        rm = {"oprit": {k: o[k] for k in (A1, A2, B)}, "a34b": {k: mr[et("reglaj", 1, "a34b", mod)][k] for k in (A1, A2, B)},
              "limite": lim, "frane": {}}
        for fr, cand in FRANE.items():
            rows = []
            for c in cand:
                x = mr[et("reglaj", 1, c, mod)]
                g = j("gen-" + et("reglaj", 1, c, mod) + ".json")
                trece = x[A1] <= lim[A1] and x[A2] <= lim[A2] and x[B] <= lim[B]
                rows.append({"brat": c, A1: x[A1], A2: x[A2], B: x[B], "c_potrivite_din_8": x["c_potrivite_din_8"],
                             "parte_pasi_cu_memoria": g["parte_pasi_cu_memoria"], "lambda_mediu": g["lambda_mediu"],
                             "castig_scor_reglaj": sc[c]["castig"] if c in sc else None, "trece": trece})
            ok = [r for r in rows if r["trece"]]
            if ok:
                if fr == "a":
                    ales = min(ok, key=lambda r: r["castig_scor_reglaj"])      # câștigul e negativ: cel mai mic = cel mai mare
                elif fr == "b":
                    ales = max(ok, key=lambda r: r["parte_pasi_cu_memoria"])
                else:
                    ales = ok[0]
                nota = "trece pe reglaj"
            else:
                ales = min(rows, key=lambda r: r[A1])
                nota = "NU TRECE nici pe reglaj (ales cel cu a1 cel mai mic)"
            rm["frane"][fr] = {"candidati": rows, "ales": ales["brat"], "nota": nota}
        out["moduri"][mod] = rm
    json.dump(out, open(os.path.join(R, "alegere-v%d.json" % V), "w"), ensure_ascii=False, indent=1)
    for mod in MODURI:
        for fr, v in out["moduri"][mod]["frane"].items():
            print(mod, fr, v["ales"], v["nota"])

elif CMD == "verdict":
    g0 = json.load(open(sys.argv[3]))                     # SIM-G: oprit și a34b pe probă
    mp = j("masuri-proba-v%d.json" % V)
    al = j("alegere-v%d.json" % V)
    sc = j("scor-v%d.json" % V)["seturi"]["proba"]

    def baza(s, brat, mod, t=1):
        return g0["s%d-%s-%s-t%d" % (s, brat, mod, t)]

    out = {"moduri": {}}
    for mod in MODURI:
        z = {}
        for k in MAS:
            zz = abs(baza(1, "oprit", mod)[k] - baza(2, "oprit", mod)[k])
            if mod != "argmax":
                zz = max(zz, abs(baza(1, "oprit", mod, 1)[k] - baza(1, "oprit", mod, 2)[k]))
            if k in (A2, B):
                zz = max(zz, 1)
            z[k] = zz
        med = {b: {k: (baza(1, b, mod)[k] + baza(2, b, mod)[k]) / 2 for k in MAS} for b in ("oprit", "a34b")}
        o = med["oprit"]
        ver = {}
        for fr in ("a", "b", "c"):
            br = al["moduri"][mod]["frane"][fr]["ales"]
            x = [mp[et("proba", s, br, mod)] for s in (1, 2)]
            c = {k: (x[0][k] + x[1][k]) / 2 for k in MAS}
            v, strica = {}, []
            for k in (A1, A2):
                d = c[k] - o[k]
                rel = d / o[k] if o[k] > 0 else None
                pt = (rel is not None and rel > 1 / 3) or (rel is None and d > 0)
                pz = d > 2 * z[k]
                stt = "strica" if (pt and pz) else ("nedovedit" if pt else "nu strica")
                if stt == "strica":
                    strica.append(k)
                v[k] = {"oprit": o[k], "cu_frana": c[k], "pe_seminte": [x[0][k], x[1][k]], "relativ": rel,
                        "2x_zgomot": 2 * z[k], "judecata": stt}
            d = c[B] - o[B]
            stt = "strica" if d > 2 * z[B] else "nu strica"
            if stt == "strica":
                strica.append(B)
            v[B] = {"oprit": o[B], "cu_frana": c[B], "pe_seminte": [x[0][B], x[1][B]], "2x_zgomot": 2 * z[B], "judecata": stt}
            v["c_potrivite_din_8"] = {"oprit": o["c_potrivite_din_8"], "a34b": med["a34b"]["c_potrivite_din_8"], "cu_frana": c["c_potrivite_din_8"]}
            nedov = any(isinstance(q, dict) and q.get("judecata") == "nedovedit" for q in v.values())
            v["VERDICT"] = ("STRICA (" + ", ".join(strica) + ")") if strica else ("NU STRICA" + (" (nedovedit la o măsură)" if nedov else ""))
            v["tinta_repetari_jos"] = c[B] <= o[B] / 2
            v["brat"] = br
            if fr == "a":
                rr = br if br in sc["s1"] else None
                v["scor_pastrat_din_a34b"] = [sc["s%d" % s][rr]["pastrat_din_a34b"] for s in (1, 2)] if rr else None
                v["castig_scor"] = [sc["s%d" % s][rr]["castig"] for s in (1, 2)] if rr else None
            else:
                v["scor_pastrat_din_a34b"] = "100 % (frâna lucrează doar la generare; scorul e cel al lui a34 + b)"
            ver[fr] = v
        out["moduri"][mod] = {"zgomot": z, "medii_baza": med, "verdict": ver}
    json.dump(out, open(os.path.join(R, "verdict-v%d.json" % V), "w"), ensure_ascii=False, indent=1)
    for mod in MODURI:
        for fr, v in out["moduri"][mod]["verdict"].items():
            print(mod, fr, v["brat"], v["VERDICT"], "repetari jos:", v["tinta_repetari_jos"],
                  {k: round(v[k]["cu_frana"], 2) for k in (A1, A2, B)})
