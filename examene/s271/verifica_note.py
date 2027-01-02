#!/usr/bin/env python3
"""Verificarea aritmeticii notelor N1 / N2 (S271), după cele două pre-înregistrări ale lui Kronos.

Agentul `examene`, 2 ian 2027 (1.1: E90-1 orele ca timp cu fus, E90-2 clasa N2 pe r rotunjit / nerotunjit). Programul NU notează niciun model și NU scrie verdictul lui Kronos:
reface doar socotelile din cifrele raportului S271 (numere scrise de mână într-un JSON), ca să se vadă
dacă pragurile și verdictele socotite de supraveghetor ies la fel. Toate regulile sunt luate din:
  - `docs/preinregistrari/2026-12-31_linia_noua.md` §3.1, §3.4, §4, §12.1, §12.3, §16.1, §16.4 (N1 față de martor);
  - `docs/preinregistrari/2027-01-01_noaptea_2.md` §3.1–§3.4, §4 (N2 față de N1).
Niciun prag nou. Unde textul poate fi citit în două feluri, programul scrie ambele citiri și semnul „DE LĂMURIT”.

Folosire:  python3 verifica_note.py cifre.json   (cod 0 = socotit; cod 2 = intrarea greșită)
Forma intrării: vezi `CITESTE.md` și `exemplu_inventat.json` (cifre INVENTATE, doar pentru probă).
"""
import json
import sys
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP

# Cifrele scrise dinainte (nu se schimbă după note)
PAZA_ROMANA = Decimal("1.124434")          # S265, linia nouă §16.1 / noaptea 2 §3.2
OCTETI_WIKI = 103_501                      # romana_wikipedia_curat, bucata 21b6681e…
OCTETI_CARTI = 80_259                      # romana_carti_curat, bucata 9922ef8e…
F_CRESTE = Decimal("0.97")                 # linia nouă §3.1 (×0,97); noaptea 2 §3.1 (r ≤ 0,97)
F_NU = Decimal("1.00")                     # linia nouă §3.1 (×1,00); noaptea 2 §3.1 (r ≥ 1,00)
F_CMX = Decimal("1.13")                    # §12.1: paza CM-X lărgită, r ≤ 1,13
TOCESTE = Decimal("0.005")                 # noaptea 2 §3.3
PE_DE_ROST_RECITA = Decimal("0.10")        # linia nouă §3.4
PE_DE_ROST_DIF = Decimal("0.30")           # linia nouă §3.4
MIN_ITEMI = 150                            # linia nouă §3.1: ≥ 150 + 150
LIMITA = Decimal("0.000001")               # sub atât de prag = „la limită” (o zecimală a șasea)
ZEC6 = Decimal("0.000001")


class IntrareGresita(Exception):
    pass


def d(x):
    """Număr din JSON → Decimal exact cum e scris (fără plutire)."""
    if isinstance(x, bool) or not isinstance(x, (int, float, str)):
        raise IntrareGresita(f"nu e număr: {x!r}")
    try:
        return Decimal(str(x))
    except Exception:
        raise IntrareGresita(f"nu e număr: {x!r}")


def r6(x):
    """6 zecimale, rotunjire la jumătate în sus (S271 pasul 2)."""
    return x.quantize(ZEC6, rounding=ROUND_HALF_UP)


def clasa_cm(nota, p_creste, p_nu):
    if nota <= p_creste:
        return "crește"
    if nota >= p_nu:
        return "nu crește"
    return "parțial"


def verdict(clasa, paza_ro_tine, paza_cmx_tine):
    """§4, la fel în ambele pre-înregistrări."""
    picate = []
    if not paza_ro_tine:
        picate.append("paza română")
    if not paza_cmx_tine:
        picate.append("paza CM-X")
    if clasa == "nu crește" or picate:
        return "NU CREȘTE" + (f" (picat: {', '.join(picate)})" if picate else "")
    return "CREȘTE" if clasa == "crește" else "PARȚIAL"


