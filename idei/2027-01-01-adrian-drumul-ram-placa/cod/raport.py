# Raportul probei mici: citeste rez/*.json (nu antreneaza nimic) si scrie tabelul.
# Nota = pierderea pe textul tinut deoparte, in nati pe octet (mai mic = mai bine), dupa 2.000 de pasi.
import sys, os, json, glob

d = sys.argv[1]
r = {}
for f in sorted(glob.glob(os.path.join(d, '*.json'))):
    if os.path.getsize(f) == 0: continue
    j = json.load(open(f)); r[(j['fel'], j['samanta'])] = j
ref = {s: r[('adamw', s)]['val_final'] for (f, s) in r if f == 'adamw'}
zg = max(ref.values()) - min(ref.values())
print(f"referinta AdamW (m, v pe 32 de biti): " + '; '.join(f"s{s} {v:.4f}" for s, v in sorted(ref.items())) +
      f"   -> zgomotul dintre seminte (max - min) = {zg:.4f}")
nume = {'mini': 'v pe bloc (Adam-mini)', 'v16': 'v pe 16 biti, cod logaritmic pe bloc, cu zar', 'v8': 'v pe 8 biti, cod logaritmic pe bloc, cu zar',
        'mv8': 'm si v pe 8 biti, cu zar', 'v8n': 'v pe 8 biti, fara zar (cea mai apropiata treapta)',
        'u16': 'v pe u8.8, cu zar', 'u16n': 'v pe u8.8, FARA zar (cea mai apropiata treapta)', 'mu16': 'm pe f16 + v pe u8.8 cu zar'}
print(f"{'fel':50s} {'stare o./greut.':>15s}  {'diferenta fata de AdamW pe aceeasi samanta':44s} {'media':>8s}")
for fel in ('u16', 'mu16', 'u16n', 'v16', 'v8', 'mv8', 'v8n', 'mini'):
    dif = {s: r[(fel, s)]['val_final'] - ref[s] for (f, s) in r if f == fel and s in ref}
    if not dif: continue
    o = r[(fel, min(dif))]['octeti_stare_pe_greutate']
    print(f"{nume[fel]:50s} {o:15.2f}  {'; '.join(f's{s} {v:+.4f}' for s, v in sorted(dif.items())):44s} {sum(dif.values()) / len(dif):+8.4f}")
