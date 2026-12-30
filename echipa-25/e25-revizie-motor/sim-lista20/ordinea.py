#!/usr/bin/env python3
"""e25-revizie-motor, sesiunea 73: ordinea cuvintelor de la capatul unui rand `test-placa` (doar citire de cod).

Model scris de noi dupa citirea lui `kernel/src/shell/ciclu.rs` r. 316-420 (OS `c8422238`): cuvintele se iau de la
capatul randului, pe rand, in ordinea de mai jos; un cuvant care nu e la capat cand ii vine randul ramane pe loc,
iar ce ramane la sfarsit trebuie sa fie randul de baza (altfel FORM = refuzat inainte de primul pas).
Nu e codul OS-ului: e doar ordinea, ca sa se vada dintr-o privire. Folosire:
    python3 -I ordinea.py <lista.txt>
"""
import sys

# (cuvant, cate cuvinte ia) — de la capat spre inceput, ca in ciclu.rs. `--mareste-20` pus ca `--mareste-16/24`.
ORDINE = [
    ("--adunare-fara-acc", 1), ("--ln-comun", 1), ("--act-comun", 1), ("--trecere-proba", 2), ("--rata-pe-pas", 1),
    ("--din-deoparte", 2), ("--scara-513", 2), ("--nefinit-unde", 1), ("--garda-creste", 2), ("--garda-scara", 1),
    ("--p-impaturit", 1), ("--fara-zone-moarte", 1), (("--mareste-16", "--mareste-20", "--mareste-24"), 1),
    ("--greutati-o-data", 1), ("--zone-comune", 1), ("--pierderi-ferestre", 1), ("--ecran-ab", 1),
    ("--faza-bucati", 1), ("--ferestre-pachet", 1),
    (("--adunare-loturi", "--adunare-loturi-4", "--adunare-loturi-8"), 1), ("--start-pachet", 1),
    ("--rata-kronos", 1), ("--punct-513", 2),
]


def strip(words):
    w = list(words)
    luate = []
    for nume, n in ORDINE:
        nume = nume if isinstance(nume, tuple) else (nume,)
        if len(w) >= n and w[-n] in nume:
            luate.append(" ".join(w[-n:]))
            del w[-n:]
    ramase = [x for x in w if x.startswith("--") and x not in ("--baza", "--pas-q8-adunare-2", "--viteza-513",
                                                                "--lot-513", "--pasi-513")]
    return luate, ramase


def main(path):
    ok_all = True
    for i, line in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
        if not line.startswith("test-placa"):
            continue
        luate, ramase = strip(line.split())
        ok = not ramase
        ok_all &= ok
        print(f"randul {i}: {'PRIMIT' if ok else 'REFUZAT inainte de primul pas'}; luate de la capat: {luate[::-1]}"
              + ("" if ok else f"; ramase nepotrivite: {ramase}"))
    print("TOATE PRIMITE" if ok_all else "CEL PUTIN UN RAND REFUZAT")


if __name__ == "__main__":
    main(sys.argv[1])
