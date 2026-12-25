"""Martorul regulilor TM0-TM7 pentru Taskmaster-1 scris (self-dialogs.json), rețeta `dialog-en` W2.
Scris de sesiunea `biblioteca`, 25 dec 2026. Doar Python standard. Folosire:
  python3 -I tm1_martor.py self-dialogs.json train.csv iesire.jsonl   -> tipărește numărătorile (JSON pe un rând)
Programul Rust `unelte/dialog_tm1` trebuie să scrie același `iesire.jsonl`, la octet, și aceleași numere."""
import json, re, sys

SUFIX = {"street", "st", "avenue", "ave", "road", "rd", "boulevard", "blvd", "drive", "dr", "lane", "ln", "way",
         "court", "ct", "place", "pl", "parkway", "pkwy", "highway", "hwy", "circle", "cir", "terrace", "trail",
         "square", "sq"}
FRAZE_NUME = ["my name", "name is", "name's", "under the name", "last name", "first name", "full name", "name for",
              "name on"]
FRAZE_ADRESA = ["lives at", "live at", "my address", "home address"]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def cifre_lungi(t):
    """Cel mai lung șir de cifre, cu despărțitori ' ', '-', '.', '(', ')' între ele (câte cifre are)."""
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
            rest = t[b:]
            m2 = re.match(r"[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}", rest)
            if m2:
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


def nume(t, adnot):
    if any(("name.customer" in a) or ("name.reservation" in a) for a in adnot):
        return True
    m = t.lower()
    return any(f in m for f in FRAZE_NUME)


def main():
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    train = set(l.strip().rstrip(",") for l in open(sys.argv[2], encoding="utf-8") if l.strip())
    c = {"total": 0, "TM0": 0, "TM2": 0, "TM3": 0, "TM4": 0, "TM5": 0, "TM6": 0, "TM7": 0, "TM8": 0,
         "ramase": 0, "rostiri": 0, "rostiri_goale": 0, "cuvinte": 0}
    vazut = set()
    out = open(sys.argv[3], "w", encoding="utf-8")
    for x in sorted(d, key=lambda x: x["conversation_id"]):
        c["total"] += 1
        k = x["conversation_id"]
        if k not in train:
            c["TM0"] += 1
            continue
        ro = []
        for u in x["utterances"]:
            t = norm(u.get("text", ""))
            if not t:
                c["rostiri_goale"] += 1
                continue
            ad = [a["name"] for s in u.get("segments", []) for a in s.get("annotations", [])]
            ro.append((u["speaker"], t, ad))
        if len(ro) < 2 or len(set(s for s, _, _ in ro)) < 2:
            c["TM2"] += 1
            continue
        tot = " \n ".join(t for _, t, _ in ro)
        if any(nume(t, a) for _, t, a in ro):
            c["TM3"] += 1
            continue
        mx = max(cifre_lungi(t) for _, t, _ in ro)
        if mx >= 13:
            c["TM5"] += 1
            continue
        if mx >= 7:
            c["TM4"] += 1
            continue
        if any(email(t) for _, t, _ in ro):
            c["TM6"] += 1
            continue
        if any(strada(t) for _, t, _ in ro):
            c["TM7"] += 1
            continue
        cheie = "\n".join(s + "\t" + t for s, t, _ in ro)
        if cheie in vazut:
            c["TM8"] += 1
            continue
        vazut.add(cheie)
        c["ramase"] += 1
        c["rostiri"] += len(ro)
        c["cuvinte"] += sum(len(t.split()) for _, t, _ in ro)
        r = {"id": k, "sursa": "Taskmaster-1 (self-dialogs)", "licenta": "CC BY 4.0", "scenariu": x["instruction_id"],
             "rostiri": [{"cine": "U" if s == "USER" else "S", "text": t} for s, t, _ in ro]}
        out.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
    out.close()
    print(json.dumps(c, separators=(",", ":")))


main()
