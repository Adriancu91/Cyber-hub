# e25-sim-b, SIM-8: tabelele și verdictele, doar din rezultate/sim8/*.json (pragurile din sim8/PREDICTIE.md, neschimbate).
#   python3 -I raport8.py   (din echipa-25/e25-sim-b/cod)
import json, os

AICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(AICI, "..", "rezultate", "sim8")
R7 = os.path.join(AICI, "..", "rezultate", "sim7")
S = [1, 2, 3, 4]


def ia(nume):
    c = os.path.join(R, nume + ".json")
    return json.load(open(c)) if os.path.exists(c) else None


def ex(d, cheie="proba_cu_memorie"):
    return None if d is None else d[cheie]["exact"] * 100


def rand(vals):
    v = [x for x in vals if x is not None]
    if not v:
        return "—", None, None, None
    m = sum(v) / len(v)
    return " / ".join(f"{x:.2f}" for x in v) + ("" if len(v) == 4 else f" (doar {len(v)})"), m, min(v), max(v)


def media(vals):
    v = [x for x in vals if x is not None]
    return sum(v) / len(v) if len(v) == 4 else None


print("## Refacerea modelelor (paza): nota fără memorie și memoria biografiilor, SIM-8 față de SIM-7")
for br in ("c", "a"):
    for s in S:
        n8, n7 = ia(f"{br}{s}"), json.load(open(os.path.join(R7, f"{br}{s}.json")))
        if n8:
            print(f"- {br}{s}: nota probă {n8['nota_proba']['exact']*100:.2f} % (SIM-7 {n7['nota_proba']['exact']*100:.2f} %), "
                  f"văzute {n8['nota_invatare']['exact']*100:.2f} % ({n7['nota_invatare']['exact']*100:.2f} %), memoria la capăt "
                  f"{n8['memorie_la_capat']['exact']*100:.2f} % ({n7['memorie_la_capat']['exact']*100:.2f} %)")

print("\n## (1) Mărimea rezervei, brațul (c) — răspunsuri exacte pe probă, %")
m1c = [ex(ia(f"m1-c{s}")) for s in S]
_, M1, _, _ = rand(m1c)
print("| memoria | oameni | chei | semințele 1–4 | media | max − min | față de 1× | verdict (prag: ≥ ½ × 1×) |")
print("|---|---|---|---|---|---|---|---|")
for p, et in (("m1", "1×"), ("v", "~2,9× (nume vechi)"), ("m4", "4×"), ("m16", "16×")):
    ds = [ia(f"{p}-c{s}") for s in S]
    txt, m, lo, hi = rand([ex(d) for d in ds])
    d0 = next((d for d in ds if d), None)
    full = media([ex(d) for d in ds])
    if m is None:
        print(f"| {et} | | | — | | | | |"); continue
    verdict = "—" if full is None or M1 is None else ("ține" if full >= 0.5 * M1 else "cade sub jumătate")
    print(f"| {et} | {d0['oameni_in_memorie']} | {d0['chei']:,} | {txt} | {m:.2f} | {hi-lo:.2f} | "
          f"{'' if M1 is None else f'{m / M1:.2f} ×'} | {verdict}{'' if full is not None else ' (incomplet)'} |")
_, _, lo1, hi1 = rand(m1c)
if M1 is not None:
    print(f"Întinderea la 1×: {hi1 - lo1:.2f} puncte (o scădere mai mică decât asta = „nedovedit”).")
print("fără memorie (c): " + rand([ex(ia(f"m1-c{s}"), "proba_fara_memorie") for s in S])[0])
for p in ("m1", "v", "m4", "m16"):
    al = [ia(f"{p}-c{s}") for s in S]
    print(f"  ales {p}: " + "; ".join(f"k {d['ales']['k']}, τ {d['ales']['tau_rel']}×, λ {d['ales']['lambda']}"
                                      + (" (lărgit)" if d['largit'] else "") for d in al if d))

