# e25-sim-d, SIM-A3: ceasul, a treia măsurare (Adaos 2 din PREDICTIE.md). Brațele ALTERNATE: 5 runde, în fiecare rundă câte
# 50 de pași din fiecare braț, pe rând (adamw8, mini9, adamw9, mini14); s pe pas = mediana celor 5 runde. Paza: AdamW 9 × 256
# nu poate fi mai rapid decât AdamW 8 × 256; dacă e, bugetul se ia din raportul calculului (`raport_calcul_fata_de_8`).
#   python3 ceas3.py  → rezultate/ceas.json
import json, os, statistics as st, subprocess, sys
AICI = os.path.dirname(os.path.abspath(__file__))
S = "/home/claude/simA3-ceas3"; os.makedirs(S, exist_ok=True)
brate = [("adamw", 8), ("mini", 9), ("adamw", 9), ("mini", 14)]
t = {f"{b}{L}": [] for b, L in brate}
for r in range(5):
    for b, L in brate:
        iesire = os.path.join(S, f"{b}{L}-r{r}.json")
        subprocess.run([sys.executable, os.path.join(AICI, "..", "simA2", "antreneazaA2.py"), "--brat", b, "--straturi", str(L),
                        "--samanta", "9", "--pasi", "4000", "--pasi_max", "50", "--evaluari", "100000", "--iesire", iesire],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        d = json.load(open(iesire.replace(".json", "-bucata.json")))
        t[f"{b}{L}"].append(d["ceas_sec"] / d["bucata_pana_la_pas"])
    print("runda", r, {k: round(v[-1], 4) for k, v in t.items()}, flush=True)


def calcul(L, V=16384, d=256, T=128):   # înainte + înapoi pe simbol: ~6 × greutățile din produse + atenția (12·L·T·d)
    return 6 * (V * d + L * 12 * d * d) + 12 * L * T * d


med = {k: st.median(v) for k, v in t.items()}
paza = med["adamw9"] >= med["adamw8"]
rap = {"8": 1.0, "9": calcul(9) / calcul(8), "14": calcul(14) / calcul(8)}
if paza:
    pasi = {k: round(4000 * med["adamw8"] / v) for k, v in med.items()}
else:
    pasi = {"adamw8": 4000, "mini9": round(4000 / rap["9"]), "adamw9": round(4000 / rap["9"]), "mini14": round(4000 / rap["14"])}
rez = {"metoda": "5 runde alternate x 50 de pasi pe brat (samanta 9), mediana s pe pas, secunde de antrenare fara notare, 2 fire",
       "s_pe_pas_runde": {k: [round(x, 4) for x in v] for k, v in t.items()}, "s_pe_pas_mediana": {k: round(v, 5) for k, v in med.items()},
       "paza_adamw9_nu_e_mai_rapid": paza, "bugetul_din": "ceasul masurat" if paza else "raportul calculului (paza n-a trecut)",
       "pasi": pasi, "raport_calcul_fata_de_8": {k: round(v, 4) for k, v in rap.items()},
       "SIMULARE": "procesor; raportul vitezelor tine si de implementarea PyTorch a optimizatorilor"}
json.dump(rez, open(os.path.join(AICI, "rezultate", "ceas.json"), "w"), indent=1)
print(json.dumps(rez, indent=1))
