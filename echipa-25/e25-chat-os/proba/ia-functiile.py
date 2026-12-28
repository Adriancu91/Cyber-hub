#!/usr/bin/env python3
"""Takes functions out of the patched kronos.rs, as they are, into luat.rs (included by the t_*.rs tests).
Usage: ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs [function | CONSTANT ...]   (no names = the ones of diff 01)"""
import re
import sys

FUNCTIONS = ["history_turns", "read_text", "write_new", "export_text", "export_name", "export_history"]  # + "append" from diff 06 on (see OPTIONAL)
OPTIONAL = ["append"]
CONSTS = ["ASK_Q", "ASK_A", "OUT_Q", "OUT_A", "OUT_MAX"]


def function(src, name):
    at = re.search(r"\n *(pub )?fn %s\(" % name, src).start() + 1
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
CONSTS += [a for a in sys.argv[3:] if a.isupper()]
FUNCTIONS = [a for a in sys.argv[3:] if not a.isupper()] or FUNCTIONS
if not [a for a in sys.argv[3:] if not a.isupper()]:
    FUNCTIONS += [f for f in OPTIONAL if re.search(r"\n *(pub )?fn %s\(" % f, src)]
parts = [const(src, c) for c in CONSTS] + [function(src, f) for f in FUNCTIONS]
open(sys.argv[2], "w", encoding="utf-8").write("\n\n".join(parts) + "\n")
print("luat.rs: %d constante, %d functii" % (len(CONSTS), len(FUNCTIONS)))