def ora(x):
    """Ora ca timp cu fus (E90-1). Întoarce (datetime sau None, motiv). Fără fus → None: nu se judecă ordinea."""
    if not isinstance(x, str):
        return None, f"ora {x!r} nu e text"
    t = x.strip()
    if t.endswith(("Z", "z")):
        t = t[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(t)
    except ValueError:
        return None, f"ora {x!r} nu se citește (formă ISO 8601 așteptată)"
    if dt.tzinfo is None or dt.utcoffset() is None:
        return None, f"ora {x!r} nu are fus"
    return dt.astimezone(timezone.utc), None


def ordinea_pragurilor(ora_commit, ora_nota):
    """„Pragurile înaintea primei note”: comparate ca timp, în UTC (E90-1, nu ca text).
    Întoarce („în ordine” | „NU în ordine” | „de lămurit”, motiv)."""
    a, ma = ora(ora_commit)
    b, mb = ora(ora_nota)
    if a is None or b is None:
        return "de lămurit", "; ".join(m for m in (ma, mb) if m)
    if a < b:
        return "în ordine", f"{a.isoformat()} < {b.isoformat()} (UTC)"
    return "NU în ordine", f"{a.isoformat()} ≥ {b.isoformat()} (UTC)"


def aproape(a, b):
    return abs(a - b) <= LIMITA


def paza_model(m, nume, semne):
    """Media pe octeți Wikipedia + cărți. Din biți pe octet pe bucăți (dacă sunt), altfel media dată."""
    are_parti = "paza_bpb_wiki" in m and "paza_bpb_carti" in m
    if are_parti:
        w, c = d(m["paza_bpb_wiki"]), d(m["paza_bpb_carti"])
        media = (w * OCTETI_WIKI + c * OCTETI_CARTI) / (OCTETI_WIKI + OCTETI_CARTI)
        if "paza_media" in m:
            data = d(m["paza_media"])
            if abs(r6(media) - data) > ZEC6:
                semne.append(f"{nume}: media pazei din raport {data} ≠ refăcută {r6(media)} (pe octeți, {OCTETI_WIKI} + {OCTETI_CARTI})")
        return media
    if "paza_media" in m:
        return d(m["paza_media"])
    raise IntrareGresita(f"{nume}: lipsește paza română (paza_bpb_wiki + paza_bpb_carti sau paza_media)")


def pe_de_rost(m, nume, semne):
    dp = m.get("deoparte")
    if dp is None:
        return None
    vaz, dep = d(dp["bpc_vazut"]), d(dp["bpc_deoparte"])
    dif = d(dp["diferenta"]) if "diferenta" in dp else dep - vaz
    if abs(dif - (dep - vaz)) > ZEC6:
        semne.append(f"{nume}: `diferenta` {dif} ≠ bpc_deoparte − bpc_vazut = {dep - vaz}")
    rec = d(dp["recita_vazut"]) - d(dp["recita_deoparte"])
    return bool(rec > PE_DE_ROST_RECITA or dif > PE_DE_ROST_DIF)


def valabil(m, nume, semne):
    ok = True
    for parte in ("itemi_d", "itemi_x"):
        n = m.get(parte)
        if not isinstance(n, int) or isinstance(n, bool):
            raise IntrareGresita(f"{nume}: `{parte}` trebuie să fie număr întreg")
        if n < MIN_ITEMI:
            ok = False
            semne.append(f"{nume}: {parte} = {n} < {MIN_ITEMI} → CM-1 nevalid (§3.1)")
    return ok


def socoteste(c):
    semne = []          # nepotriviri cu raportul sau cu Kronos
    limite = []         # comparații la mai puțin de o zecimală a șasea de prag
    lamurit = []        # locuri unde textul se citește în două feluri
    out = {}

    for cheie in ("martor_reuniune", "N1", "N2"):
        if cheie not in c:
            raise IntrareGresita(f"lipsește `{cheie}`")
    M, N1, N2 = c["martor_reuniune"], c["N1"], c["N2"]

    # 1. Pragurile pe reuniune (linia nouă §3.1, §12.1, §16.4; S271 pasul 2)
    cmd_m, cmx_m = d(M["cm_d"]), d(M["cm_x"])
    valabil(M, "martorul pe reuniune", semne)
    p = {"creste": r6(cmd_m * F_CRESTE), "nu_creste": r6(cmd_m * F_NU), "paza_cmx": r6(cmx_m * F_CMX)}
    out["praguri_refacute"] = {k: str(v) for k, v in p.items()}
    pk = c.get("praguri_kronos")
    if pk is None:
        semne.append("lipsesc pragurile lui Kronos (`praguri.json`): nu se poate spune dacă au fost împinse înaintea notelor")
    else:
        for k, v in p.items():
            if k not in pk:
                semne.append(f"`praguri.json` nu are `{k}`")
            elif d(pk[k]) != v:
                semne.append(f"pragul `{k}`: Kronos {d(pk[k])} ≠ refăcut {v}")
        if "ora_commit" not in pk or "ora_prima_nota" not in pk:
            semne.append("lipsește ora commit-ului pragurilor sau ora primei note: ordinea „pragurile întâi” nu se poate verifica")
        else:
            ordine, motiv = ordinea_pragurilor(pk["ora_commit"], pk["ora_prima_nota"])
            out["ordinea_pragurilor"] = {"rezultat": ordine, "motiv": motiv}
            if ordine == "NU în ordine":
                semne.append(f"pragurile ({pk['ora_commit']}) NU sunt înaintea primei note ({pk['ora_prima_nota']}): {motiv}")
            elif ordine == "de lămurit":
                lamurit.append(f"ordinea „pragurile înaintea primei note” nu se judecă: {motiv} — scrieți orele cu fus (de ex. +02:00 sau Z)")

    # 2. N1 față de martor (linia nouă §4)
    v1 = valabil(N1, "N1", semne)
    cmd1, cmx1 = d(N1["cm_d"]), d(N1["cm_x"])
    paza1 = paza_model(N1, "N1", semne)
    cl1 = clasa_cm(cmd1, p["creste"], p["nu_creste"])
    ro1 = r6(paza1) <= PAZA_ROMANA
    x1 = cmx1 <= p["paza_cmx"]
    for nume, a, b in (("N1 CM-D / „crește”", cmd1, p["creste"]), ("N1 CM-D / „nu crește”", cmd1, p["nu_creste"]),
                       ("N1 paza română", r6(paza1), PAZA_ROMANA), ("N1 CM-X", cmx1, p["paza_cmx"])):
        if aproape(a, b):
            limite.append(f"{nume}: {a} față de {b}")
    out["N1"] = {
        "cm1": cl1, "paza_romana": str(r6(paza1)), "paza_romana_tine": ro1, "paza_cmx_tine": x1,
        "verdict": verdict(cl1, ro1, x1) if v1 else "NEVALID (itemi < 150)",
        "pe_de_rost": pe_de_rost(N1, "N1", semne),
    }

    # 3. N2 față de N1 (noaptea 2 §3, §4)
    v2 = valabil(N2, "N2", semne)
    cmd2, cmx2 = d(N2["cm_d"]), d(N2["cm_x"])
    paza2 = paza_model(N2, "N2", semne)
    r = cmd2 / cmd1
    cl2 = clasa_cm(r, F_CRESTE, F_NU)
    cl2_rot = clasa_cm(r6(r), F_CRESTE, F_NU)
    if cl2 != cl2_rot:   # E90-2: r se afișează rotunjit, clasa se face pe r nerotunjit
        lamurit.append(f"clasa N2: pe r nerotunjit {r} iese „{cl2}”, pe r afișat {r6(r)} iese „{cl2_rot}” (programul dă clasa pe r nerotunjit; care se aplică o spune Kronos)")
    ro2 = r6(paza2) <= PAZA_ROMANA
    prag_x2 = cmx1 * F_CMX
    x2 = cmx2 <= prag_x2
    if x2 != (cmx2 <= r6(prag_x2)):
        lamurit.append(f"paza CM-X a lui N2: cu pragul nerotunjit {prag_x2} iese {x2}, cu cel rotunjit {r6(prag_x2)} iese invers")
    for nume, a, b in (("N2 r / 0,97", r, F_CRESTE), ("N2 r / 1,00", r, F_NU),
                       ("N2 paza română", r6(paza2), PAZA_ROMANA), ("N2 CM-X", cmx2, prag_x2)):
        if aproape(a, b):
            limite.append(f"{nume}: {a} față de {b}")
    dif_paza = paza2 - paza1
    toc_nerot = dif_paza > TOCESTE
    toc_rot = (r6(paza2) - r6(paza1)) > TOCESTE
    if toc_nerot != toc_rot:
        lamurit.append(f"„tocește”: pe cifre nerotunjite {toc_nerot}, pe rotunjite {toc_rot} (întrebarea 3 din VERIFICARE-NOAPTEA-2)")
    rost1, rost2 = out["N1"]["pe_de_rost"], pe_de_rost(N2, "N2", semne)
    rost_nou = None if (rost1 is None or rost2 is None) else bool(rost2 and not rost1)
    out["N2"] = {
        "r": str(r6(r)), "r_nerotunjit": str(r), "cm1": cl2, "paza_romana": str(r6(paza2)), "paza_romana_tine": ro2,
        "paza_cmx_prag": str(r6(prag_x2)), "paza_cmx_tine": x2,
        "verdict": verdict(cl2, ro2, x2) if (v1 and v2) else "NEVALID (itemi < 150)",
        "toceste": bool(toc_nerot or rost_nou), "toceste_paza": toc_nerot, "toceste_pe_de_rost": rost_nou,
        "diferenta_paza_N2_minus_N1": str(r6(dif_paza)),
        # informativ (întrebarea 2): N2 față de pragul absolut al liniei noi, pe reuniune
        "informativ_cmx_fata_de_prag_absolut": {"prag": str(p["paza_cmx"]), "tine": cmx2 <= p["paza_cmx"]},
    }

    # 4. Alegerea modelului pentru chat (noaptea 2 §4, ultimul rând) — două citiri
    rang = {"CREȘTE": 2, "PARȚIAL": 1}
    def rg(v):
        return rang.get(v.split(" (")[0], 0)
    vd1, vd2 = out["N1"]["verdict"], out["N2"]["verdict"]
    if rg(vd2) > rg(vd1):
        literal = "N2"
    elif rg(vd1) > rg(vd2):
        literal = "N1"
    else:
        literal = "N2" if paza2 < paza1 else "N1"
    propusa = "N2" if rg(vd2) >= 1 else "N1"
    out["alegerea_chat"] = {"citirea_la_litera": literal, "citirea_propusa_examene": propusa}
    if literal != propusa:
        lamurit.append(f"alegerea modelului pentru chat: la literă {literal}, citirea propusă {propusa} (întrebarea 1)")

    out["nepotriviri"] = semne
    out["la_limita"] = limite
    out["de_lamurit"] = lamurit
    return out


def main(argv):
    if len(argv) != 2:
        print("folosire: python3 verifica_note.py cifre.json", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            c = json.load(f)
        rez = socoteste(c)
    except (OSError, ValueError, KeyError, IntrareGresita) as e:
        print(f"intrarea greșită: {e}", file=sys.stderr)
        return 2
    sys.stdout.buffer.write((json.dumps(rez, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
