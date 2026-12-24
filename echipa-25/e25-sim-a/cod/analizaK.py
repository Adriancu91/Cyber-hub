# e25-sim-a, SIM-K: raportul. Citește doar json-urile din rezultate/simK/ (nu cere date, nici modele).
#   python3 analizaK.py            (din cod/)
# Pragul centrului (nota 24 dec 21:26): trece dacă simbolurile sunt aceleași și (1) e de cel puțin 3 ori
# mai rapid la 200 de simboluri.
import glob, json, os

DIR = os.environ.get('SIMK_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rezultate', 'simK')
for f in sorted(glob.glob(os.path.join(DIR, "k*.json"))):
    r = json.load(open(f))
    m = r["model"]
    print(f"\n=== {os.path.basename(f)}: {m['straturi']} x {m['latime']}, context {m['ctx']}, "
          f"{m['parametri']:,} parametri, {r['fire']} fire de procesor (SIMULARE) ===")
    print("1) Aceleași simboluri (din 200) și cea mai mare abatere a logiturilor:")
    toate = True
    for k, v in r["aceleasi"].items():
        ab = v.get("abatere_max_logit_f32", v.get("abatere_max_logit_f64"))
        print(f"   {k:12s}  (0)=(1): {v['aceleasi_0_1']:3d}/200"
              + (f"   (0)=(1c): {v['aceleasi_0_1c']:3d}/200" if "aceleasi_0_1c" in v else "")
              + f"   abatere max {ab:.2e}")
        toate &= v["aceleasi_0_1"] == 200 and v.get("aceleasi_0_1c", 200) == 200
    print("2) Timpul pe simbol (ms, mediana) după câte simboluri sunt deja scrise:")
    print("   poziție    (0) refac   (1) țin   (1c) lipit   ori (1)   ori (1c)")
    for poz, v in r["la_pozitii"].items():
        print(f"   {poz:>7s}   {v['ms_0']:9.3f}   {v['ms_1']:7.3f}   {v['ms_1c']:10.3f}   {v['ori_1']:7.2f}   {v['ori_1c']:8.2f}")
    print("3) Un răspuns întreg de 200 de simboluri (secunde, cu trecerea începutului):")
    for inc, v in r["raspuns_200"].items():
        print(f"   început {inc:>3s}: (0) {v['s_0']:.3f}  (1) {v['s_1']:.3f}  (1c) {v['s_1c']:.3f}   ori (1) {v['ori_1']:.2f}  ori (1c) {v['ori_1c']:.2f}")
    mf = r["memorie_formula"]
    print(f"4) Memoria lui (1): măsurat {mf['masurat_1_MiB']:.2f} MiB (formula: {mf['acest_model_f32_MiB']:.2f}); "
          f"12x768 la 512: {mf['12x768_ctx512_f32_MiB']:.0f} MiB pe 32 biți, {mf['12x768_ctx512_f16_MiB']:.0f} pe 16 biți; "
          f"26x768: {mf['26x768_ctx512_f16_MiB']:.0f} pe 16 biți (pe un șir)")
    print("5) Peste context (început 256 + 600 simboluri; ms pe simbol după ce s-a umplut):")
    for k, v in r["peste_context"].items():
        print(f"   {k:8s} medie {v['ms_medie_dupa_plin']:7.3f}   cel mai lung pas {v['ms_max_dupa_plin']:8.3f}   total {v['s_total_600']:.2f} s")
    if "flux" in r:
        fl = r["flux"]; baza = fl["alunecare-exacta"]["biti_pe_octet"]
        print(f"6) Nota pe {fl['simboluri']} simboluri nevăzute citite în flux (biți/octet; față de alunecarea exactă):")
        for k in ("alunecare-exacta", "salt-384", "salt-256", "salt-128", "de-la-capat-0"):
            v = fl[k]
            print(f"   {k:17s} {v['biti_pe_octet']:.4f}  ({v['biti_pe_octet'] - baza:+.4f})"
                  + (f"  context mediu {v['context_mediu']:.0f}" if v["context_mediu"] else ""))
        print("   biți pe simbol după poziția în fereastră:",
              ", ".join(f"{k}+: {v:.3f}" for k, v in fl["biti_pe_simbol_dupa_pozitie"].items()))
    ori200 = r["la_pozitii"]["200"]["ori_1"]
    print(f"VERDICT (pragul centrului): simboluri aceleași = {'DA' if toate else 'NU'}; "
          f"(1) la 200 de simboluri = x{ori200:.2f} (prag x3) -> {'TRECE' if toate and ori200 >= 3 else 'NU TRECE'}")

f = os.path.join(DIR, "ceas.json")
if os.path.exists(f):
    print("\n=== Verificarea ceasului (ceasK.py): poziția 200, aceeași formă repetată de 15 ori, 3 runde alternate ===")
    for n, v in json.load(open(f)).items():
        print(f"   {n}: " + "; ".join(f"(0) {r['ms_0']:.2f} ms, (1) {r['ms_1']:.2f} ms, x{r['ms_0'] / r['ms_1']:.2f}" for r in v))