print("\n## (2) Întrebări / fapte puse altfel — %")
print("| braț | forma | cu memoria (1–4) | media | fără memorie, media | prag 2 × fără | prag ½ × (1), 1× | verdict |")
print("|---|---|---|---|---|---|---|---|")
for br in ("b", "c"):
    ref = media([ex(ia(f"m1-{br}{s}")) for s in S])
    for p, et in (("m1", "veche (1×, referința)"), ("f2", "(2i) faptele în altă formulare"), ("q2", "(2ii) întrebări noi")):
        ds = [ia(f"{p}-{br}{s}") for s in S]
        txt, m, _, _ = rand([ex(d) for d in ds])
        f = media([ex(d, "proba_fara_memorie") for d in ds])
        full = media([ex(d) for d in ds])
        if p == "m1" or full is None or f is None or ref is None:
            v = "—"
        else:
            v = "ține" if (full >= 2 * f and full >= 0.5 * ref) else "nu ține"
        print(f"| ({br}) | {et} | {txt} | {'' if m is None else f'{m:.2f}'} | {'' if f is None else f'{f:.2f}'} | "
              f"{'' if f is None else ('da' if full is not None and full >= 2 * f else 'nu')} | "
              f"{'' if ref is None or full is None else ('da' if full >= 0.5 * ref else 'nu')} | {v} |")

print("\n## (3) Memoria de vecini față de memoria numărată (aceleași texte, 1×) — %")
print("| braț | memoria | semințele 1–4 | media | min | max | octeți pe fapt |")
print("|---|---|---|---|---|---|---|")
for br in ("b", "c"):
    vec = [ex(ia(f"m1-{br}{s}")) for s in S]
    tab = [ex(ia(f"tab-{br}{s}")) for s in S]
    t0 = next((ia(f"tab-{br}{s}") for s in S if ia(f"tab-{br}{s}")), None)
    for et, vals, oct_ in (("vecini", vec, None if t0 is None else f"{t0['octeti_vecini_f32_pe_fapt']:,.0f} (32 de biți; ~{t0['octeti_vecini_8biti_64_pe_fapt']:,.0f} la 64 × 8 biți)"),
                           ("numărată (MEMNUMv1)", tab, None if t0 is None else f"{t0['octeti_pe_fapt']:,.0f}")):
        txt, m, lo, hi = rand(vals)
        print(f"| ({br}) | {et} | {txt} | {'' if m is None else f'{m:.2f}'} | {'' if lo is None else f'{lo:.2f}'} | "
              f"{'' if hi is None else f'{hi:.2f}'} | {oct_ or ''} |")
    mv, mt = media(vec), media(tab)
    if mv is not None and mt is not None:
        vv, tt = [x for x in vec], [x for x in tab]
        if mv > mt and min(vv) > max(tt):
            ver = "vecinii regăsesc mai bine"
        elif mt > mv and min(tt) > max(vv):
            ver = "tabelul regăsește mai bine"
        else:
            ver = "nedovedit"
        print(f"  ({br}) verdict: {ver}; ales la tabel: " + "; ".join(
            f"α {ia(f'tab-{br}{s}')['ales']['alfa']}, λ {ia(f'tab-{br}{s}')['ales']['lambda']}" for s in S)
              + f"; diferența față de oracol: {max(ia(f'tab-{br}{s}')['dif_max_fata_de_oracol'] for s in S)}")

print("\n## (4) Data nașterii (1×, parametrii aleși pe reglaj) — medii pe semințe, %")
for br in ("b", "c"):
    ds = [ia(f"m1-{br}{s}") for s in S]
    ds = [d for d in ds if d]
    if not ds:
        continue
    n = len(ds)
    for et in ("cu_memorie", "fara_memorie"):
        bb = [sum(d[f"data_{et}"]["bucati_bune"][j] for d in ds) / n * 100 for j in range(3)]
        print(f"- ({br}) {et}: ziua {bb[0]:.1f}, luna {bb[1]:.1f}, anul {bb[2]:.1f} (bucata bună la alegerea lacomă)")
        pf = {f: (sum(d[f"data_{et}"]["pe_formulare"][str(f)]["exact"] for d in ds) / n * 100,
                  sum(d[f"data_{et}"]["pe_formulare"][str(f)]["ziua"] for d in ds) / n * 100,
                  sum(d[f"data_{et}"]["pe_formulare"][str(f)]["n"] for d in ds) / n) for f in range(5)}
        print("    pe formularea propoziției cu data (exact / ziua, n): " +
              "; ".join(f"{f}: {pf[f][0]:.1f} / {pf[f][1]:.1f} ({pf[f][2]:.0f})" for f in range(5)))
    print(f"  ({br}) cel mai apropiat vecin la fiecare bucată a răspunsului (cu prefixul bun), pe atribute:")
    print("  | atribut/poziție | vecin1 = biografia aceluiași om | biografia altcuiva | o întrebare învățată | omul bun în primii 8 | în 64 | bun: model / vecini / amestec |")
    print("  |---|---|---|---|---|---|---|")
    for key in ds[0]["diagnostic_proba"]:
        g = [d["diagnostic_proba"][key] for d in ds if key in d["diagnostic_proba"]]
        f = lambda c: sum(x[c] for x in g) / len(g) * 100
        print(f"  | {key} | {f('vecin1_bio_acelasi_om'):.1f} | {f('vecin1_bio_alt_om'):.1f} | {f('vecin1_intrebare'):.1f} | "
              f"{f('acelasi_om_in_8'):.1f} | {f('acelasi_om_in_64'):.1f} | {f('bun_model'):.1f} / {f('bun_vecini'):.1f} / {f('bun_amestec'):.1f} |")

