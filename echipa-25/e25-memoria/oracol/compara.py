# e25-memoria: compară crate-ul Rust cu referința Python, la ultimul bit, pe trei texte.
#   python3 compara.py <dosar_date> <unealta_rust> <iesire.json>
# Textele: trei bucăți disjuncte din Wikipedia RO (CC BY-SA 4.0), simbolizate cu vocabularul comun
# de 4.096 (e25-sim-a/cod/bpe.py, prin e25-sim-a/cod/aduce.py).
import hashlib, json, os, struct, subprocess, sys, tempfile, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numarari_ref as ref

dosar, unealta, iesire = sys.argv[1], sys.argv[2], sys.argv[3]
V, K = 4096, 4
antr = np.fromfile(os.path.join(dosar, "antr.bin"), dtype=np.uint16)
proba = np.fromfile(os.path.join(dosar, "proba.bin"), dtype=np.uint16)
texte = {
    "A_antr_0_1M": (antr[:1_000_000], proba[:60_000]),
    "B_antr_1.5M_2.5M": (antr[1_500_000:2_500_000], proba[60_000:120_000]),
    "C_proba_toata": (proba, antr[2_500_000:2_560_000]),
}
ALFE = [0.5, 1.0, 2.0]
tmp = tempfile.mkdtemp()
rez = {"V": V, "K": K, "alfe": ALFE, "texte": {}}
for nume, (txt, cerere) in texte.items():
    r = {"simboluri": int(txt.size), "cerere": int(cerere.size)}
    fs = os.path.join(tmp, nume + ".bin"); txt.tofile(fs)
    fq = os.path.join(tmp, nume + "_q.bin"); cerere.tofile(fq)
    ftab = os.path.join(tmp, nume + ".tab")
    t0 = time.time()
    b_ref = ref.serializeaza([int(x) for x in txt], V, K)
    r["sec_construire_python"] = round(time.time() - t0, 2)
    out = subprocess.run([unealta, "construieste", fs, str(V), str(K), str(txt.size), ftab],
                         capture_output=True, text=True, check=True).stdout
    r["rust"] = json.loads(out)
    b_rust = open(ftab, "rb").read()
    r["fisier_identic"] = b_ref == b_rust
    r["sha256_fisier"] = hashlib.sha256(b_rust).hexdigest()
    r["sha256_continut"] = b_rust[ref.ANTET:ref.INCEPUT].hex()
    tab = ref.Tabel(b_ref)
    q = [int(x) for x in cerere]
    r["prob"] = {}
    for alfa in ALFE:
        fp = os.path.join(tmp, "p.f64")
        subprocess.run([unealta, "prob", ftab, fq, repr(alfa), fp], check=True)
        p_rust = np.fromfile(fp, dtype="<u8")
        p_ref = np.array([struct.unpack("<Q", struct.pack("<d", tab.prob(q[max(0, i - K):i], q[i], alfa)))[0]
                          for i in range(len(q))], dtype=np.uint64)
        dif = int((p_rust != p_ref).sum())
        r["prob"][str(alfa)] = {"pozitii": len(q), "biti_diferiti": dif}
    # distribuția întreagă la primele 100 de poziții, față de oracol simbol cu simbol
    nd = 100
    fd = os.path.join(tmp, "d.f64")
    subprocess.run([unealta, "dist", ftab, fq, "1.0", str(nd), fd], check=True)
    d_rust = np.fromfile(fd, dtype="<f8").reshape(nd, V)
    dif = 0
    for i in range(nd):
        c = q[max(0, i - K):i]
        for y in range(V):
            if tab.prob(c, y, 1.0) != d_rust[i, y]:  # comparație exactă de f64
                dif += 1
    r["distributie"] = {"pozitii": nd, "valori": nd * V, "diferite": dif,
                        "suma_max_abatere": float(np.abs(d_rust.sum(1) - 1).max())}
    # λ = 0 dă exact modelul (amestecul din referință)
    pm = np.random.default_rng(1).random(1000)
    r["lambda0_exact"] = all(ref.amesteca(float(x), 0.3, 0.0) == float(x) for x in pm)
    rez["texte"][nume] = r
    print(nume, json.dumps(r, ensure_ascii=False), flush=True)
rez["toate_identice"] = all(t["fisier_identic"] and t["distributie"]["diferite"] == 0 and
                            all(p["biti_diferiti"] == 0 for p in t["prob"].values())
                            for t in rez["texte"].values())
json.dump(rez, open(iesire, "w"), ensure_ascii=False, indent=1)
print("toate_identice:", rez["toate_identice"])
