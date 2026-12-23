"""Scrie tabelul `EXTRA` din `pachet_kronos/src/rex.rs`: literele care, la `re.IGNORECASE`, se potrivesc și cu alte
litere decât forma lor mică (`re._casefix._EXTRA_CASES` din Python 3.12.3; date Unicode, nu cod).

    python3.12 -I tabel_rex.py
"""
import re._casefix as c

intrari = [f"(0x{k:x}, &[{', '.join(f'0x{x:x}' for x in v)}])" for k, v in sorted(c._EXTRA_CASES.items())]
print(f"static EXTRA: [(u32, &[u32]); {len(intrari)}] = [")
print("    " + ", ".join(intrari) + ",")
print("];")
