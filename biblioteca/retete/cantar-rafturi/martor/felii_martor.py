# Martorul lui `felii_cantar` 0.1.0 (regulile FC1–FC4 din unelte/felii_cantar/src/lib.rs), scris separat, doar Python standard.
# Sesiunea biblioteca, 29 dec 2026. Folosire (aceleași argumente ca unealta):
#   python3 -I felii_martor.py --intrare F --raft NUME --octeti N [--parti P] [--camp text] [--busola] --iesire DOSAR
import json, os, sys

SARE = b"cantar-1\0"
DIACR = set("ăâîșțşţĂÂÎȘȚŞŢ")
# spațiile = proprietatea Unicode White_Space (= char::is_whitespace din Rust; str.isspace mai are U+001C–U+001F)
WS = set("\t\n\x0b\x0c\r \x85\xa0\u1680\u2028\u2029\u202f\u205f\u3000") | {chr(c) for c in range(0x2000, 0x200B)}


def litera(c):
    v = ord(c)
    return ("A" <= c <= "Z") or ("a" <= c <= "z") or (0xC0 <= v <= 0x24F and v not in (0xD7, 0xF7)) or 0x370 <= v <= 0x4FF


def cuv(t):
    n, in_c = 0, False
    for c in t:
        if c in WS: in_c = False
        elif not in_c: n += 1; in_c = True
    return n


def rstrip(t):
    while t and t[-1] in WS: t = t[:-1]
    return t


def strip(t):
    return rstrip(t).lstrip("".join(WS))


def fnv(b):
    h = 0xcbf29ce484222325
    for x in SARE + b:
        h = ((h ^ x) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h


def sir(t):  # aceeași scriere JSON ca `scrie_sir`
    o = ['"']
    for c in t:
        if c == '"': o.append('\\"')
        elif c == '\\': o.append('\\\\')
        elif c == '\n': o.append('\\n')
        elif c == '\r': o.append('\\r')
        elif c == '\t': o.append('\\t')
        elif ord(c) < 0x20: o.append('\\u00%02x' % ord(c))
        else: o.append(c)
    o.append('"')
    return "".join(o)


def motiv(t):
    n = len(t)
    cifre = sum(1 for c in t if c in "0123456789")
    nesp = [c for c in t if c not in WS]
    lit = sum(1 for c in nesp if litera(c))
    d = sum(1 for c in t if c in DIACR)
    if n < 1500 or n > 30000: return "LUNGIME"
    if cifre * 100 > n * 5: return "CIFRE"
    if lit * 100 < len(nesp) * 75: return "LITERE"
    if d * 200 < n: return "FARA_DIACRITICE"
    r = [strip(l) for l in t.split("\n")]
    r = [l for l in r if l]
    if sum(1 for l in r if len(l) < 30) * 100 > len(r) * 30: return "RANDURI_SCURTE"
    return None


def taie(t, mx):
    b = t.encode()
    if len(b) <= mx: return t
    cap, i = 0, 0
    for c in t:
        if i > mx: break
        if c in WS: cap = i
        i += len(c.encode())
    return rstrip(b[:cap].decode())


def main(a):
    g = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    intrare, raft, octeti, ies = g("--intrare"), g("--raft"), int(g("--octeti").replace(".", "")), g("--iesire")
    parti, camp, busola = int(g("--parti", "1")), g("--camp", "text"), "--busola" in a
    date = open(intrare, encoding="utf-8", newline="").read()
    fara = 0
    if intrare.endswith(".txt"):
        texte = date.split("\n<|endoftext|>\n")
    else:
        texte = []
        for r in date.split("\n"):
            if not strip(r): continue
            v = json.loads(r)
            if isinstance(v, dict) and isinstance(v.get(camp), str): texte.append(v[camp])
            else: fara += 1
    MOT = ["LUNGIME", "CIFRE", "LITERE", "FARA_DIACRITICE", "RANDURI_SCURTE"]
    afara, gol, trec, ordn = {m: 0 for m in MOT}, 0, 0, []
    for i, t in enumerate(texte):
        if not strip(t): gol += 1; continue
        if busola:
            m = motiv(t)
            if m: afara[m] += 1; continue
            trec += 1
        ordn.append((fnv(t.encode()), i))
    ordn.sort()
    out, felii, p, loc = [], [[0, 0, 0, 0]], 0, octeti
    for _, i in ordn:
        if p >= parti: break
        t = texte[i]; L = len(t.encode())
        if L <= loc:
            loc -= L; out.append((p, i, False, t)); f = felii[p]; f[0] += 1; f[2] += L; f[3] += cuv(t); continue
        b = taie(t, loc)
        if b:
            out.append((p, i, True, b)); f = felii[p]; f[0] += 1; f[1] += 1; f[2] += len(b.encode()); f[3] += cuv(b)
        p += 1; loc = octeti
        if p < parti: felii.append([0, 0, 0, 0])
    os.makedirs(ies, exist_ok=True)
    with open(os.path.join(ies, raft + ".jsonl"), "w", encoding="utf-8", newline="\n") as o:
        for p_, i, tt, t in out:
            o.write('{"raft": %s, "parte": %d, "nr": %d, "taiat": %s, "text": %s}\n' % (sir(raft), p_, i, "true" if tt else "false", sir(t)))
    j = '{"program": "felii_cantar 0.1.0", "raft": %s, "octeti_pe_felie": %d, "busola": %s, "texte_intrare": %d, "gol": %d' % (
        sir(raft), octeti, "true" if busola else "false", len(texte), gol)
    if busola:
        j += ', "busola_trec": %d, "busola_afara": {%s}' % (trec, ", ".join('"%s": %d' % (m, afara[m]) for m in MOT))
    j += ', "felii": [%s]' % ", ".join('{"parte": %d, "texte": %d, "taiate": %d, "octeti": %d, "cuvinte": %d}' % (k, *f) for k, f in enumerate(felii))
    j += ', "fara_camp": %d}\n' % fara
    open(os.path.join(ies, raft + ".numaratori.json"), "w", encoding="utf-8", newline="\n").write(j)


main(sys.argv[1:])
