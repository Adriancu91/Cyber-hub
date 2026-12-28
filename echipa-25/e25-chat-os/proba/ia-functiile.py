#!/usr/bin/env python3
"""Takes the functions of diff 01 out of the patched kronos.rs, as they are, into luat.rs (included by t_scoate.rs).
Usage: ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs"""
import sys

FUNCTIONS = ["history_turns", "read_text", "write_new", "export_text", "export_name", "export_history"]
CONSTS = ["ASK_Q", "ASK_A", "OUT_Q", "OUT_A", "OUT_MAX"]


def function(src, name):
    at = src.index("\nfn %s(" % name) + 1
    depth, i = 0, src.index("{", at)
    while True:
        depth += {"{": 1, "}": -1}.get(src[i], 0)
        i += 1
        if depth == 0:
            return src[at:i]


def const(src, name):
    at = src.index("\nconst %s:" % name) + 1
    return src[at:src.index("\n", at)]


src = open(sys.argv[1], encoding="utf-8").read()
parts = [const(src, c) for c in CONSTS] + [function(src, f) for f in FUNCTIONS]
open(sys.argv[2], "w", encoding="utf-8").write("\n\n".join(parts) + "\n")
print("luat.rs: %d constante, %d functii" % (len(CONSTS), len(FUNCTIONS)))