print("\n## Paza la fiecare memorie cu paza: λ = 0 identic întrebare cu întrebare")
for br in ("b", "c"):
    for p in ("m1", "q2"):
        print(f"- {p}-{br}: " + ", ".join(str(ia(f'{p}-{br}{s}')['paza_lambda0_identic']) for s in S if ia(f"{p}-{br}{s}")))

print("\n## (4) Ce schimbă ordinea propozițiilor: nota pe atribute (media semințelor), memoria 1× cu biografiile de probă și reglaj")
print("| braț | memoria | toate | data | oraș naștere | universitate | specializare | firmă | oraș firmă |")
print("|---|---|---|---|---|---|---|---|---|")
for br in ("b", "c"):
    for p, et in (("m1", "bio1 (data mereu prima)"), ("o2", "aceleași șabloane, ordinea amestecată"),
                  ("s2", "alte șabloane, ordinea fixă"), ("f2", "alte șabloane + ordinea amestecată")):
        ds = [ia(f"{p}-{br}{s}") for s in S]
        ds = [d for d in ds if d]
        if not ds:
            continue
        f = lambda t: sum(d["proba_cu_memorie"]["pe_atribut"][t] for d in ds) / len(ds) * 100
        print(f"| ({br}) | {et}{'' if len(ds) == 4 else f' (doar {len(ds)})'} | "
              f"{sum(d['proba_cu_memorie']['exact'] for d in ds) / len(ds) * 100:.1f} | " +
              " | ".join(f"{f(t):.1f}" for t in ("data", "oras", "univ", "spec", "firma", "oras_f")) + " |")
print("\n## (4) Unde e cheia bună la primul simbol al răspunsului (sim8_data.py; media semințelor)")
print("| braț | memoria/atribut | cheia bună e vecinul 1 | în primii 4 | rangul median | poziția ei în text (mediana) | distanța ei / a vecinului 1 | vecinul 1 când e devreme (poz. < 8) / mai târziu |")
print("|---|---|---|---|---|---|---|---|")
for br in ("b", "c"):
    ds = [json.load(open(os.path.join(R, f"data-{br}{s}.json"))) for s in S if os.path.exists(os.path.join(R, f"data-{br}{s}.json"))]
    if not ds:
        continue
    for key in [k for k in ds[0] if "/" in k]:
        g = [d[key] for d in ds]
        m = lambda c: sum(x.get(c, 0) for x in g) / len(g)
        early = [x for x in g if "cheia_buna_prima_poz_sub_8" in x]
        late = [x for x in g if "cheia_buna_prima_poz_8_si_peste" in x]
        e_txt = f"{sum(x['cheia_buna_prima_poz_sub_8'] for x in early) / len(early) * 100:.1f}" if early else "—"
        l_txt = f"{sum(x['cheia_buna_prima_poz_8_si_peste'] for x in late) / len(late) * 100:.1f}" if late else "—"
        print(f"| ({br}){'' if len(ds) == 4 else f' doar {len(ds)}'} | {key} | {m('cheia_buna_prima') * 100:.1f} | "
              f"{m('cheia_buna_in_primele_4') * 100:.1f} | {m('rang_median'):.0f} | {m('pozitia_cheii_bune_mediana'):.0f} | "
              f"{m('distanta_cheii_bune_fata_de_vecinul_1_mediana'):.2f} | {e_txt} / {l_txt} |")
