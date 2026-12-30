#!/usr/bin/env python3
"""Tests of proba.py on an invented hub (a temporary git repository); the OS rules come from a real OS clone.

  python3 -I test_proba.py <OS clone> [<OS commit> (default be9219b)] [<scara> <rata> <r3>]
Prints one line per case and `TOATE TREC` / `PICA: n`. Writes only in a temporary folder, removed at the end.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "proba.py")
OS = os.path.abspath(sys.argv[1])
PE = sys.argv[2] if len(sys.argv) > 2 else "be9219b"
# R12-2: an OS commit that knows `--scara-513` with a working verifica-rand.py (638d03c3 + R12-1); without it case 19 is skipped.
PE_SCARA = sys.argv[3] if len(sys.argv) > 3 else None
# R22-2: an OS commit that knows `--rata-pe-pas` (8da513c4, P6-612); without it case 20 is skipped.
PE_RATA = sys.argv[4] if len(sys.argv) > 4 else None
# R24-1: an OS commit that knows `--fara-zone-moarte` (3c7a01ab, P6-613); without it cases 21, 22 are skipped.
PE_R3 = sys.argv[5] if len(sys.argv) > 5 else None
# R30-1: an OS commit that knows `--garda-scara` (0bdc50d1, P6-616); without it case 29 is skipped.
PE_GARDA = sys.argv[6] if len(sys.argv) > 6 else None
# T46-1 (trecerea 46): an OS commit that knows `--mareste-16` on `--faza-bucati` (2ea6c312, P6-641); without it case 37 is skipped.
PE_A3 = sys.argv[7] if len(sys.argv) > 7 else None
# T49-1 (trecerea 49): an OS commit WITHOUT the guards T46-2 / T47-3 (bdca408 = cand-857j); without it case 39 is skipped.
PE_VECHI = sys.argv[8] if len(sys.argv) > 8 else None
A4 = ("test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 26000 --punct-513 2000 --rata-kronos --start-pachet"
      " --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --mareste-16 --fara-zone-moarte --p-impaturit"
      " --garda-scara --garda-creste 250")
RATA = "test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4"

ROW = "test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 20 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --zone-comune"
LONG = "test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati"

STATE_1 = """# stare inventata
CERERE DE PROBĂ: aaaaaaa — **proba cu etichete** (aceeași pornire (K-C1 în pachet)). (r) `%s`; (b) `%s --mareste-16`. **Așteptat:** la (b) `marit …`.
CERERE DE PROBĂ: bbbbbbb — **proba cu același** (M) `%s`; (Z) același + ` --greutati-o-data`.
CERERE DE PROBĂ: ccccccc — **proba fara etichete**, cu `ceas 30` înainte: `test-placa --ram-vram --stare-ram`, apoi `test-placa --ram-vram --p-comun`.
CERERE DE PROBĂ: ddddddd — **nefinit**, `ceas 30`, rândul: `%s --nefinit-unde`.
CERERE DE PROBĂ: eeeeeee — **nefinit gresit**, `ceas 30`, rândul: `%s --nefinit-unde`.
CERERE DE PROBĂ: fffffff — **punct fara nefinit**: `%s`.
CERERE DE PROBĂ: 4444444 — **scara**, `ceas 30`, rândul: `%s --nefinit-unde --scara-513 8192`.
CERERE DE PROBĂ: 5555555 — **rata pe pas**, fiecare cu `ceas 30` înainte: (M) `%s --rata-pe-pas`; (Z) același cu ` --zone-comune` înainte de ` --rata-pe-pas`; (O) același cu ` --zone-comune --greutati-o-data` înainte de ` --rata-pe-pas` (toate trei: PRIMIT). **Așteptat:** `rata pe pas …`.
CERERE DE PROBĂ: 6666666 — **R-3** Două rânduri, fiecare cu `ceas 30` înainte: (Z) `%s --zone-comune --rata-pe-pas`; (Z-R3) același cu ` --fara-zone-moarte` înainte de ` --rata-pe-pas` (amândouă PRIMIT; opțional O / O-R3 cu ` --greutati-o-data` după `--zone-comune`). **Așteptat:** `R-3 …`.
CERERE DE PROBĂ: 7777777 — **eticheta necunoscuta**, `ceas 30`: (Z) `%s --zone-comune --rata-pe-pas`; (Z R3) același cu ` --fara-zone-moarte` înainte de ` --rata-pe-pas`.
CERERE DE PROBĂ: 9999999 — **garda**, `ceas 30`, rândul: `%s --garda-scara --nefinit-unde`.
CERERE DE PROBĂ: 1111111 — **fara rand**. Rând pentru `teste.txt`: niciunul.
CERERE DE PROBĂ: 2222222 — **cinci** (a) `%s` (b) `%s` (c) `%s` (d) `%s` (e) `%s`
GATA DE TEST: os-1 — nimic
## Urmează
- `test-placa --nu-e-rand`
""" % (ROW, ROW, ROW, LONG, LONG.replace("170000", "91000"), LONG, LONG, RATA, RATA, RATA, LONG, ROW, ROW, ROW, ROW, ROW)
# R35-1 / R35-2 / R35-3 (trecerea 35): two requests on one commit; a night row with the economies; the night's row writing.
ECO = " --zone-comune --greutati-o-data --fara-zone-moarte"
STATE_1 = STATE_1.replace("GATA DE TEST", """CERERE DE PROBĂ: abcdef1 — **prima a commitului**, `ceas 20`: `%s`.
CERERE DE PROBĂ: abcdef1 — **a doua a commitului**, `ceas 20`: `%s --mareste-16`.
CERERE DE PROBĂ: abcdef2 — **economii pe randul noptii**, `ceas 30`: `%s --p-impaturit --nefinit-unde`.
CERERE DE PROBĂ: abcdef3 — **noaptea reluata**, `ceas 30`: `%s --p-impaturit --garda-scara`.
CERERE DE PROBĂ: abcdef4 — **A4 la 16 straturi**, `ceas 30`: `%s`.
CERERE DE PROBĂ: abcdef5 — **A4 cu un pas prea mult**, `ceas 30`: `%s`.
GATA DE TEST""" % (ROW, ROW, LONG + ECO, LONG + ECO, A4, A4.replace("26000", "26001")), 1)
# RO59-1 (trecerea 59; forma cererii `0a6c36f`, P6-663): fara etichete, `același rând + ` --x`` = randul al doilea.
STATE_1 = STATE_1.replace("GATA DE TEST", """CERERE DE PROBĂ: abcdef6 — **fara etichete, același rând**: `ceas 30` · `ore-max 1` · `antrenare punct-513` · `%s` · același rând + ` --zone-comune` · `antrenare punct-513`. **Așteptat:** doua randuri.
GATA DE TEST""" % RATA, 1)
STATE_2 = "# stare noua: cererea aaaaaaa a iesit din fisier\nCERERE DE PROBĂ: 3333333 — **alta** `test-placa --ram-vram --stare-ram` cu `ceas 10`.\n"

REPORT_PHASE = """== test pe placa
in lucru: test-placa --i9 c135 --tablou-viteza --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati (testul pe placa nr. 1 in aceasta pornire, cel mult 4; ...)
antrenare: punctele de control (--punct-513 4000, P6-426): REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 88000 din 170000)
antrenare ferestre-bucati: pachetul /disk/antrenare/pachet: reteta 1, faza pe bucati 7296 s (trecerea e dupa ceas)
startul: reteta 1 (SHA-256 = SHA256SUMS), start_f32.kgr 392361792 octeti, SHA-256 98c154eb04181477aa = SHA256SUMS
"""
REPORT_NOPHASE = """== test pe placa
ferestrele din pachetul Kronos /disk/antrenare/pachet (--ferestre-pachet, P6-435 c): ferestre.bin SHA-256 abc... = SHA256SUMS, 20 pasi x adunare 4 x lot 6 x context 513, K 1 = ale retetei 0 (fara faza pe bucati)
"""
REPORT_COPY = "== [1/2] antrenare copiaza-pachet S999\n"
# R30-1: as the hub on 25 Dec 20:01: the newest resumed report is a PROBE resumed from punct-proba.ck (13.000 steps), and the
# report before it resumed the night's punct.ck with `--nefinit-unde --scara-513 8192` spelled out in its row.
REPORT_PROBE = """== test pe placa
in lucru: test-placa --i9 c135 --tablou-viteza --lot-513 6 --pasi-513 13000 --punct-513 1000 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --fara-zone-moarte (testul pe placa nr. 1 in aceasta pornire, cel mult 4; ...)
antrenare: punctele de control (--punct-513 1000, P6-426): REIAU de la punctul din /disk/antrenare/punct-513/punct-proba.ck (dupa pasul 10628 din 13000, pierderea 9.703992)
"""
REPORT_K5 = REPORT_PHASE + "kronos --gpu: antrenare #513: punctul de pe disc e fara amprenta datelor (scris inainte de K5), cu semnatura acestui rand fara amprenta si acelasi start: PRIMIT DOAR pentru --nefinit-unde (R14-1)\n"
REPORT_B = REPORT_PHASE.replace("--faza-bucati (testul", "--faza-bucati --nefinit-unde --scara-513 8192 (testul")


def sh(*a, cwd=None):
    subprocess.run(list(a), cwd=cwd, check=True, capture_output=True)


def make_hub(d, reports):
    sh("git", "init", "-q", d)
    sh("git", "-C", d, "config", "user.email", "t@t")
    sh("git", "-C", d, "config", "user.name", "t")
    os.makedirs(os.path.join(d, "stare"))
    with open(os.path.join(d, "stare/cyber-universe.md"), "w", encoding="utf-8") as f:
        f.write(STATE_1)
    for name, text in reports:
        p = os.path.join(d, "rezultate/os-automat", name[11:19], name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
    sh("git", "-C", d, "add", "-A")
    sh("git", "-C", d, "commit", "-qm", "1")
    with open(os.path.join(d, "stare/cyber-universe.md"), "w", encoding="utf-8") as f:
        f.write(STATE_2)
    sh("git", "-C", d, "commit", "-qam", "2")


def run(hub, *args, pe=None):
    r = subprocess.run([sys.executable, "-I", TOOL, "--hub", hub, "--os", OS, "--pe", pe or PE] + list(args), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def listing(out):
    a = out.split("----- teste.txt (inceput; sfarsit de rand LF) -----\n", 1)
    return a[1].split("----- teste.txt (sfarsit)", 1)[0] if len(a) == 2 else None


def main():
    tmp = tempfile.mkdtemp(prefix="proba-test-")
    fails = 0
    try:
        h1 = os.path.join(tmp, "hub-faza")
        make_hub(h1, [("ciclu-auto-20261224-1624.txt", REPORT_PHASE)])
        h2 = os.path.join(tmp, "hub-fara")
        make_hub(h2, [("ciclu-auto-20261224-1624.txt", REPORT_PHASE), ("ciclu-auto-20261224-1700.txt", REPORT_NOPHASE)])
        h3 = os.path.join(tmp, "hub-copie")
        make_hub(h3, [("ciclu-auto-20261224-1624.txt", REPORT_PHASE), ("ciclu-auto-20261224-1800.txt", REPORT_COPY)])

        h4 = os.path.join(tmp, "hub-proba-reluata")
        make_hub(h4, [("ciclu-auto-20261225-1819.txt", REPORT_B), ("ciclu-auto-20261225-2001.txt", REPORT_PROBE)])

        def case(name, want_code, args, hub=h1, has=(), lacks=(), exact=None, pe=None):
            nonlocal fails
            code, out = run(hub, *args, pe=pe)
            ok = code == want_code and all(s in out for s in has) and not any(s in out for s in lacks)
            if exact is not None:
                ok = ok and listing(out) == exact
            print("%-4s %s (cod %d)" % ("DA" if ok else "NU", name, code))
            if not ok:
                fails += 1
                print("     " + out.replace("\n", "\n     ")[-1500:])

        P = "antrenare punct-513\n"
        case("1 etichete, din istoria hub-ului, fara pachet cerut -> lista exacta", 0, ["aaaaaaa:r", "--ceas", "20"], hub=h2,
             exact="ceas 20\n" + P + ROW + "\n" + P, has=["K-C1 în pachet", "fara faza pe bucati"])
        case("2 aceeasi lista pe pachetul cu bucati -> refuz dinainte", 1, ["aaaaaaa:r,b", "--ceas", "20"],
             has=["va fi REFUZAT pe placa", "(aaaaaaa:b)"])
        case("3 fara ceas -> eroare", 2, ["aaaaaaa:r"], has=["da --ceas N"])
        case("4 `(Z) același + ...` = randul (M) + cuvintele", 0, ["bbbbbbb:Z", "--ceas", "20"], hub=h2,
             exact="ceas 20\n" + P + ROW + " --greutati-o-data\n" + P)
        case("5 fara etichete: 1, 2; ceasul din cerere", 0, ["ccccccc:2"],
             exact="ceas 30\n" + P + "test-placa --ram-vram --p-comun\n" + P)
        case("6 ceasul din cerere bate --ceas diferit", 1, ["ccccccc:1", "--ceas", "60"], has=["dar cererea cere `ceas 30`"])
        case("7 nefinit = randul reluat + cuvant -> bun", 0, ["ddddddd", "--ore-max", "4", "--reia", "2"],
             exact="ceas 30\nore-max 4\nreia 2\n" + P + LONG + " --nefinit-unde\n" + P, has=["R10-1", "NOTA: `reia 2`"])
        case("8 nefinit cu alt --pasi-513 -> refuz R10-1", 1, ["eeeeeee", "--ore-max", "4"], has=["semnatura punctului difera"])
        case("9 rand lung fara --ore-max -> refuz", 1, ["ddddddd"], has=["cere `ore-max N`"])
        case("10 --punct-513 fara --nefinit-unde -> refuz", 1, ["fffffff", "--ore-max", "4", "--ceas", "30"], has=["scrie puncte de control pe disc"])
        case("11 ... cu --permite --punct-513 --permite punct.ck -> trece, cu nota", 0, ["fffffff", "--ore-max", "4", "--ceas", "30", "--permite", "--punct-513", "--permite", "punct.ck"],
             has=["PERMIS DE MANA", "NU e proba"])
        # R31-2: over 26.000 steps the row writes punct.ck (the night's point): `--permite --punct-513` alone does not lift it.
        case("30 rand de 170.000 de pasi cu --punct-513 si doar --permite --punct-513 -> refuz: scrie in punct.ck (R31-2)", 1,
             ["fffffff", "--ore-max", "4", "--ceas", "30", "--permite", "--punct-513"], has=["NU e proba", "punct.ck", "(R31-2"])
        # R28-1: `reia` with a checkpoint row says that the list's clock does not cut a working board test.
        case("25 `reia` cu --punct-513: nota ca `ceas N` nu taie un test-placa care face pasi (R28-1)", 0,
             ["fffffff", "--ore-max", "4", "--ceas", "30", "--reia", "1", "--permite", "--punct-513", "--permite", "punct.ck"], has=["NU taie un test-placa"])
        # R29-1: `ore-max` shorter than the row = the level-1 stop closes the list; the rest needs a second list.
        case("26 `ore-max 1` pe un rand de 170.000 de pasi: nota ca lista se inchide si reia doar a doua lista (R29-1)", 0,
             ["fffffff", "--ore-max", "1", "--ceas", "30", "--permite", "--punct-513", "--permite", "punct.ck"], has=["va TAIA", "a doua lista", "(R29-1)"])
        # R30-1: the night's row is compared with the report that resumed punct.ck, not with a probe resumed from punct-proba.ck,
        # and the words outside the signature (`--nefinit-unde`, `--scara-513 S`) are taken off the report's row as well.
        case("27 nefinit dupa o proba reluata din punct-proba.ck: se compara cu raportul lui punct.ck (R30-1)", 0, ["ddddddd", "--ore-max", "4"], hub=h4,
             exact="ceas 30\nore-max 4\n" + P + LONG + " --nefinit-unde\n" + P, has=["randul reluat in raportul 20261225-1819"], lacks=["semnatura punctului difera"])
        case("28 ... si un rand cu alti pasi tot e refuzat (R30-1 nu slabeste R10-1)", 1, ["eeeeeee", "--ore-max", "4"], hub=h4, has=["semnatura punctului difera", "20261225-1819"])
        if PE_GARDA:
            case("29 `--garda-scara --nefinit-unde` = randul reluat + doua cuvinte; `ore-max 1`: niciun punct scris (R30-1, R30-2)", 0, ["9999999", "--ore-max", "1"], hub=h4, pe=PE_GARDA,
                 exact="ceas 30\nore-max 1\n" + P + LONG + " --garda-scara --nefinit-unde\n" + P, has=["R10-1", "NU se scrie niciun punct de control", "(R29-1, R30-2)"], lacks=["semnatura punctului difera", "punctul de control scris"])
        else:
            print("SARIT 29 (--garda-scara: da al saselea argument, un commit OS cu P6-616)")
        # R35-3: one commit, two requests: the first by default (with a note), `#2` the second.
        case("31 doua cereri pe acelasi commit: implicit prima + nota; `#2` = a doua (R35-3)", 0, ["abcdef1#2"], hub=h2,
             exact="ceas 20\n" + P + ROW + " --mareste-16\n" + P, has=["NOTA (R35-3)", "a 2-a"])
        case("31b ... fara `#`: prima, cu nota", 0, ["abcdef1"], hub=h2, exact="ceas 20\n" + P + ROW + "\n" + P, has=["NOTA (R35-3)", "a 1-a"])
        if PE_R3:
            # R35-1: `--p-impaturit` and the economies are not in the signature: the row is still the resumed one (L3-B on the board).
            case("32 nefinit cu economiile + --p-impaturit = randul reluat (cuvinte in afara semnaturii) (R35-1)", 0, ["abcdef2", "--ore-max", "2"], pe=PE_R3 if PE == PE_R3 else PE,
                 exact="ceas 30\nore-max 2\n" + P + LONG + ECO + " --p-impaturit --nefinit-unde\n" + P, has=["R10-1"], lacks=["semnatura punctului difera"])
        else:
            print("SARIT 32 (da al cincilea argument)")
        h5 = os.path.join(tmp, "hub-k5")
        make_hub(h5, [("ciclu-auto-20261226-0447.txt", REPORT_K5)])
        case("33 randul noptii care scrie puncte, pe un punct fara amprenta -> refuz chiar cu --permite (R35-2)", 1,
             ["abcdef3", "--ore-max", "4", "--permite", "--punct-513", "--permite", "punct.ck"], hub=h5, pe=PE_GARDA or PE,
             has=["fara amprenta datelor", "(R35-2)", "20261226-0447"])
        case("33b ... fara raportul K5: doar notele R31-2", 0,
             ["abcdef3", "--ore-max", "4", "--permite", "--punct-513", "--permite", "punct.ck"], pe=PE_GARDA or PE,
             has=["NU e proba"], lacks=["(R35-2)"])
        # R35-5 / R35-2: with `--pastreaza` on an OS that has the command, the night row is a note, not a refusal; on today's OS
        # the command itself is refused.
        r35 = os.environ.get("R35_PE")
        if r35:
            case("34 --pastreaza pe OS-ul cu R35-5: randul noptii primit, cu nota (R35-5)", 0,
                 ["abcdef3", "--ore-max", "4", "--pastreaza", "--permite", "--punct-513", "--permite", "punct.ck"], hub=h5, pe=r35,
                 exact="ceas 30\nore-max 4\n" + P + "antrenare punct-deoparte\n" + LONG + ECO + " --p-impaturit --garda-scara\n" + P,
                 has=["(R35-2)", "deoparte/punct-513-pas"], lacks=["REFUZAT"])
        else:
            print("SARIT 34 (R35_PE = un commit OS cu P6-628, de ex. bffcfc24)")
        # R36-3: on f27fa26 (P6-627: the word, without P6-628's acceptance) the copy is made but the night row is still
        # refused before its first step.
        if r35:
            case("36 --pastreaza pe f27fa26 (cuvantul fara primire) -> randul noptii tot refuzat (R36-3)", 1,
                 ["abcdef3", "--ore-max", "4", "--pastreaza", "--permite", "--punct-513", "--permite", "punct.ck"], hub=h5, pe="f27fa265",
                 has=["fara amprenta datelor", "(R35-2)"], lacks=["nu exista in OS-ul"])
        case("35 --pastreaza pe OS-ul de azi -> refuz (comanda nu exista)", 1,
             ["abcdef3", "--ore-max", "4", "--pastreaza", "--permite", "--punct-513", "--permite", "punct.ck"], hub=h5, pe=PE,
             has=["nu exista in OS-ul de pe stick"])
        case("12 cerere fara rand -> eroare", 2, ["1111111", "--ceas", "10"], has=["niciun rand"])
        case("13 cinci teste pe placa -> refuz (cel mult 4)", 1, ["2222222", "--ceas", "20"], hub=h2, has=["cel mult 4"])
        case("14 eticheta lipsa -> eroare cu etichetele cererii", 2, ["aaaaaaa:x", "--ceas", "20"], has=["are: (r), (b)"])
        case("15 copiaza-pachet intr-un raport mai nou -> refuz", 1, ["aaaaaaa:r", "--ceas", "20"], hub=h3, has=["pachetul poate fi altul"])
        case("16 --raport-pana inainte de raportul fara bucati -> se vede pachetul cu bucati", 1, ["aaaaaaa:r", "--ceas", "20", "--raport-pana", "20261224-1630"], hub=h2,
             has=["va fi REFUZAT pe placa"])
        case("17 --fara-punct", 0, ["ccccccc:1", "--fara-punct"], exact="ceas 30\ntest-placa --ram-vram --stare-ram\n")
        if PE_SCARA:
            case("19 nefinit + --scara-513 8192 = randul reluat + doua cuvinte -> bun (R12-2)", 0, ["4444444", "--ore-max", "4"], pe=PE_SCARA,
                 exact="ceas 30\nore-max 4\n" + P + LONG + " --nefinit-unde --scara-513 8192\n" + P, has=["R10-1"], lacks=["semnatura punctului difera"])
        else:
            print("SARIT 19 (--scara-513: da al treilea argument, un commit OS cu R12-1)")
        if PE_RATA:
            case("20 `(Z) același cu ` --x` înainte de ` --y`` = randul (M) cu cuvintele puse inaintea ultimului (R22-2)", 0, ["5555555:M,Z,O"], pe=PE_RATA,
                 exact="ceas 30\n" + P + RATA + " --rata-pe-pas\n" + RATA + " --zone-comune --rata-pe-pas\n" + RATA + " --zone-comune --greutati-o-data --rata-pe-pas\n" + P)
        else:
            print("SARIT 20 (--rata-pe-pas: da al patrulea argument, un commit OS cu P6-612)")
        if PE_R3:
            case("21 eticheta cu cratima `(Z-R3) același cu ...` = randul (Z) cu cuvantul inaintea ultimului (R24-1)", 0, ["6666666"], pe=PE_R3,
                 exact="ceas 30\n" + P + RATA + " --zone-comune --rata-pe-pas\n" + RATA + " --zone-comune --fara-zone-moarte --rata-pe-pas\n" + P)
            case("22 `același ...` fara eticheta recunoscuta -> eroare, nu un rand pierdut in tacere (R24-1)", 2, ["7777777"], pe=PE_R3,
                 has=["acela"])
            # R27-1: the centre runs M / Z / O (8da513c) and Z-R3 (3c7a01a) in one list; a label with a dash was refused on the
            # command line (`argument necunoscut: 3c7a01a:Z-R3`), so one row of a request could not be picked alone.
            case("23 eticheta cu cratima pe linia de comanda: `6666666:Z-R3` = doar randul (Z-R3) (R27-1)", 0, ["6666666:Z-R3"], pe=PE_R3,
                 exact="ceas 30\n" + P + RATA + " --zone-comune --fara-zone-moarte --rata-pe-pas\n" + P)
            case("24 doua cereri intr-o lista: M / Z / O + Z-R3 = patru randuri, in ordine (R27-1)", 0, ["5555555:M,Z,O", "6666666:Z-R3"], pe=PE_R3,
                 exact="ceas 30\n" + P + RATA + " --rata-pe-pas\n" + RATA + " --zone-comune --rata-pe-pas\n" + RATA
                 + " --zone-comune --greutati-o-data --rata-pe-pas\n" + RATA + " --zone-comune --fara-zone-moarte --rata-pe-pas\n" + P)
        else:
            print("SARIT 21 … 24 (--fara-zone-moarte: da al cincilea argument, un commit OS cu P6-613)")
        if PE_A3:
            # T46-1: the A4 list (16 x 768 on patches, 26.000 steps, `ore-max 1`): cut near step ~22.000, not ~11.000 (12 layers on tokens).
            code, out = run(h1, "abcdef4", "--ore-max", "1", "--permite", "--punct-513", pe=PE_A3)
            import re
            m = re.search(r"pe la pasul ~(\d+) din 26000", out)
            cut = int(m.group(1)) if m else -1
            ok = code == 0 and 20000 <= cut <= 24000 and "socoteala taierii (T46-1): 16 x 768" in out and "NU e proba" not in out
            print("%-4s %s (cod %d, taierea ~%d)" % ("DA" if ok else "NU", "37 A4: 26.000 de pasi la 16 x 768 pe bucati cu `ore-max 1` = proba, taiata pe la ~22.000 (T46-1)", code, cut))
            if not ok:
                fails += 1
                print("     " + out.replace("\n", "\n     ")[-1500:])
            case("37b ... cu 26.001 de pasi: NU e proba, scrie punct.ck -> refuz, cu motivul modelului scos (R31-2, T46-2)", 1,
                 ["abcdef5", "--ore-max", "1", "--permite", "--punct-513"], pe=PE_A3, has=["NU e proba", "modelul lui e scos", "T46-2"])
            # T47-3 (trecerea 47): the 16-layer night list's agreement, always with the step, right before the row.
            case("38 --acord-nou 117064 + --permite punct.ck: `antrenare punct-nou 117064` chiar inaintea randului (T47-3)", 0,
                 ["abcdef5", "--ore-max", "1", "--pastreaza", "--acord-nou", "117064", "--permite", "--punct-513", "--permite", "punct.ck"], pe=PE_A3,
                 has=["antrenare punct-513\nantrenare punct-deoparte\nantrenare punct-nou 117064\ntest-placa ", "T47-3", "pasul 117064 = pasul lui punct.ck"])
            case("38b --acord-nou fara numar -> eroare (T47-3)", 2, ["abcdef5", "--ore-max", "1", "--acord-nou", "x"], pe=PE_A3, has=["--acord-nou cere pasul"])
            case("38c `--permite \"antrenare punct-nou\"` nu pune acordul fara pas (lista fara el; T47-3)", 1,
                 ["abcdef5", "--ore-max", "1", "--permite", "antrenare punct-nou", "--permite", "--punct-513"], pe=PE_A3, lacks=["antrenare punct-nou\n"])
            # T48-1 (trecerea 48): the agreement in a probe's list (A4, 26.000 steps) is never used and stays on disk.
            case("38d --acord-nou 117064 pe lista A4 (proba, 26.000 de pasi) -> refuz: acordul ar ramane nefolosit (T48-1)", 1,
                 ["abcdef4", "--ore-max", "1", "--acord-nou", "117064", "--permite", "--punct-513"], pe=PE_A3, has=["T48-1", "nu foloseste acordul"])
            # T49-1 (trecerea 49): a row writing punct.ck on a stick OS without T46-2 / T47-3 is refused; with them it is not.
            case("39b rand care scrie punct.ck pe un OS cu T46-2 si T47-3 -> fara refuzul T49-1", 0,
                 ["abcdef5", "--ore-max", "1", "--permite", "--punct-513", "--permite", "punct.ck"], pe=PE_A3, lacks=["T49-1"])
            if PE_VECHI:
                case("39 rand care scrie punct.ck pe un OS fara T46-2 / T47-3 (cand-857j) -> refuz (T49-1)", 1,
                     ["abcdef5", "--ore-max", "1", "--permite", "--punct-513", "--permite", "punct.ck"], pe=PE_VECHI, has=["T49-1", "T46-2 (P6-645"])
                case("39c ... cu `--permite garda-veche` -> nota, nu refuz (T49-1)", 0,
                     ["abcdef5", "--ore-max", "1", "--permite", "--punct-513", "--permite", "punct.ck", "--permite", "garda-veche"], pe=PE_VECHI, has=["PERMIS DE MANA: OS-ul de pe stick"])
                case("39d proba A4 (26.000 de pasi) pe acelasi OS vechi -> neatinsa de T49-1", 0,
                     ["abcdef4", "--ore-max", "1", "--permite", "--punct-513"], pe=PE_VECHI, lacks=["T49-1"])
            else:
                print("SARIT 39 (T49-1: dati al optulea argument, un commit OS fara P6-645, de ex. bdca408)")
        else:
            print("SARIT 37 (A4: dati al saptelea argument, un commit OS cu P6-641)")
        # RO59-1 (trecerea 59): the unlabelled `același rând + ` --x`` was dropped in silence (one row instead of two).
        case("40 fara etichete: `același rând + ` --zone-comune`` = al doilea rand, nu pierdut (RO59-1)", 0, ["abcdef6", "--ore-max", "1"], pe=PE_A3 or PE,
             has=["\n" + RATA + "\n" + RATA + " --zone-comune\n"])
        # T73-1 / T73-2 (trecerea 73): `--verifica-pachet LxE` = RO72-1 as P6-703 (c00fdea), first row; refused on an OS without it.
        t73_new, t73_old = os.environ.get("T73_NOU"), os.environ.get("T73_VECHI")
        if t73_new and t73_old:
            A4ARGS = ["abcdef4", "--ore-max", "1", "--permite", "--punct-513"]
            case("43 --verifica-pachet 16x768 pe un OS cu P6-703 -> primul rand al listei, PRIMIT (T73-1)", 0, A4ARGS + ["--verifica-pachet", "16x768"],
                 pe=t73_new, has=["\nantrenare verifica-pachet --forma 16x768\nantrenare punct-513\n", "PRIMIT de verifica-rand.py", "RO72-1"])
            case("43b ... pe un OS fara P6-703 (7cfb89d) -> refuz: randurile noptii ar rula oricum (T73-1)", 1, A4ARGS + ["--verifica-pachet", "16x768"],
                 pe=t73_old, has=["T73-1", "nu e in OS-ul de pe stick"])
            case("43c --verifica-pachet 16 (fara latime) -> eroare (T73-1)", 2, A4ARGS + ["--verifica-pachet", "16"], pe=t73_new, has=["--verifica-pachet cere forma"])
            case("43d fara --verifica-pachet -> lista neschimbata, fara randul (T73-1)", 0, A4ARGS, pe=t73_new, lacks=["verifica-pachet"])
        else:
            print("SARIT 43 (T73-1: T73_NOU = un commit OS cu P6-703, de ex. c00fdea9; T73_VECHI = unul fara, de ex. 7cfb89da)")
        case("18 randurile din `## Urmează` nu sunt luate", 0, ["3333333"], exact="ceas 10\n" + P + "test-placa --ram-vram --stare-ram\n" + P)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("TOATE TREC" if fails == 0 else "PICA: %d" % fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
