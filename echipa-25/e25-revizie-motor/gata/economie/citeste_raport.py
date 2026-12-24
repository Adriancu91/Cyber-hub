#!/usr/bin/env python3
"""citeste-raport (C-213, U6): scoate cifrele din rapoartele plăcii, fără să judece nimic.

Scris de e25-revizie-motor, 24 dec 2026. Doar biblioteca standard Python 3. Doar citește fișierele date
și tipărește o pagină Markdown; nu scrie nimic, nu pornește nimic.

Folosire:
  python3 citeste_raport.py RAPORT [RAPORT ...] [--lista RAPORT_LISTA ...] [--fara-schelet]
  python3 citeste_raport.py --zi rezultate/os-automat/2026-12-24 [--de-la 1801 --pana-la 1809]

RAPORT = `ciclu-auto-*.txt` (raportul unui rând test-placa) sau un raport de listă (`ciclu-*.txt`, `raport-*.txt`);
felul se recunoaște din primul rând, nu din nume. Fișierele `*-procesorul-513.txt`, `*-randuri-513*.txt` sunt sărite.
"""
import os
import re
import sys

PREFIX = re.compile(r"^kronos: lant: gpu\d+: kronos --gpu: ")
TAG513 = "antrenare #513 pe placa (arena in VRAM): "

R_STEP = re.compile(r"antrenare #513 [^:]*: pasul (\d+): pierderea ([0-9.eE+-]+|NaN|inf|-inf)(.*)$")
R_LUNG = re.compile(r"antrenare #513 [^:]*: pas-lung (\d+): pierderea ([0-9.eE+-]+|NaN|inf)")
R_NAN = re.compile(r"pasul (\d+): pierderea ([0-9.eE+-]+|NaN|inf|-inf) / norma gradientului (\S+) nu e un numar")
R_VITEZA = re.compile(r"timpul pe pas \(median, (\d+) pasi\): placa (\d+) us = (\d+) simboluri/s la antrenare.*?pasul intreg (\d+) us = (\d+) simboluri/s")
R_MEDIA = re.compile(r"pasul intreg pe pasii (\d+)\.\.(\d+): media (\d+) us, mediana (\d+) us")
R_PUNCT = re.compile(r"punct de control dupa pasul (\d+): .*?sha256 ([0-9a-f]+)")
R_SCRISE = re.compile(r"puncte de control scrise in aceasta rulare: (\d+)")
R_GATA = re.compile(r"^-- gata in (\d+) ms")
R_ORA = re.compile(r"^ora: (.+)$")
R_INLUCRU = re.compile(r"^in lucru(?: \(inceput\))?: (.+?) \(de la ([0-9: -]+)[;)]")
R_ROW = re.compile(r"^== \[(\d+)/(\d+)\] (.+) ==$")
R_P513 = re.compile(r"^antrenare punct-513: (\S+): pasul (\d+) din (\d+);.*?pierderea la pas ([0-9.]+); sha256 ([0-9a-f]{64})")
R_P513_NU = re.compile(r"^antrenare punct-513: (?!semnatura)(.*)$")


def scurt(line, n=400):
    s = PREFIX.sub("", line.rstrip("\n"))
    if s.startswith(TAG513):
        s = "#513: " + s[len(TAG513):]
    return s if len(s) <= n else s[: n - 5] + " [...]"


def minute(ms):
    s = int(ms) / 1000.0
    if s < 120:
        return "%.0f s" % s
    return "%.1f min (%d s)" % (s / 60.0, round(s))


