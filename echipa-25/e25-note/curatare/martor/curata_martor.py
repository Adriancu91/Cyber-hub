"""Martorul Python al crate-ului `curatare` (e25-note, R7 pas 1): diacritice și codări.

Scris separat de codul Rust, după regulile din `curatare/REGULI-CURATARE.md` §1. Nu e o unealtă a nimănui: e doar
oracolul cu care se fac vectorii. Rulează cu Python 3.12, fără biblioteci în afară de cele standard.
"""
import json

# ---- literele (definiția din REGULI-CURATARE.md §0) ----
def e_litera(c):
    o = ord(c)
    return (('A' <= c <= 'Z') or ('a' <= c <= 'z') or o in (0xAA, 0xB5, 0xBA)
            or 0xC0 <= o <= 0xD6 or 0xD8 <= o <= 0xF6 or 0xF8 <= o <= 0x24F
            or 0x300 <= o <= 0x36F or 0x370 <= o <= 0x3FF or 0x400 <= o <= 0x52F or 0x1E00 <= o <= 0x1EFF)

RO_DIA = set("ăâîșțşţĂÂÎȘȚŞŢ")
def e_romana(c):
    return ('A' <= c <= 'Z') or ('a' <= c <= 'z') or c in RO_DIA

SEMN_RO = set("ăĂțȚţŢșȘ")        # semnele numai românești (î, â sunt și în alte limbi)
SEMN_TR = set("ğĞıİ")            # semnele numai turcești (azere, tătare)
SEMN_IS = set("ðÐæÆ")            # islandeză / feroeză / engleza veche
SEMN_PT = set("õÕ")              # portugheză (sigur)
SEMN_PT_SLAB = set("çÇêÊôÔáÁóÓúÚíÍéÉàÀ")   # și în alte limbi
SEMN_RO2 = SEMN_RO | set("âîÂÎ")  # semnul că textul e românesc (â, î cu tot)
TARE_UTF8 = set("ăâîșțşţĂÂÎȘȚŞŢ„”“’‘–—…«»€")   # ce dă de obicei UTF-8 românesc citit greșit

def e_tare(sch, k):
    """Semn sigur de UTF-8 citit greșit: o literă românească, un semn tipografic, sau ceva ce e iar UTF-8 citit greșit
    (un semn C1 / cp1252 de la 0x80–0x9F; ori o literă latin1 care poate începe o secvență, lipită de o schimbare care dă
    un semn de continuare: stricare de două ori)."""
    poz, ln, s = sch[k]
    o = ord(s)
    if s in TARE_UTF8 or 0x80 <= o <= 0x9F or (octet(s) is not None and octet(s) < 0xA0):
        return True
    if 0xC2 <= o <= 0xF4 and k + 1 < len(sch) and sch[k + 1][0] == poz + ln:
        b = octet(sch[k + 1][2])
        return b is not None and 0x80 <= b <= 0xBF
    return False

# ---- octetul unui semn citit ca cp1252 / latin1 ----
def octet(c):
    o = ord(c)
    if 0x80 <= o <= 0xFF:
        return o
    for b in range(0x80, 0xA0):
        try:
            if bytes([b]).decode('cp1252') == c:
                return b
        except UnicodeDecodeError:
            pass
    return None

def lung_utf8(b):
    if 0xC2 <= b <= 0xDF: return 1
    if 0xE0 <= b <= 0xEF: return 2
    if 0xF0 <= b <= 0xF4: return 3
    return 0

class Pas:
    def __init__(self, nr, regula, text):
        self.nr, self.regula, self.text = nr, regula, text
        self.sch = []      # (poz, lung, nou)
        self.amb = []      # (poz, lung, motiv)
        self.reguli = None # regula fiecărei schimbări, când pasul are mai multe (forma.despartire*)

    def regula_sch(self, k):
        return self.reguli[k] if self.reguli is not None else self.regula

