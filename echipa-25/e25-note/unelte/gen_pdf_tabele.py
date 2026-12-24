"""e25-note, runda R5 (2): scrie `pdf_text_r4/src/tabele.rs` din `pdftext.py` (importat neschimbat) și din Python 3.12:
`_GLIFE`, `_CIFRE`, `_SYMBOL`, `_PAD`, cp1252 (`bytes([c]).decode("cp1252", "replace")`) și `str.isspace()`.

    python3.12 -I unelte/gen_pdf_tabele.py <dosarul examene/ din hub> pdf_text_r4/src/tabele.rs
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "r4" / "program"))
import pdftext  # noqa: E402

assert sys.version_info[:2] == (3, 12)


def rs(s: str) -> str:
    return '"' + "".join(c if c.isalnum() and ord(c) < 128 or c in " .,:;()=+/%?!-_'[]#&*<>|{}~^`@$" else f"\\u{{{ord(c):x}}}" for c in s) + '"'


o = ["//! Tabele scrise de `unelte/gen_pdf_tabele.py` din `examene/r4/program/pdftext.py` și din Python 3.12 (nu le schimba de mână).", ""]
o.append("/// `_GLIFE` din pdftext.py, sortat după nume.")
o.append("pub const GLIFE: &[(&str, &str)] = &[")
for k in sorted(pdftext._GLIFE):
    o.append(f"    ({rs(k)}, {rs(pdftext._GLIFE[k])}),")
o.append("];")
o.append("/// `_CIFRE`.")
o.append("pub const CIFRE: &[&str] = &[" + ", ".join(rs(x) for x in pdftext._CIFRE) + "];")
o.append("/// `_SYMBOL`: (cod, text), sortat după cod.")
o.append("pub const SYMBOL: &[(u8, &str)] = &[")
for k in sorted(pdftext._SYMBOL):
    o.append(f"    ({k}, {rs(pdftext._SYMBOL[k])}),")
o.append("];")
o.append("/// `_PAD`.")
o.append("pub const PAD: [u8; 32] = [" + ", ".join(str(b) for b in pdftext._PAD) + "];")
o.append("/// `bytes([c]).decode(\"cp1252\", errors=\"replace\")` pentru c = 0x80..=0x9F (restul: același punct de cod).")
o.append("pub const CP1252: [char; 32] = [" + ", ".join("'" + rs(bytes([c]).decode("cp1252", "replace"))[1:-1] + "'" for c in range(0x80, 0xA0)) + "];")
sp = [c for c in range(0x110000) if chr(c).isspace()]
o.append("/// Punctele de cod pentru care `str.isspace()` e adevărat.")
o.append("pub const SPATII: &[u32] = &[" + ", ".join(hex(c) for c in sp) + "];")
assert all(bytes([c]).decode("cp1252", "replace") == chr(c) for c in list(range(0x80)) + list(range(0xA0, 0x100)))
Path(sys.argv[2]).write_text("\n".join(o) + "\n", encoding="utf-8")
print(len(pdftext._GLIFE), len(pdftext._SYMBOL), len(sp))
