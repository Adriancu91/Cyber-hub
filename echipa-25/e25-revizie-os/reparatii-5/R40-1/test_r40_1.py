#!/usr/bin/env python3
"""R40-1 (e25-revizie-os): model, scris de noi, al drumului de la pornirea unui rand
`--faza-bucati ... --nefinit-unde --din-deoparte N` pe OS 18126e15 (P6-634/P6-635).
Functiile modelate: reluare::row_phase, gpu_i14::row_phase_513 (alegerea fisierului),
semnatura (doar cuvantul fazei), gpu_i14::ckpt_513_find (potrivirea semnaturii, R14-1).
Pica pe codul de azi (randul e REFUZAT), trece cu reparatia (REIAU din 88000)."""
import sys

AT_BUDGET, AT_PHASE_END = "buget", "capat-faza"
BASE = "reteta S230; 170000 pasi; lot 6; adunare 4; ferestre pachet"
FP = " | amprenta ferestre.bin f index.json i"   # amprenta K5 (P6-599)

def data_of(sig):                      # ckpt_guard::data_of
    return (sig.split(" | amprenta")[0],) if " | amprenta" in sig else None

def row_phase(point, steps, agreed):   # reluare.rs r. 90-109
    if point is None: return False
    sig, stopped, step = point
    if agreed: return False
    if stopped == AT_PHASE_END: return True
    d = data_of(sig); sig = d[0] if d else sig
    tokens = sig.rsplit("; ", 1)[-1].startswith("dupa bucati ")
    return tokens and stopped is None and 0 < step < steps

# discul dupa noaptea 2 (27 dec): punct.ck = 117064, oprit la buget, cu amprenta;
# copia deoparte = punctul A2 de la 88000, scris de cand-801k (fara amprenta), faza a doua.
DISK = {
    "/disk/antrenare/punct-513/punct.ck": (BASE + "; dupa bucati 4" + FP, AT_BUDGET, 117064),
    "/disk/antrenare/deoparte/punct-513-pas88000.ck": (BASE + "; dupa bucati 4", None, 88000),
}
WRITES = []

def aside_path(path, n):
    top = path.rsplit("/", 2)[0]
    return f"{top}/deoparte/punct-513-pas{n}.ck"

def row_phase_513(fixed, nf_where, from_aside, probe=False):
    path = "/disk/antrenare/punct-513/punct.ck"
    if fixed and not probe and from_aside > 0 and nf_where:
        path = aside_path(path, from_aside)
    return row_phase(DISK.get(path), 170000, agreed=False)

def ckpt_513_find(path, sig, steps, before_k5_ok):
    theirs, stopped, done = DISK[path]
    before_k5 = before_k5_ok and stopped is None and data_of(theirs) is None and \
        (data_of(sig) or ("",))[0] == theirs
    if not (theirs == sig or before_k5):
        return None, f"punctul de pe disc e al altui rand ({theirs})"
    if done == 0 or done >= steps: return None, "terminat"
    return done, "ok"

def start(fixed, from_aside=88000):
    nf_where = True
    tokens = row_phase_513(fixed, nf_where, from_aside)
    phase = "; dupa bucati 4" if tokens else "; bucati 4"   # after_k / patch_k (gpu_i14 r. 15419-15422)
    sig = BASE + phase + FP
    find = aside_path("/disk/antrenare/punct-513/punct.ck", from_aside)
    done, why = ckpt_513_find(find, sig, 170000, nf_where)
    if done is None:
        return f"REFUZAT inainte de primul pas (R10-1): {why}; faza aleasa: {'SIMBOLURI' if tokens else 'BUCATI'}"
    if done != from_aside: return "REFUZAT: alt pas"
    return f"REIAU de la {find} (dupa pasul {done}), faza pe SIMBOLURI, PRIMIT DOAR pentru --nefinit-unde"

ok = True
for fixed in (False, True):
    got = start(fixed)
    want_resume = got.startswith("REIAU")
    print(("reparat " if fixed else "azi    ") + ": " + got)
    if fixed != want_resume: ok = False
# nimic scris, pe niciun drum (modelul nu are scrieri; nucleul: nf_where inchide scrierile)
print("scrieri pe disc:", len(WRITES))
# fara --din-deoparte, reparatia nu schimba nimic (randul ia faza din punct.ck ca azi)
a = row_phase_513(False, True, 0); b = row_phase_513(True, True, 0)
print("fara --din-deoparte, aceeasi faza azi / reparat:", a == b); ok &= (a == b)
# fara --nefinit-unde, reparatia nu schimba nimic
a = row_phase_513(False, False, 88000); b = row_phase_513(True, False, 88000)
print("fara --nefinit-unde, aceeasi faza azi / reparat:", a == b); ok &= (a == b)
print("TRECE" if ok else "PICA (asteptat pe codul de azi: randul REFUZAT; reparat: REIAU)")
sys.exit(0 if ok else 1)
