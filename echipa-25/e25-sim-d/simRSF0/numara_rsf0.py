# e25-sim-d, SIM-RSF-0: P0-b, P0-c, P0-d (doar numărat, procesor). Scris de noi.
#   python3 numara_rsf0.py /home/claude/rsf/date  > numara_rsf0-rezultat.txt
# Definițiile sunt cele din PREDICTIE.md (scrise înaintea cifrelor). În hub intră doar numărătorile.
import csv
import json
import os
import random
import re
import sys
import time
import unicodedata
from collections import Counter

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "cod"))
sys.path.insert(0, AICI)
from bpe import antreneaza, Codor  # noqa: E402  (mașina comună, neschimbată)
import dictionar  # noqa: E402

DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/rsf/date"
OCT_PROBA, OCT_BPE, VOCAB, MIN_ART = 5_000_000, 6_000_000, 16384, 400

CUV = re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*")
SEDILA = str.maketrans("şţŞŢ", "șțȘȚ")
INAPOI = str.maketrans("șțȘȚ", "şţŞŢ")


def fara_diacritice(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


class Lexicon:
    def __init__(self, forme):
        self.forme = forme                       # formă -> rădăcină
        self.fd = {}                             # formă fără diacritice -> o formă din dicționar
        for x in forme:
            k = fara_diacritice(x)
            if k != x or k not in forme:
                self.fd.setdefault(k, x)

    def bucata(self, s):
        """o bucată fără schimbare de literă: (forma din dicționar, semn) sau None"""
        if s in self.forme:
            return s, ""
        if any(c in s for c in "şţŞŢ"):
            t = s.translate(SEDILA)
            if t in self.forme and t.translate(INAPOI) == s:
                return t, "sedila"
        if fara_diacritice(s) == s and s in self.fd:
            x = self.fd[s]
            if fara_diacritice(x) == s:
                return x, "fd"
        return None

    def analizeaza(self, w):
        """listă de bucăți [(forma, semn)] + semnul de literă, sau None (rezervă BPE)."""
        for caz, s in self._cazuri(w):
            r = self._bucati(s)
            if r is not None:
                return r, caz
        return None

    def _cazuri(self, w):
        yield "", w
        if w[:1].isupper() and w[1:] == w[1:].lower() and w[:1].lower() + w[1:] != w:
            yield "Mare", w[:1].lower() + w[1:]
        elif len(w) > 1 and w.isupper():
            yield "TOT", w.lower()

    def _bucati(self, s):
        b = self.bucata(s)
        if b is not None:
            return [b]
        if "-" not in s:
            return None
        p = s.split("-")
        if len(p) > 5 or any(not x for x in p):
            return None
        n = len(p) - 1
        for masca in range(1 << n):                 # fiecare cratimă: lipită la stânga (0) sau la dreapta (1)
            buc = []
            for i, x in enumerate(p):
                st = "-" if i > 0 and (masca >> (i - 1)) & 1 else ""
                dr = "-" if i < n and not (masca >> i) & 1 else ""
                buc.append(st + x + dr)
            r = [self.bucata(x) for x in buc]
            if all(r):
                return r
        return None


def aplica_caz(s, caz):
    if caz == "Mare":
        return s[:1].upper() + s[1:]
    if caz == "TOT":
        return s.upper()
    return s


def reface_bucata(forma, semn):
    if semn == "sedila":
        return forma.translate(INAPOI)
    if semn == "fd":
        return fara_diacritice(forma)
    return forma


REZ = Counter()


def codeaza(text, lex, cod):
    """segmente: ('G', ids) = alt segment pe BPE; ('W', sp, caz, [(forma, semn)]) = cuvânt din dicționar;
    ('F', ids) = cuvânt pe rezervă (spațiul dinainte inclus în BPE). Întoarce și numărătorile."""
    seg, st = [], Counter()
    poz = 0
    for m in CUV.finditer(text):
        gol, w = text[poz:m.start()], m.group(0)
        poz = m.end()
        sp = gol.endswith(" ")
        if sp:
            gol = gol[:-1]
        if gol:
            ids = cod.codeaza(gol)
            seg.append(("G", ids)); st["poz_alte"] += len(ids)
        st["cuvinte"] += 1
        st["oct_cuvinte"] += len(w.encode("utf-8"))
        a = lex.analizeaza(w)
        if a is not None:
            buc, caz = a
            refacut = aplica_caz("".join(reface_bucata(f, s) for f, s in buc), caz)
            if refacut != w:            # semnul nu reface exact: rezervă
                a = None
        if a is not None:
            buc, caz = a
            seg.append(("W", sp, caz, buc))
            st["cu_analiza"] += 1
            st["poz_cuvinte"] += len(buc)
            if len(buc) > 1:
                st["din_bucati"] += 1
            if caz:
                st["semn_" + caz] += 1
            for _, s in buc:
                if s:
                    st["semn_" + s] += 1
        else:
            ids = cod.codeaza((" " if sp else "") + w)
            seg.append(("F", ids))
            st["rezerva"] += 1
            st["poz_cuvinte"] += len(ids)
            st["poz_rezerva"] += len(ids)
            fel = "Mare" if w[:1].isupper() and not w.isupper() else ("TOT" if w.isupper() else
                                                                      ("mic" if w.islower() else "amestec"))
            st["rez_" + fel] += 1
            REZ[w] += 1
    gol = text[poz:]
    if gol:
        ids = cod.codeaza(gol)
        seg.append(("G", ids)); st["poz_alte"] += len(ids)
    return seg, st


def decodeaza(seg, cod):
    out = []
    for s in seg:
        if s[0] in ("G", "F"):
            out.append(cod.decodeaza(s[1]))
        else:
            _, sp, caz, buc = s
            out.append((" " if sp else "") + aplica_caz("".join(reface_bucata(f, x) for f, x in buc), caz))
    return "".join(out)


def bpe_singur(text, cod):
    """BPE-ul nostru pe tot textul și pe cuvinte (spațiul dinainte inclus), ca martor (NU e P0-a)."""
    tot = len(cod.codeaza(text))
    pc = 0
    poz = 0
    for m in CUV.finditer(text):
        gol = text[poz:m.start()]
        poz = m.end()
        pc += len(cod.codeaza((" " if gol.endswith(" ") else "") + m.group(0)))
    return tot, pc


def felii():
    import pyarrow.parquet as pq
    texte = [t for t in pq.read_table(os.path.join(DOSAR, "wiki-ro-0000.parquet"), columns=["text"])
             .column("text").to_pylist() if len(t.encode("utf-8")) >= MIN_ART]
    random.Random(25).shuffle(texte)
    proba, antr, n = [], [], 0
    for t in texte:
        b = len(t.encode("utf-8"))
        if n < OCT_PROBA:
            proba.append(t)
        elif n < OCT_PROBA + OCT_BPE:
            antr.append(t)
        else:
            break
        n += b
    tat = [r.rstrip("\n").split("\t", 1)[1] for r in open(os.path.join(DOSAR, "tatoeba_ron.tsv"), encoding="utf-8")]
    csv.field_size_limit(10 ** 9)
    rd = csv.reader(open(os.path.join(DOSAR, "reddit.csv"), encoding="utf-8"))
    next(rd)
    red = [r[0] for r in rd if r and r[0].strip()]
    return {"wiki": "\n\n".join(proba), "C1_tatoeba": "\n".join(tat), "C2_reddit": "\n\n".join(red)}, \
        "\n\n".join(antr), {"wiki_articole": len(proba), "bpe_articole": len(antr),
                            "tatoeba_propozitii": len(tat), "reddit_texte": len(red)}


def main():
    t0 = time.time()
    D = dictionar.toate(DOSAR)
    unire = {}
    for k in ("D3", "D2", "D1"):
        unire.update(D[k])
    lexi = {"UNIRE": Lexicon(unire), "D1": Lexicon(D["D1"]), "D2": Lexicon(D["D2"]), "D3": Lexicon(D["D3"])}
    texte, text_bpe, cati = felii()
    cod = Codor(antreneaza(text_bpe, VOCAB))
    rez = {"marimi": cati, "forme_dictionar": {k: len(v) for k, v in D.items()} | {"UNIRE": len(unire)},
           "octeti_bpe": len(text_bpe.encode("utf-8")), "felii": {}}
    for nume, text in texte.items():
        tot_bpe, pc_bpe = bpe_singur(text, cod)
        r = {"octeti": len(text.encode("utf-8")), "bpe_nostru_simboluri": tot_bpe, "bpe_nostru_pe_cuvinte": pc_bpe}
        for ln, lex in lexi.items():
            REZ.clear()
            seg, st = codeaza(text, lex, cod)
            x = dict(st)
            if ln == "UNIRE":
                x["refacut_identic"] = decodeaza(seg, cod) == text
                if os.environ.get("RSF_LOCAL"):   # doar local, în afara hub-ului (ar fi cuvinte din text)
                    with open(os.path.join(os.environ["RSF_LOCAL"], nume + "-rezerva.txt"), "w") as g:
                        g.write("\n".join(f"{c}\t{w}" for w, c in REZ.most_common(400)))
            r[ln] = x
        rez["felii"][nume] = r
    rez["secunde"] = round(time.time() - t0, 1)
    with open(os.path.join(AICI, "numara_rsf0.json"), "w", encoding="utf-8") as f:
        json.dump(rez, f, ensure_ascii=False, indent=1)
    tabel(rez)


def tabel(rez):
    print("SIM-RSF-0 — P0-b / P0-c / P0-d (numărat pe procesor; verdictul pe UNIRE = D1 ∪ D2 ∪ D3)")
    print("mărimi:", rez["marimi"], "| forme în dicționare:", rez["forme_dictionar"])
    for nume, r in rez["felii"].items():
        print(f"\n== {nume}: {r['octeti']:,} octeți".replace(",", "."))
        u = r["UNIRE"]
        n = u["cuvinte"]
        print(f"  cuvinte {n:,}".replace(",", "."))
        for ln in ("UNIRE", "D1", "D2", "D3"):
            x = r[ln]
            print(f"  {ln:5s} acoperire {100 * x.get('cu_analiza', 0) / n:6.2f} %   poziții/cuvânt {x['poz_cuvinte'] / n:.4f}"
                  f"   rezervă {x.get('rezerva', 0) / n * 100:5.2f} % ({x.get('poz_rezerva', 0) / max(1, x.get('rezerva', 0)):.2f} buc.)")
        semne = {k[5:]: round(100 * v / n, 2) for k, v in u.items() if k.startswith("semn_")}
        rz = {k[4:]: round(100 * v / n, 2) for k, v in u.items() if k.startswith("rez_")}
        print(f"  rezerva după fel (UNIRE, % din cuvinte): {rz}")
        print(f"  semne (UNIRE, % din cuvinte): {semne}; din bucăți cu cratimă {100 * u.get('din_bucati', 0) / n:.2f} %")
        print(f"  BPE-ul nostru 16.384 singur (NU e P0-a): {r['bpe_nostru_pe_cuvinte'] / n:.4f} simboluri/cuvânt")
        tot_rsf = u["poz_cuvinte"] + u.get("poz_alte", 0)
        print(f"  tot textul: BPE {r['bpe_nostru_simboluri']:,} poziții · rădăcină+formă {tot_rsf:,} poziții · raport "
              f"{r['bpe_nostru_simboluri'] / tot_rsf:.3f}× · octeți/poziție {r['octeti'] / r['bpe_nostru_simboluri']:.2f} → "
              f"{r['octeti'] / tot_rsf:.2f}".replace(",", "."))
        print(f"  P0-d refăcut identic octet cu octet: {u['refacut_identic']}")
    w = rez["felii"]["wiki"]["UNIRE"]
    n = w["cuvinte"]
    ac, pz = w["cu_analiza"] / n, w["poz_cuvinte"] / n
    print(f"\nP0-b (Wikipedia): acoperire {100 * ac:.2f} % (prag ≥ 90) → {'DA' if ac >= 0.90 else 'NU'}; "
          f"poziții/cuvânt {pz:.4f} (prag ≤ 1,15) → {'DA' if pz <= 1.15 else 'NU'}; "
          f"P0-b {'TRECE' if ac >= 0.90 and pz <= 1.15 else 'NU TRECE'}")
    for c in ("C1_tatoeba", "C2_reddit"):
        x = rez["felii"][c]["UNIRE"]
        a = x["cu_analiza"] / x["cuvinte"]
        print(f"P0-c ({c}): acoperire {100 * a:.2f} %, poziții/cuvânt {x['poz_cuvinte'] / x['cuvinte']:.4f}"
              f"{'  (sub 75 %: semn rău)' if a < 0.75 else ''}")
    ok = all(r["UNIRE"]["refacut_identic"] for r in rez["felii"].values())
    print(f"P0-d: {'TRECE (100 % pe toate feliile)' if ok else 'NU TRECE'}")
    print(f"(timp {rez['secunde']} s)")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "--tabel":
        tabel(json.load(open(os.path.join(AICI, "numara_rsf0.json"), encoding="utf-8")))
    else:
        main()
