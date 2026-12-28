# Martorul Python al uneltei `dgt_tm` (rețeta `dgt-tm-2012`), sesiunea biblioteca, 28 dec 2026. Doar Python standard.
# Folosire: python3 -I tm_martor.py <dosar-iesire> [--ferit docs.jsonl] <dosar_tmx_1> [<dosar_tmx_2> ...]
# Fiecare dosar = o arhivă Vol_2012_N.zip desfăcută (`unzip -q`); fișierele .tmx în ordinea numelui (octeți).
# Regulile TM1–TM8 (RETETA.md §3, §4b); albul, literele și cuvintele definite aici, la fel ca în Rust (fără funcțiile Unicode).
import json, os, sys

SED = str.maketrans("şţŞŢ", "șțȘȚ")
ALB = " \t\r\n\x0b\x0c\xa0"
CUV = " \t\r\n"


def cuvinte(t):
    n, in_c = 0, False
    for ch in t:
        if ch in CUV:
            in_c = False
        elif not in_c:
            in_c = True; n += 1
    return n


def litera(ch):
    o = ord(ch)
    if ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
        return True
    return o >= 0xC0 and o not in (0xD7, 0xF7) and not (0x2000 <= o <= 0x2BFF) and not (0x3000 <= o <= 0x303F)


def seg_ro(t):
    out, i = [], 0
    while True:
        a = t.find('<tuv lang="RO-RO">', i)
        if a < 0:
            return out
        b = t.find("<seg>", a)
        if b < 0:
            return out
        c = t.find("</seg>", b)
        if c < 0:
            return out
        s = t[b + 5:c]
        for x, y in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
            s = s.replace(x, y)
        out.append(s.strip(ALB).translate(SED))
        i = c


# TM8 (0.2.0): ca DA4 la dgt_acquis (Î55 (3 b)), mai strâns (lib.rs); litere mici doar pentru A–Z și Ă Â Î Ș Ț.
TIPARE_PERSOANE = ["data nașterii:", "data nasterii:", "locul nașterii:", "locul nasterii:", "data și locul nașterii",
                   "locul și data nașterii", "număr de pașaport", "pașaport nr", "pașaport:"]
TIPARE_NUMIRE = ["privind numirea", "de numire a"]
MICI = {chr(c): chr(c + 32) for c in range(ord("A"), ord("Z") + 1)}
MICI.update({"Ă": "ă", "Â": "â", "Î": "î", "Ș": "ș", "Ț": "ț"})


def mici(t):
    return "".join(MICI.get(ch, ch) for ch in t)


def persoane(segs):
    c = mici("\n".join(segs))
    for p in TIPARE_PERSOANE:
        if p in c:
            return p
    t = mici("\n".join(segs[:4]))
    for p in TIPARE_NUMIRE:
        if p in t:
            return p
    return None


def doar_trimitere(s):
    return s.startswith("JO ") and s.endswith(".") and len(s) < 60


def main():
    a = sys.argv[1:]
    ies = a.pop(0); ferit = set()
    if a and a[0] == "--ferit":
        a.pop(0)
        for l in open(a.pop(0), encoding="utf-8"):
            for p in json.loads(l)["text"].split("\n"):
                ferit.add(p.strip(ALB).translate(SED))
    os.makedirs(ies, exist_ok=True)
    n = {"acte": 0, "acte_cu_ro": 0, "seg_ro": 0, "cuv_ro": 0, "TM3_acte_indreptare": 0, "TM3_cuv": 0,
         "TM8_acte_persoane": 0, "TM8_cuv": 0, "TM4_seg": 0, "TM7_seg_ferite": 0, "TM7_cuv": 0, "TM5_seg_dubluri": 0, "TM5_cuv": 0, "TM6_acte_scurte": 0,
         "TM6_cuv": 0, "acte_raft": 0, "cuv_raft": 0}
    vazute = set()
    with open(os.path.join(ies, "texte.jsonl"), "w", encoding="utf-8", newline="\n") as o:
        for d in a:
            vol = os.path.basename(os.path.normpath(d))
            for nume in sorted(x for x in os.listdir(d) if x.endswith(".tmx")):
                n["acte"] += 1
                b = open(os.path.join(d, nume), "rb").read()
                t = b.decode("utf-16-le")
                if t.startswith("\ufeff"):
                    t = t[1:]
                segs = seg_ro(t)
                if not segs:
                    continue
                w = sum(cuvinte(s) for s in segs)
                n["acte_cu_ro"] += 1; n["seg_ro"] += len(segs); n["cuv_ro"] += w
                if "R(" in nume:
                    n["TM3_acte_indreptare"] += 1; n["TM3_cuv"] += w
                    continue
                if persoane(segs):
                    n["TM8_acte_persoane"] += 1; n["TM8_cuv"] += w
                    continue
                bune = []
                for s in segs:
                    if not any(litera(ch) for ch in s) or doar_trimitere(s):
                        n["TM4_seg"] += 1; continue
                    if s in ferit:
                        n["TM7_seg_ferite"] += 1; n["TM7_cuv"] += cuvinte(s); continue
                    if s in vazute:
                        n["TM5_seg_dubluri"] += 1; n["TM5_cuv"] += cuvinte(s); continue
                    vazute.add(s); bune.append(s)
                w = sum(cuvinte(s) for s in bune)
                if w < 50:
                    n["TM6_acte_scurte"] += 1; n["TM6_cuv"] += w; continue
                n["acte_raft"] += 1; n["cuv_raft"] += w
                o.write(json.dumps({"id": nume[:-4], "vol": vol, "cuvinte": w, "text": "\n".join(bune)},
                                   ensure_ascii=False) + "\n")
    with open(os.path.join(ies, "numaratori.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(n, ensure_ascii=False) + "\n")
    print(json.dumps(n, ensure_ascii=False))


main()