def citeste_rand(lines):
    """Cifrele unui rând test-placa (dintr-un ciclu-auto sau din blocul unui rând din raportul listei)."""
    r = {"nu_a_rulat": [], "nu_a_terminat": [], "refuzat": [], "pasi": [], "lung": [], "nan": [],
         "viteza": None, "media": None, "marit": [], "reiau": [], "puncte": [], "scrise": None,
         "model_capat": [], "nefinit": [], "parcurs": [], "verdict513": None, "gata_ms": None,
         "ora": None, "cmd": None, "intrerupt": False}
    for ln in lines:
        t = ln.rstrip("\n")
        if t.startswith("("):  # rândurile de descriere ale opțiunilor: nu sunt rezultate
            continue
        m = R_ORA.match(t)
        if m and r["ora"] is None:
            r["ora"] = m.group(1)
        m = R_INLUCRU.match(t)
        if m and r["cmd"] is None:
            r["cmd"], r["ora"] = m.group(1), r["ora"] or m.group(2)
        m = R_GATA.match(t)
        if m:
            r["gata_ms"] = int(m.group(1))
        if t.startswith("== INTRERUPT"):
            r["intrerupt"] = True
        if t.startswith("pe parcurs "):
            r["parcurs"].append(t)
        if t.startswith("REFUZAT"):
            r["refuzat"].append(t)
        if t.startswith("REZULTAT TEST PLACA"):
            i = t.find("antrenare #513")
            if i >= 0:
                r["verdict513"] = t[i:].split("; antrenare ")[0]
            continue
        if "NU A RULAT" in t:
            r["nu_a_rulat"].append(scurt(t))
        if "NU A TERMINAT" in t:
            r["nu_a_terminat"].append(scurt(t))
        m = R_NAN.search(t)
        if m:
            r["nan"].append((int(m.group(1)), m.group(2), m.group(3), scurt(t)))
        m = R_STEP.search(t)
        if m:
            r["pasi"].append((int(m.group(1)), m.group(2)))
        m = R_LUNG.search(t)
        if m:
            r["lung"].append((int(m.group(1)), m.group(2)))
        if "antrenare #513" in t:  # nu `antrenare mini` (alt model, alt rând de viteză)
            m = R_VITEZA.search(t)
            if m:
                r["viteza"] = m.groups()
            m = R_MEDIA.search(t)
            if m:
                r["media"] = m.groups()
        if ": marit" in t and t.startswith("kronos:"):
            r["marit"].append(scurt(t))
        if "REIAU" in t and t.startswith("kronos:"):
            r["reiau"].append(scurt(t, 300))
        m = R_PUNCT.search(t)
        if m and t.startswith("kronos:"):
            r["puncte"].append((int(m.group(1)), m.group(2)))
        m = R_SCRISE.search(t)
        if m:
            r["scrise"] = int(m.group(1))
        if "modelul de la capatul rularii" in t and t.startswith("kronos:"):
            r["model_capat"].append(scurt(t, 300))
        if "unde e primul nefinit" in t or re.search(r": nefinit \(pasul \d+\)", t):
            r["nefinit"].append(scurt(t))
    return r


def e_rand_placa(r):
    return bool(r["cmd"] and r["cmd"].startswith("test-placa")) or bool(
        r["pasi"] or r["nu_a_rulat"] or r["verdict513"] or r["nan"])


def pagina_rand(nume, r, out):
    w = out.append
    stare = "a rulat"
    if r["nu_a_rulat"]:
        stare = "**NU A RULAT**"
    elif r["refuzat"]:
        stare = "**REFUZAT**"
    elif r["intrerupt"]:
        stare = "**ÎNTRERUPT** (fără `-- gata`)"
    elif r["nan"]:
        stare = "a rulat, **oprit la NaN**"
    elif r["nu_a_terminat"]:
        stare = "a rulat, **NU A TERMINAT**"
    w("### %s" % nume)
    if r["cmd"]:
        w("- rândul: `%s`" % r["cmd"])
    w("- pornit: %s · durata: %s · %s" % (r["ora"] or "?", minute(r["gata_ms"]) if r["gata_ms"] is not None else "lipsește `-- gata`", stare))
    for x in r["nu_a_rulat"]:
        w("- motivul, cuvânt cu cuvânt: `%s`" % x)
    for x in r["refuzat"]:
        w("- motivul, cuvânt cu cuvânt: `%s`" % x)
    w("- primul `pe parcurs`: %s" % (("`%s`" % r["parcurs"][0][:300]) if r["parcurs"] else "niciunul (în acest fișier)"))
    if r["pasi"]:
        a, b = r["pasi"][0], r["pasi"][-1]
        w("- pierderea (rândurile `pasul N`): primul pasul %d → %s; ultimul pasul %d → %s (%d rânduri)" % (a[0], a[1], b[0], b[1], len(r["pasi"])))
    if r["lung"]:
        a, b = r["lung"][0], r["lung"][-1]
        w("- pierderea (rândurile `pas-lung`): primul pasul %d → %s; ultimul pasul %d → %s (%d rânduri)" % (a[0], a[1], b[0], b[1], len(r["lung"])))
    if not r["pasi"] and not r["lung"]:
        w("- pierderea: niciun rând de pas #513")
    if r["viteza"]:
        n, pl, pls, pi, pis = r["viteza"]
        w("- viteza (median, %s pași): placa %s µs = %s simboluri/s; pasul întreg %s µs = %s simboluri/s" % (n, pl, pls, pi, pis))
    elif r["media"]:
        a, b, med, mdn = r["media"]
        w("- viteza: rândul de viteză lipsește; pasul întreg pe pașii %s..%s: media %s µs, mediana %s µs" % (a, b, med, mdn))
    else:
        w("- viteza: niciun rând")
    if r["nan"]:
        for st, loss, norm, _ in r["nan"]:
            w("- **NaN:** pasul %d, pierderea %s, norma `%s`" % (st, loss, norm))
    else:
        w("- NaN: niciun rând")
    for x in r["nefinit"]:
        w("- nefinit: `%s`" % x)
    for x in r["marit"]:
        w("- marit: `%s`" % x)
    for x in r["reiau"]:
        w("- REIAU: `%s`" % x)
    if r["puncte"]:
        w("- puncte de control scrise: %d (pașii %s; ultimul sha256 %s…)" % (
            len(r["puncte"]), ", ".join(str(p[0]) for p in r["puncte"]), r["puncte"][-1][1][:16]))
    else:
        w("- puncte de control scrise: niciun rând `punct de control dupa pasul`")
    if r["scrise"] is not None:
        w("- rândul `puncte de control scrise in aceasta rulare`: %d" % r["scrise"])
    for x in r["model_capat"]:
        w("- model la capăt: `%s`" % x)
    if r["verdict513"]:
        w("- verdictul #513 din `REZULTAT TEST PLACA`: `%s`" % r["verdict513"][:300])
    w("")


