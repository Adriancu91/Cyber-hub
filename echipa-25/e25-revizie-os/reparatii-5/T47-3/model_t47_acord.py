#!/usr/bin/env python3
"""T47-3 (e25-revizie-os, trecerea 47): the second start of a night list with a bare `antrenare punct-nou`.

A model on the processor of four OS functions, rewritten by us from reading OS `main` 6ec7e3ed (no OS code copied):
  run_end, punct_nou_at   kernel/src/shell/antrenare_model513.rs r. 602-610, 635-690
  row_phase               kernel/src/shell/reluare.rs r. 90-110
  the start of a `--faza-bucati` row: row_phase_513 + ckpt_513_find + ckpt_513_row_done + ckpt_513_guard
                          kernel/src/drivers/gpu_i14.rs r. 23593-23624, 23742-23790, 18544-18612, 23487-23525
`fix=True` = the same functions with reparatie.diff. Prints one line per case; exit 0 = every case as expected.
"""
import sys

PHASE_END = "faza pe bucati incheiata"
BUDGET = "buget"
PATCH = "v16 straturi 16; pasi 170000; bucati 4"   # the night's patch-phase signature (shortened)
TOKEN = "v16 straturi 16; pasi 170000; dupa bucati 4"  # its token-phase signature
OLD = "v16 straturi 12; pasi 170000; dupa bucati 4"     # the 12-layer night 2 (117.064)


def run_end(ck, fix):
    if ck["oprit"] == PHASE_END and fix:
        return False
    if ck["oprit"] is not None:
        return True
    return ck["pas"] >= ck["pasi"]


def punct_nou(disk, step, fix):
    ck = disk["punct"]
    if step is not None and step != ck["pas"]:
        return "REFUZAT (alt pas)"
    end = run_end(ck, fix)
    model_out = ck["model"]
    if fix:
        refuse = (not end) and step is None
    else:
        refuse = (not end) and (not model_out) and step is None
    if refuse:
        return "REFUZAT (P6-623)"
    disk["acord"] = (ck["pas"], ck["sig"])
    return "ACORD"


def agreed(disk):
    ck = disk["punct"]
    return disk["acord"] == (ck["pas"], ck["sig"])


def row_phase(ck, agreed_):
    if ck is None:
        return "bucati"
    if agreed_:
        return "bucati"  # a new run
    if ck["oprit"] == PHASE_END:
        return "simboluri"
    if ck["sig"].endswith("dupa bucati 4") and ck["oprit"] is None and 0 < ck["pas"] < ck["pasi"]:
        return "simboluri"
    return "bucati"


def start_row(disk):
    """What the `--faza-bucati` row of the night does at its start: 'REIA <phase> <step>' / 'PASUL 1' / 'REFUZAT'."""
    ck = disk["punct"]
    phase = row_phase(ck, agreed(disk))
    sig = PATCH if phase == "bucati" else TOKEN
    # ckpt_513_find
    from_patches = ck["oprit"] == PHASE_END and ck["sig"] == PATCH and sig == TOKEN
    if ck["sig"] == sig or from_patches:
        if 0 < ck["pas"] < ck["pasi"] and ck["oprit"] != BUDGET and not (ck["oprit"] == PHASE_END and not from_patches):
            return "REIA %s %d" % (phase, ck["pas"])
    # row_done (P6-519 step 5)
    if phase == "bucati" and ck["sig"] == TOKEN and not agreed(disk):
        return "REFUZAT (ambele faze gata)"
    # ckpt_513_guard (with T46-2)
    same_shape = ck["sig"].split(";")[0] == sig.split(";")[0]
    if ck["model"] and same_shape:
        return "PASUL 1 (peste punctul %d: modelul lui e scos)" % ck["pas"]
    if agreed(disk):
        disk["acord"] = None
        return "PASUL 1 (peste punctul %d: acordul folosit)" % ck["pas"]
    return "REFUZAT (paza)"


def second_start(ck, list_step, fix):
    """The same night list started again: `antrenare punct-nou [<step>]`, then the row."""
    disk = {"punct": dict(ck), "acord": None}
    said = punct_nou(disk, list_step, fix)
    return said, start_row(disk)


def main():
    cases = [
        # (name, checkpoint on the disk at the second start, step in the list, what must happen with the fix)
        ("capatul fazei pe bucati", {"sig": PATCH, "pas": 70000, "pasi": 170000, "oprit": PHASE_END, "model": False}, None, "REIA simboluri"),
        ("taiere ore-max pe simboluri, model scris", {"sig": TOKEN, "pas": 90000, "pasi": 170000, "oprit": None, "model": True}, None, "REIA simboluri"),
        ("taiere ore-max pe bucati, model scris", {"sig": PATCH, "pas": 30000, "pasi": 170000, "oprit": None, "model": True}, None, "REIA bucati"),
        ("lista cu pasul 117064, capatul fazei", {"sig": PATCH, "pas": 70000, "pasi": 170000, "oprit": PHASE_END, "model": False}, 117064, "REIA simboluri"),
        ("lista cu pasul 117064, taiere pe simboluri", {"sig": TOKEN, "pas": 90000, "pasi": 170000, "oprit": None, "model": True}, 117064, "REIA simboluri"),
    ]
    bad_today, bad_fix = 0, 0
    for name, ck, step, want in cases:
        for fix in (False, True):
            said, did = second_start(ck, step, fix)
            ok = did.startswith(want)
            tag = "cu reparatia" if fix else "azi        "
            print("%-46s %s: punct-nou -> %-17s rand -> %-40s %s" % (name, tag, said, did, "BINE" if ok else "PIERDE NOAPTEA"))
            if not ok:
                if fix:
                    bad_fix += 1
                else:
                    bad_today += 1
    # The first start must still work: punct.ck = 117.064 of 12 layers (at the budget, model out).
    first = {"punct": {"sig": OLD, "pas": 117064, "pasi": 170000, "oprit": BUDGET, "model": True}, "acord": None}
    for step in (None, 117064):
        for fix in (False, True):
            d = {"punct": dict(first["punct"]), "acord": None}
            said = punct_nou(d, step, fix)
            did = start_row(d)
            ok = said == "ACORD" and did.startswith("PASUL 1 (peste punctul 117064: acordul folosit)")
            print("%-46s %s: punct-nou -> %-17s rand -> %-40s %s" % ("prima pornire, pasul %s" % step, "cu reparatia" if fix else "azi        ", said, did, "BINE" if ok else "GRESIT"))
            if not ok:
                bad_fix += 1
    print("azi: %d din %d cazuri pierd noaptea; cu reparatia: %d gresite" % (bad_today, len(cases), bad_fix))
    return 0 if bad_fix == 0 and bad_today > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
