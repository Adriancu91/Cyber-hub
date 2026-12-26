#!/usr/bin/env python3
"""R36-2 (e25-revizie-os, trecerea 36): the start of a writing #513 run after a power cut between the two renames of a
checkpoint rewrite. A model on the CPU of the logic in OS `bffcfc24` (written by us, from reading the code):
  bucati::commit_new  (kernel/src/fs/bucati.rs 177-199): path -> path.vechi; path.nou -> path; flush; remove path.vechi
  bucati::recover     (bucati.rs 215-256): .vechi without path -> renamed back; .nou left -> removed (path whole)
  punct_control::head (punct_control.rs 602): reads path only, no recover
  row_phase_513       (gpu_i14.rs 23426): head(path) fails -> "niciun punct de control" -> the patch phase, from step 1
  ckpt_513_find       (gpu_i14.rs 23563): head(path) fails -> "niciun punct pe disc"; ckpt_513_guard: no point -> start
  save_inner          (punct_control.rs 330-339): recover(path) first, then the safe rewrite of the new checkpoint
The disk is a dict name -> (step). fix=True adds `recover(path)` before the phase is read and before the lookup.
"""
import sys

P = "punct.ck"


def recover(d):
    if P + ".vechi" in d:
        if P in d:
            del d[P + ".vechi"]
        else:
            d[P] = d.pop(P + ".vechi")
    if P + ".nou" in d:
        del d[P + ".nou"]


def save(d, step):
    recover(d)
    d[P + ".nou"] = step
    if P in d:
        d[P + ".vechi"] = d.pop(P)
    d[P] = d.pop(P + ".nou")
    del_old = P + ".vechi"
    if del_old in d:
        del d[del_old]


def cut_between_renames(d, step):
    """The night writes the checkpoint after `step`; the power goes after the first rename."""
    recover(d)
    d[P + ".nou"] = step
    d[P + ".vechi"] = d.pop(P)


def start(d, fix, every=4000):
    """A second start of the same list: the row looks for its checkpoint, then runs to its first checkpoint."""
    if fix:
        recover(d)
    if P in d:
        first = d[P] + every
        how = "REIAU de la %d" % d[P]
    else:
        first = every
        how = "pornesc de la pasul 1"
    save(d, first)  # the run's first checkpoint
    return how, d[P]


def case(fix):
    d = {P: 92000}  # the night's point after 92.000 (88.000 is aside in deoparte/)
    cut_between_renames(d, 96000)  # cut while writing 96.000
    left = sorted(d)
    how, after = start(d, fix)
    return left, how, after


ok = True
for fix in (False, True):
    left, how, after = case(fix)
    good = how.startswith("REIAU") and after == 96000
    print("%s  %s: pe disc dupa taiere %s -> %s; primul punct scris: pasul %d" % (
        "TRECE" if good else "PICA ", "cu reparatia" if fix else "codul de azi", left, how, after))
    if fix and not good:
        ok = False
    if not fix and good:
        ok = False  # the test must fail on today's code
print("R36-2: " + ("asteptat: pica pe codul de azi, trece cu reparatia" if ok else "NEASTEPTAT"))
sys.exit(0 if ok else 1)
