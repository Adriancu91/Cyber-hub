# e25-sim-b, SIM-7: tabelul și verdictul la prag, doar din rezultate/sim7/*.json (fără calcul nou, în afară de ghicitul orb).
#   python3 raport7.py   (din echipa-25/e25-sim-b/cod; ghicitul orb cere /home/claude/sim7-date/lume.json, dacă există)
import json, os
from collections import Counter

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "sim7")
ld = lambda n: json.load(open(os.path.join(R, n + ".json"))) if os.path.exists(os.path.join(R, n + ".json")) else None
pc = lambda x: f"{100 * x:.2f} %"

L = "/home/claude/sim7-date/lume.json"
if os.path.exists(L):
    lume = json.load(open(L))
    bune = tot = 0
    for t in ("data", "oras", "univ", "spec", "firma", "oras_f"):
        cel = Counter(lume["oameni"][i][t] for i in lume["invatare"]).most_common(1)[0][0]
        bune += sum(lume["oameni"][i][t] == cel for i in lume["proba"]); tot += len(lume["proba"])
    print(f"ghicitul orb (răspunsul cel mai des din jumătatea de învățare): {pc(bune / tot)}")


def paza_pierdere(ist):
    pre = [h["pierdere"] for h in ist if h["faza"] == "pre"]
    urcari = sum(1 for x, y in zip(pre, pre[1:]) if y > x * 1.05)
    return f"pierderea {pre[0]:.2f} → {pre[-1]:.3f}, urcări > 5 %: {urcari}"


A, B, C, CM = {}, {}, {}, {}
print("\n| sămânța | (a) nota | (b) nota | (b) k, τ, λ | (b) doar biografii | (c) fără memorie | (c) cu memorie | (c) k, τ, λ |")
print("|---|---|---|---|---|---|---|---|")
for s in (1, 2, 3, 4):
    a, b, c, cm = ld(f"a{s}"), ld(f"b{s}"), ld(f"c{s}"), ld(f"cm{s}")
    rand = [str(s)]
    rand.append(pc(a["nota_proba"]["exact"]) if a else "—")
    if b:
        m = b["memorie_tot_textul"]; mb = b["memorie_doar_biografii"]
        rand += [pc(m["proba_lacom_cu_memorie"]["exact"]), f"{m['ales']['k']}, {m['ales']['tau_rel']}×, {m['ales']['lambda']}",
                 pc(mb["proba_lacom_cu_memorie"]["exact"])]
    else:
        rand += ["—"] * 3
    rand.append(pc(c["nota_proba"]["exact"]) if c else "—")
    if cm:
        m = cm["memorie_tot_textul"]
        rand += [pc(m["proba_lacom_cu_memorie"]["exact"]), f"{m['ales']['k']}, {m['ales']['tau_rel']}×, {m['ales']['lambda']}"]
    else:
        rand += ["—"] * 2
    print("| " + " | ".join(rand) + " |")
    if a: A[s] = a["nota_proba"]["exact"]
    if b: B[s] = b["memorie_tot_textul"]["proba_lacom_cu_memorie"]["exact"]
    if c: C[s] = c["nota_proba"]["exact"]
    if cm: CM[s] = cm["memorie_tot_textul"]["proba_lacom_cu_memorie"]["exact"]

print("\n## Paza")
for s in (1, 2, 3, 4):
    for br in ("a", "c"):
        x = ld(f"{br}{s}")
        if not x:
            continue
        print(f"{br}{s}: memoria biografiilor după text {pc(x['memorie_dupa_pregatire']['exact'])}, la capăt "
              f"{pc(x['memorie_la_capat']['exact'])}; întrebările văzute {pc(x['nota_invatare']['exact'])}; "
              f"reglaj (fără memorie) {pc(x['nota_reglaj']['exact'])}; {paza_pierdere(x['istoric'])}")
    for nume, br in (("b", "a"), ("cm", "c")):
        x, y = ld(f"{nume}{s}"), ld(f"{br}{s}")
        if not x:
            continue
        for mem in ("memorie_tot_textul", "memorie_doar_biografii"):
            if mem not in x:
                continue
            m = x[mem]
            leg = (y and m["proba_lacom_fara_memorie"]["exact"] == y["nota_proba"]["exact"])
            print(f"{nume}{s} {mem}: λ = 0 identic întrebare cu întrebare: {m['paza_lambda0_identic']}; fără memorie = nota "
                  f"de la antrenare: {leg}; cu prefixul bun (verificare): λ0 {pc(m['proba_cu_prefix']['lambda0'])}, ales "
                  f"{pc(m['proba_cu_prefix']['ales'])}; reglaj ales {pc(m['reglaj_exact_ales'])} (λ0 {pc(m['reglaj_exact_lambda0'])}); "
                  f"lărgit: {m['largit']}; același om printre vecini (proba, primul simbol): {m['acelasi_om_printre_vecini_primul_simbol']['proba']}; "
                  f"{m['chei']} chei, {m['GB_chei_f32']} GB; {m['sec']:.0f} s")

print("\n## Pragul")
med = lambda d: sum(d.values()) / len(d)
if len(A) == 4 and len(B) == 4:
    c1, c2 = min(B.values()) > max(A.values()), med(B) >= 2 * med(A)
    print(f"(b): cea mai slabă (b) {pc(min(B.values()))} > cea mai bună (a) {pc(max(A.values()))}: {c1}; media (b) {pc(med(B))} "
          f"≥ 2 × media (a) {pc(med(A))} = {pc(2 * med(A))}: {c2} → {'REZERVA AJUTĂ LA FAPTE' if c1 and c2 else 'NU TRECE'}")
    print(f"zgomotul (a) (max − min): {100 * (max(A.values()) - min(A.values())):.2f} p.; (b): {100 * (max(B.values()) - min(B.values())):.2f} p.")
else:
    print(f"(b): incomplet ({len(A)} semințe (a), {len(B)} semințe (b))")
if len(CM) == 4:
    print(f"(c): media {pc(med(CM))} (semințele: {', '.join(pc(v) for v in CM.values())}) ≥ 30 %: {med(CM) >= 0.30} → "
          f"{'AFLĂ LUCRURI NOI DOAR DIN REZERVĂ' if med(CM) >= 0.30 else 'NU TRECE'}; fără memorie media "
          f"{pc(med(C)) if len(C) == 4 else '—'}")
else:
    print(f"(c): incomplet ({len(CM)} semințe)")
