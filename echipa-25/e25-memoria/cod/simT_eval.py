# e25-memoria, SIM-T „tabelul tăiat”: pentru fiecare variantă a tabelului, octeți pe simbol, câștigul
# (α, λ aleși doar pe reglaj, apoi proba) și ns pe căutare. Scris de noi. SIMULARE pe procesor.
#   python3 simT_eval.py --date /home/claude/sim-v4k --unealta <unealta rust> --model /home/claude/m1/v4096-s1.pt \
#       --lucru /home/claude/simT/lucru --iesire ../rezultate/simT/eval.json [--doar v1,v2,...]
# Tabelele le fac și le citesc crate-ul `numarari` (v1 și v2; identic cu oracolul, vezi rezultate/simT/identic2.json).
import argparse, json, math, os, subprocess, sys, time
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--unealta", required=True)
p.add_argument("--model", required=True)
p.add_argument("--lucru", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--doar", default="")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
V, W, L, U = 4096, 129, a.lucru, a.unealta
os.makedirs(L, exist_ok=True)
ALFE = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8]
ALFE_LARG = [1 / 256, 1 / 128, 1 / 64, 1 / 32] + ALFE + [16, 32, 64]
LAME = [round(0.05 * i, 2) for i in range(1, 15)]
LAME_LARG = [0.01, 0.02, 0.03] + LAME + [0.75, 0.8, 0.85, 0.9, 0.95]

cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung = np.array([len(b) for b in cod.octeti], dtype=np.float64)
sim = {n: np.fromfile(os.path.join(a.date, n + ".bin"), dtype=np.uint16) for n in ("antr", "proba", "reglaj", "plus")}
NA = sim["antr"].size


def tinte(n):
    nw = sim[n].size // W
    return np.arange(nw * W).reshape(nw, W)[:, 1:].reshape(-1)


IDX = {n: tinte(n) for n in ("proba", "reglaj")}
OCT = {n: lung[sim[n][IDX[n]]].sum() for n in IDX}
for n in IDX:
    fq = os.path.join(L, n + ".bin")
    if not os.path.exists(fq):
        sim[n].tofile(fq)

