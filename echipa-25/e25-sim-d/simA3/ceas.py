# e25-sim-d, SIM-A3: ceasul. Câte secunde de antrenare ia un pas (fără notare) la fiecare braț, pe rând, pe mașina liberă,
# media pe 300 de pași cu sămânța 9 (nefolosită în probă); bugetul în pași = round(4.000 × t(AdamW 8) / t(braț)).
#   python3 ceas.py  → rezultate/ceas.json
import json, os, subprocess, sys
AICI = os.path.dirname(os.path.abspath(__file__))
S = "/home/claude/simA3-ceas"; os.makedirs(S, exist_ok=True)
brate = [("adamw", 8), ("mini", 9), ("mini", 14), ("mini", 8), ("adamw", 9)]
t = {}
for b, L in brate:
    iesire = os.path.join(S, f"{b}{L}.json")
    subprocess.run([sys.executable, os.path.join(AICI, "..", "simA2", "antreneazaA2.py"), "--brat", b, "--straturi", str(L),
                    "--samanta", "9", "--pasi", "4000", "--pasi_max", "300", "--iesire", iesire],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    d = json.load(open(iesire.replace(".json", "-bucata.json")))
    t[f"{b}{L}"] = d["ceas_sec"] / d["bucata_pana_la_pas"]
    print(b, L, round(t[f"{b}{L}"], 4), "s pe pas", flush=True)


def calcul(L, V=16384, d=256, T=128):   # înainte + înapoi pe simbol: ~6 × greutățile din produse + atenția (12·L·T·d)
    return 6 * (V * d + L * 12 * d * d) + 12 * L * T * d


rez = {"metoda": "media pe 300 de pasi (samanta 9), secunde de antrenare fara notare, pe rand, 2 fire",
       "s_pe_pas": {k: round(v, 5) for k, v in t.items()},
       "pasi": {k: round(4000 * t["adamw8"] / v) for k, v in t.items()},
       "raport_calcul_fata_de_8": {str(L): round(calcul(L) / calcul(8), 4) for L in (8, 9, 14)},
       "SIMULARE": "procesor; raportul vitezelor tine si de implementarea PyTorch a optimizatorilor"}
json.dump(rez, open(os.path.join(AICI, "rezultate", "ceas.json"), "w"), indent=1)
print(json.dumps(rez, indent=1))
