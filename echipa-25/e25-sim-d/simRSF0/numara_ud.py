# e25-sim-d, SIM-RSF-0: refacerea numărătorii din §2 a fișei pe UD_Romanian-RRT (codul studiului nu e în hub).
# Scris de noi; definițiile sunt ale noastre și sunt scrise lângă fiecare cifră. Două citiri: forma ca în text / cu literă mică;
# două feluri de „etichetă de formă”: UPOS+FEATS și XPOS (eticheta MSD a textului).
#   python3 numara_ud.py /home/claude/rsf/date/ud > numara_ud-rezultat.txt
import hashlib
import os
import re
import sys
from collections import Counter, defaultdict

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AICI)
from dictionar import ud_cuvinte  # noqa: E402

DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/rsf/date/ud"


def sha(c):
    return hashlib.sha256(open(c, "rb").read()).hexdigest()


LITERA = re.compile(r"[^\W\d_]")


def cuvinte(fis, xpos, litera=False):
    """litera=False: fără PUNCT; litera=True: doar cuvintele cu cel puțin o literă (fără numere și semne)."""
    out = []
    for fis in (fis if isinstance(fis, tuple) else (fis,)):
      with open(fis, encoding="utf-8") as f:
        for rand in f:
            if not rand.strip() or rand.startswith("#"):
                continue
            p = rand.rstrip("\n").split("\t")
            if not p[0].isdigit() or (p[3] == "PUNCT" if not litera else not LITERA.search(p[1])):
                continue
            et = p[4] if xpos else p[3] + "|" + p[5]
            out.append((p[1], p[2], et))
    return out


def acoperire(cnt, k, text):
    sus = {w for w, _ in cnt.most_common(k)}
    return 100 * sum(1 for w in text if w in sus) / len(text)


def masoara(tr, te, mic):
    f = (lambda s: s.lower()) if mic else (lambda s: s)
    tr = [(f(a), f(b), c) for a, b, c in tr]
    te = [(f(a), f(b), c) for a, b, c in te]
    cf, cl = Counter(a for a, _, _ in tr), Counter(b for _, b, _ in tr)
    r = {"cuvinte_train": len(tr), "cuvinte_test": len(te), "forme": len(cf), "leme": len(cl)}
    for k in (4000, 8000):
        r[f"top{k}_forme_pe_train"] = acoperire(cf, k, [a for a, _, _ in tr])
        r[f"top{k}_leme_pe_train"] = acoperire(cl, k, [b for _, b, _ in tr])
        r[f"top{k}_forme_pe_test"] = acoperire(cf, k, [a for a, _, _ in te])
        r[f"top{k}_leme_pe_test"] = acoperire(cl, k, [b for _, b, _ in te])
    nf = [x for x in te if x[0] not in cf]
    r["test_forma_nevazuta_%"] = 100 * len(nf) / len(te)
    r["test_lema_nevazuta_%"] = 100 * sum(1 for x in te if x[1] not in cl) / len(te)
    r["din_formele_nevazute_lema_cunoscuta_%"] = 100 * sum(1 for x in nf if x[1] in cl) / len(nf)
    ce = Counter(c for _, _, c in tr)
    r["etichete"] = len(ce)
    s, k = 0, 0
    for _, v in ce.most_common():
        s += v; k += 1
        if s >= 0.99 * len(tr):
            break
    r["etichete_pentru_99%"] = k
    analize, forme = defaultdict(set), defaultdict(set)
    for a, b, c in tr:
        analize[a].add((b, c)); forme[(b, c)].add(a)
    r["cuvinte_train_forma_ambigua_%"] = 100 * sum(1 for a, _, _ in tr if len(analize[a]) > 1) / len(tr)
    r["cuvinte_train_lema+eticheta_mai_multe_forme_%"] = 100 * sum(1 for a, b, c in tr if len(forme[(b, c)]) > 1) / len(tr)
    return r


def main():
    tr_f, te_f = os.path.join(DOSAR, "ro_rrt-ud-train.conllu"), os.path.join(DOSAR, "ro_rrt-ud-test.conllu")
    print("UD_Romanian-RRT (CC BY-SA 4.0), commit 806266ab; SHA-256 train", sha(tr_f)[:12], "test", sha(te_f)[:12])
    print("cuvânt = cuvânt sintactic (fără rândurile cu interval), fără PUNCT; acoperirea „pe train” = pe textul din care s-a numărat")
    studiu = {"forme": 27841, "leme": 14967, "top4000_forme_pe_train": 76.1, "top4000_leme_pe_train": 89.8,
              "top8000_forme_pe_train": 84.8, "top8000_leme_pe_train": 95.6, "test_forma_nevazuta_%": 10.83,
              "test_lema_nevazuta_%": 5.49, "din_formele_nevazute_lema_cunoscuta_%": 51.3, "etichete": 445,
              "etichete_pentru_99%": 207, "cuvinte_train_forma_ambigua_%": 38.8,
              "cuvinte_train_lema+eticheta_mai_multe_forme_%": 8.62, "cuvinte_train": 158141, "cuvinte_test": 28443}
    rez = {}
    for xpos in (False, True):
        tr, te = cuvinte(tr_f, xpos), cuvinte(te_f, xpos)
        for mic in (False, True):
            rez[("XPOS" if xpos else "UPOS+FEATS") + (" · literă mică" if mic else " · ca în text")] = masoara(tr, te, mic)
    # citirea care se potrivește cu numărul de cuvinte al studiului (dedusă din numere, nu din codul lui):
    # doar cuvintele cu literă, proba = dev + test, XPOS, literă mică
    dv_f = os.path.join(DOSAR, "ro_rrt-ud-dev.conllu")
    print("dev", sha(dv_f)[:12])
    rez["C: XPOS·mic·literă·dev+test"] = masoara(cuvinte(tr_f, True, True), cuvinte((dv_f, te_f), True, True), True)
    rez["C: XPOS·text·literă·dev+test"] = masoara(cuvinte(tr_f, True, True), cuvinte((dv_f, te_f), True, True), False)
    chei = list(next(iter(rez.values())).keys())
    cap = list(rez.keys())
    print(f"{'măsura':48s} {'studiul':>9s} " + " ".join(f"{c[:22]:>22s}" for c in cap))
    for k in chei:
        v = [rez[c][k] for c in cap]
        s = studiu.get(k, "")
        fmt = (lambda x: f"{x:22.2f}") if isinstance(v[0], float) else (lambda x: f"{x:22d}")
        print(f"{k:48s} {str(s):>9s} " + " ".join(fmt(x) for x in v))


if __name__ == "__main__":
    main()