def rand_col(text, poz):
    r = text.count('\n', 0, poz) + 1
    k = text.rfind('\n', 0, poz)
    return r, poz - k   # k = -1 → col = poz + 1

def aplica(p):
    out, i = [], 0
    for poz, ln, nou in p.sch:
        out.append(p.text[i:poz]); out.append(nou); i = poz + ln
    out.append(p.text[i:])
    return ''.join(out)

def cuvinte(text):
    i, n = 0, len(text)
    while i < n:
        if e_litera(text[i]):
            j = i
            while j < n and e_litera(text[j]):
                j += 1
            yield i, j
            i = j
        else:
            i += 1

# ---- pașii ----
def pas_bom(t):
    p = Pas(1, "cod.bom", t)
    if t.startswith('\ufeff'):
        p.sch.append((0, 1, ''))
    return p

def semne_latin2(t):
    n = len(t)
    return sum(1 for k, c in enumerate(t) if c in 'ºªþÞ' and
               ((k > 0 and t[k - 1].isascii() and t[k - 1].isalpha()) or
                (k + 1 < n and t[k + 1].isascii() and t[k + 1].isalpha())))

def pas_utf8(t, nr):
    p = Pas(nr, "cod.utf8_citit_cp1252", t)
    i, n = 0, len(t)
    while i < n:
        b0 = octet(t[i])
        k = lung_utf8(b0) if b0 is not None else 0
        if k == 0:
            i += 1; continue
        bs = [b0]
        j = i + 1
        while j < n and len(bs) <= k:
            b = octet(t[j])
            if b is None or not (0x80 <= b <= 0xBF):
                break
            bs.append(b); j += 1
        if len(bs) == 1:
            i += 1; continue
        if len(bs) < k + 1:
            p.amb.append((i, j - i, "secvență UTF-8 ruptă"))
            i = j; continue
        try:
            s = bytes(bs).decode('utf-8')
        except UnicodeDecodeError:
            p.amb.append((i, j - i, "secvență UTF-8 nevalidă"))
            i = j; continue
        p.sch.append((i, j - i, s))
        i = j
    u = sum(1 for k in range(len(p.sch)) if e_tare(p.sch, k))
    motiv = None
    if u == 0:
        motiv = "fără semne sigure de UTF-8 citit greșit"
    elif semne_latin2(t) > u:
        motiv = "textul pare cp1250 / latin2 citit ca latin1"
    if motiv is not None and p.sch:
        p.amb = sorted(p.amb + [(poz, ln, motiv) for poz, ln, _s in p.sch])
        p.sch = []
    return p

def pas_c1(t):
    p = Pas(5, "cod.c1_citit_latin1", t)
    for i, c in enumerate(t):
        o = ord(c)
        if 0x80 <= o <= 0x9F:
            try:
                p.sch.append((i, 1, bytes([o]).decode('cp1252')))
            except UnicodeDecodeError:
                p.amb.append((i, 1, "semn de control C1 fără pereche în cp1252"))
    return p

L2 = {'º': 'ș', 'ª': 'Ș', 'þ': 'ț', 'Þ': 'Ț'}   # ã / Ã le lasă pasului tilda
L2_SEMNE = set('ºªþÞ')

def pas_latin2(t):
    p = Pas(6, "cod.latin2_citit_latin1", t)
    islandez = any(c in SEMN_IS for c in t)
    for a, b in cuvinte(t):
        w = t[a:b]
        if not any(c in L2_SEMNE for c in w):
            continue
        if islandez:
            motiv = "text cu litere islandeze"
        elif any(not (e_romana(c) or c in L2 or c in 'ãÃ') for c in w):
            motiv = "cuvânt cu litere străine"
        elif w in ('º', 'ª') or (len(w) == 2 and w[0] in 'nN' and w[1] in 'ºª'):
            motiv = "prescurtare posibilă (nº, 1º)"
        else:
            motiv = None
        for k in range(a, b):
            if t[k] in L2:
                if motiv is None:
                    p.sch.append((k, 1, L2[t[k]]))
                else:
                    p.amb.append((k, 1, motiv))
    return p

