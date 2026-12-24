# e25-memoria, SIM-T: ns pe căutare pentru fiecare variantă, pe mașina liberă (fără alte lucrări),
# 7 repetări, mediana; de 2 ori la rând, ca să se vadă zgomotul. Scris de noi. SIMULARE pe procesor.
#   python3 simT_timp.py <unealta> <dosar_lucru> <eval.json> <iesire.json>
import json, os, subprocess, sys
U, L, fe, iesire = sys.argv[1:5]
ev = json.load(open(fe))["variante"]
rez = {}
for runda in (1, 2):
    for nume, e in ev.items():
        ft = os.path.join(L, nume + ".tab")
        cmd = "masoara" if e["format"] == 1 else "masoara2"
        o = json.loads(subprocess.run([U, cmd, ft, os.path.join(L, "proba.bin"), repr(e["alfa"]), "7"],
                                      capture_output=True, text=True, check=True).stdout)
        rez.setdefault(nume, {})["runda%d" % runda] = {k: o[k] for k in ("ns_cautare_median", "ns_cautare_min", "ns_distributie_median")}
        print(runda, nume, o["ns_cautare_median"], o["ns_distributie_median"], flush=True)
json.dump(rez, open(iesire, "w"), indent=1)
