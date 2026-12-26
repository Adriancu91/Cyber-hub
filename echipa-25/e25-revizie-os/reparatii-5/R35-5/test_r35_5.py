#!/usr/bin/env python3
"""R35-5 (e25-revizie-os, trecerea 35): test pe procesor, pe logica izolata (un model, nu nucleul), al deciziei de pornire a
randului noptii A2 reluate (fara --nefinit-unde) pe punctul 88.000 scris inainte de K5, pe codul de azi (9cc7bec) si reparat.

Modelul urmeaza randurile: gpu_i14.rs r. 15385-15390 (patch_row / row_tokens / after_k), 18429-18505 (ckpt_on: find, apoi
ramurile Err), 23492-23515 (ckpt_513_find: before_k5, resume_data_verdict), reluare.rs r. 90-108 (row_phase), Cyber-GPU
ckpt_guard.rs r. 167-187 (resume_data_verdict). Plus copia: antrenare_punct_pastreaza.rs (keep / kept), pe un disc in memorie.
Ruleaza:  python3 -I test_r35_5.py   (iesirea in IESIRE.txt)
"""
import hashlib

FP = "; date ferestre a9e175fd index fb5501ec"  # coada K5 (forma, nu cifrele adevarate)
BASE = "vocabular 9; pasi 170000; lot 6 x 2048; ferestre pachet; dupa bucati 4"  # semnatura punctului A2 (fara amprenta)


def data_of(sig):
    return (sig[: sig.index("; date ")], "f", "i") if "; date " in sig else None


def verdict(on_disk, now):
    base_now = data_of(now)[0]
    if on_disk == now:
        return None
    if data_of(on_disk) is None and on_disk == base_now:
        return "fara amprenta datelor (scris inainte de K5): nu se reia"
    return "al altui rand"


def row_phase(head, steps):
    sig = head["semnatura"]
    sig = data_of(sig)[0] if data_of(sig) else sig
    tokens = sig.rsplit("; ", 1)[-1].startswith("dupa bucati ")
    return tokens and head.get("oprit") is None and 0 < head["pas"] < steps


def find(head, sig, before_k5_ok):
    theirs = head["semnatura"]
    before_k5 = before_k5_ok and head.get("oprit") is None and data_of(theirs) is None and data_of(sig)[0] == theirs
    if not (theirs == sig or before_k5):
        return None, verdict(theirs, sig) or "al altui rand"
    return {"done": head["pas"], "before_k5": before_k5}, None


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Disk:
    def __init__(self):
        self.f = {}
        self.writes = []

    def write(self, p, b):
        self.writes.append(p)
        self.f[p] = bytes(b)

    def rename(self, a, b):
        self.writes.append(b)
        self.f[b] = self.f.pop(a)


PUNCT = "/disk/antrenare/punct-513/punct.ck"
COPY = "/disk/antrenare/punct-513-pastrat/punct-pas-88000.ck"


def kept(disk, head):
    c = "/disk/antrenare/punct-513-pastrat/punct-pas-%d.ck" % head["pas"]
    if c not in disk.f or len(disk.f[c]) != len(disk.f[PUNCT]) or sha(disk.f[c]) != sha(disk.f[PUNCT]):
        return None
    return c


def keep(disk, head):
    """antrenare_punct_pastreaza::keep: .tmp, rename, recitire; nu scrie peste o copie straina; punctul doar citit."""
    to = "/disk/antrenare/punct-513-pastrat/punct-pas-%d.ck" % head["pas"]
    if to in disk.f:
        return "DEJA PASTRAT" if kept(disk, head) else "REFUZAT: exista si nu e copia; nu scriu peste ea"
    disk.write(to + ".tmp", disk.f[PUNCT])
    disk.rename(to + ".tmp", to)
    return "PASTRAT" if kept(disk, head) == to else "REFUZAT: recitire"


def start(disk, head, nf_where, repaired, steps=170000):
    """Ce face randul la pornire: 'REIAU …' / 'REFUZAT …' / 'DE LA PASUL 1 …'."""
    sig = BASE + FP
    after_k = 4 if row_phase(head, steps) else 0
    k5_copy = kept(disk, head) if (repaired and not nf_where) else None
    r, why = find(head, sig, nf_where or k5_copy is not None)
    if r:
        writes = "nimic scris" if nf_where else "scrie punct.ck la 92000"
        return "REIAU din %d (%s%s)" % (r["done"], writes, ", copia " + k5_copy if k5_copy else "")
    if nf_where:
        return "REFUZAT R10-1: " + why
    if after_k > 0:
        return "REFUZAT trecerea la simboluri: " + why
    return "DE LA PASUL 1 (scrie peste punct.ck!): " + why


def main():
    out = []
    fails = 0

    def check(name, got, want):
        nonlocal fails
        ok = got.startswith(want)
        fails += 0 if ok else 1
        out.append("%-3s %s\n     -> %s" % ("DA" if ok else "NU", name, got))

    head = {"semnatura": BASE, "pas": 88000, "fel": "513"}
    body = b"punctul 88000 " * 1000
    for repaired in (False, True):
        tag = "reparat" if repaired else "azi"
        d = Disk()
        d.f[PUNCT] = body
        check("%s: randul noptii fara copie" % tag, start(d, head, False, repaired), "REFUZAT trecerea la simboluri")
        check("%s: P626b (--nefinit-unde) neschimbat" % tag, start(d, head, True, repaired), "REIAU din 88000 (nimic scris")
        if not repaired:
            d.f[COPY] = body  # a copy made by hand (e.g. from Windows): today's code does not look at it
            check("azi: randul noptii cu o copie pusa de mana", start(d, head, False, False), "REFUZAT trecerea la simboluri")
            del d.f[COPY]
        if repaired:
            r = keep(d, head)
            check("reparat: antrenare punct-pastreaza", r, "PASTRAT")
            check("reparat: punct.ck neatins de copie", "neatins" if d.f[PUNCT] == body and PUNCT not in d.writes else "ATINS", "neatins")
            check("reparat: a doua copie nu scrie nimic", keep(d, head) + (" (scrieri %d)" % len(d.writes)), "DEJA PASTRAT (scrieri 2)")
            check("reparat: randul noptii cu copia", start(d, head, False, True), "REIAU din 88000 (scrie punct.ck la 92000, copia " + COPY)
            d.f[COPY] = body[:-1] + b"x"
            check("reparat: copia cu alt octet nu e primita", start(d, head, False, True), "REFUZAT trecerea la simboluri")
            check("reparat: copia straina nu e rescrisa", keep(d, head) + (" " + ("neatinsa" if d.f[COPY].endswith(b"x") else "RESCRISA")), "REFUZAT: exista si nu e copia")
            d.f[COPY] = body
            other = dict(head, semnatura=BASE.replace("lot 6", "lot 3"))
            check("reparat: alt rand, cu copie", start(d, other, False, True), "REFUZAT trecerea la simboluri: al altui rand")
    out.append("TOATE TREC" if fails == 0 else "PICA: %d" % fails)
    text = "\n".join(out) + "\n"
    print(text, end="")
    with open(__file__.rsplit("/", 1)[0] + "/IESIRE.txt", "w", encoding="utf-8") as f:
        f.write(text)
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
