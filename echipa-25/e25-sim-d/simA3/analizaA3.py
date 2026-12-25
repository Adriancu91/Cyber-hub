# e25-sim-d, SIM-A3: tabelul și verdictul după pragul din PREDICTIE.md (neschimbat).   python3 analizaA3.py
# (a) = AdamW 8 × 256 din ../simA2/rezultate; (b) = Adam-mini 9 × 256, (c) = Adam-mini 14 × 256 (informativ) din rezultate/.
import json, os, statistics as st
AICI = os.path.dirname(os.path.abspath(__file__))


def ia(f):
    return json.load(open(f)) if os.path.exists(f) else None


ceas = ia(os.path.join(AICI, "rezultate", "ceas.json"))
if ceas:
    print("Ceasul (mediana s pe pas, runde alternate):", ceas["s_pe_pas_mediana"], "\nPaza ceasului:", ceas["paza_adamw9_nu_e_mai_rapid"], "→ bugetul din", ceas["bugetul_din"], "\nPașii:", ceas["pasi"],
          "\nRaportul calculului față de 8 straturi:", ceas["raport_calcul_fata_de_8"])
A, B = {}, {}
for s in (1, 2, 3):
    a = ia(os.path.join(AICI, "..", "simA2", "rezultate", f"adamw8-s{s}.json"))
    b = ia(os.path.join(AICI, "rezultate", f"mini9-s{s}.json"))
    for nume, d, cut in (("(a) AdamW 8", a, A), ("(b) Adam-mini 9", b, B)):
        if d:
            cut[s] = d["final"]["nats_pe_simbol"]
            mem = 4 * (2 * d["greutati"] + d["v_numere"]) / 2 ** 20
            print(f"{nume} s{s}: {d['pasi_facuti']} pași, {cut[s]:.5f} nats/simbol, {d['final']['biti_pe_octet']:.5f} biți/octet, "
                  f"greutăți + stare {mem:.1f} MiB")
c = ia(os.path.join(AICI, "rezultate", "mini14-s1.json"))
if c:
    print(f"(c) Adam-mini 14 s1 (informativ): {c['pasi_facuti']} pași, {c['final']['nats_pe_simbol']:.5f} nats/simbol, "
          f"greutăți + stare {4 * (2 * c['greutati'] + c['v_numere']) / 2 ** 20:.1f} MiB")
if len(A) >= 2 and B:
    z = st.stdev(A.values())
    marja = max(0.005, 2 * z)
    dif = st.mean(B.values()) - st.mean(A.values())
    v = "MAI BUN" if dif < -marja else ("MAI RĂU" if dif > marja else "NEDOVEDIT")
    print(f"\n(a) media {st.mean(A.values()):.5f}, abaterea {z:.5f}; (b) media {st.mean(B.values()):.5f}")
    print(f"(b) − (a) = {dif:+.5f}; marja = {marja:.5f} → (b) {v}" + ("" if len(A) == 3 and len(B) == 3 else "  (PROVIZORIU)"))
    print("pe perechi:", " / ".join(f"s{s} {B[s] - A[s]:+.4f}" for s in B if s in A))
