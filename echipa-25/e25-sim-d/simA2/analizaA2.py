# e25-sim-d, SIM-A2: tabelul și verdictul după pragul din PREDICTIE.md (neschimbat).   python3 analizaA2.py
import json, os, statistics as st
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rezultate")


def ia(n):
    f = os.path.join(R, n + ".json")
    return json.load(open(f)) if os.path.exists(f) else None


def stabil(d):
    """Pe palier (rata = vârful, după încălzire): NaN, salturi > 1 nats, nota care urcă > 0,05 între ferestre."""
    ist = d["istoric"]
    nan = any("EROARE" in h for h in ist)
    pal = [h for h in ist[1:] if h.get("rata") == d["lr_varf"] and h["pas"] > 250]   # fereastra 1–250 are încălzirea (200 de pași)
    salt = max((h["salt_max"] for h in pal), default=0)
    urc = max((b["nats_pe_simbol"] - a["nats_pe_simbol"] for a, b in zip(ist[1:], ist[2:])), default=0)
    taiat = sum(h["pasi_taiati"] for h in pal) / max(1, sum(h["pasi"] for h in pal))
    return nan, salt, urc, taiat, max((h["norma_max"] for h in pal), default=0)


rand = []
for b in ("adamw", "mini"):
    for s in (1, 2, 3):
        d = ia(f"{b}8-s{s}")
        if d:
            nan, salt, urc, taiat, nmax = stabil(d)
            rand.append((b, s, d))
            print(f"{b:>5} 8×256 s{s}: {d['final']['nats_pe_simbol']:.5f} nats/simbol, {d['final']['biti_pe_octet']:.5f} biți/octet, "
                  f"v {d['v_numere']:,}; palier: tăiați {100 * taiat:.1f} %, normă max {nmax:.3f}, salt max {salt:.3f}, "
                  f"nota urcă cel mult {urc:+.4f}, NaN {nan}".replace(",", "."))
g = ia("adamw4-s1")
a8 = ia("adamw8-s1")
if g and a8:
    print("\nPaza mărimilor (AdamW, sămânța 1): pasul | 4×256 | 8×256")
    for h4, h8 in zip(g["istoric"], a8["istoric"]):
        print(f"  {h4['pas']:>5} | {h4['nats_pe_simbol']:.4f} | {h8['nats_pe_simbol']:.4f}")
    print("  8×256 sub 4×256 la capăt:", a8["final"]["nats_pe_simbol"] < g["final"]["nats_pe_simbol"])
A = [d["final"]["nats_pe_simbol"] for b, s, d in rand if b == "adamw"]
M = [d["final"]["nats_pe_simbol"] for b, s, d in rand if b == "mini"]
if len(A) >= 2 and M:
    z = st.stdev(A)
    marja = max(0.005, 2 * z)
    print(f"\nAdamW: media {st.mean(A):.5f}, abaterea {z:.5f} (n={len(A)}); Adam-mini: media {st.mean(M):.5f} (n={len(M)})")
    dif = st.mean(M) - st.mean(A)
    print(f"Adam-mini − AdamW = {dif:+.5f}; marja = max(0,005; 2 × {z:.5f}) = {marja:.5f} → "
          f"{'TRECE' if dif <= marja else 'NU TRECE'}" + ("" if len(A) == 3 and len(M) == 3 else "  (PROVIZORIU: lipsesc semințe)"))
    per = {s: d["final"]["nats_pe_simbol"] for b, s, d in rand if b == "adamw"}
    print("pe perechi:", " / ".join(f"s{s} {d['final']['nats_pe_simbol'] - per[s]:+.4f}" for b, s, d in rand if b == "mini" and s in per))
    print("\nCurba (media semințelor): pasul | AdamW | Adam-mini")
    for i, h in enumerate(rand[0][2]["istoric"]):
        ca = [d["istoric"][i]["nats_pe_simbol"] for b, s, d in rand if b == "adamw"]
        cm = [d["istoric"][i]["nats_pe_simbol"] for b, s, d in rand if b == "mini"]
        print(f"  {h['pas']:>5} | {st.mean(ca):.4f} | {st.mean(cm):.4f}")