COMP = {('s', '\u0326'): 'ș', ('S', '\u0326'): 'Ș', ('t', '\u0326'): 'ț', ('T', '\u0326'): 'Ț',
        ('s', '\u0327'): 'ş', ('S', '\u0327'): 'Ş', ('t', '\u0327'): 'ţ', ('T', '\u0327'): 'Ţ',
        ('a', '\u0306'): 'ă', ('A', '\u0306'): 'Ă', ('a', '\u0302'): 'â', ('A', '\u0302'): 'Â',
        ('i', '\u0302'): 'î', ('I', '\u0302'): 'Î'}

def pas_compunere(t):
    p = Pas(7, "diacritice.compunere", t)
    i = 0
    while i + 1 < len(t):
        c = COMP.get((t[i], t[i + 1]))
        if c is not None:
            p.sch.append((i, 2, c)); i += 2
        else:
            i += 1
    return p

SED = {'ş': 'ș', 'Ş': 'Ș', 'ţ': 'ț', 'Ţ': 'Ț'}

def pas_sedila(t):
    p = Pas(9, "diacritice.sedila", t)
    R = sum(1 for c in t if c in SEMN_RO2)
    T = sum(1 for c in t if c in SEMN_TR)
    V = sum(1 for c in t if c in 'șȘ')
    for a, b in cuvinte(t):
        w = t[a:b]
        if not any(c in SED for c in w):
            continue
        strain = any(not e_romana(c) for c in w)
        for k in range(a, b):
            c = t[k]
            if c not in SED:
                continue
            if strain:
                p.amb.append((k, 1, "cuvânt cu litere străine"))
            elif c in 'ţŢ':
                p.sch.append((k, 1, SED[c]))
            elif T > 0:
                p.amb.append((k, 1, "text cu litere turcești"))
            elif V > 0:
                p.amb.append((k, 1, "textul are și ș cu virgulă: ş poate fi străin"))
            elif R == 0:
                p.amb.append((k, 1, "text fără semne românești"))
            else:
                p.sch.append((k, 1, SED[c]))
    return p

def pas_tilda(t):
    p = Pas(8, "diacritice.tilda", t)
    R = sum(1 for c in t if c in SEMN_RO2)
    P = sum(1 for c in t if c in SEMN_PT)
    P2 = sum(1 for c in t if c in SEMN_PT_SLAB)
    A = sum(1 for c in t if c in 'ăĂ')
    for a, b in cuvinte(t):
        w = t[a:b]
        if 'ã' not in w and 'Ã' not in w:
            continue
        strain = any(not (e_romana(c) or c in 'ãÃ') for c in w)
        for k in range(a, b):
            c = t[k]
            if c not in 'ãÃ':
                continue
            urm = t[k + 1] if k + 1 < len(t) else ''
            if strain:
                motiv = "cuvânt cu litere străine"
            elif P > 0 or P2 > R:
                motiv = "text cu litere portugheze"
            elif A > 0:
                motiv = "textul are și ă: ã poate fi străin"
            elif R == 0:
                motiv = "text fără semne românești"
            elif urm in ('o', 'O', 'e', 'E'):
                motiv = "ã urmat de o / e (portugheză?)"
            else:
                motiv = None
            if motiv is None:
                p.sch.append((k, 1, 'ă' if c == 'ã' else 'Ă'))
            else:
                p.amb.append((k, 1, motiv))
    return p

REGULI_DIA = ["cod.bom", "cod.utf8_citit_cp1252", "cod.c1_citit_latin1", "cod.latin2_citit_latin1",
              "diacritice.compunere", "diacritice.tilda", "diacritice.sedila"]

