# Model scris de noi (e25-revizie-os, trecerea 77): poarta listei automate din kernel/src/shell/auto.rs (7c210775),
# pe lista probei de 200 de pasi pe pachetul nou (LISTA-PROBA-200-PACHET-NOU.txt, 54262ede...).
# Nu e codul OS-ului: e logica lui, izolata, ca sa se vada ce randuri ruleaza dupa o copie esuata.
# Rulare: python3 t77.py

LISTA = [
    "antrenare copiaza-pachet linia_noua_16x768",
    "antrenare verifica-pachet linia_noua_16x768 --forma 16x768",
    "antrenare punct-513",
    "test-placa --baza ... --rata-kronos --start-pachet ...",
    "antrenare punct-513",
]
GOOD = ": BUN: pachetul se poate folosi pentru noapte"


def reads_package(cmd):
    w = cmd.split()
    return w[0].startswith("test-placa") and ("--start-pachet" in w or "--ferestre-pachet" in w)


def ruleaza(disc, stick_bun, copia, reparat):
    """disc: dict cu 'sums' (pachetul de pe disc are SHA256SUMS) si 'forma'.
    copia: 'gata' | 'refuz_fara_retire' (copia refuzata si SHA256SUMS vechi n-a putut fi scos)."""
    refused = False
    out = []
    for cmd in LISTA:
        if reads_package(cmd) and refused:
            out.append("NU A RULAT")
            continue
        if cmd.startswith("antrenare copiaza-pachet"):
            if copia == "gata":
                disc = {"sums": True, "forma": "16x768"}
                text = "antrenare copiaza-pachet: GATA: /disk/antrenare/pachet = PACHET BUN"
            else:
                text = "antrenare copiaza-pachet: REFUZAT: ...; ATENTIE: pachetul vechi a ramas pe disc"
            if reparat and not (": GATA: " in text or ": DEJA PE DISC: " in text):
                refused = True
            out.append("copia " + copia)
        elif cmd.startswith("antrenare verifica-pachet"):
            text = ("antrenare verifica-pachet: /usb/antrenare/pachete/linia_noua_16x768" + GOOD) if stick_bun else "REFUZAT"
            if GOOD not in text:
                refused = True
            out.append("verifica stick " + ("BUN" if stick_bun else "REFUZ"))
        elif reads_package(cmd):
            out.append("RULEAZA pe pachetul de pe disc, forma " + disc["forma"] if disc["sums"] else "REFUZAT: LIPSESTE PACHETUL")
        else:
            out.append(cmd)
    return out


def caz(nume, reparat, **k):
    r = ruleaza(**k, reparat=reparat)
    rand = r[3]
    return nume, reparat, rand


vechi = {"sums": True, "forma": "12x768"}  # pachetul S230 ramas pe disc cu SHA256SUMS
rez = []
rez.append(caz("copia gata", False, disc=dict(vechi), stick_bun=True, copia="gata"))
rez.append(caz("copia gata", True, disc=dict(vechi), stick_bun=True, copia="gata"))
rez.append(caz("copia refuzata, vechiul ramas", False, disc=dict(vechi), stick_bun=True, copia="refuz_fara_retire"))
rez.append(caz("copia refuzata, vechiul ramas", True, disc=dict(vechi), stick_bun=True, copia="refuz_fara_retire"))

ok = True
for nume, reparat, rand in rez:
    print(f"{'reparat' if reparat else 'azi    '} | {nume:32s} | randul de antrenare: {rand}")
asteptat = {
    ("copia gata", False): "RULEAZA pe pachetul de pe disc, forma 16x768",
    ("copia gata", True): "RULEAZA pe pachetul de pe disc, forma 16x768",
    ("copia refuzata, vechiul ramas", True): "NU A RULAT",
}
for (nume, reparat, rand) in rez:
    if (nume, reparat) in asteptat and asteptat[(nume, reparat)] != rand:
        ok = False
azi_gresit = rez[2][2].startswith("RULEAZA") and "12x768" in rez[2][2]
print("azi: randul ruleaza pe pachetul vechi de 12 straturi dupa o copie esuata:", "DA (greseala)" if azi_gresit else "nu")
print("cu reparatia: TOATE TREC" if ok else "cu reparatia: PICA")
