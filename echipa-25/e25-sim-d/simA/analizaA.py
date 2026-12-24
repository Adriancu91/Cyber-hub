# e25-sim-d, SIM-A: tabelul și verdictul, după regula din PREDICTIE.md (scrisă înaintea cifrelor). Scris de noi.
#   python3 analizaA.py   (din simA/; citește rezultate/<adamw|mini><sămânța>.json)
import glob, json, os, statistics as st

AICI = os.path.dirname(os.path.abspath(__file__))
R = {}
for f in sorted(glob.glob(os.path.join(AICI, "rezultate", "*[0-9].json"))):
    r = json.load(open(f))
    R[(r["brat"], r["samanta"])] = r

print("SIM-A (SIMULARE pe procesor, mașina comună PyTorch, 4 x 256, vocabular 16.384, 2.000 de pași, Wikipedia RO)")
print("braț | sămânța | nats pe simbol (ținut deoparte) | biți pe octet | pierderea pe lot la capăt | v-uri | stare optimizator (MiB, f32)")
for (b, s), r in sorted(R.items()):
    f = r["final"]
    print(f"{b} | {s} | {f['nats_pe_simbol']:.5f} | {f['biti_pe_octet']:.5f} | {f['pierdere_lot']} | {r['v_numere']} | "
          f"{r['stare_optimizator_octeti_f32'] / 2**20:.1f}")
print("\ncurba (nats pe simbol, la pașii 0 / 500 / 1000 / 1500 / 2000):")
for (b, s), r in sorted(R.items()):
    d = {h["pas"]: h["nats_pe_simbol"] for h in r["istoric"] if "nats_pe_simbol" in h}
    print(f"  {b}{s}: " + " / ".join(f"{d[k]:.3f}" for k in (0, 500, 1000, 1500, 2000) if k in d))

w = [R[("adamw", s)]["final"]["nats_pe_simbol"] for s in (1, 2, 3) if ("adamw", s) in R]
m = [R[("mini", s)]["final"]["nats_pe_simbol"] for s in (1, 2, 3) if ("mini", s) in R]
if len(w) >= 2 and m:
    zg = st.stdev(w)
    marja = max(0.005, 2 * zg)
    mw, mm = st.mean(w), st.mean(m)
    print(f"\nAdamW: media {mw:.5f} (semințe {len(w)}), abaterea standard {zg:.5f}; Adam-mini: media {mm:.5f} (semințe {len(m)})")
    print(f"Adam-mini − AdamW = {mm - mw:+.5f}; marja = max(0,005; 2 × {zg:.5f}) = {marja:.5f}")
    print("VERDICT:", "TRECE" if mm <= mw + marja else "NU TRECE")
    per = [R[("mini", s)]["final"]["nats_pe_simbol"] - R[("adamw", s)]["final"]["nats_pe_simbol"]
           for s in (1, 2, 3) if ("mini", s) in R and ("adamw", s) in R]
    print("(informativ) pe perechi de semințe, Adam-mini − AdamW:", " / ".join(f"{d:+.5f}" for d in per))
