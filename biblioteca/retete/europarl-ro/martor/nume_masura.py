# Î68 (3)(b): cât ar ieși din raftul Europarl RO dacă s-ar scoate locurile cu nume de oameni obișnuiți.
# Doar MĂSOARĂ (nu scoate nimic). Scris de sesiunea biblioteca, 28 dec 2026. Fără expresii regulate.
# Folosire: python3 -I nume_masura.py <texte.jsonl>  → tipărește un JSON cu numărătorile.
# Tiparul NB (scris înainte de rulare):
#  NB1: rândul conține „cazul lui ”, „cazul dlui ”, „cazul dnei ”, „cazul domnului ”, „cazul doamnei ”;
#  NB2: rândul conține „dl ”, „dna ”, „dlui ”, „dnei ”, „domnul ”, „doamna ” urmat, în cel mult 80 de semne, de un verb
#       de caz: „a fost arestat/ă”, „a fost condamnat/ă”, „a fost ucis/ă”, „a fost închis/ă”, „a fost executat/ă”,
#       „a fost răpit/ă”, „a fost torturat/ă”, „a fost reținut/ă”, „a fost deținut/ă”, „a fost asasinat/ă”.
import json, sys

CAZ = ["cazul lui ", "cazul dlui ", "cazul dnei ", "cazul domnului ", "cazul doamnei "]
TITLU = ["dl ", "dna ", "dlui ", "dnei ", "domnul ", "doamna "]
VERB = ["arestat", "condamnat", "ucis", "închis", "executat", "răpit", "torturat", "reținut", "deținut", "asasinat"]
VERBE = ["a fost " + v for v in VERB]


def nb2(rand):
    r = rand.lower()
    for t in TITLU:
        i = r.find(t)
        while i >= 0:
            if i == 0 or not r[i - 1].isalpha():
                fereastra = r[i:i + len(t) + 80]
                for v in VERBE:
                    if v in fereastra:
                        return True
            i = r.find(t, i + 1)
    return False


def main():
    texte = randuri = cuv_texte = cuv_randuri = r_nb1 = r_nb2 = 0
    total_cuv = total_texte = 0
    for linie in open(sys.argv[1], encoding="utf-8"):
        o = json.loads(linie)
        total_texte += 1
        total_cuv += o["cuvinte"]
        atins = False
        for rand in o["text"].split("\n"):
            a = any(c in rand.lower() for c in CAZ)
            b = nb2(rand)
            if a:
                r_nb1 += 1
            if b:
                r_nb2 += 1
            if a or b:
                randuri += 1
                cuv_randuri += len(rand.split())
                atins = True
        if atins:
            texte += 1
            cuv_texte += o["cuvinte"]
    print(json.dumps({
        "texte_raft": total_texte, "cuvinte_raft": total_cuv,
        "randuri_NB1": r_nb1, "randuri_NB2": r_nb2, "randuri_atinse": randuri,
        "cuvinte_in_randurile_atinse": cuv_randuri,
        "texte_atinse": texte, "cuvinte_in_textele_atinse": cuv_texte,
    }, ensure_ascii=False))


main()