def imparte_lista(lines):
    """Raportul listei → antet, rânduri [(i, n, cmd, linii)], rândul REZULTAT."""
    head, rows, cur, rez = [], [], None, None
    for ln in lines:
        t = ln.rstrip("\n")
        m = R_ROW.match(t)
        if m:
            cur = (int(m.group(1)), int(m.group(2)), m.group(3), [])
            rows.append(cur)
            continue
        if t.startswith("== REZULTAT:"):
            rez = t
            cur = None
            continue
        if t.startswith("== INTRERUPT") and cur is not None:
            cur[3].append(t)
            continue
        (cur[3] if cur is not None else head).append(t)
    return head, rows, rez


def pagina_lista(nume, lines, out, punct):
    w = out.append
    head, rows, rez = imparte_lista(lines)
    w("## Lista: %s" % nume)
    for t in head:
        if t.startswith(("comanda:", "pornit:", "/usb/VERSIUNE", "CICLU ", "-- raportul listei")):
            w("- `%s`" % t[:300])
    w("- %s" % (("`%s`" % rez) if rez else "**fără rândul `== REZULTAT`** (listă tăiată?)"))
    w("")
    for i, n, cmd, blk in rows:
        if cmd.startswith("antrenare punct-513"):
            found = False
            for t in blk:
                m = R_P513.match(t)
                if m:
                    punct.append((nume, i, int(m.group(2)), m.group(4), m.group(5)))
                    found = True
            if not found:
                for t in blk:
                    m = R_P513_NU.match(t)
                    if m:
                        punct.append((nume, i, None, None, m.group(1)[:200]))
                        break
        r = citeste_rand(blk)
        r["cmd"] = r["cmd"] or cmd
        if e_rand_placa(r):
            pagina_rand("[%d/%d] din %s" % (i, n, nume), r, out)
        else:
            stare = "a rulat"
            if r["refuzat"]:
                stare = "**REFUZAT**: `%s`" % r["refuzat"][0][:300]
            elif r["intrerupt"]:
                stare = "**ÎNTRERUPT**"
            elif r["gata_ms"] is None:
                stare = "**fără `-- gata`**"
            w("- [%d/%d] `%s` · %s · %s" % (i, n, cmd[:200], minute(r["gata_ms"]) if r["gata_ms"] is not None else "?", stare))
            if r["parcurs"]:
                w("  - primul `pe parcurs`: `%s`" % r["parcurs"][0][:300])
    w("")


def felul(lines):
    first = lines[0] if lines else ""
    if first.startswith("== test pe placa din lista automata"):
        return "rand"
    if any(l.startswith("== bucla automata") for l in lines[:40]):
        return "lista"
    return "necunoscut"


