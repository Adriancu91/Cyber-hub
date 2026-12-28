# Martorul alegerii `curia-ro` v1 (regulile CU0–CU3 din ../RETETA.md). Sesiunea biblioteca, 28 dec 2026. Python standard.
# Folosire: python3 -I alege_curia.py <lista.csv> <alese.tsv>   (lista.csv = ieșirea interogării ../lista.rq)
import csv, re, sys, collections, hashlib

INST = """comisi, consiliul, parlamentul, republic, regat, statul, stat , ducat, irland, minister, guvern, bundesrepublik,
land , stadt, gemeente, comune, comunidad, finanzamt, zollamt, agenzia, agencia, agence, agenția, administración,
administration, administrația, oficiul, autoritat, autorité, autorità, commissioners, staatssecretaris, état, staat, valsts,
úřad, urząd, inspector, ombudsman, banca centrală, curtea de conturi, comitetul, institutul, bundesamt, bundesanstalt,
landkreis, provincia, region, kommune, kunta, municipiul, prefect, procuror, ufficio, tesoro, hacienda, belastingdienst,
skatteverket, revenue, customs, council, authority, national, consejo, consiglio, conseil, kamer, kammer"""
# v1: bucățile se despart la virgulă (în v0 se tăiau la spații, iar „curtea de conturi” dădea „de” singur — greșeala probei)
INST = [" ".join(w.split()) for w in INST.split(",")]
INST = [(" " + w + " " if w in ("stat", "land") else w) for w in INST]
FORME = set("""ltd limited plc gmbh ag kg kgaa sa s.a. spa s.p.a. srl s.r.l. sarl s.à r.l. sàrl sas sca scrl nv bv cv vof oy
oyj ab as a/s aps asa kft zrt nyrt rt sp. s.r.o. a.s. spol. d.o.o. d.d. ood eood ad ead ehf inc llc corp corporation company
co sl s.l. sal coop cooperativa coöperatie eg ev e.v. asbl vzw vereniging stichting verband verein association asociația
federația federation union uniunea fondazione fundația foundation consorzio bank banca banque holding group sc s.c. se""".split())


def parti(titlu):
    b = titlu.split("#")
    p = b[1] if len(b) > 1 else ""
    p = re.sub(r"\([^)]*\)", " ", p).replace("ș.a.", " ").replace("ş.a.", " ").rstrip(". ")
    bucati = re.split(r" împotriva | și |, |; ", p)
    return p, [x.strip() for x in bucati if x.strip()]


def nu_persoana(x):
    j = " " + x.lower() + " "
    if any(w in j for w in INST):
        return True
    cuv = [c.strip(".,;:()[]«»„”\"'") for c in x.lower().replace("\u2019", "'").split()]
    cuv += [c + "." for c in cuv]
    toate = set(cuv) | set(x.lower().split())
    return any(c in FORME for c in toate) or "s.à r.l." in j


def main():
    rand = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    vazut, n, alese = set(), collections.Counter(), []
    for r in sorted(rand, key=lambda r: r["celex"]):
        if r["celex"] in vazut:
            continue
        vazut.add(r["celex"])
        fel = "hotarare" if r["tip"].endswith("judgement") else "concluzii"
        n["total_" + fel] += 1
        if "FJ" in r["celex"]:
            n["afara_FJ"] += 1; continue
        p, ps = parti(r["title"])
        if not ps:
            n["afara_fara_parti"] += 1; continue
        # CU1b (v1): bucata a doua e „părțile” doar cu „ împotriva ”, sau o singură parte fără semnul rezumatelor
        if " împotriva " not in p and (len(ps) > 1 or " - " in p or " – " in p):
            n["afara_titlu"] += 1; continue
        if all(nu_persoana(x) for x in ps):
            n["intra_" + fel] += 1
            alese.append((r["celex"], fel, r["date"][:4], p))
        else:
            n["afara_persoana"] += 1
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as o:
        for a in alese:
            o.write("\t".join(a) + "\n")
    print(dict(sorted(n.items())))
    print("alese.tsv", hashlib.sha256(open(sys.argv[2], "rb").read()).hexdigest())
    print("doar CELEX:", hashlib.sha256("".join(a[0] + "\n" for a in alese).encode()).hexdigest())


main()
