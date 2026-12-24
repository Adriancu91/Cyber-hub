# e25-sim-b, SIM-8 partea (4): de ce nu iese data nașterii. Diagnostic, fără reglaj și fără prag (SIMULARE pe procesor).
# Pentru întrebările de probă, la primul simbol al răspunsului (starea de la „Răspuns:”), se caută în memoria 1× (bio1) și în
# memoria o2 (aceleași șabloane, ordinea amestecată) unde stă cheia „bună”: cheia din biografia aceluiași om al cărei simbol
# următor e primul simbol al răspunsului (de ex. cheia de la „pe” → „ 17”). Se dă: rangul ei printre vecini, poziția ei în
# biografie (al câtelea simbol), distanța față de cel mai apropiat vecin și ce cheie a omului e cea mai apropiată.
#   python3 sim8_data.py --brat c --samanta 1 --model /home/claude/sim8-date/model-c1.pt
import argparse, json, os, sys, time
import torch

AICI = os.path.dirname(os.path.abspath(__file__))
p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["a", "c"])
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--model", required=True)
p.add_argument("--fire", type=int, default=1)
a = p.parse_args()
# refolosim funcțiile din sim8_mem.py fără să rulăm părțile lui (--parti gol)
sys.argv = [os.path.join(AICI, "sim8_mem.py"), "--brat", a.brat, "--samanta", str(a.samanta), "--model", a.model,
            "--parti", "nimic", "--fire", str(a.fire)]
import runpy  # noqa: E402
G = runpy.run_path(os.path.join(AICI, "sim8_mem.py"))
lume, s8, cod, NL, prb, QA1 = G["lume"], G["s8"], G["cod"], G["NL"], G["prb"], G["QA1"]
texte_1x, fa_memoria, vecini, stari = G["texte_1x"], G["fa_memoria"], G["vecini"], G["stari"]
T0 = time.time()
alt = set(lume["proba"]) | set(lume["reglaj"])
rez = {"brat": "b" if a.brat == "a" else "c", "samanta": a.samanta, "SIMULARE": "procesor, model 4 x 256"}
for nume_m, bio_de in (("bio1", None), ("o2", lambda i: s8["bio_ordine"][i] if i in alt else lume["bio1"][i])):
    tx = texte_1x(bio_de)
    M = fa_memoria(tx)
    # pozițiile: pentru fiecare cheie, al câtelea simbol e în textul ei
    poz = torch.cat([torch.arange(len(t) - 1) for t, _, _ in tx])
    for atr in ("data", "univ", "oras", "spec"):
        qs = [(i, q) for i in prb for q in QA1[i] if q["atr"] == atr]
        seqs = [cod.codeaza(q["q"]) for _, q in qs]
        K, _ = stari(seqs)
        Q = torch.stack([k[-1] for k in K]).float()
        d, v, om, fel = vecini(Q, M, 256)
        prim = torch.tensor([cod.codeaza(q["r"])[0] for _, q in qs])
        # cheia bună: aceeași persoană, biografie, valoarea = primul simbol al răspunsului; o căutăm direct în memorie
        n2q = (Q * Q).sum(1)
        ranguri, poz_buna, raport_d, poz_cel_mai_apropiat_acelasi = [], [], [], []
        for j, (i, q) in enumerate(qs):
            sel = ((M["om"] == i) & (M["fel"] == 0) & (M["val"] == prim[j])).nonzero().flatten()
            if len(sel) == 0:
                continue
            dk = (M["n2"][sel] - 2 * M["chei"][sel] @ Q[j] + n2q[j]).clamp_min(0)
            b = sel[dk.argmin()]
            db = float(dk.min())
            ranguri.append(int((d[j] < db).sum()))   # câte chei sunt mai aproape (256 = „cel puțin 256”)
            poz_buna.append(int(poz[b]))
            raport_d.append(db / max(float(d[j, 0]), 1e-9))
            acel = ((M["om"] == i) & (M["fel"] == 0)).nonzero().flatten()
            da = (M["n2"][acel] - 2 * M["chei"][acel] @ Q[j] + n2q[j])
            poz_cel_mai_apropiat_acelasi.append(int(poz[acel[da.argmin()]]))
        R = torch.tensor(ranguri)
        rez[f"{nume_m}/{atr}"] = {
            "n": len(ranguri), "cheia_buna_prima": round(float((R == 0).float().mean()), 4),
            "cheia_buna_in_primele_4": round(float((R < 4).float().mean()), 4),
            "cheia_buna_in_primele_64": round(float((R < 64).float().mean()), 4),
            "rang_median": float(R.float().median()),
            "pozitia_cheii_bune_mediana": float(torch.tensor(poz_buna).float().median()),
            "pozitia_cheii_bune_sub_8": round(sum(x < 8 for x in poz_buna) / len(poz_buna), 4),
            "distanta_cheii_bune_fata_de_vecinul_1_mediana": round(float(torch.tensor(raport_d).median()), 3),
            "pozitia_celei_mai_apropiate_chei_a_omului_mediana": float(torch.tensor(poz_cel_mai_apropiat_acelasi).float().median()),
            "cea_mai_apropiata_cheie_a_omului_sub_4": round(sum(x < 4 for x in poz_cel_mai_apropiat_acelasi) / len(ranguri), 4)}
        P = torch.tensor(poz_buna)
        for et, msk in (("poz_sub_8", P < 8), ("poz_8_si_peste", P >= 8)):   # aceeași întrebare, cheia bună devreme / mai târziu
            if msk.sum() > 0:
                rez[f"{nume_m}/{atr}"][f"cheia_buna_prima_{et}"] = round(float((R[msk] == 0).float().mean()), 4)
                rez[f"{nume_m}/{atr}"][f"cheia_buna_in_primele_4_{et}"] = round(float((R[msk] < 4).float().mean()), 4)
                rez[f"{nume_m}/{atr}"][f"n_{et}"] = int(msk.sum())
        print(nume_m, atr, json.dumps(rez[f"{nume_m}/{atr}"]), flush=True)
    del M
rez["sec"] = round(time.time() - T0, 1)
json.dump(rez, open(os.path.join(AICI, "..", "rezultate", "sim8", f"data-{rez['brat']}{a.samanta}.json"), "w"), indent=1)