# variantele: (nume, text numărat, format, tăieri)
TEXT = {"A": ("antr",), "A/2": ("antr", NA // 2), "A/4": ("antr", NA // 4), "A/8": ("antr", NA // 8), "T2": ("antr", "plus")}
VAR = [("v1", "A", 1, "-"), ("v2", "A", 2, "-"), ("a4", "A", 2, "s4"), ("a34", "A", 2, "s3"), ("b", "A", 2, "t"),
       ("c4", "A", 2, "p4"), ("c8", "A", 2, "p8"), ("c16", "A", 2, "p16"),
       ("d2", "A/2", 2, "-"), ("d4", "A/4", 2, "-"), ("d8", "A/8", 2, "-")]
IN_PLUS = [("x_a234", "A", 2, "s2"), ("x_a34_b", "A", 2, "s3,t"), ("x_a4_b", "A", 2, "s4,t"),
           ("x_a234_b", "A", 2, "s2,t"), ("x_a34_b_c8", "A", 2, "s3,p8,t"), ("x_a4_b_c8", "A", 2, "s4,p8,t"),
           ("x_d2_a34_b", "A/2", 2, "s3,t"),
           ("T2_v2", "T2", 2, "-"), ("T2_a34_b", "T2", 2, "s3,t"), ("T2_a4_b", "T2", 2, "s4,t"), ("T2_a34", "T2", 2, "s3"),
           ("T2_a234_b", "T2", 2, "s2,t"),
           # „c reparat” (24 dec, nota centrului de 12:20): masa tăiată trece la coborâre („m”)
           ("cm4", "A", 2, "p4,m"), ("cm8", "A", 2, "p8,m"), ("cm16", "A", 2, "p16,m"),
           ("x_a34_b_cm4", "A", 2, "s3,p4,t,m"), ("x_a34_b_cm8", "A", 2, "s3,p8,t,m"), ("x_a34_b_cm16", "A", 2, "s3,p16,t,m")]


def fisier_text(t):
    f = os.path.join(L, "text-%s.bin" % t.replace("/", "_"))
    if not os.path.exists(f):
        d = TEXT[t]
        if t == "T2":
            x = np.concatenate([sim["antr"], sim["plus"]])
        elif len(d) == 2:
            x = sim["antr"][:d[1]]
        else:
            x = sim["antr"]
        x.tofile(f)
    return f


def construieste(nume, text, fmt, taieri):
    ft = os.path.join(L, nume + ".tab")
    fj = ft + ".json"
    if not os.path.exists(fj):
        fs = fisier_text(text)
        if fmt == 1:
            out = subprocess.run([U, "construieste", fs, str(V), "4", "1000000000", ft], capture_output=True, text=True, check=True).stdout
        else:
            out = subprocess.run([U, "construieste2", fs, str(V), "4", "1000000000", taieri, ft], capture_output=True, text=True, check=True).stdout
        info = json.loads(out)
        info["octeti_pe_simbol"] = info["octeti"] / info["simboluri"]
        json.dump(info, open(fj, "w"))
    return ft, json.load(open(fj))


def p_tabel(nume, ft, fmt, text, alfa):
    f = os.path.join(L, "pt-%s-%s-%r.f64" % (nume, text, alfa))
    if not os.path.exists(f):
        subprocess.run([U, "prob_fer" if fmt == 1 else "prob_fer2", ft, os.path.join(L, text + ".bin"), repr(alfa), str(W), f], check=True)
    return np.fromfile(f, dtype="<f8")[IDX[text]]


@torch.no_grad()
def p_model(text):
    f = os.path.join(L, "pm-%s.npy" % text)
    if os.path.exists(f):
        return np.load(f)
    m = Model(vocab=V)
    m.load_state_dict(torch.load(a.model))
    m.eval()
    x = torch.from_numpy(sim[text][:(sim[text].size // W) * W].astype(np.int64)).view(-1, W)
    out = []
    for i in range(0, x.size(0), 64):
        b = x[i:i + 64]
        lp = torch.log_softmax(m(b[:, :-1]).double(), -1)
        out.append(lp.gather(-1, b[:, 1:].unsqueeze(-1)).squeeze(-1).exp().reshape(-1))
    r = torch.cat(out).numpy()
    np.save(f, r)
    return r


def bpb(pr, text):
    return float(-np.log(pr).sum() / math.log(2) / OCT[text])


def amesteca(pm, pt, lam):
    return pm if lam == 0.0 else (1.0 - lam) * pm + lam * pt


pm_r, pm_p = p_model("reglaj"), p_model("proba")
B0 = bpb(pm_p, "proba")
rez = json.load(open(a.iesire)) if os.path.exists(a.iesire) else {"variante": {}}
rez.update({"B0_proba": B0, "B0_reglaj": bpb(pm_r, "reglaj"), "simboluri_A": int(NA), "tinte_proba": int(IDX["proba"].size)})
doar = set(a.doar.split(",")) if a.doar else None
for nume, text, fmt, taieri in VAR + IN_PLUS:
    if (doar and nume not in doar) or nume in rez["variante"]:
        continue
    t0 = time.time()
    ft, info = construieste(nume, text, fmt, taieri)

    def cauta(alfe, lame):
        best = None
        for al in alfe:
            pt = p_tabel(nume, ft, fmt, "reglaj", al)
            for lam in lame:
                v = bpb(amesteca(pm_r, pt, lam), "reglaj")
                if best is None or v < best[0]:
                    best = (v, al, lam)
        return best

    best = cauta(ALFE, LAME)
    larg = best[1] in (ALFE[0], ALFE[-1]) or best[2] in (LAME[0], LAME[-1])
    if larg:
        best = cauta(ALFE_LARG, LAME_LARG)
    v_r, al, lam = best
    pt = p_tabel(nume, ft, fmt, "proba", al)
    pmix = amesteca(pm_p, pt, lam)
    b = bpb(pmix, "proba")
    ms = json.loads(subprocess.run([U, "masoara" if fmt == 1 else "masoara2", ft, os.path.join(L, "proba.bin"), repr(al), "7"],
                                   capture_output=True, text=True, check=True).stdout)
    e = {"text": text, "format": fmt, "taieri": taieri, "simboluri_numarate": info["simboluri"], "octeti": info["octeti"],
         "octeti_pe_simbol": info["octeti_pe_simbol"], "niveluri": info["niveluri"], "secunde_construire": info["secunde_construire"],
         "alfa": al, "lambda": lam, "grila_largita": larg,
         "la_margine_dupa_largire": larg and (al in (ALFE_LARG[0], ALFE_LARG[-1]) or lam in (LAME_LARG[0], LAME_LARG[-1])),
         "reglaj_bpb": v_r, "proba_bpb": b, "castig": b / B0 - 1, "tabel_singur_proba_bpb": bpb(pt, "proba"),
         "lambda0_identic_B0": bool(np.array_equal(amesteca(pm_p, pt, 0.0), pm_p)),
         "ns_cautare_median": ms["ns_cautare_median"], "ns_cautare_min": ms["ns_cautare_min"],
         "ns_distributie_median": ms["ns_distributie_median"], "sec": round(time.time() - t0, 1)}
    rez["variante"][nume] = e
    if "v1" in rez["variante"]:
        g = rez["variante"]["v1"]["castig"]
        for x in rez["variante"].values():
            x["castig_pastrat"] = x["castig"] / g
    print(nume, "%.3f B/simb" % e["octeti_pe_simbol"], "castig %.4f" % e["castig"], "al", al, "lam", lam,
          "ns %.0f" % e["ns_cautare_median"], flush=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)
# v2 fără tăieri trebuie să dea aceleași p ca v1 (la bit), pe probă
if "v1" in rez["variante"] and "v2" in rez["variante"]:
    a1 = rez["variante"]["v1"]["alfa"]
    x1 = np.fromfile(os.path.join(L, "pt-v1-proba-%r.f64" % a1), dtype="<u8")
    f2 = os.path.join(L, "pt-v2-proba-%r.f64" % a1)
    if not os.path.exists(f2):
        p_tabel("v2", os.path.join(L, "v2.tab"), 2, "proba", a1)
    rez["v2_egal_v1_biti_diferiti"] = int((x1 != np.fromfile(f2, dtype="<u8")).sum())
json.dump(rez, open(a.iesire, "w"), indent=1)