def curata(text, fara="", lipire=False):
    """fara = "" (totul), "forma" (doar §1) sau "diacritice" (doar §2); lipire = pasul 18 (§2b) la sfârșit."""
    import forma_martor
    pasi = []
    t = text
    def fa(p, cu_amb=True):
        nonlocal t
        if not cu_amb:
            p.amb = []
        pasi.append(p)
        t = aplica(p)
    if fara != "diacritice":
        fa(pas_bom(t))
        for it in range(3):
            p = pas_utf8(t, 2 + it)
            ultim = (not p.sch) or it == 2
            fa(p, cu_amb=ultim)
            if not p.sch:
                break
        fa(pas_c1(t))
        fa(pas_latin2(t))
        fa(pas_compunere(t))
        fa(pas_tilda(t))
        fa(pas_sedila(t))
    if fara != "forma":
        for f in forma_martor.PASI_FORMA:
            fa(f(t))
    if lipire:
        import lipire_martor
        fa(lipire_martor.pas_lipire(t))
    return t, pasi

def jd(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))

def jurnal(pasi):
    rs = []
    for p in pasi:
        for k, (poz, ln, nou) in enumerate(p.sch):
            r, c = rand_col(p.text, poz)
            rs.append(jd({"pas": p.nr, "regula": p.regula_sch(k), "poz": poz, "rand": r, "col": c,
                          "era": p.text[poz:poz + ln], "este": nou}) + "\n")
    return ''.join(rs)

def ambigue(pasi):
    rs = []
    for p in pasi:
        for poz, ln, motiv in p.amb:
            r, c = rand_col(p.text, poz)
            rs.append(jd({"pas": p.nr, "regula": p.regula, "poz": poz, "rand": r, "col": c,
                          "text": p.text[poz:poz + ln], "motiv": motiv}) + "\n")
    return ''.join(rs)

def rezumat(intrare, iesire, pasi):
    import forma_martor
    reg = {r: 0 for r in REGULI_DIA + forma_martor.REGULI_FORMA}
    if any(p.regula == "forma.lipire_rand" for p in pasi):
        reg["forma.lipire_rand"] = 0
    amb = {}
    for p in pasi:
        for k in range(len(p.sch)):
            reg[p.regula_sch(k)] += 1
        for _poz, _ln, m in p.amb:
            amb[m] = amb.get(m, 0) + 1
    o = {"format": "curatare-rezumat", "versiune": 1,
         "caractere_intrare": len(intrare), "caractere_iesire": len(iesire),
         "corecturi": sum(reg.values()), "reguli": reg,
         "ambigue": sum(amb.values()), "ambigue_pe_motiv": dict(sorted(amb.items())),
         "semne_pierdute_U+FFFD": iesire.count('\ufffd')}
    return json.dumps(o, ensure_ascii=False, indent=1) + "\n"

def intoarce(iesire, jurnal_text):
    """Întoarce corecturile din jurnal, de la ultima la prima (proba că jurnalul e complet)."""
    rs = [json.loads(l) for l in jurnal_text.split("\n") if l]
    pe_pas = {}
    for e in rs:
        pe_pas.setdefault(e["pas"], []).append(e)
    t = iesire
    for nr in sorted(pe_pas, reverse=True):
        es = pe_pas[nr]
        mut, loc = 0, []
        for e in es:              # poz e în textul de la intrarea pasului; în ieșire se mută cu ce au schimbat cele dinainte
            loc.append((e["poz"] + mut, e))
            mut += len(e["este"]) - len(e["era"])
        for q, e in reversed(loc):
            assert t[q:q + len(e["este"])] == e["este"]
            t = t[:q] + e["era"] + t[q + len(e["este"]):]
    return t

def decodeaza(date, cod):
    if cod == "utf8":
        return date.decode('utf-8')
    return date.decode({"cp1250": "cp1250", "latin2": "iso8859-2", "latin1": "latin-1"}[cod])
