# e25-memoria (SIM-T): compară formatul v2 din Rust cu referința Python, la ultimul bit, pe trei texte
# și pe mai multe tăieri; plus: feliile unite din fișiere = construirea dintr-o bucată (la octet).
#   python3 compara2.py <dosar_date> <unealta_rust> <iesire.json> [tăieri separate prin „;”]
import hashlib, json, os, struct, subprocess, sys, tempfile, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numarari_ref as ref
import numarari_ref2 as ref2

dosar, unealta, iesire = sys.argv[1], sys.argv[2], sys.argv[3]
V, K = 4096, 4
antr = np.fromfile(os.path.join(dosar, "antr.bin"), dtype=np.uint16)
proba = np.fromfile(os.path.join(dosar, "proba.bin"), dtype=np.uint16)
texte = {
    "A_antr_0_1M": (antr[:1_000_000], proba[:20_000]),
    "B_antr_1.5M_2.5M": (antr[1_500_000:2_500_000], proba[60_000:80_000]),
    "C_proba_toata": (proba, antr[2_500_000:2_520_000]),
}
TAIERI = {"-": {}, "s4": {"singur_de_la": 4}, "s3": {"singur_de_la": 3}, "t": {"trepte": True},
          "p4": {"primele": 4}, "p8": {"primele": 8}, "s3,t": {"singur_de_la": 3, "trepte": True},
          "s4,p8,t": {"singur_de_la": 4, "primele": 8, "trepte": True}}
# „c reparat” (SIM-G, 24 dec): „m” = masa tăiată trece la coborâre
TAIERI.update({"p4,m": {"primele": 4, "masa": True}, "p8,m": {"primele": 8, "masa": True},
               "s3,p8,t,m": {"singur_de_la": 3, "primele": 8, "trepte": True, "masa": True}})
if len(sys.argv) > 4:  # doar tăierile cerute, separate prin „;” (de ex. „-;p4,m”)
    TAIERI = {k: TAIERI[k] for k in sys.argv[4].split(";")}
ALFE = [0.5, 1.0, 4.0]


def biti(x):
    return struct.unpack("<Q", struct.pack("<d", x))[0]


tmp = tempfile.mkdtemp()
rez = {"V": V, "K": K, "alfe": ALFE, "texte": {}}
for nume, (txt, cerere) in texte.items():
    r = {"simboluri": int(txt.size), "cerere": int(cerere.size), "taieri": {}}
    fs = os.path.join(tmp, nume + ".bin"); txt.tofile(fs)
    fq = os.path.join(tmp, nume + "_q.bin"); cerere.tofile(fq)
    lista = [int(x) for x in txt]
    t0 = time.time()
    numarate = ref.numara(lista, V, K)
    r["sec_numarare_python"] = round(time.time() - t0, 1)
    q = [int(x) for x in cerere]
    for tn, tk in TAIERI.items():
        e = {}
        ftab = os.path.join(tmp, nume + ".tab")
        out = subprocess.run([unealta, "construieste2", fs, str(V), str(K), str(txt.size), tn, ftab],
                             capture_output=True, text=True, check=True).stdout
        e["rust"] = json.loads(out)
        b_rust = open(ftab, "rb").read()
        b_ref = ref2.serializeaza2(lista, V, K, numarate=numarate, **tk)
        e["fisier_identic"] = b_ref == b_rust
        e["sha256_continut"] = b_rust[ref2.ANTET2:ref2.INCEPUT2].hex()
        # felii pe disc (5 felii) + unire din fișiere = același fișier
        df = os.path.join(tmp, "felii"); os.makedirs(df, exist_ok=True)
        for x in os.listdir(df):
            os.remove(os.path.join(df, x))
        fl = json.loads(subprocess.run([unealta, "felii", fs, str(V), str(K), str(txt.size),
                                        str(txt.size // 5 + 1), df], capture_output=True, text=True, check=True).stdout)
        fu = os.path.join(tmp, "unit.tab")
        subprocess.run([unealta, "uneste", tn, fu] + sorted(os.path.join(df, x) for x in os.listdir(df)),
                       capture_output=True, text=True, check=True)
        e["felii"] = fl["felii"]
        e["felii_unite_identic"] = open(fu, "rb").read() == b_rust
        # probabilitățile, poziție cu poziție, față de oracol (din dicționare, nu din fișier)
        tab = ref2.Tabel2.__new__(ref2.Tabel2)
        tab.V, tab.K, tab.N = V, K, len(lista)
        tab.uni, pz, tz = ref2.taie_cu_total(lista, V, K, numarate=numarate, **tk)
        tab.masa = tk.get("masa", False)
        tab.niv = {k: {c: (tz[k][c], dict(per)) for c, per in pz[k].items()} for k in pz}
        e["prob"] = {}
        for alfa in ALFE:
            fp = os.path.join(tmp, "p.f64")
            subprocess.run([unealta, "prob2", ftab, fq, repr(alfa), fp], check=True)
            p_rust = np.fromfile(fp, dtype="<u8")
            p_ref = np.array([biti(tab.prob(q[max(0, i - K):i], q[i], alfa)) for i in range(len(q))], dtype=np.uint64)
            e["prob"][str(alfa)] = {"pozitii": len(q), "biti_diferiti": int((p_rust != p_ref).sum())}
        nd = 40
        fd = os.path.join(tmp, "d.f64")
        subprocess.run([unealta, "dist2", ftab, fq, "1.0", str(nd), fd], check=True)
        d_rust = np.fromfile(fd, dtype="<f8").reshape(nd, V)
        dif = 0
        for i in range(nd):
            c = q[max(0, i - K):i]
            for y in range(V):
                if tab.prob(c, y, 1.0) != d_rust[i, y]:
                    dif += 1
        e["distributie"] = {"pozitii": nd, "valori": nd * V, "diferite": dif,
                            "suma_max_abatere": float(np.abs(d_rust.sum(1) - 1).max())}
        if tn == "-":
            # fără tăieri, v2 = v1 la bit
            f1 = os.path.join(tmp, "v1.tab")
            subprocess.run([unealta, "construieste", fs, str(V), str(K), str(txt.size), f1], capture_output=True, check=True)
            subprocess.run([unealta, "prob", f1, fq, "1.0", os.path.join(tmp, "p1.f64")], check=True)
            subprocess.run([unealta, "prob2", ftab, fq, "1.0", os.path.join(tmp, "p2.f64")], check=True)
            e["v2_egal_v1_biti_diferiti"] = int((np.fromfile(os.path.join(tmp, "p1.f64"), dtype="<u8") !=
                                                 np.fromfile(os.path.join(tmp, "p2.f64"), dtype="<u8")).sum())
        r["taieri"][tn] = e
        print(nume, tn, e["fisier_identic"], e["felii_unite_identic"], e["prob"], e["distributie"]["diferite"],
              e.get("v2_egal_v1_biti_diferiti", ""), flush=True)
    rez["texte"][nume] = r
rez["toate_identice"] = all(
    e["fisier_identic"] and e["felii_unite_identic"] and e["distributie"]["diferite"] == 0
    and all(p["biti_diferiti"] == 0 for p in e["prob"].values()) and e.get("v2_egal_v1_biti_diferiti", 0) == 0
    for t in rez["texte"].values() for e in t["taieri"].values())
json.dump(rez, open(iesire, "w"), ensure_ascii=False, indent=1)
print("toate_identice:", rez["toate_identice"])
