# e25-memoria, SIM-T (f): tabelul construit pe felii, cu memorie mărginită, față de construirea dintr-o bucată.
# Măsoară: timpul, memoria de vârf a fiecărui proces (VmHWM), octeții feliilor pe disc, identitatea la octet.
#   python3 simT_felii.py <unealta> <dosar_lucru> <iesire.json> <nume=fisier_simb> ...
# SIMULARE pe procesor. Scris de noi.
import hashlib, json, os, shutil, subprocess, sys
U, L, iesire = sys.argv[1], sys.argv[2], sys.argv[3]
texte = dict(x.split("=", 1) for x in sys.argv[4:])
V, K = 4096, 4
rez = {}
for nume, fs in texte.items():
    n = os.path.getsize(fs) // 2
    r = {"simboluri": n}
    for taieri in ("-", "s3,t"):
        e = {}
        f1 = os.path.join(L, "mono.tab")
        e["o_bucata"] = json.loads(subprocess.run([U, "construieste2", fs, str(V), str(K), str(n), taieri, f1],
                                                  capture_output=True, text=True, check=True).stdout)
        h1 = hashlib.sha256(open(f1, "rb").read()).hexdigest()
        for nf in (8, 32):
            df = os.path.join(L, "felii")
            shutil.rmtree(df, ignore_errors=True); os.makedirs(df)
            fl = json.loads(subprocess.run([U, "felii", fs, str(V), str(K), str(n), str((n + nf - 1) // nf), df],
                                           capture_output=True, text=True, check=True).stdout)
            f2 = os.path.join(L, "unit.tab")
            un = json.loads(subprocess.run([U, "uneste", taieri, f2] + sorted(os.path.join(df, x) for x in os.listdir(df)),
                                           capture_output=True, text=True, check=True).stdout)
            e["felii_%d" % nf] = {"felii": fl, "unire": un,
                                  "identic_la_octet": hashlib.sha256(open(f2, "rb").read()).hexdigest() == h1}
            print(nume, taieri, nf, json.dumps(e["felii_%d" % nf]), flush=True)
        e["sha256_fisier"] = h1
        r[taieri] = e
    rez[nume] = r
json.dump(rez, open(iesire, "w"), indent=1)
