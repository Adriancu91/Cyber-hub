"""Scrie src/tabele_cod.rs: semnul Unicode al octeților 0x80–0xFF în cp1252, cp1250 și ISO-8859-2 (0 = nedefinit).
Din tabelele codecurilor Python (care urmează fișierele de potrivire publicate de Unicode)."""
import sys
def tab(cod):
    r = []
    for b in range(0x80, 0x100):
        try:
            r.append(ord(bytes([b]).decode(cod)))
        except UnicodeDecodeError:
            r.append(0)
    return r
out = ["// Generat de unelte/gen_tabele_cod.py (Python %s). Nu se scrie de mână." % sys.version.split()[0], ""]
for nume, cod in (("CP1252", "cp1252"), ("CP1250", "cp1250"), ("LATIN2", "iso8859-2")):
    t = tab(cod)
    out.append("pub const %s: [u16; 128] = [" % nume)
    for i in range(0, 128, 8):
        out.append("    " + ", ".join("0x%04X" % x for x in t[i:i + 8]) + ",")
    out.append("];")
    out.append("")
open(sys.argv[1], "w").write("\n".join(out))
