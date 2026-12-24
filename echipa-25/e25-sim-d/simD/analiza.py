# e25-sim-d, SIM-D: tabelul și verdictul, după regula scrisă în PREDICTIE.md (înaintea cifrelor). Scris de noi.
#   python3 analiza.py   (din simD/; citește rezultate/<brat><samanta>.json)
import glob, json, os, statistics as st

AICI = os.path.dirname(os.path.abspath(__file__))
R = {}
for f in sorted(glob.glob(os.path.join(AICI, "rezultate", "[abc][0-9].json"))):
    r = json.load(open(f))
    R[(r["brat"], r["samanta"])] = r


def pct(x):
    return 100.0 * x


print("SIM-D (SIMULARE pe procesor, model 4 x 256, lumea fictivă a probei D)")
print("braț | sămânța | memoria % (la capăt) | memoria % la pasul 3.600, (c) | nota nevăzuți % | nota văzuți % | "
      "text biți/octet (la capăt) | text la pasul 3.600, (c) | pierderea bio la ultimul pas cu biografii | min, ultima bucată")


def inainte(r):
    for h in r["istoric"]:
        if "inaintea_etapei_separate" in h:
            return h["inaintea_etapei_separate"]
    return None


for (b, s), r in sorted(R.items()):
    ist = [h for h in r["istoric"] if h.get("pierdere_bio") is not None]
    i = inainte(r)
    print(f"({b}) | {s} | {pct(r['memorie']['exact']):.2f} | {round(pct(i['memorie']['exact']), 2) if i else '—'} | "
          f"{pct(r['nota_proba']['exact']):.2f} | {pct(r['nota_invatare']['exact']):.2f} | "
          f"{r['text']['biti_pe_octet']:.5f} | {i['text']['biti_pe_octet'] if i else '—'} | "
          f"{ist[-1]['pierdere_bio'] if ist else float('nan')} | {r['istoric'][-1]['sec'] / 60:.1f}")

note = {b: [pct(R[(b, s)]["nota_proba"]["exact"]) for s in range(1, 5) if (b, s) in R] for b in "abc"}
text = {b: [R[(b, s)]["text"]["biti_pe_octet"] for s in range(1, 5) if (b, s) in R] for b in "abc"}
def mem_paza(r):   # adaosul 1: la (c), memoria de la pasul 3.600, unde există
    i = inainte(r)
    return (i["memorie"]["exact"] if i else r["memorie"]["exact"])


def seminte_paza(b):   # la (c): doar semințele cu măsurătoarea de la pasul 3.600 (c1 n-o are), dacă există vreuna
    ss = [s for s in range(1, 5) if (b, s) in R]
    if b == "c" and any(inainte(R[(b, s)]) for s in ss):
        ss = [s for s in ss if inainte(R[(b, s)])]
    return ss


paza = {b: all(mem_paza(R[(b, s)]) >= 0.80 and R[(b, s)]["nota_invatare"]["exact"] >= 0.80
               for s in seminte_paza(b)) for b in "abc"}
for b in "abc":
    if note[b]:
        sd = st.stdev(note[b]) if len(note[b]) > 1 else float("nan")
        print(f"({b}) semințe {len(note[b])}: nota medie {st.mean(note[b]):.2f} %, abaterea standard {sd:.2f} p., "
              f"plaja {max(note[b]) - min(note[b]):.2f} p.; text mediu {st.mean(text[b]):.5f}; paza {'DA' if paza[b] else 'NU'} (pe semințele {seminte_paza(b)})")
if len(note["a"]) >= 2 and len(note["b"]) >= 2 and note["c"]:
    ma, mb, mc = st.mean(note["a"]), st.mean(note["b"]), st.mean(note["c"])
    zg = max(st.stdev(note["a"]), st.stdev(note["b"]))
    zg_plaja = max(max(note["a"]) - min(note["a"]), max(note["b"]) - min(note["b"]))
    t_rel = st.mean(text["b"]) / st.mean(text["a"]) - 1
    c1, c2, c3 = mb - ma > 3 * zg, mb > mc, t_rel <= 0.01
    print(f"\n(b) − (a) = {mb - ma:+.2f} p.; zgomotul (abaterea standard cea mai mare) = {zg:.2f} p.; 3 × zgomotul = {3 * zg:.2f}")
    print(f"(b) − (a) > 3 × zgomotul: {c1};  (b) > (c) ({mb:.2f} față de {mc:.2f}): {c2};  "
          f"text (b) față de (a): {100 * t_rel:+.2f} % (≤ +1 %): {c3}")
    verdict = "TRECE" if (c1 and c2 and c3 and paza["a"] and paza["b"]) else "NU TRECE"
    if abs(mb - ma) < 2 * zg:
        verdict += " — (b) față de (a): nedovedit (sub 2 × zgomotul)"
    if not (paza["a"] and paza["b"] and paza["c"]):
        verdict += " — atenție: paza n-a trecut la toate brațele"
    print("VERDICT:", verdict)
    print(f"(informativ) cu zgomotul = plaja dintre semințe ({zg_plaja:.2f} p.): (b) − (a) > 3 × plaja: {mb - ma > 3 * zg_plaja}")
