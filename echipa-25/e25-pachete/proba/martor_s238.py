# Numărătorile T1–T7 din sarcina S238 a lui Kronos (tiparele lui, scrise literal), pe bucata învățată refăcută din copia publică.
import re, sys, json
T = {
 "T1": r"\S {2,}\S", "T2": r"\(\s*%\s*\)", "T3": r"\(\s*[,;]?\s*\)", "T4": r"suprafață de\s*[,.;)]",
 "T5": r"\b(?:de|cu|din|la|în|aproximativ|circa) [,.;:)]", "T6": r"\b(?:de|cu) (?:locuitori|km|km²|hectare|metri|%)\b",
 "T7": r",\s*,"}
R = {k: re.compile(v) for k, v in T.items()}
date = open(sys.argv[1], encoding="utf-8", newline="").read()
texte = [t for t in date.split("<|endoftext|>") if t.strip()]
pot = {k: 0 for k in T}; inx = {k: 0 for k in T}; oricare = 0; cuv = 0
for t in texte:
    cuv += len(t.split()); are = False
    for k, r in R.items():
        n = sum(len(r.findall(rd)) for rd in t.split("\n"))
        pot[k] += n
        if n: inx[k] += 1; are = True
    oricare += are
out = {"texte": len(texte), "cuvinte": cuv, "tipare": {k: {"potriviri": pot[k], "la_1000_cuvinte": round(pot[k]*1000/cuv, 4),
       "texte": inx[k], "procent_texte": round(100*inx[k]/len(texte), 2)} for k in T}, "texte_cu_oricare": oricare,
       "procent_texte_cu_oricare": round(100*oricare/len(texte), 2)}
print(json.dumps(out, ensure_ascii=False, indent=1))
