#!/usr/bin/env python3
"""e25-noaptea-1: scrie listele primei nopti (16 x 768) si dovada lor.
Folosire: python3 fa-listele.py <calea depozitului OS, pus la commitul [candidat] dorit>
Randurile vin din docs/LISTA-NOPTII.md (depozitul OS); aici doar se combina. Nu porneste nimic."""
import hashlib, os, subprocess, sys

OS = sys.argv[1]
AICI = os.path.dirname(os.path.abspath(__file__))
INCEPUT = "test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet"
MEMORIE = "--zone-comune --greutati-o-data"
COADA = "--fara-zone-moarte --p-impaturit"
PAZA = "--garda-scara --garda-creste 250"

def rand(economii, mareste):
    p = [INCEPUT]
    if economii:
        p.append("--faza-bucati")
    p.append(MEMORIE)
    if mareste:
        p.append("--mareste-16")
    p.append(COADA)
    if economii:
        p.append(PAZA)
    return " ".join(p)

DISC = {
    "Z": [],                                                         # niciun acord in lista
    "A": ["antrenare punct-deoparte", "antrenare punct-nou 117064"],  # copia intreaga, apoi acordul
    "B": ["antrenare punct-nou 117064"],                              # doar acordul
}

def lista(disc, economii, mareste):
    r = rand(economii, mareste)
    randuri = [r, r] if economii else [r]   # cu faza pe bucati randul se scrie de doua ori (bucati, apoi simboluri)
    return ["ceas 30", "ore-max 10", "reia 2", "antrenare punct-513"] + DISC[disc] + randuri + ["antrenare punct-513", "antrenare model-pe-stick"]

commit = subprocess.run(["git", "-C", OS, "log", "-1", "--format=%h %s"], capture_output=True, text=True).stdout.strip()
dovada = ["DOVADA - listele din LISTE/ trecute prin tools/verifica-rand.py", "Depozitul OS la commitul: " + commit,
          "Cele trei randuri de la inceput (ceas / ore-max / reia) nu sunt randuri de comanda: le citeste lista automata",
          "(kernel/src/shell/auto.rs), nu unealta; de aceea nu apar mai jos. Tot restul listei e dat uneltei, rand cu rand.", ""]
for mareste in (False, True):
    for economii in (True, False):
        for disc in ("Z", "A", "B"):
            nume = "%s-%s%s.txt" % (disc, "economii" if economii else "fara-economii", "-mareste16" if mareste else "")
            linii = lista(disc, economii, mareste)
            text = "\n".join(linii) + "\n"
            with open(os.path.join(AICI, nume), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            b = text.encode("utf-8")
            r = subprocess.run([sys.executable, os.path.join(OS, "tools/verifica-rand.py")] + linii[3:], capture_output=True, text=True)
            dovada += ["== %s  (%d octeti, sha256 %s)" % (nume, len(b), hashlib.sha256(b).hexdigest()),
                       r.stdout.rstrip(), "cod de iesire al uneltei: %d%s" % (r.returncode, ("\n" + r.stderr.rstrip()) if r.stderr.strip() else ""), ""]
with open(os.path.join(AICI, "DOVADA.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(dovada))
