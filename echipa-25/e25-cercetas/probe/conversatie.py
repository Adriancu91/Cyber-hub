# e25-cercetas, proba P-C1 (tema 8: conversatie fara profesor). Scris de la zero; doar biblioteca standard.
# (1) MASURARE: cata romana au seturile de conversatie scrise de oameni (Aya, oasst1, oasst2), citit prin
#     serverul public de statistici al Hugging Face (nu se descarca seturile).
# (2) SOCOTEALA: cate treceri prin felia de conversatie face racirea unei nopti K-C1, azi si la 30 %.
import json, math, urllib.request

SETURI = [  # (set, coloana de limba, valorile cautate pentru romana)
    ("CohereLabs/aya_dataset", "language_code", ("ron", "rum", "ro")),
    ("OpenAssistant/oasst1", "lang", ("ro", "ro-RO")),
    ("OpenAssistant/oasst2", "lang", ("ro", "ro-RO")),
]
API = "https://datasets-server.huggingface.co"

def ia(url):
    with urllib.request.urlopen(url, timeout=90) as r:
        return json.load(r)

def masurare():
    print("== (1) MASURARE: romana in seturile scrise de oameni")
    for nume, col, ro in SETURI:
        card = ia("https://huggingface.co/api/datasets/" + nume)
        print(f"{nume}: commit {card.get('sha')}, licenta {card.get('cardData', {}).get('license')}")
        imp = ia(f"{API}/splits?dataset={nume}")
        for s in imp["splits"]:
            st = ia(f"{API}/statistics?dataset={nume}&config={s['config']}&split={s['split']}")
            fr = {}
            for c in st["statistics"]:
                if c["column_name"] == col:
                    fr = c["column_statistics"].get("frequencies") or {}
            n_ro = sum(fr.get(v, 0) for v in ro)
            top = sorted(fr.items(), key=lambda x: -x[1])
            print(f"  {s['config']}/{s['split']}: {st.get('num_examples')} randuri, {len(fr)} limbi, romana = {n_ro}"
                  f" (statistici partiale: {st.get('partial')})")
            vecine = {k: v for k, v in fr.items() if k in ("it", "ita", "es", "spa", "fr", "fra", "pt-BR", "por", "ca", "cat")}
            print(f"    limbi romanice prezente: {vecine}")
            print(f"    cele mai mici 5: {top[-5:]}")

def socoteala():
    print("== (2) SOCOTEALA: racirea si felia de conversatie")
    noapte = 1.440e9        # simboluri pe noapte K-C1 (P-R1)
    racire = 0.25           # WSD 5 / 70 / 25 %
    conv = 8.913851e6       # felia de conversatie (LANT-DATE.md)
    R = 15.0                # R*_D (Muennighoff 2023), rescris ca la P-R1
    def echiv(treceri):     # text echivalent / text unic, U * (1 + R (1 - e^{-(t-1)/R}))
        rep = max(treceri - 1.0, 0.0)
        return (1.0 + R * (1.0 - math.exp(-rep / R))) / treceri if treceri > 0 else 0.0
    for parte in (0.10, 0.20, 0.30):
        simb = noapte * racire * parte
        t_racire = simb / conv
        t_noapte = (noapte * (1 - racire) * 0.10 + simb) / conv
        print(f"  felia in racire {parte:.0%}: {simb/1e6:6.1f} mil. simboluri in racire = {t_racire:5.2f} treceri;"
              f" toata noaptea {t_noapte:5.2f} treceri; text echivalent {echiv(t_noapte):.1%} din nominal")

if __name__ == "__main__":
    masurare()
    socoteala()
