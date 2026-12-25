"""Martorul regulilor M1-M10 pentru Taskmaster-3 (TicketTalk, `TM-3-2020/data/data_*.json`), rețeta `dialog-en` W3.
Scris de sesiunea `biblioteca`, 26 dec 2026 (Î41, varianta (1), mers pe recomandare; regulile de date despre oameni
ca la Taskmaster-1, Î40 strict). Doar Python standard. Folosire:
  python3 -I tm3_martor.py iesire.jsonl data_00.json data_01.json ...   -> tipărește numărătorile (JSON pe un rând)
Programul Rust `unelte/dialog_tm1` (binarul `dialog_tm3`) trebuie să scrie același `iesire.jsonl`, la octet, și
aceleași numere."""
import json, re, sys

SUFIX = {"street", "st", "avenue", "ave", "road", "rd", "boulevard", "blvd", "drive", "dr", "lane", "ln", "way",
         "court", "ct", "place", "pl", "parkway", "pkwy", "highway", "hwy", "circle", "cir", "terrace", "trail",
         "square", "sq"}
FRAZE_NUME = ["my name", "name is", "name's", "under the name", "last name", "first name", "full name", "name for",
              "name on"]
FRAZE_ADRESA = ["lives at", "live at", "my address", "home address"]
# M5b: vârsta unui om spusă în ani („10 years old”, „a 5-year-old”)
VARSTA = re.compile(r"\b(years?|yrs?)[ -]old\b|\b[0-9]{1,2}[ -]year[ -]old", re.I)
# M3 (Î41): scenariile în care omul primește replicile gata scrise sau completate de un program dintr-un tabel inventat
SCENARIU_DAT = ["template", "predefined", "fake kb", "static variable"]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def curata(s):
    """M1: `\\r`, `\\n`, `\\t` rămase ca text (o bară inversă și litera, resturi de marcaj) → un spațiu; apoi `norm`."""
    return norm(re.sub(r"\\[rnt]", " ", s))


def cifre_lungi(t):
    best = 0
    i, n = 0, len(t)
    while i < n:
        if t[i].isascii() and t[i].isdigit():
            j, k, last = i, 0, i
            while j < n and (t[j].isascii() and (t[j].isdigit() or t[j] in " -.()")):
                if t[j].isdigit():
                    k += 1
                    last = j
                j += 1
            best = max(best, k)
            i = last + 1
        else:
            i += 1
    return best


def email(t):
    for m in re.finditer("@", t):
        a, b = m.start(), m.end()
        if a > 0 and (t[a - 1].isascii() and t[a - 1].isalnum()):
            if re.match(r"[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}", t[b:]):
                return True
    return False


def cuvinte_mici(t):
    return [w.strip(".,;:!?\"'()").lower() for w in t.split()]


def strada(t):
    w = cuvinte_mici(t)
    for i, x in enumerate(w):
        if x.isascii() and x.isdigit() and 1 <= len(x) <= 6:
            for y in w[i + 1:i + 5]:
                if y in SUFIX:
                    return True
    m = t.lower()
    return any(f in m for f in FRAZE_ADRESA)


def nume(t):
    m = t.lower()
    return any(f in m for f in FRAZE_NUME)


def main():
    d = []
    for f in sys.argv[2:]:
        d.extend(json.load(open(f, encoding="utf-8")))
    c = {"total": 0, "M2": 0, "M3": 0, "M4": 0, "M5": 0, "M5b": 0, "M6": 0, "M7": 0, "M8": 0, "M9": 0, "M10": 0,
         "ramase": 0, "rostiri": 0, "rostiri_goale": 0, "rostiri_true": 0, "cuvinte": 0}
    vazut = set()
    out = open(sys.argv[1], "w", encoding="utf-8")
    for x in sorted(d, key=lambda x: x["conversation_id"]):
        c["total"] += 1
        k = x["conversation_id"]
        ro = []
        for u in x.get("utterances", []):
            t = curata(u.get("text", ""))
            if not t:
                c["rostiri_goale"] += 1
                continue
            if t == "TRUE":  # M1: rest al formularului de strângere (o rostire doar „TRUE”), nu e scris de om
                c["rostiri_true"] += 1
                continue
            ro.append((u.get("speaker", ""), t))
        instr = norm(x.get("instructions", ""))
        scen = x.get("scenario", "")
        if len(ro) < 2 or len(set(s for s, _ in ro)) < 2:
            r = "M2"
        elif any(w in scen.lower() for w in SCENARIU_DAT):
            r = "M3"
        elif any(len(t.split()) >= 4 and t in instr for _, t in ro):
            r = "M4"
        elif any(nume(t) for _, t in ro):
            r = "M5"
        elif any(VARSTA.search(t) for _, t in ro):
            r = "M5b"
        else:
            mx = max(cifre_lungi(t) for _, t in ro)
            if mx >= 13:
                r = "M6"
            elif mx >= 7:
                r = "M7"
            elif any(email(t) for _, t in ro):
                r = "M8"
            elif any(strada(t) for _, t in ro):
                r = "M9"
            else:
                r = None
        if r is None:
            cheie = "\n".join(s + "\t" + t for s, t in ro)
            if cheie in vazut:
                r = "M10"
            else:
                vazut.add(cheie)
        if r is not None:
            c[r] += 1
            continue
        c["ramase"] += 1
        c["rostiri"] += len(ro)
        c["cuvinte"] += sum(len(t.split()) for _, t in ro)
        o = {"id": k, "sursa": "Taskmaster-3 (TicketTalk)", "licenta": "CC BY 4.0", "scenariu": scen,
             "rostiri": [{"cine": "U" if s == "user" else "S", "text": t} for s, t in ro]}
        out.write(json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "\n")
    out.close()
    print(json.dumps(c, separators=(",", ":")))


main()
