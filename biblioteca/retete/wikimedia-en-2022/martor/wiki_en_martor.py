# Martorul Python al uneltei `curata_wiki_en` (rețeta wikimedia-en-2022). Sesiunea biblioteca, 28 dec 2026.
# Folosire: python3 -I wiki_en_martor.py <plin.jsonl> <wikitext.jsonl> <we8_sabloane.txt> <dosar-iesire>
# Intrările: ieșirile lui `desface --plin` și `desface --wikitext` (pachet_kronos) pe aceeași arhivă, în aceeași ordine.
# Regulile WE1–WE10 sunt scrise în RETETA.md §4. Fără expresii regulate și fără funcțiile Unicode ale limbajului
# (lower, strip, isalpha, split): albul, literele și cuvintele sunt definite mai jos, la fel ca în Rust.
import json, os, sys

COADA = {"references", "other websites", "related pages", "notes", "sources", "further reading", "footnotes",
         "external links", "gallery", "bibliography", "citations", "notes and references", "references and notes",
         "official website", "other website", "see also", "related articles", "external link", "reference",
         "gallery of images"}
DEZAMB = ["{{disambig", "{{disambiguation", "{{dab}}", "{{dab|", "{{hndis", "{{geodis", "{{surname", "{{given name"]
ALB = " \t\r\x0b\x0c\xa0"          # albul unui rând (fără \n)
CUV = " \t\r\n"                    # despărțitorii de cuvinte (ca la europarl_ro)
MIC = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


def mic(s):
    return s.translate(MIC)


def cuvinte(t):
    n, in_cuv = 0, False
    for ch in t:
        if ch in CUV:
            in_cuv = False
        elif not in_cuv:
            in_cuv = True
            n += 1
    return n


def litera(ch):
    o = ord(ch)
    if ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
        return True
    return o >= 0xC0 and o not in (0xD7, 0xF7) and not (0x2000 <= o <= 0x2BFF) and not (0x3000 <= o <= 0x303F)


def categorii(wt):
    out = set()
    low = mic(wt)
    i = low.find("[[category:")
    while i >= 0:
        j = wt.find("]]", i)
        if j < 0:
            break
        nume = wt[i + 11:j].split("|")[0].strip(ALB + "\n")
        if nume:
            out.add(nume)
        i = low.find("[[category:", j)
    return out


def main():
    plin, wtf, we8f, iesire = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    we8 = [r.rstrip("\n") for r in open(we8f, encoding="utf-8") if r.strip("\n")]
    os.makedirs(iesire, exist_ok=True)
    n = {"citite": 0, "cuvinte_intrare": 0, "WE1_dezambiguare": 0, "WE8_sabloane_ro": 0, "WE2_randuri_categorie": 0,
         "WE3_cozi_taiate": 0, "WE9_randuri_tabel": 0, "WE10_randuri_intretinere": 0, "WE4_goluri": 0,
         "WE6_scurte": 0, "WE7_dubluri": 0, "texte_raft": 0, "cuvinte_raft": 0}
    vazute = set()
    with open(plin, encoding="utf-8") as fp, open(wtf, encoding="utf-8") as fw, \
            open(os.path.join(iesire, "texte.jsonl"), "w", encoding="utf-8", newline="\n") as out:
        for lp, lw in zip(fp, fw):
            p = json.loads(lp); w = json.loads(lw)
            if p["id"] != w["id"]:
                sys.exit("id-uri diferite: " + p["id"] + " " + w["id"])
            n["citite"] += 1
            n["cuvinte_intrare"] += cuvinte(p["text"])
            wt = w["text"]; wl = mic(wt)
            if p["title"].endswith("(disambiguation)") or any(d in wl for d in DEZAMB):
                n["WE1_dezambiguare"] += 1
                continue
            if any(x in wt for x in we8):
                n["WE8_sabloane_ro"] += 1
                continue
            cats = categorii(wt)
            randuri = []
            for r in p["text"].split("\n"):
                r = r.rstrip(ALB)
                s = r.strip(ALB)
                if mic(s) in COADA:
                    n["WE3_cozi_taiate"] += 1
                    break
                if s.startswith("|") or s.startswith("!") or s.startswith("{|") or "||" in s:
                    n["WE9_randuri_tabel"] += 1
                    continue
                if "you can help Wikipedia" in s or "You can help Wikipedia" in s:
                    n["WE10_randuri_intretinere"] += 1
                    continue
                if s in cats:
                    n["WE2_randuri_categorie"] += 1
                    continue
                randuri.append(r)
            # WE5: rândurile goale la rând se strâng într-unul; cele de la început și de la sfârșit ies
            curat = []
            for r in randuri:
                gol = r.strip(ALB) == ""
                if gol and (not curat or curat[-1] == ""):
                    continue
                curat.append("" if gol else r)
            while curat and curat[-1] == "":
                curat.pop()
            t = "\n".join(curat)
            if t.count("[…]") >= 5:
                n["WE4_goluri"] += 1
                continue
            if sum(1 for ch in t if litera(ch)) < 300:
                n["WE6_scurte"] += 1
                continue
            if t in vazute:
                n["WE7_dubluri"] += 1
                continue
            vazute.add(t)
            k = cuvinte(t)
            n["texte_raft"] += 1
            n["cuvinte_raft"] += k
            out.write(json.dumps({"id": p["id"], "title": p["title"], "cuvinte": k, "text": t}, ensure_ascii=False) + "\n")
    with open(os.path.join(iesire, "numaratori.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(n, ensure_ascii=False) + "\n")
    print(json.dumps(n, ensure_ascii=False))


main()
