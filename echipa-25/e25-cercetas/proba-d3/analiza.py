# e25-cercetas, proba D3: tabelul și verdictul la pragul din PREDICTIE.md (scris înaintea rulărilor), din rezultate/*.json.
#   python3 analiza.py
# k = 5 este brațul (b) din proba D (semințele 1–2) și D2 (3–6); (a) doar reper.
import json, os

AICI = os.path.dirname(os.path.abspath(__file__))
D1 = os.path.join(AICI, "..", "proba-d", "rezultate", "runda2")
D2 = os.path.join(AICI, "..", "proba-d2", "rezultate")
D3 = os.path.join(AICI, "rezultate")


def citeste(dosar, br):
    f = os.path.join(dosar, br + ".json")
    if not os.path.exists(f):
        return None
    x = json.load(open(f))
    sec = x["sec_total"] + sum(json.load(open(os.path.join(dosar, g)))["sec_bucata"] for g in os.listdir(dosar)
                               if g.startswith(br + "-pas") and g.endswith(".json"))
    return x, sec


def paza(x):
    return x["memorie_dupa_pregatire"]["exact"] >= 0.80 and x["nota_invatare"]["exact"] >= 0.85


note, rnd = {}, []
for k in (1, 2, 3):
    for s in (1, 2, 3):
        r = citeste(D3, f"f{k}s{s}")
        if r:
            note.setdefault(k, []).append(r[0]["nota_proba"]["exact"] * 100); rnd.append((f"k{k} s{s}", *r))
for s in range(1, 7):
    r = citeste(D1 if s <= 2 else D2, f"b{s}")
    if r:
        note.setdefault(5, []).append(r[0]["nota_proba"]["exact"] * 100); rnd.append((f"k5 s{s}", *r))
ref_a = [citeste(D1 if s <= 2 else D2, f"a{s}") for s in range(1, 7)]
ref_a = [r[0]["nota_proba"]["exact"] * 100 for r in ref_a if r]

for nume, x, sec in rnd:
    print(f"{nume}: memoria {x['memorie_dupa_pregatire']['exact']*100:.1f} %  nevăzuți {x['nota_proba']['exact']*100:.2f} %"
          f"  văzuți {x['nota_invatare']['exact']*100:.1f} %  paza {'da' if paza(x) else 'NU'}  treceri {x['treceri_pregatire']}"
          f"  {sec/60:.1f} min")
print()
m = {k: sum(v) / len(v) for k, v in note.items()}
for k in sorted(note):
    v = note[k]
    print(f"k = {k}: media {m[k]:.2f} %  (cea mai slabă {min(v):.2f}, cea mai bună {max(v):.2f}, {len(v)} semințe)")
if 5 in note:
    print(f"k = 5 doar pe semințele 1–3: media {sum(note[5][:3])/3:.2f} %")
print(f"reper (a), {len(ref_a)} semințe: media {sum(ref_a)/len(ref_a):.2f} %")
print()
if 1 in note and len(note[1]) == 3:
    baza, max_baza, nume_baza = m[1], max(note[1]), "k = 1"
else:
    baza, max_baza, nume_baza = sum(ref_a) / len(ref_a), max(ref_a), "(a) — ÎNLOCUIRE: brațul 1 nu e gata"
G5 = m[5] - baza
print(f"baza: {nume_baza}, media {baza:.2f} %; G(5) = {G5:.2f} puncte; 0,75 × G(5) = {0.75*G5:.2f}")
valabil = min(note[5]) > max_baza
print(f"valabil (cea mai slabă la 5 = {min(note[5]):.2f} > cea mai bună la bază = {max_baza:.2f}): {valabil}")
raspuns = None
for k in (2, 3):
    if k in note and len(note[k]) == 3:
        G = m[k] - baza
        sigur = min(note[k]) > max_baza
        print(f"G({k}) = {G:.2f} puncte = {G/G5*100:.0f} % din G(5); trece 0,75: {G >= 0.75*G5}; cea mai slabă la {k} peste bază: {sigur}")
        if raspuns is None and G >= 0.75 * G5:
            raspuns = (k, sigur)
    else:
        print(f"k = {k}: nu e gata ({len(note.get(k, []))} semințe)")
if not valabil:
    print("VERDICT: NEDECIS (câștigul lui 5 față de bază nu e peste zgomot)")
elif raspuns:
    print(f"VERDICT: ajung {raspuns[0]} formulări ({'sigur' if raspuns[1] else 'probabil'})")
else:
    print("VERDICT: câștigul nu se strânge devreme: e nevoie de 5 (sau mai multe)")
