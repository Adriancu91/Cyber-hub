#!/usr/bin/env python3
"""proba (C-213, U5): from a "CERERE DE PROBA" in the hub, the list for the stick (`auto/teste.txt`), checked.

Written by e25-revizie-os (team 25) for the command centre. It only READS the hub and the OS clone and PRINTS.
It never writes to the stick, never starts anything, never touches keys.

  python3 proba.py --hub <hub clone> --os <OS clone> <commit>[:<labels>] [<commit>[:<labels>] ...]
                   [--pe <commit>] [--ceas N] [--ore-max N] [--reia N] [--raport-pana AAAAMMZZ-HHMM]
                   [--fara-punct] [--pastreaza] [--acord-nou <pas>] [--verifica-pachet LxE] [--permite <word>]

  <commit>[#N]        the commit of a "CERERE DE PROBA:" line (#N: its N-th request, when one commit has several, R35-3) in stare/cyber-universe.md (7+ hex characters);
                      the newest version of that file in the hub's history that still has the request is used
  :<labels>           the rows wanted, comma separated: the request's own labels `(r)`, `(b)`, `(M)` ... or, when the
                      request has no labels, their order 1, 2, ...; without labels: every row of the request
  --pe <commit>       the OS version on the stick, whose ciclu.rs judges the rows (default: the last request given)
  --ceas N            the list's clock in minutes, when the request names none (a request's own `ceas N` wins;
                      a different --ceas is refused)
  --ore-max N         the list's limit in hours (required by the OS for a run over 4000 steps)
  --reia N            resumes after a cut (`reia N`)
  --raport-pana T     use only the hub's reports up to that time (to replay what the tool would have said then)
  --fara-punct        without `antrenare punct-513` first and last
  --pastreaza         `antrenare punct-deoparte` right after the first `antrenare punct-513` (R35-5 as P6-627 / P6-628,
                      R36-3; only on an OS that has the command and takes the point with its copy)
  --acord-nou <pas>   `antrenare punct-nou <pas>` right before the first board row (T47-3, trecerea 47): the agreement that
                      punct.ck, at step <pas>, may be written over (the 16-layer night over the 12-layer 117.064, T46-2);
                      always with the step, never bare: on a second start of the same list the step no longer matches and
                      the OS refuses it, nothing written (P6-623). Only with a decision of the centre (Adrian's "da")
  --verifica-pachet LxE  `antrenare verifica-pachet --forma LxE` as the list's first row (RO72-1, P6-703 c00fdea): without
                      its BUN the rows that read the package do not run and `punct-nou` writes no agreement. Refused on an
                      OS without P6-703 (there the row is refused and the night rows run anyway, T73-1)
  --permite <word>    lets one stopped word through (printed as PERMIS DE MANA); only with a decision of the centre

Exit code: 0 = the list is ready (the manual checks are still printed); 1 = refused (each reason printed);
2 = the tool could not run (wrong arguments, request not found, ciclu.rs copy does not build).
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

KEEP = "antrenare punct-deoparte"  # R36-3: the copy aside (P6-627), the word the OS has


def git_grep(osrepo, commit, needle, path):
    """True when `path` at `commit` of the OS clone contains `needle` (fixed text)."""
    r = subprocess.run(["git", "-C", osrepo, "grep", "-q", "-F", needle, commit, "--", path], capture_output=True)
    return r.returncode == 0


# T46-1: the patch phase of recipe 1 (the package on the disk since 24 Dec: `faza pe bucati 7296 s` in every report).
PATCH_PHASE_S = 7296

STOPPED = [
    # (word in a row, why): the centre's note C-213 (19:04)
    ("antrenare punct-nou", "muta acordul punctului de control (punctul 88.000 nu are voie sa fie atins)"),
    ("antrenare copiaza-pachet", "scrie peste pachetul de pe disc (S230 trebuie sa ramana, diagnosticul NaN are nevoie de el)"),
    ("antrenare model-513", "scrie modelul de pe disc"),
    ("antrenare roteste", "sterge modele de langa punct (cu cheia lui Adrian)"),
    ("ramai", "OS-ul nu se mai intoarce singur in Windows"),
]
REQ = "CERERE DE PROB"  # the line is "CERERE DE PROBĂ: <commit> — ..."
STATE = "stare/cyber-universe.md"


def die(msg):
    print("proba: EROARE: " + msg, file=sys.stderr)
    sys.exit(2)


def git(repo, *args, check=True):
    r = subprocess.run(["git", "-C", repo] + list(args), capture_output=True)
    if check and r.returncode != 0:
        die("git %s: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()[:300]))
    return r


# ------------------------------------------------------------------ the request

def chunks(text):
    """{commit7: text of its request}: from `CERERE DE PROBĂ: <c>` to the next request, title (`#`) or `GATA DE TEST`."""
    out = {}
    starts = [m for m in re.finditer(REQ + r"[ĂA]?:\s*`?([0-9a-f]{7,40})`?", text)]
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(text)
        stop = re.search(r"\n(#|GATA DE TEST)", text[m.end():end])
        if stop:
            end = m.end() + stop.start()
        # R35-3 (e25-revizie-os, trecerea 35): one commit may carry two requests (`9cc7bec`: P626b, then P626); before,
        # the second was dropped without a word. Every request of a commit is kept, in the file's order.
        out.setdefault(m.group(1)[:7], []).append(text[m.start():end])
    return out


def find_request(hub, commit):
    """(hub version, text) of the newest state file that has the request of `commit`."""
    c7, _, nth = commit.partition("#")
    c7 = c7[:7]
    nth = int(nth) if nth.isdigit() and int(nth) > 0 else 1
    revs = git(hub, "log", "--format=%H", "-n", "400", "--", STATE).stdout.decode().split()
    if not revs:
        die("%s nu are istorie in hub" % STATE)
    for rev in revs:
        t = git(hub, "show", "%s:%s" % (rev, STATE), check=False)
        if t.returncode != 0:
            continue
        found = chunks(t.stdout.decode("utf-8", "replace")).get(c7)
        if found:
            if len(found) > 1:
                print("proba: NOTA (R35-3): %s are %d cereri in %s; o iau pe a %d-a (`%s#N` alege alta)" % (c7, len(found), STATE, min(nth, len(found)), c7))
            if nth > len(found):
                die("%s are doar %d cereri" % (c7, len(found)))
            return rev[:9], found[nth - 1]
    die("nu gasesc `CERERE DE PROBĂ: %s` in ultimele 400 de versiuni ale %s" % (c7, STATE))


def rows_of(req):
    """[(label, row)] in the request's order. A label `(x)` owns the first `test-placa ...` after it; `(Z) același +
    ` --a --b`` = the first labelled row + the words; `(Z) același cu ` --a` înainte de ` --y`` = the first labelled
    row with the words right before its ending ` --y` (R22-2); rows without a label are numbered 1, 2, ..."""
    ticks = [(m.start(), m.group(1)) for m in re.finditer(r"`([^`]*)`", req)]
    # R24-1 (P6-613's request): a label may carry a dash and letters / digits, `(Z-R3)`, `(O-R3)`; before, only one letter
    # was a label, so `(Z-R3) același cu ...` was not seen and its row was dropped without a word.
    labels = [(m.start(), m.group(1)) for m in re.finditer(r"\(([A-Za-z](?:-[A-Za-z0-9]+)?)\)", req)]
    # backticks inside a label's own parentheses like `(m) memoria ... (`DRUMUL-B.md`: ...)` are not rows
    out, owned, n = [], set(), 0
    first_labelled = None
    first_row = None  # RO59-1: the first row of all, for an unlabelled `același rând + ` --x`` (P6-663's request)
    for pos, t in ticks:
        row = " ".join(t.split())
        before = [l for l in labels if l[0] < pos and l[1] not in owned]
        label = before[-1][1] if before else None
        if row.startswith("test-placa"):
            if any(c in row for c in ("…", "...", "<", "[")):
                continue  # abbreviated: a note for people
            if label is None:
                n += 1
                label = str(n)
            owned.add(label)
            out.append((label, row))
            if first_row is None:
                first_row = row
            if first_labelled is None and not label.isdigit():
                first_labelled = row
        elif row.startswith("--") and (label is None or first_labelled is None):
            # R24-1: words after `același cu` / `același +` that no label owns would be a row lost in silence: stop.
            # RO59-1 (P6-663's request `0a6c36f`): `același rând + ` --x`` in a request without labels = the first row +
            # the words, numbered like the others; before, the word `rând` hid it and the row was dropped in silence.
            if first_labelled is None and first_row is not None and re.search(r"acela[șs]i(?:\s+r[âa]nd)?\s*\+\s*$", req[:pos]):
                n += 1
                out.append((str(n), first_row + " " + row))
                continue
            if re.search(r"acela[șs]i(?:\s+r[âa]nd)?\s*(?:\+|cu)\s*$", req[:pos]):
                die("cererea: `%s` dupa `același` nu are o eticheta (X) a lui (sau eticheta e deja folosita); scrie randul de mana" % row)
        elif row.startswith("--"):
            between = req[before[-1][0]:pos]
            if re.search(r"acela[șs]i(?:\s+r[âa]nd)?\s*\+\s*$", between):
                owned.add(label)
                out.append((label, first_labelled + " " + row))
            elif re.search(r"acela[șs]i(?:\s+r[âa]nd)?\s+cu\s*$", between):
                # R22-2 (P6-612's request): `(Z) același cu ` --x` înainte de ` --y`` = the first labelled row with the
                # words put right before its last word(s) ` --y`; without `înainte de` = the words at the end.
                end = req.index("`", pos + 1) + 1
                m = re.match(r"\s*[îi]nainte de\s*`([^`]*)`", req[end:])
                owned.add(label)
                if not m:
                    out.append((label, first_labelled + " " + row))
                    continue
                tail = " ".join(m.group(1).split())
                if not tail or not first_labelled.endswith(" " + tail):
                    die("cererea: (%s) cere `%s` inainte de `%s`, dar randul de baza nu se termina asa" % (label, row, tail))
                out.append((label, first_labelled[: -len(tail)] + row + " " + tail))
    return out


def clock_of(req):
    c = sorted(set(re.findall(r"`ceas (\d+)`", req)))
    return c


# ------------------------------------------------------------------ the OS rules (from the candidate's own sources)

def os_sources(osrepo, commit):
    """A temporary tree with the files verifica-rand.py and the list rules read, at `commit`."""
    full = git(osrepo, "rev-parse", "--verify", commit + "^{commit}").stdout.decode().strip()
    d = tempfile.mkdtemp(prefix="proba-os-")
    files = ["tools/verifica-rand.py", "kernel/src/shell/ciclu.rs", "kernel/src/drivers/gpu_golden.rs",
             "kernel/src/shell/auto.rs", "kernel/src/shell/arata.rs", "kernel/src/shell/antrenare_pe_stick.rs",
             "kernel/src/shell/antrenare_copiaza_pachet.rs", "kernel/src/shell/urgenta.rs", "kernel/src/shell/reluare.rs",
             # R22-1: from P6-610 (432463b0) verifica-rand.py reads the Cyber-GPU commit pinned in kernel/Cargo.toml
             # (`nefinit::probe_scale`); without these files it stopped and every row came out "nu a fost judecat".
             "kernel/Cargo.toml", "kernel/Cargo.lock", "Cargo.toml", "Cargo.lock"]
    for f in files:
        r = git(osrepo, "show", "%s:%s" % (full, f), check=False)
        if r.returncode != 0:
            if f.endswith("verifica-rand.py") or f.endswith("ciclu.rs") or f.endswith("auto.rs"):
                die("%s nu exista la %s" % (f, full[:9]))
            continue
        p = os.path.join(d, f)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(r.stdout)
    return full, d


def const(tree, rel, name, default=None):
    try:
        with open(os.path.join(tree, rel), encoding="utf-8") as f:
            m = re.search(r"const %s: (?:u64|usize|u32) = ([\d_]+);" % name, f.read())
    except OSError:
        m = None
    if not m:
        if default is None:
            die("constanta %s nu e in %s" % (name, rel))
        return default
    return int(m.group(1).replace("_", ""))


def check_rows(tree, rows):
    """{row: (True, '') | (False, why)} by the kernel's own code (tools/verifica-rand.py of the candidate)."""
    r = subprocess.run([sys.executable, "-I", os.path.join(tree, "tools", "verifica-rand.py")] + rows,
                       capture_output=True, text=True)
    if r.returncode not in (0, 1):
        die("verifica-rand.py (codul lui ciclu.rs) nu a rulat:\n" + (r.stderr or r.stdout)[-1500:])
    res, last = {}, None
    for line in r.stdout.splitlines():
        if line.startswith("PRIMIT   "):
            last = line[9:]
            res[last] = (True, "")
        elif line.startswith("REFUZAT  "):
            last = line[9:]
            res[last] = (False, "")
        elif line.startswith("         motiv: ") and last is not None:
            res[last] = (False, line[16:])
    return res


# ------------------------------------------------------------------ the package on the disk (from the hub's reports)

def report_names(hub, until):
    base = os.path.join(hub, "rezultate", "os-automat")
    out = []
    for day in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        dd = os.path.join(base, day)
        if not os.path.isdir(dd):
            continue
        for f in os.listdir(dd):
            m = re.fullmatch(r"ciclu-auto-(\d{8}-\d{4})\.txt", f)
            if m and (until is None or m.group(1) <= until):
                out.append((m.group(1), os.path.join(dd, f)))
    return sorted(out)


def package_on_disk(hub, until):
    """(stamp, path, 'bucati K' | 'fara bucati', start sha, newer copy?) from the newest report that says it."""
    reps = report_names(hub, until)
    found = None
    for stamp, path in reversed(reps):
        with open(path, encoding="utf-8", errors="replace") as f:
            t = f.read()
        k = None
        m = re.search(r"reteta (\S+) are faza pe bucati \(K = (\d+)\)", t)
        if m:
            k = ("bucati", m.group(1), int(m.group(2)), "")
        if k is None:
            m = re.search(r"pachetul /disk/antrenare/pachet: reteta (\S+), faza pe bucati ([\d.]+) s", t)
            if m:
                k = ("bucati", m.group(1), None, m.group(2) + " s")
        if k is None:
            m = re.search(r"reteta (\S+) nu are faza pe bucati|K 1 = ale retetei (\S+) \(fara faza pe bucati\)", t)
            if m:
                k = ("fara", m.group(1) or m.group(2), 1, "")
        if k is None:
            continue
        s = re.search(r"start_f32\.kgr \d+ octeti, SHA-256 ([0-9a-f]{8,})", t)
        found = (stamp, path, k, s.group(1)[:16] if s else "?")
        break
    if found is None:
        return None
    newer = []
    for stamp, path in reps:
        if stamp <= found[0]:
            continue
        with open(path, encoding="utf-8", errors="replace") as f:
            if re.search(r"== \[\d+/\d+\] antrenare copiaza-pachet", f.read()):
                newer.append(stamp)
    return found + (newer,)


def package_need(row):
    """What the row needs of the package: 'bucati' (--faza-bucati), 'fara' (--ferestre-pachet alone) or None."""
    w = row.split()
    if "--faza-bucati" in w:
        return "bucati"
    if "--ferestre-pachet" in w:
        return "fara"
    return None


def resumed_row(hub, until, probe=None):
    """(stamp, tail from `--lot-513`) of the row of the newest report that resumed from the checkpoint (`REIAU de la
    punctul`). The report has the row spelled out (`--baza` expanded); its tail carries what the checkpoint's signature
    holds (steps, rate, package, phases). R30-1 (e25-revizie-os, trecerea 30): `probe` = True / False takes only a report
    that resumed from `punct-proba.ck` / `punct.ck` (gpu_i14.rs ckpt_513_place: a row of at most
    TRAIN_513_STEPS_NO_CKPT_MAX steps keeps its checkpoints in `punct-proba.ck`), so a probe resumed on the same evening
    does not stand for the night's checkpoint."""
    for stamp, path in reversed(report_names(hub, until)):
        with open(path, encoding="utf-8", errors="replace") as f:
            t = f.read()
        if "REIAU de la punctul" not in t:
            continue
        if probe is not None:
            fm = re.search(r"REIAU de la punctul din (\S+)", t)
            if fm is None or fm.group(1).endswith("punct-proba.ck") != probe:
                continue
        m = re.search(r"^in lucru: test-placa .*?(--lot-513 .*?) \(testul pe placa", t, re.M)
        if m:
            return stamp, m.group(1)
    return None


# R35-1 (e25-revizie-os, trecerea 35): the words that change neither the board's arch nor any argument of
# gpu_i14.rs ckpt_513_signature nor its suffixes (adunare, marit, loturi diferite, ferestre pachet, bucati, dupa bucati,
# amprenta datelor): on the board the arch is train::M513 whatever `--p-impaturit` says (its arch branch is SIMULARE
# only), and `--zone-comune --greutati-o-data --fara-zone-moarte` already resumed the A2 checkpoint on the board (L3-B,
# ciclu-auto-20261226-0447, written without them).
NOT_IN_SIG = ("--nefinit-unde", "--garda-scara", "--p-impaturit", "--zone-comune", "--greutati-o-data", "--fara-zone-moarte")


def sig_words(row):
    """R30-1: the row without the words that are not in the checkpoint's signature (gpu_i14.rs ckpt_513_signature):
    `--nefinit-unde`, `--scara-513 S` (R12-2) and `--garda-scara` (P6-616: the guard's S goes into the checkpoint as its
    own key `scara`, GG-4, not into the signature)."""
    ws = row.split()
    out = []
    i = 0
    while i < len(ws):
        # R40-2 (trecerea 40): `--garda-creste N` (P6-633, the guard's own key) and `--din-deoparte N` (P6-634, which
        # file is read) are not in the signature either; both take a number.
        if ws[i] in ("--scara-513", "--garda-creste", "--din-deoparte"):
            i += 2
            continue
        if ws[i] not in NOT_IN_SIG:
            out.append(ws[i])
        i += 1
    return " ".join(out)


def before_k5_report(hub, until):
    """R35-2: the stamp of the newest report whose run looked at punct.ck (not punct-proba.ck), when that run found it
    without the data fingerprint (R14-1's row); None when the newest such report resumed or wrote a fingerprinted point."""
    for stamp, path in reversed(report_names(hub, until)):
        with open(path, encoding="utf-8", errors="replace") as f:
            t = f.read()
        if "punct-513/punct.ck" not in t:
            continue
        if "fara amprenta datelor (scris inainte de K5)" in t:
            return stamp
        if "REIAU de la punctul din /disk/antrenare/punct-513/punct.ck" in t:
            return None
        if "punct de control dupa pasul" in t and "punct-proba.ck" not in t:
            return None
    return None


def tail(row):
    i = row.find("--lot-513 ")
    return row[i:] if i >= 0 else row


# ------------------------------------------------------------------ main

def main(argv):
    hub = osrepo = pe = until = None
    ceas = ore = reia = None
    punct = True
    keep_copy = False  # R35-5 / R36-3: `antrenare punct-deoparte` after the first `antrenare punct-513`
    acord = None  # T47-3: the step of `antrenare punct-nou <pas>`
    forma = None  # T73-1: `antrenare verifica-pachet --forma LxE` first (RO72-1, P6-703)
    allow = []
    wants = []
    i = 0
    while i < len(argv):
        a = argv[i]
        val = argv[i + 1] if i + 1 < len(argv) else None
        if a in ("-h", "--help"):
            print(__doc__)
            return 0
        if a in ("--hub", "--os", "--pe", "--ceas", "--ore-max", "--reia", "--raport-pana", "--permite", "--acord-nou", "--verifica-pachet"):
            if val is None:
                die("%s cere o valoare" % a)
            if a == "--hub":
                hub = val
            elif a == "--os":
                osrepo = val
            elif a == "--pe":
                pe = val
            elif a == "--ceas":
                ceas = val
            elif a == "--ore-max":
                ore = val
            elif a == "--reia":
                reia = val
            elif a == "--raport-pana":
                if not re.fullmatch(r"\d{8}-\d{4}", val):
                    die("--raport-pana AAAAMMZZ-HHMM")
                until = val
            elif a == "--acord-nou":
                if not val.isdigit() or int(val) <= 0:
                    die("--acord-nou cere pasul punctului (un numar > 0), de ex. --acord-nou 117064 (T47-3)")
                acord = int(val)
            elif a == "--verifica-pachet":
                if not re.fullmatch(r"[1-9][0-9]*x[1-9][0-9]*", val):
                    die("--verifica-pachet cere forma straturi x latime, de ex. --verifica-pachet 16x768 (T73-1)")
                forma = val
            else:
                allow.append(val)
            i += 2
            continue
        if a == "--fara-punct":
            punct = False
            i += 1
            continue
        if a == "--pastreaza":
            keep_copy = True
            i += 1
            continue
        # R27-1: a label may carry a dash, `3c7a01a:Z-R3` (R24-1 reads `(Z-R3)` in the request); before, it was refused here.
        m = re.fullmatch(r"([0-9a-f]{7,40}(?:#[1-9])?)(?::([A-Za-z0-9,-]+))?", a)
        if not m:
            die("argument necunoscut: %s" % a)
        wants.append((m.group(1), [x for x in (m.group(2) or "").split(",") if x]))
        i += 1
    if not hub or not osrepo or not wants:
        print(__doc__)
        return 2
    for x, name in ((ceas, "--ceas"), (ore, "--ore-max"), (reia, "--reia")):
        if x is not None and not x.isdigit():
            die("%s cere un numar" % name)

    refused = []
    notes = []
    # 1. the rows, letter for letter
    rows, clocks = [], set()
    print("proba: cererile din hub (%s)" % git(hub, "rev-parse", "--short=9", "HEAD").stdout.decode().strip())
    for c, labels in wants:
        ver, req = find_request(hub, c)
        have = rows_of(req)
        clocks.update(clock_of(req))
        title = re.search(r"\*\*(.+?)\*\*", req)
        print("  %s (din %s la %s): %s" % (c[:7], STATE, ver, title.group(1) if title else "?"))
        for p in re.findall(r"\(([^()]*pachet[^()]*)\)", req)[:2]:
            print("    cererea spune despre pachet: (%s)" % " ".join(p.split())[:160])
        if not have:
            die("cererea %s nu are niciun rand `test-placa ...` (proba fara lista: nimic de facut aici)" % c[:7])
        names = [l for l, _ in have]
        pick = labels or names
        for l in pick:
            got = [r for ll, r in have if ll == l]
            if not got:
                die("cererea %s nu are randul (%s); are: %s" % (c[:7], l, ", ".join("(%s)" % n for n in names)))
            rows.append(("%s:%s" % (c.partition("#")[0][:7] + (("#" + c.partition("#")[2]) if "#" in c else ""), l), got[0]))
    # 2. the clock
    if len(clocks) > 1:
        refused.append("cererile cer ceasuri diferite: %s" % ", ".join("ceas " + x for x in sorted(clocks)))
    if clocks:
        rc = sorted(clocks)[0]
        if ceas is not None and ceas != rc:
            refused.append("--ceas %s, dar cererea cere `ceas %s`" % (ceas, rc))
        ceas = rc
    if ceas is None:
        die("nicio cerere nu spune `ceas N`: da --ceas N")

    pe = pe or wants[-1][0].partition("#")[0]
    full, tree = os_sources(osrepo, pe)
    print("proba: regulile listei din versiunea de pe stick %s (ciclu.rs, auto.rs, verifica-rand.py de acolo)" % full[:9])
    max_min = const(tree, "kernel/src/shell/auto.rs", "MAX_MINUTES")
    max_boards = const(tree, "kernel/src/shell/ciclu.rs", "MAX_BOARD_TESTS")
    short = const(tree, "kernel/src/shell/ciclu.rs", "TRAIN_513_STEPS_SHORT", 4000)
    ore_max = const(tree, "kernel/src/shell/urgenta.rs", "ORE_MAX_MAX", 168)
    max_res = const(tree, "kernel/src/shell/reluare.rs", "MAX_RESUMES", 5)
    no_ckpt_max = const(tree, "kernel/src/shell/ciclu.rs", "TRAIN_513_STEPS_NO_CKPT_MAX", 26000)

    # 3. the list
    settings = ["ceas %s" % ceas]
    if not 1 <= int(ceas) <= max_min:
        refused.append("`ceas %s`: minute intre 1 si %d (altfel OS-ul pune ceasul implicit)" % (ceas, max_min))
    longs = [r for _, r in rows if re.search(r"--pasi-513 (\d+)", r) and int(re.search(r"--pasi-513 (\d+)", r).group(1)) > short]
    if ore is not None:
        settings.append("ore-max %s" % ore)
        if not 1 <= int(ore) <= ore_max:
            refused.append("`ore-max %s`: ore intre 1 si %d" % (ore, ore_max))
    elif longs:
        refused.append("randul are peste %d pasi: OS-ul cere `ore-max N` in lista (da --ore-max N)" % short)
    if reia is not None:
        settings.append("reia %s" % reia)
        if not 1 <= int(reia) <= max_res:
            refused.append("`reia %s`: intre 1 si %d" % (reia, max_res))
    commands = [r for _, r in rows]
    if punct and commands:
        commands = ["antrenare punct-513"] + ([KEEP] if keep_copy else []) + commands + ["antrenare punct-513"]
    elif keep_copy:
        commands = [KEEP] + commands
    # T47-3 (e25-revizie-os, trecerea 47): the agreement always names the step. A bare `antrenare punct-nou` on a second
    # start of the night's list (after an `ore-max` cut) agrees to the night's own checkpoint (a patch phase's end counts as
    # a run's end, `antrenare_model513::run_end`; a cut that wrote its model too), and the `--faza-bucati` row then starts
    # again from step 1 (`reluare::row_phase`: agreed = new run): the night's work lost. With the step it is refused there.
    ACORD = "antrenare punct-nou"
    if acord is not None:
        at = next((i for i, c in enumerate(commands) if c.startswith("test-placa")), None)
        if at is None:
            refused.append("--acord-nou: lista nu are niciun rand `test-placa` inaintea caruia sa stea acordul")
        else:
            # T48-1 (trecerea 48): a probe (<= TRAIN_513_STEPS_NO_CKPT_MAX steps) writes punct-proba.ck and never passes
            # `ckpt_513_guard` (gpu_i14.rs: `if probe { ... punct.ck neatins }`), so it never uses the agreement: it would stay
            # on disk, valid for punct.ck, and the first row of a later list that writes punct.ck would take it (a 12-layer
            # row of night A2's signature would start from step 1: `ckpt_513_row_done` and `row_phase` read agreed = new run).
            def writes_ck(c):
                ws = c.split()
                if not c.startswith("test-placa") or "--pasi-513" not in ws or "--nefinit-unde" in ws:
                    return False
                try:
                    return int(ws[ws.index("--pasi-513") + 1]) > no_ckpt_max
                except (ValueError, IndexError):
                    return False
            if not any(writes_ck(c) for c in commands[at:]):
                refused.append("--acord-nou %d: niciun rand de dupa acord nu scrie punct.ck (o proba de <= %d pasi scrie punct-proba.ck si nu foloseste acordul): acordul ar ramane pe disc pentru punctul %d si l-ar folosi primul rand care scrie punct.ck dintr-o lista de mai tarziu (T48-1); pune acordul doar in lista noptii" % (acord, no_ckpt_max, acord))
            commands = commands[:at] + ["%s %d" % (ACORD, acord)] + commands[at:]
            allow.append(ACORD)
            notes.append("`%s %d` (T47-3): acordul se scrie doar daca punct.ck e chiar la pasul %d; la o a doua pornire a aceleiasi liste punct.ck e al noptii (alt pas): REFUZAT, nimic scris, randul isi reia punctul (P6-623). Fara pas (`%s` gol) a doua pornire ar putea porni noaptea de la pasul 1" % (ACORD, acord, acord, ACORD))
    if any(c == ACORD for c in commands) and ACORD in allow:
        refused.append("`%s` fara pas: la a doua pornire a listei ar da acordul pentru punctul noptii insesi (capatul fazei pe bucati sau o taiere cu model scris) si randul `--faza-bucati` ar porni de la pasul 1; scrie-l cu pasul: --acord-nou <pas> (T47-3)" % ACORD)
    # R36-3 (trecerea 36): the OS session took R35-5 as `antrenare punct-deoparte` (P6-627, auto.rs list) + the point's
    # acceptance with that copy (P6-628, `ckpt_513_kept_before_k5` in gpu_i14.rs). The word alone (f27fa26) copies but the
    # night row is still refused; both are needed.
    has_word = git_grep(osrepo, full, '["antrenare", "punct-deoparte"]', "kernel/src/shell/auto.rs")
    has_take = git_grep(osrepo, full, "fn ckpt_513_kept_before_k5", "kernel/src/drivers/gpu_i14.rs")
    has_keep = has_word and has_take
    if acord is not None and not git_grep(osrepo, full, '["antrenare", "punct-nou", pas]', "kernel/src/shell/auto.rs"):
        refused.append("`antrenare punct-nou <pas>` (P6-623) nu exista in OS-ul de pe stick (%s): lista ar fi refuzata la citire (T47-3)" % full[:9])
    if keep_copy and not has_word:
        refused.append("`%s` (R35-5, P6-627) nu exista in OS-ul de pe stick (%s): lista ar fi refuzata la citire" % (KEEP, full[:9]))
    # T49-1 (e25-revizie-os, trecerea 49): a row that writes punct.ck needs the stick's OS to have the checkpoint's guards:
    # T46-2 (P6-645 fe56b61: a row of another number of layers does not write over punct.ck without the list's agreement;
    # before it, a model next to the point was enough, so the 16-layer night would lose m / v of 117.064 without a word) and
    # T47-3 (P6-647 1bf21e7: the end of the patch phase is not a run's end). A4 ran on cand-857j = bdca408, which has neither.
    def writes_ck_row(c):
        ws = c.split()
        if not c.startswith("test-placa") or "--pasi-513" not in ws or "--nefinit-unde" in ws:
            return False
        try:
            return int(ws[ws.index("--pasi-513") + 1]) > no_ckpt_max
        except (ValueError, IndexError):
            return False
    if any(writes_ck_row(c) for c in commands):
        lacks = []
        if not git_grep(osrepo, full, "fn ckpt_513_sig_layers", "kernel/src/drivers/gpu_i14.rs"):
            lacks.append("T46-2 (P6-645 fe56b61)")
        if not git_grep(osrepo, full, "CKPT_513_AT_PHASE_END => Some(false)", "kernel/src/shell/antrenare_model513.rs"):
            lacks.append("T47-3 (P6-647 1bf21e7)")
        if lacks and "garda-veche" in allow:
            notes.append("PERMIS DE MANA: OS-ul de pe stick (%s) n-are %s, iar lista are un rand care scrie punct.ck (T49-1)" % (full[:9], " si ".join(lacks)))
        elif lacks:
            refused.append("OS-ul de pe stick (%s) n-are %s, iar lista are un rand care scrie punct.ck: fara T46-2 un rand de alta forma (16 straturi) scrie peste punct.ck 117.064 fara acord (m / v pierdute), fara T47-3 capatul fazei pe bucati e luat drept capat de rulare; pune un candidat care le are (de ex. cand-857m = f3d94d4) (T49-1)" % (full[:9], " si ".join(lacks)))
    # T73-1 (e25-revizie-os, trecerea 73): RO72-1 as P6-703 (c00fdea): the package check first. On an OS without P6-703
    # the row is not on the automatic list's allow-list (REFUZAT, the list goes on) and nothing holds the night rows back.
    VERIFY = "antrenare verifica-pachet"
    if forma is not None:
        has_verify = (git_grep(osrepo, full, '["antrenare", "verifica-pachet", ..]', "kernel/src/shell/auto.rs")
                      and git_grep(osrepo, full, "LIST_REFUSED", "kernel/src/shell/auto.rs"))
        if not has_verify:
            refused.append("`%s --forma %s` (P6-703 c00fdea) nu e in OS-ul de pe stick (%s): randul ar fi REFUZAT, iar randurile noptii ar rula oricum, pe orice pachet (T73-1, RO72-1)" % (VERIFY, forma, full[:9]))
        if not any(" --start-pachet" in " " + c or " --ferestre-pachet" in " " + c for c in commands if c.startswith("test-placa")):
            notes.append("`%s`: niciun rand `test-placa` al listei nu citeste pachetul (`--start-pachet` / `--ferestre-pachet`): verdictul nu opreste nimic, doar se citeste in raport (T73-1)" % VERIFY)
        commands = ["%s --forma %s" % (VERIFY, forma)] + commands
        notes.append("`%s --forma %s` (RO72-1): in primul minut `...: BUN: pachetul se poate folosi pentru noapte`; altfel randurile care citesc pachetul scriu `NU A RULAT: pachetul noptii REFUZAT`, `punct-nou` nu scrie acordul, lista ESUAT. Randul real n-a spus inca BUN nicaieri pe un pachet adevarat de %s (QEMU: `--forma 2x16 --vocabular 64`): un refuz pe un pachet bun = noapte pierduta, nimic stricat (T73-1)" % (VERIFY, forma, forma))
    if any(c.startswith(VERIFY) for c in commands):
        at_v = next(i for i, c in enumerate(commands) if c.startswith(VERIFY))
        at_a = next((i for i, c in enumerate(commands) if c.startswith("antrenare punct-nou")), None)
        if at_a is not None and at_a < at_v:
            refused.append("`antrenare punct-nou` sta inaintea lui `%s`: acordul s-ar scrie inainte de verdict si ar ramane pe disc dupa un pachet REFUZAT, pentru prima lista de mai tarziu care scrie punct.ck (T73-2)" % VERIFY)
    lines = settings + commands
    boards = sum(1 for r in commands if r.startswith("test-placa"))
    if boards > max_boards:
        refused.append("lista are %d teste pe placa; OS-ul ruleaza cel mult %d intr-o pornire" % (boards, max_boards))

    # 4. stopped words
    for l in lines:
        for w, why in STOPPED:
            if (l == w or l.startswith(w + " ")) and w not in allow:
                refused.append("`%s`: cuvant oprit (%s)" % (l, why))
            elif (l == w or l.startswith(w + " ")):
                notes.append("PERMIS DE MANA: `%s` (%s)" % (l, why))
        ws = l.split()
        if "--punct-513" in ws and "--nefinit-unde" not in ws:
            if "--punct-513" in allow:
                notes.append("PERMIS DE MANA: `--punct-513` fara `--nefinit-unde` (randul scrie puncte de control pe disc)")
            else:
                refused.append("`%s`: `--punct-513` fara `--nefinit-unde` scrie puncte de control pe disc" % l[:60])
            # R31-2 (e25-revizie-os, trecerea 31): over TRAIN_513_PROBE_MAX steps the row is not a probe: its checkpoints go
            # to punct.ck itself (gpu_i14.rs ckpt_513_place / ckpt_513_path_for), the night's point. `--permite --punct-513`
            # does not lift this; only `--permite punct.ck` (a decision of the centre that the night's point may go).
            try:
                n_steps = int(ws[ws.index("--pasi-513") + 1])
            except (ValueError, IndexError):
                n_steps = None
            # R35-2 (e25-revizie-os, trecerea 35): a writing run (no `--nefinit-unde`) never takes a checkpoint from before
            # K5 (gpu_i14.rs ckpt_513_find: `before_k5_ok` = nf_where); a `--faza-bucati` row on the token phase is then
            # REFUSED before its first step (the `after_k > 0` branch), so the night's row cannot resume such a point.
            if n_steps is not None and n_steps > no_ckpt_max and "--faza-bucati" in ws:
                k5 = before_k5_report(hub, until)
                if k5 is not None and keep_copy and has_keep:
                    notes.append("punctul de pe disc e fara amprenta (raportul %s): randul il reia doar cu copia intreaga facuta de `%s` inaintea lui (R35-5, P6-628); primul lui punct inlocuieste punct.ck, copia ramane in /disk/antrenare/deoparte/punct-513-pas<N>.ck (R35-2)" % (k5, KEEP))
                elif k5 is not None:
                    refused.append("`%s`: punctul de pe disc e fara amprenta datelor (K5; raportul %s: `PRIMIT DOAR pentru --nefinit-unde`): un rand care scrie puncte NU il reia; pe placa: `trecerea la simboluri (P6-519 pasul 4) REFUZATA inainte de primul pas`, nimic trimis (R35-2)" % (l[:60], k5))
            if n_steps is not None and n_steps > no_ckpt_max:
                if "punct.ck" in allow:
                    notes.append("PERMIS DE MANA: `--pasi-513 %d` > %d: NU e proba, punctele se scriu in punct.ck (R31-2)" % (n_steps, no_ckpt_max))
                else:
                    refused.append("`%s`: `--pasi-513 %d` > %d = NU e proba: punctele merg in /disk/antrenare/punct-513/punct.ck, punctul noptii (se pierde la primul punct cand e pe disc un acord `punct-nou` pentru el, sau cand modelul lui e scos langa el si randul are acelasi numar de straturi, ca la punctul 117.064 din 26 dec; de la P6-645 `fe56b61` un rand de alta forma e refuzat pe placa fara acord; altfel randul e refuzat pe placa: gpu_i14.rs ckpt_513_guard) (R31-2, T46-2)" % (l[:60], n_steps, no_ckpt_max))
    # R28-1 (e25-revizie-os, trecerea 28): `reia N` works only after a real cut; the list's `ceas N` never cuts a board test
    # that makes steps (auto.rs board_start pushes it to 20 min, gpu_i14.rs every step to 5 min ahead).
    if reia is not None and any(r.startswith("test-placa") and "--punct-513" in r.split() for r in commands):
        notes.append("`reia %s`: se reia doar dupa o taiere adevarata (curent, reset de mana); `ceas N` NU taie un test-placa care face pasi (fiecare test impinge ceasul la 20 min, fiecare pas la 5 min: auto.rs BOARD_TEST_MS, gpu_i14.rs STEP_SAFETY_MS)" % reia)
    # R29-1 (e25-revizie-os, trecerea 29): `ore-max N` past its hours is the level-1 stop (urgenta.rs stop_by_limit): the
    # run ends at its checkpoint, NOT marked finished (gpu_i14.rs urgent_stop), but the list is closed and renamed
    # (auto.rs close_for_emergency -> close_list: marker removed), so `reia N` never resumes it. The rest runs only from a
    # second list with exactly the same row (the run itself says `REIAU de la punctul ...`, not `== RELUARE`).
    if ore is not None:
        for r in commands:
            ws = r.split()
            if not (r.startswith("test-placa") and "--punct-513" in ws and "--pasi-513" in ws):
                continue
            try:
                steps = int(ws[ws.index("--pasi-513") + 1])
                every = max(1, int(ws[ws.index("--punct-513") + 1]))
            except (ValueError, IndexError):
                continue
            # The board, 25 Dec 14:39 (c579448): ~0.27 s a step at 12 x 768, lot 6 x 4; ~54 s a checkpoint of 1,121 MiB;
            # ~5 min before the first step. An estimate only: the point is whether the limit falls inside the row.
            # R30-2: a `--nefinit-unde` row writes no checkpoint (gpu_i14.rs ckpt_at: `!nf_where`), so no checkpoint time,
            # and the cut leaves nothing to resume: a second list starts again from the checkpoint the row resumed from.
            nf = "--nefinit-unde" in ws
            # T46-1 (e25-revizie-os, trecerea 46): the speed depends on the shape and the phase (measured on the board):
            # 12 x 768 on tokens ~0.27 s a step (25 Dec), on patches ~0.0885 (P626, 26 Dec); 16 x 768 (`--mareste-16`) on
            # patches ~0.1147 (A3, 27 Dec 18:53), on tokens ~0.3495 (I16, 27 Dec 00:19); a checkpoint of 1,121 MiB ~54 s,
            # of 1,446 MiB (16 layers) ~60 s; ~5 min (12) / ~6,5 min (16) before the first step. A `--faza-bucati` row
            # that starts at step 1 (no `--nefinit-unde`, no `--din-deoparte`) is on patches for the phase's 7,296 s of clock.
            big = "--mareste-16" in ws
            tok_s, pat_s, ck_s, pre = (0.3495, 0.1147, 60.0, 390) if big else (0.27, 0.0885, 54.0, 300)
            ck = 0.0 if nf else ck_s / every
            from_one = "--faza-bucati" in ws and not nf and "--din-deoparte" not in ws
            left = int(ore) * 3600 - pre
            phase_steps = int(PATCH_PHASE_S / (pat_s + ck)) if from_one else 0
            if from_one and steps <= phase_steps:
                per_step, cut_at = pat_s + ck, int(left / (pat_s + ck))
            elif from_one:
                per_step = None
                after = left - PATCH_PHASE_S
                cut_at = int(left / (pat_s + ck)) if after <= 0 else phase_steps + int(after / (tok_s + ck))
            else:
                per_step, cut_at = tok_s + ck, int(left / (tok_s + ck))
            cut_at = max(0, cut_at)
            secs = (steps * per_step if per_step is not None else PATCH_PHASE_S + (steps - phase_steps) * (tok_s + ck)) + pre
            if secs > int(ore) * 3600 and from_one:
                notes.append("socoteala taierii (T46-1): %s, de la pasul 1: ~%.4f s pe pas pe bucati%s + %.0f s la fiecare punct de %d pasi, ~%d s inainte de pasul 1; lista ar avea nevoie de ~%d min, `ore-max %s` = %d min; marja ~%d min (estimare dupa probele de pe placa, nu masurata pe acest rand)"
                             % ("16 x 768" if big else "12 x 768", pat_s, "" if steps <= phase_steps else " (apoi ~%.4f pe simboluri)" % tok_s, ck_s, every, pre, secs / 60, ore, int(ore) * 60, (secs - int(ore) * 3600) / 60))
            if secs > int(ore) * 3600 and nf:
                notes.append("`ore-max %s` va TAIA randul `%s...` dupa ~%d pasi (numarati de la pasul de pornire; la un rand reluat, de la punct; pe placa, 25 dec, proba (b): 88.000 -> 97.927 intr-o ora) (oprirea de urgenta nivelul 1, lista INCHISA si redenumita); cu `--nefinit-unde` NU se scrie niciun punct de control: pe disc ramane punctul de la care s-a reluat, iar o a doua lista ar porni iar de la el, nu de unde s-a oprit; ultimul `antrenare punct-513` din lista nu ruleaza (R29-1, R30-2)"
                             % (ore, r[:40], cut_at))
            elif secs > int(ore) * 3600:
                notes.append("`ore-max %s` va TAIA randul `%s...` pe la pasul ~%d din %d (oprirea de urgenta nivelul 1: punctul de control scris, lista INCHISA si redenumita, repornire); `reia N` nu-l reia: restul ruleaza doar dintr-o a doua lista cu ACELASI rand, litera cu litera (raportul spune `REIAU de la punctul ... dupa pasul K`, nu `== RELUARE`) (R29-1)"
                             % (ore, r[:40], cut_at, steps))
    if reia is not None and any("--nefinit-unde" in r.split() for r in commands):
        notes.append("`reia %s` cu `--nefinit-unde`: dupa o pana de curent proba se reia din acelasi punct (nimic scris), de cel mult %s ori" % (reia, reia))

    # 5. each row by the kernel's code
    judged = check_rows(tree, [l for l in commands])
    for (lab, r) in rows:
        ok, why = judged.get(r, (False, "nu a fost judecat"))
        print("  %-12s %s" % (lab, "PRIMIT de ciclu.rs" if ok else "REFUZAT de ciclu.rs: " + why[:300]))
        if not ok:
            refused.append("(%s) refuzat de ciclu.rs la %s: %s" % (lab, full[:9], why[:300]))
    if punct and commands and not judged.get("antrenare punct-513", (False,))[0]:
        refused.append("`antrenare punct-513` nu e pe lista alba la %s" % full[:9])
    if forma is not None:
        vrow = "antrenare verifica-pachet --forma %s" % forma
        ok, why = judged.get(vrow, (False, "nu a fost judecat"))
        print("  %-12s %s" % ("verifica", "PRIMIT de verifica-rand.py" if ok else "REFUZAT de verifica-rand.py: " + why[:300]))
        if not ok:
            refused.append("`%s` refuzat de verifica-rand.py la %s: %s (T73-1)" % (vrow, full[:9], why[:300]))

    # 6. the package on the disk
    pk = package_on_disk(hub, until)
    needs = [(lab, package_need(r)) for lab, r in rows if package_need(r)]
    if needs:
        if pk is None:
            refused.append("niciun raport din hub nu spune ce pachet e pe disc: verifica-l cu mana inainte")
        else:
            stamp, path, k, start, newer = pk
            kind = "faza pe bucati" + (" (K = %d)" % k[2] if k[2] else "") + (" %s" % k[3] if k[3] else "") if k[0] == "bucati" else "fara faza pe bucati"
            print("proba: pachetul de pe disc dupa raportul %s: reteta %s, %s, start_f32 %s..." % (os.path.relpath(path, hub), k[1], kind, start))
            if newer:
                refused.append("rapoarte mai noi (%s) au `antrenare copiaza-pachet`: pachetul poate fi altul, verifica-l" % ", ".join(newer))
            for lab, need in needs:
                if need == "fara" and k[0] == "bucati":
                    refused.append("(%s): `--ferestre-pachet` fara `--faza-bucati` cere un pachet FARA faza pe bucati; pe disc reteta %s are faza pe bucati: randul va fi REFUZAT pe placa (`NU A RULAT`, nimic trimis)" % (lab, k[1]))
                if need == "bucati" and k[0] == "fara":
                    refused.append("(%s): `--faza-bucati` cere un pachet CU faza pe bucati; pe disc reteta %s nu are: randul va fi REFUZAT pe placa" % (lab, k[1]))

    # 6a. R40-1 (e25-revizie-os, trecerea 40): on 18126e15 a `--faza-bucati ... --nefinit-unde --din-deoparte N` row reads
    # its phase from punct.ck (row_phase_513), not from the copy: with punct.ck = another run, finished (117.064, at its
    # budget), the phase is "patches", the signature is not the copy's, and the row is refused before its first step.
    fixed_aside = git_grep(osrepo, full, "aside_path(path, from_aside)", "kernel/src/drivers/gpu_i14.rs")
    for lab, r in rows:
        ws = r.split()
        if "--din-deoparte" in ws and "--faza-bucati" in ws and not fixed_aside:
            refused.append("(%s): `--din-deoparte` cu `--faza-bucati` pe %s: faza se citeste din punct.ck, nu din copie (row_phase_513); cu punct.ck al altei rulari, terminata, randul va fi REFUZAT pe placa inainte de primul pas, nimic scris (R40-1; reparatia in reparatii-5/R40-1)" % (lab, full[:9]))

    # 6b. R10-1 (e25-revizie-os, RUNDA-5 trecerea 10): a `--nefinit-unde` row must be the cut row word for word + the word,
    # else it starts from step 1 (the probe lost) or moves the `punct-nou` agreement.
    for lab, r in rows:
        ws = r.split()
        if "--nefinit-unde" not in ws or "--punct-513" not in ws:
            continue
        try:
            probe = int(ws[ws.index("--pasi-513") + 1]) <= no_ckpt_max
        except (ValueError, IndexError):
            probe = None
        cut = resumed_row(hub, until, probe)
        # R12-2 / R30-1: the words that are not in the checkpoint's signature are taken off both rows before comparing.
        mine = tail(sig_words(r))
        if cut is not None:
            cut = (cut[0], tail(sig_words(cut[1])))
        if cut is None:
            refused.append("(%s): niciun raport din hub nu arata randul reluat din punct (`REIAU de la punctul`): nu pot spune daca semnatura e a punctului" % lab)
        elif cut[1] != mine:
            refused.append("(%s): fara `--nefinit-unde`, coada randului (`%s`) nu e cea a randului reluat in %s (`%s`): semnatura punctului difera, proba porneste de la pasul 1 sau muta acordul (R10-1)" % (lab, mine, cut[0], cut[1]))
        else:
            print("proba: (%s) = randul reluat in raportul %s + `--nefinit-unde` (coada de la `--lot-513`, R10-1)" % (lab, cut[0]))

    # 7. print
    text = "".join(l + "\n" for l in lines)
    data = text.encode("utf-8")
    print()
    print("----- teste.txt (inceput; sfarsit de rand LF) -----")
    sys.stdout.write(text)
    print("----- teste.txt (sfarsit): %d octeti, sha256 %s -----" % (len(data), hashlib.sha256(data).hexdigest()))
    for n in dict.fromkeys(notes):  # R35-4: one line per note (a row with two notes printed them twice)
        print("NOTA: " + n)
    print()
    print("De verificat cu mana, in acelasi pas cu scrierea pe stick:")
    print("  [ ] versiunea de pe stick (D:\\VERSIUNE) = %s" % full[:7])
    print("  [ ] laboratorul LIBER (laborator-ocupat.txt) si niciun job Kronos `in_lucru` (plan/coada.md al lui Kronos)")
    print("  [ ] randul din registru (DECIZII.md / placa/COADA.md) scris, cu aprobarea care il acopera")
    print("  [ ] teste.txt recitit de pe stick: aceiasi %d octeti si acelasi sha256" % len(data))
    if acord is not None:
        print("  [ ] pasul %d = pasul lui punct.ck din ultimul `antrenare punct-513` (si \"da\"-ul lui Adrian pentru pierderea lui m / v, T46-2)" % acord)
    if needs:
        print("  [ ] pachetul de pe disc e cel de mai sus (niciun `copiaza-pachet` de la ultimul raport din hub)")
    if refused:
        print()
        print("REFUZAT (%d):" % len(refused))
        for r in refused:
            print("  - " + r)
        return 1
    print()
    print("GATA: lista e buna dupa regulile de mai sus.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
