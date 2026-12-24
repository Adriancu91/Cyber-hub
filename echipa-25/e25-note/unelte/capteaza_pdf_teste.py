"""e25-note, runda R5 (2): rulează testele lui `examene/r4/program/test_r4.py` (neschimbate) cu `pdftext.citeste_pdf`
învelit, ca să păstreze fiecare PDF citit și textul (sau oprirea) lui; scrie un .tsv ca `fa_vectori_pdf.py`
(nume, pdf hex, T|N|E, text hex). PDF-urile sunt cele scrise de teste (inventate de ele), nu subiecte.

    python3.12 -I unelte/capteaza_pdf_teste.py <dosarul examene/ din hub> <iesire.tsv>
"""
import io
import sys
import unittest
from pathlib import Path

prog = Path(sys.argv[1]).resolve() / "r4" / "program"
sys.path.insert(0, str(prog))
import pdftext  # noqa: E402

prinse = []
orig = pdftext.citeste_pdf


def invelit(cale):
    b = Path(cale).read_bytes()
    try:
        t = orig(cale)
        prinse.append((b, "T", t))
        return t
    except pdftext.PdfNecitit as e:
        prinse.append((b, "N", str(e)))
        raise
    except Exception as e:
        prinse.append((b, "E", type(e).__name__))
        raise


pdftext.citeste_pdf = invelit
import test_r4  # noqa: E402

if hasattr(test_r4, "citeste_pdf"):            # dacă testele au importat numele direct
    test_r4.citeste_pdf = invelit
r = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(unittest.defaultTestLoader.loadTestsFromModule(test_r4))
print("teste:", r.testsRun, "greșeli:", len(r.failures), "erori:", len(r.errors))
vazute = set()
linii = []
for k, (b, fel, t) in enumerate(prinse):
    if b in vazute:
        continue
    vazute.add(b)
    linii.append(f"test-{k:03d}\t{b.hex()}\t{fel}\t{t.encode('utf-8').hex()}")
Path(sys.argv[2]).write_text("\n".join(linii) + "\n", encoding="ascii")
print(len(linii), "PDF-uri diferite")