def sari(nume):
    b = os.path.basename(nume)
    return "-procesorul-" in b or "-randuri-" in b or b.startswith(("gpu-jurnal", "agent-"))


def citeste_fisier(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read().splitlines()


def main(argv):
    rapoarte, liste, schelet, zi, de_la, pana_la = [], [], True, None, None, None
    it = iter(argv)
    for a in it:
        if a == "--lista":
            liste.append(next(it))
        elif a == "--fara-schelet":
            schelet = False
        elif a == "--zi":
            zi = next(it)
        elif a == "--de-la":
            de_la = next(it)
        elif a == "--pana-la":
            pana_la = next(it)
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            rapoarte.append(a)
    if zi:
        for b in sorted(os.listdir(zi)):
            mm = re.match(r"(ciclu-auto|ciclu|raport)-\d{8}-(\d{4})\.txt$", b)
            if not mm or (de_la and mm.group(2) < de_la) or (pana_la and mm.group(2) > pana_la):
                continue
            rapoarte.append(os.path.join(zi, b))
    if not rapoarte and not liste:
        print(__doc__)
        return 2
    out, punct, nume_rand = [], [], []
    out.append("# Citirea rapoartelor (citeste-raport, C-213 U6; doar cifre, fără judecăți)")
    out.append("")
    for p in liste + rapoarte:
        if sari(p):
            continue
        lines = citeste_fisier(p)
        k = felul(lines) if p not in liste else "lista"
        nume = os.path.basename(p)
        if k == "lista":
            pagina_lista(nume, lines, out, punct)
        elif k == "rand":
            r = citeste_rand(lines)
            nume_rand.append((nume, r))
            pagina_rand(nume, r, out)
        else:
            out.append("### %s\n- felul raportului necunoscut (primul rând: `%s`): sărit\n" % (nume, (lines[0] if lines else "")[:120]))
    out.append("## Punctul de control (`antrenare punct-513`)")
    ok = [x for x in punct if x[4] and len(x[4]) == 64]
    if not punct:
        out.append("- **nedovedit:** niciun rând `antrenare punct-513` în fișierele date (de obicei e în raportul listei: `--lista`).")
    else:
        for nm, i, st, loss, sha in punct:
            if st is None:
                out.append("- %s [%d]: `%s`" % (nm, i, sha))
            else:
                out.append("- %s [%d]: pasul %d, pierderea %s, sha256 `%s`" % (nm, i, st, loss, sha))
        if len(ok) >= 2:
            same = ok[0][4] == ok[-1][4] and ok[0][2] == ok[-1][2]
            out.append("- **început față de sfârșit: %s**" % ("la fel" if same else "DIFERIT"))
        else:
            out.append("- început față de sfârșit: un singur rând cu sha256, nu am ce compara")
    out.append("")
    if schelet:
        out.append("## Schelet pentru `REZULTAT.md` (de completat de om)")
        out.append("```")
        out.append("# <proba> pe placă — <zi>, <ora>: <A RULAT / NU A RULAT>")
        out.append("**Versiunea:** <cand-…> (`<commit>`). **Lista:** <rândurile>. **Rapoartele:** %s" % ", ".join(
            "`%s`" % os.path.basename(p) for p in liste + rapoarte if not sari(p)))
        out.append("## Ce a ieșit")
        for nm, r in nume_rand:
            if r["nu_a_rulat"]:
                out.append("- %s: NU A RULAT — %s" % (nm, r["nu_a_rulat"][0][:160]))
            elif r["nan"]:
                st, loss = r["nan"][0][0], r["nan"][0][1]
                out.append("- %s: NaN la pasul %d, pierderea %s" % (nm, st, loss))
            else:
                last = r["pasi"][-1] if r["pasi"] else None
                out.append("- %s: %s" % (nm, ("ultimul pas %d, pierderea %s" % last) if last else "<cifre>"))
        if len(ok) >= 2:
            out.append("- Punctul: pasul %d, sha256 `%s…` la început; %s la sfârșit" % (
                ok[0][2], ok[0][4][:16], "același" if ok[0][4] == ok[-1][4] else "ALTUL"))
        else:
            out.append("- Punctul: <nedovedit din fișierele date>")
        out.append("## De ce / Ce urmează")
        out.append("<de scris de om>")
        out.append("```")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
