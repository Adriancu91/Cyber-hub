"""e25-note, runda R5 (2): vectorii de probă pentru `pdf_text_r4` (textul „propriu” al lui `pdftext.py`).

Face, cu `random.Random(<sămânța>)`, PDF-uri MICI scrise de programul de aici (cuvinte inventate, fără nicio legătură cu
subiectele): text simplu, două coloane, diacritice prin `/Differences` și prin ToUnicode, fonturi Type0 pe 2 octeți (cu
`bfchar`, `bfrange`, liste), fontul Symbol, lățimi (`/Widths`, `/W`, `MissingWidth`), `Tc` `Tw` `Tz` `Ts` `TL` `TJ` `'` `"`,
`q`/`Q` cu `Tf` înăuntru, rotiri, exponenți, obiecte `/Form` (și unele în altele), imagini în flux (`BI … ID … EI`), fluxuri
Flate (cu predictor PNG, tăiate, stricate), ASCIIHex, filtre necunoscute, fluxuri de obiecte, arbori de pagini cu
`Resources` moștenit, pagini fără arbore, pagini goale, criptare RC4 (R2, R3, R4) și AES (refuzată); plus variante
stricate la întâmplare (octeți schimbați, jetoane aruncate în conținut). Pe fiecare rulează `citeste_pdf` ADEVĂRAT
(`examene/r4/program/pdftext.py`, importat neschimbat) și scrie ce a ieșit: textul sau oprirea (`PdfNecitit` + mesajul,
ori numele excepției). Fișierul: un caz pe rând, `nume<TAB>pdf hex<TAB>T|N|E<TAB>text / mesaj (UTF-8, hex)`.

    python3.12 -I vectori/fa_vectori_pdf.py <dosarul examene/ din hub> vectori/pdf_r4.tsv [sămânța] [câte] [stricat]
(în hub: 3636 × 600, cu felurile „ciudățenii” de la proba de mutație; probele nesalvate: 3737 × 2000 și 3939 × 3000 `stricat`)
"""
from __future__ import annotations

import hashlib
import random
import sys
import tempfile
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "r4" / "program"))
import pdftext  # noqa: E402

IESIRE = Path(sys.argv[2])
SAMANTA = int(sys.argv[3]) if len(sys.argv) > 3 else 3636
CATE = int(sys.argv[4]) if len(sys.argv) > 4 else 600
R = random.Random(SAMANTA)

CUVINTE = ["ana", "are", "mere", "școală", "țară", "înger", "câine", "pâine", "ăsta", "Ștefan", "Țepeș", "Ăla", "Îndemn",
           "Âți", "x", "y", "2", "13", "3,5", "=", "(a+b)", "„citat”", "–", "—", "…", "°", "×", "÷", "%", "!", "?", "'", "\"",
           "zero", "una", "cât", "fără", "măr", "ştiu", "ţara", "ÎNCEPUT", "SFÂRȘIT", "A", "b)", "c.", "I.", "II.", "1.",
           "fi", "fl", "€", "‰", "œ", "Ÿ", "ß", "é", "ü", "þÿĀ"]


def text(a=1, b=6) -> str:
    return " ".join(R.choice(CUVINTE) for _ in range(R.randint(a, b)))


# ---------------------------------------------------------------- fonturile de probă
class FontProba:
    """Un font din PDF-ul de probă: dicționarul lui (fără număr) și cum se scrie un text cu el."""

    def __init__(self, fel: str, pdf: "Pdf"):
        self.fel = fel
        self.doi = False
        self.harta: dict[str, bytes] = {}
        if fel == "simplu":                         # cp1252 (fără /Encoding sau WinAnsi)
            enc = R.choice(["", "/Encoding /WinAnsiEncoding ", ""])
            w = self._latimi_simple()
            self.dic = f"<< /Type /Font /Subtype /Type1 /BaseFont /{R.choice(['Helvetica', 'Times-Roman', 'Arial'])} {enc}{w}>>"
            for c in range(32, 256):
                ch = bytes([c]).decode("cp1252", "replace")
                if ch != "\ufffd" and ch not in self.harta:
                    self.harta[ch] = bytes([c])
        elif fel == "dif":                          # /Differences cu nume de glife
            nume = [("scommaaccent", "ș"), ("tcommaaccent", "ț"), ("abreve", "ă"), ("acircumflex", "â"),
                    ("icircumflex", "î"), ("Scommaaccent", "Ș"), ("Tcommaaccent", "Ț"), ("Abreve", "Ă"),
                    ("Icircumflex", "Î"), ("Acircumflex", "Â"), ("scedilla", "ş"), ("tcedilla", "ţ"),
                    ("quotedblbase", "„"), ("quotedblright", "”"), ("endash", "–"), ("emdash", "—"), ("ellipsis", "…"),
                    ("uni0219", "ș"), ("uni021B", "ț"), ("u00E9", "é"), ("uni00660069", "fi"), ("degree", "°"),
                    ("multiply", "×"), ("five", "5"), ("seven", "7"), ("Q", "Q"), ("eacute", None), ("fi", None),
                    ("a.sc", None), ("uniD7FF", "\ud7ff")]
            R.shuffle(nume)
            cod = R.choice([128, 160, 1, 200])
            dif = [str(cod)]
            self.harta = {}
            for c in range(32, 127):
                self.harta[chr(c)] = bytes([c])
            for n, ch in nume[:R.randint(8, len(nume))]:
                if cod > 255:
                    break
                dif.append("/" + n)
                if ch is not None:
                    self.harta[ch] = bytes([cod])
                cod += 1
            w = self._latimi_simple()
            self.dic = (f"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman /Encoding << /Type /Encoding "
                        f"{R.choice(['', '/BaseEncoding /WinAnsiEncoding '])}/Differences [{' '.join(dif)}] >> {w}>>")
        elif fel == "symbol":
            base = R.choice(["Symbol", "ABCDEF+Symbol", "SymbolMT", "Symbol,Bold", "XSymbol"])
            enc = R.choice(["", "", "/Encoding << /Differences [65 /alpha] >> ", "/Encoding << /BaseEncoding /WinAnsiEncoding >> "])
            self.dic = f"<< /Type /Font /Subtype /Type1 /BaseFont /{base} {enc}>>"
            for c in range(32, 127):
                self.harta[chr(c)] = bytes([c])
        elif fel == "tu1":                          # font simplu cu ToUnicode pe 1 octet
            car = sorted(set("".join(CUVINTE) + " "))
            R.shuffle(car)
            car = car[:R.randint(20, 60)]
            perechi = []
            cifre = R.choice([2, 2, 2, 4])          # 4 cifre la un font simplu: Python îl citește pe 2 octeți
            self.doi = cifre == 4
            for k, ch in enumerate(car):
                c = 33 + k
                self.harta[ch] = c.to_bytes(cifre // 2, "big")
                perechi.append((c, ch))
            cmap = self._cmap(perechi, cifre)
            ref = pdf.add_flux(cmap, comprima=R.random() < 0.5)
            self.dic = f"<< /Type /Font /Subtype /TrueType /BaseFont /ABCDEF+Arial /ToUnicode {ref} 0 R {self._latimi_simple()}>>"
        else:                                       # Type0 pe 2 octeți
            self.doi = True
            car = sorted(set("".join(CUVINTE) + " "))
            R.shuffle(car)
            perechi = []
            for k, ch in enumerate(car):
                c = R.choice([1, 0x100, 0x20]) + k if k == 0 else perechi[-1][0] + R.choice([1, 1, 1, 2, 7])
                self.harta[ch] = c.to_bytes(2, "big")
                perechi.append((c, ch))
            if R.random() < 0.3:                    # ligatură: un cod → două litere
                c = perechi[-1][0] + 1
                self.harta["fl"] = c.to_bytes(2, "big")
                perechi.append((c, "fl"))
            cmap = self._cmap(perechi, 4)
            ref = pdf.add_flux(cmap, comprima=R.random() < 0.5)
            w = ""
            if R.random() < 0.7:
                el = []
                for c, _ in perechi[:R.randint(1, len(perechi))]:
                    if R.random() < 0.5:
                        el.append(f"{c} [{R.randint(200, 900)} {R.randint(200, 900)}]")
                    else:
                        el.append(f"{c} {c + R.randint(0, 3)} {R.choice([500, 333.5, 0, 1000])}")
                w = f"/W [{' '.join(el)}] "
            dw = R.choice(["", "/DW 500 ", "/DW 0 ", "/DW 1000 "])
            desc = pdf.add(f"<< /Type /Font /Subtype /CIDFontType2 /BaseFont /ABCDEF+Calibri {dw}{w}"
                           f"/CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> >>")
            self.dic = (f"<< /Type /Font /Subtype /Type0 /BaseFont /ABCDEF+Calibri /Encoding /Identity-H "
                        f"/DescendantFonts [{desc} 0 R] /ToUnicode {ref} 0 R >>")

    def _latimi_simple(self) -> str:
        x = R.random()
        if x < 0.4:
            return ""
        first = R.choice([32, 0, 65])
        n = R.randint(1, 120)
        ws = " ".join(str(R.choice([250, 278, 500, 556, 611, 722, 0, 333.3])) for _ in range(n))
        md = R.choice(["", "", "/FontDescriptor << /MissingWidth 400 >> ", "/FontDescriptor << /MissingWidth 0 >> "])
        return f"/FirstChar {first} /LastChar {first + n - 1} /Widths [{ws}] {md}"

    def _cmap(self, perechi, cifre) -> bytes:
        """Un CMap ToUnicode cu blocuri bfchar și bfrange amestecate (destinații UTF-16BE)."""
        def u(ch: str) -> str:
            return ch.encode("utf-16-be").hex().upper()
        linii = ["/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap", "1 begincodespacerange",
                 f"<{'0' * cifre}> <{'F' * cifre}>", "endcodespacerange"]
        k = 0
        while k < len(perechi):
            n = R.randint(1, 12)
            bucata = perechi[k:k + n]
            k += n
            # o rundă de coduri consecutive cu litere consecutive → bfrange cu <…>; altfel bfrange cu listă sau bfchar
            if len(bucata) > 1 and R.random() < 0.4:
                a, b = bucata[0][0], bucata[-1][0]
                if b - a + 1 == len(bucata):
                    linii.append(f"1 beginbfrange\n<{a:0{cifre}X}> <{b:0{cifre}X}> [{' '.join('<' + u(ch) + '>' for _, ch in bucata)}]\nendbfrange")
                    continue
            if len(bucata) == 1 and len(bucata[0][1]) == 1 and R.random() < 0.3:
                c, ch = bucata[0]
                linii.append(f"1 beginbfrange\n<{c:0{cifre}X}> <{c:0{cifre}X}> <{u(ch)}>\nendbfrange")
                continue
            linii.append(f"{len(bucata)} beginbfchar")
            for c, ch in bucata:
                linii.append(f"<{c:0{cifre}X}> <{u(ch)}>")
            linii.append("endbfchar")
        if R.random() < 0.5:                       # bfrange cu transport: <00FE> + 2 = <0100>
            c0 = perechi[-1][0] + 1
            if c0 + 2 < 16 ** cifre:
                linii.append(f"1 beginbfrange\n<{c0:0{cifre}X}> <{c0 + 2:0{cifre}X}> <00FE>\nendbfrange")
                for k, ch in enumerate("þÿĀ"):
                    self.harta[ch] = (c0 + k).to_bytes(cifre // 2, "big")
        linii += ["endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"]
        return "\n".join(linii).encode()

    def scrie(self, t: str) -> bytes:
        o = b""
        i = 0
        while i < len(t):
            if t[i:i + 2] in self.harta and len(t[i:i + 2]) == 2:
                o += self.harta[t[i:i + 2]]
                i += 2
                continue
            o += self.harta.get(t[i], b"")
            i += 1
        return o


def sir_pdf(b: bytes) -> bytes:
    """Un șir PDF: hex sau literal (cu escape-uri)."""
    if R.random() < 0.3:
        return b"<" + b.hex().encode() + b">"
    o = b"("
    for c in b:
        ch = bytes([c])
        if ch in b"()\\":
            o += b"\\" + ch
        elif c < 32 or c > 126:
            o += (b"\\%03o" % c) if R.random() < 0.5 else ch if ch not in b"\r" else b"\\r"
        else:
            o += ch
    return o + b")"


# ---------------------------------------------------------------- PDF-ul
class Pdf:
    def __init__(self):
        self.ob: list[tuple[bytes, bytes | None, dict]] = []

    def add(self, dic: str | bytes, flux: bytes | None = None, **extra) -> int:
        self.ob.append((dic.encode("latin-1") if isinstance(dic, str) else dic, flux, extra))
        return len(self.ob)

    def add_flux(self, date: bytes, comprima=False, extra_dic: str = "") -> int:
        if comprima:
            z = zlib.compress(date, R.choice([1, 6, 9]))
            return self.add(f"<< /Length {len(z)} /Filter /FlateDecode {extra_dic}>>", z)
        return self.add(f"<< /Length {len(date)} {extra_dic}>>", date)

    def construieste(self, root: int, trailer_extra: str = "", cripteaza=None) -> bytes:
        o = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n")
        poz = []
        for k, (dic, flux, _x) in enumerate(self.ob, 1):
            poz.append(len(o))
            if flux is not None and cripteaza is not None:
                flux = cripteaza(k, flux)
            o += f"{k} 0 obj\n".encode() + dic
            if flux is not None:
                o += b"\nstream" + R.choice([b"\n", b"\r\n", b"\n"]) + flux + R.choice([b"\nendstream", b"\r\nendstream", b"endstream"])
            o += b"\nendobj\n"
        x = len(o)
        o += f"xref\n0 {len(self.ob) + 1}\n0000000000 65535 f \n".encode()
        for p in poz:
            o += f"{p:010d} 00000 n \n".encode()
        o += f"trailer\n<< /Size {len(self.ob) + 1} /Root {root} 0 R {trailer_extra}>>\nstartxref\n{x}\n%%EOF\n".encode()
        return bytes(o)


# ---------------------------------------------------------------- conținutul paginilor
def continut(fonturi: list[tuple[str, FontProba]], forme: list[str], fel: str) -> bytes:
    """Fluxul de conținut al unei pagini: rânduri de text cu operatorii lui pdftext."""
    o: list[bytes] = []
    if fel == "gol":
        return R.choice([b"", b"q Q", b"0 0 m 100 100 l S"])
    y = R.randint(600, 800)
    coloane = [R.randint(40, 80)] if fel != "doua_coloane" else [R.randint(40, 60), R.randint(300, 330)]
    for _ in range(R.randint(1, 8)):
        if R.random() < 0.15:
            o.append(b"q " + f"{R.choice([1, 0.5, 2])} 0 0 {R.choice([1, 0.5, 2])} {R.randint(0, 20)} {R.randint(0, 20)} cm".encode())
        for x0 in coloane:
            nf, f = R.choice(fonturi)
            m = R.choice([9, 10, 11, 12, 14, 8.5, 24])
            o.append(b"BT")
            o.append(f"/{nf} {m} Tf".encode())
            if R.random() < 0.1:
                o.append(f"{R.choice([0, 1, 2])} 0 0 {R.choice([1, -1])} {x0} {y} Tm".encode() if R.random() < 0.3 else
                         f"0.7071 0.7071 -0.7071 0.7071 {x0} {y} Tm".encode())
            else:
                o.append(f"{x0} {y} Td".encode())
            for _r in range(R.randint(1, 3)):
                t = text()
                b = f.scrie(t)
                x = R.random()
                if x < 0.1:
                    o.append(f"{R.choice([0, 0.5, -0.3, 1])} Tc".encode())
                elif x < 0.2:
                    o.append(f"{R.choice([0, 2, 5, -1])} Tw".encode())
                elif x < 0.25:
                    o.append(f"{R.choice([100, 80, 120, 50])} Tz".encode())
                elif x < 0.3:
                    o.append(f"{R.choice([0, 3, -2, 6])} Ts".encode())
                op = R.random()
                if op < 0.5:
                    o.append(sir_pdf(b) + b" Tj")
                elif op < 0.8:
                    parti = []
                    for k in range(0, len(b), max(1, R.randint(1, 6) * (2 if f.doi else 1))):
                        parti.append(sir_pdf(b[k:k + max(1, R.randint(1, 6))] if not f.doi else b[k:k + 2 * R.randint(1, 3)]))
                        parti.append(str(R.choice([0, -50, 120, -300, -1000, 33.3, -250])).encode())
                    o.append(b"[" + b" ".join(parti) + b"] TJ")
                elif op < 0.9:
                    o.append(f"{m * 1.2:.1f} TL".encode() if R.random() < 0.5 else b"")
                    o.append(sir_pdf(b) + b" '")
                else:
                    o.append(f"{R.choice([0, 1])} {R.choice([0, 0.2])} ".encode() + sir_pdf(b) + b' "')
                if R.random() < 0.5:
                    o.append(f"0 {-m * 1.2:.2f} Td".encode() if R.random() < 0.6 else (f"{m * 1.3:.1f} TL T*".encode()))
                if R.random() < 0.1:                # exponent mic, ridicat
                    o.append(f"/{nf} {m * 0.6:.1f} Tf {m * 0.4:.1f} Ts".encode() + sir_pdf(f.scrie("2")) + b" Tj 0 Ts" +
                             f" /{nf} {m} Tf".encode())
            o.append(b"ET")
        if forme and R.random() < 0.3:
            o.append(f"q 1 0 0 1 {R.randint(0, 200)} {R.randint(0, 200)} cm /{R.choice(forme)} Do Q".encode())
        if R.random() < 0.1:
            img = bytes(R.randrange(256) for _ in range(R.randint(0, 40)))
            o.append(b"BI /W 4 /H 4 /BPC 8 /CS /G ID " + img + b" EI")
        if R.random() < 0.1:
            o.append(b"% un comentariu (cu paranteze\n")
        if o and o[0].startswith(b"q ") and R.random() < 0.8:
            o.append(b"Q")
        y -= R.randint(20, 90)
    return b"\n".join(o)


def strica_continut(c: bytes) -> bytes:
    """Jetoane aruncate în conținut: operatori fără operanzi, numere ciudate, paranteze, liste neînchise."""
    bucati = c.split(b" ")
    for _ in range(R.randint(1, 6)):
        x = R.choice([b"Tj", b"TJ", b"Tf", b"Td", b"Tm", b"]", b"[", b"<<", b">>", b"Q", b"q", b"cm", b"1.5.5", b"-.5", b".",
                      b"1_0", b"1e5", b"+3", b"true", b"null", b"/F9 12 Tf", b"(x) Tj", b"<4142> Tj", b"' ", b'"', b"Do",
                      b"/Fm9 Do", b"BT", b"ET", b"T*", b"Tz", b"0 Tz", b"{", b"}", b"/#5B", b"/#5D", b"99999999999 Tc",
                      b"BI", b"ID", b"EI", b"(\\", b"<zz>", b"%"])
        bucati.insert(R.randint(0, len(bucati)), x)
    return b" ".join(bucati)


# ---------------------------------------------------------------- criptarea (ca un scriitor de PDF, după algoritmii publici)
def cripteaza(pdf: Pdf, id0: bytes, r: int, lung_biti: int, aes: bool, parola_buna: bool, meta: bool):
    o = bytes(R.randrange(256) for _ in range(32))
    p = R.choice([-4, -3904, -1, 0xFFFFF0C0 - 2 ** 32])
    v = {2: 1 if lung_biti == 40 else 2, 3: 2, 4: 4}[r]
    lung = lung_biti // 8 if v >= 2 else 5
    h = hashlib.md5(pdftext._PAD + o + (p & 0xFFFFFFFF).to_bytes(4, "little") + id0)
    if r >= 4 and not meta:
        h.update(b"\xff\xff\xff\xff")
    cheie = h.digest()
    if r >= 3:
        for _ in range(50):
            cheie = hashlib.md5(cheie[:lung]).digest()
    cheie = cheie[:lung]
    if r == 2:
        u = pdftext.rc4(cheie, pdftext._PAD)
    else:
        x = pdftext.rc4(cheie, hashlib.md5(pdftext._PAD + id0).digest())
        for i in range(1, 20):
            x = pdftext.rc4(bytes(b ^ i for b in cheie), x)
        u = x + bytes(16)
    if not parola_buna:
        u = bytes([u[0] ^ 1]) + u[1:]
    cf = ""
    if r == 4:
        cfm = "/AESV2" if aes else "/V2"
        cf = f"/CF << /StdCF << /CFM {cfm} /Length 16 >> >> /StmF /StdCF /StrF /StdCF "
        if not meta:
            cf += "/EncryptMetadata false "
    enc = pdf.add(f"<< /Filter /Standard /V {v} /R {r} /Length {lung_biti} /P {p} ".encode() + b"/O <" + o.hex().encode() +
                  b"> /U <" + u.hex().encode() + b"> " + cf.encode() + b">>")

    def f(k, date):
        if k == enc:
            return date
        kk = hashlib.md5(cheie + k.to_bytes(3, "little") + b"\x00\x00").digest()[: min(len(cheie) + 5, 16)]
        return pdftext.rc4(kk, date)
    return enc, f


# ---------------------------------------------------------------- un caz
FELURI = (["simplu"] * 6 + ["doua_coloane"] * 4 + ["diacritice"] * 4 + ["tounicode"] * 5 + ["type0"] * 5 + ["symbol"] * 2 +
          ["gol", "fara_arbore", "mostenire", "forme", "forme", "imagini", "flate", "flate_taiat", "flate_stricat",
           "predictor", "hex", "filtru_necunoscut", "objstm", "objstm", "rc4", "rc4", "rc4", "aes", "parola", "nu_e_pdf",
           "fara_pagini", "fara_font", "control", "cmap_rau", "stricat_continut", "stricat_continut", "stricat_continut",
           "stricat_octeti", "stricat_octeti", "stricat_octeti", "lungime_rea", "mai_multe_fluxuri",
           "true_ref", "true_ref", "nume_R", "nume_R", "cheie_dubla", "cheie_dubla", "actualizare", "actualizare",
           "objstm_first_mare", "objstm_first_mare", "rc4_fara_lungime", "rc4_fara_lungime", "rc4_fara_lungime"])


STRICAT = len(sys.argv) > 5 and sys.argv[5] == "stricat"   # proba grea, nesalvată: doar fișiere stricate


def caz(i: int) -> tuple[str, bytes]:
    fel = R.choice(FELURI) if not STRICAT else R.choice(["stricat_octeti"] * 3 + ["stricat_continut", "flate_stricat"])
    pdf = Pdf()
    tipuri = {"simplu": ["simplu"], "doua_coloane": ["simplu", "tu1"], "diacritice": ["dif"], "tounicode": ["tu1"],
              "type0": ["type0"], "symbol": ["symbol", "simplu"]}.get(fel, ["simplu", "dif", "tu1", "type0", "symbol"])
    fonturi = []
    for k in range(R.randint(1, 3)):
        fp = FontProba(R.choice(tipuri), pdf)
        ref = pdf.add(fp.dic)
        if fel == "nume_R":
            ref = pdf.add(f"{ref} 0 /R")                 # Python îl citește ca referință (Nume „R” == "R")
        fonturi.append((f"F{k + 1}", fp, ref))
    forme = []
    res_forme = ""
    if fel in ("forme", "mai_multe_fluxuri") or R.random() < 0.15:
        for k in range(R.randint(1, 3)):
            nume = f"Fm{k + 1}"
            fp = [(n, f) for n, f, _r in fonturi]
            date = continut(fp, [], "simplu")
            if k > 0 and R.random() < 0.5:
                date += f"\n/Fm{k} Do".encode()
            if R.random() < 0.2:
                date += f"\n/Fm{k + 1} Do".encode()          # cerc: Python îl sare
            mat = R.choice(["", "/Matrix [1 0 0 1 0 0] ", "/Matrix [0.5 0 0 0.5 100 100] ", "/Matrix [1 0 0 1] ",
                            "/Matrix [1 0 0 1 (x) 0] "])
            own = R.random() < 0.4
            rf = (" /Resources << /Font << " + " ".join(f"/{n} {r} 0 R" for n, _f, r in fonturi) + " >> >>") if own else ""
            ref = pdf.add_flux(date, comprima=R.random() < 0.5, extra_dic=f"/Type /XObject /Subtype /Form /BBox [0 0 600 800] {mat}{rf} ")
            forme.append((nume, ref))
        res_forme = " /XObject << " + " ".join(f"/{n} {r} 0 R" for n, r in forme) + " /Im1 << /Subtype /Image >> >>"
    res = "<< /Font << " + " ".join(f"/{n} {r} 0 R" for n, _f, r in fonturi) + " >>" + res_forme + " >>"
    pagini = []
    continuturi: list[int] = []
    for _p in range(R.randint(1 if fel != "actualizare" else 2, 3)):
        fpl = [(n, f) for n, f, _r in fonturi]
        c = continut(fpl, [n for n, _r in forme], "gol" if (fel == "gol" or R.random() < 0.1) else
                     ("doua_coloane" if fel == "doua_coloane" else "simplu"))
        if fel == "fara_font":
            c = b"BT 50 700 Td (fara font \x81\x8d \xe9) Tj ET\n" + c
        if fel == "control":
            c += b"\nBT /F1 12 Tf 50 100 Td (a\x01\x02b\tc\x7f\x0cd) Tj ET"
        if fel == "stricat_continut":
            c = strica_continut(c)
        if fel == "rc4_fara_lungime":
            c += b"\nBT /F1 10 Tf 20 20 Td (z) Tj"
        if fel == "imagini":
            c = (b"BI /W 2 /H 2 ID \x00BI ID EI\xff EI\nBT /F1 10 Tf 10 10 Td (dupa) Tj ET\nXBI ID EI\n"
                 b"BT /F1 10 Tf 10 30 Td XBI (vizibil) Tj ID x EI ET\n" + c)
        filtre = ""
        if fel == "flate" or R.random() < 0.3:
            z = zlib.compress(c)
            ref = pdf.add(f"<< /Length {len(z)} /Filter /FlateDecode >>", z)
        elif fel == "flate_taiat":
            z = zlib.compress(c)[: R.randint(2, max(2, len(c) // 2))]
            ref = pdf.add(f"<< /Length {len(z)} /Filter [/FlateDecode] >>", z)
        elif fel == "flate_stricat":
            z = bytearray(zlib.compress(c))
            z[R.randrange(2, len(z))] ^= 1 << R.randrange(8)
            ref = pdf.add(f"<< /Length {len(z)} /Filter /Fl >>", bytes(z))
        elif fel == "hex":
            h = c.hex().encode()
            h = b" ".join(h[k:k + 60] for k in range(0, len(h), 60)) + b">"
            ref = pdf.add(f"<< /Length {len(h)} /Filter /ASCIIHexDecode >>", h)
        elif fel == "filtru_necunoscut":
            ref = pdf.add(f"<< /Length {len(c)} /Filter /{R.choice(['DCTDecode', 'LZWDecode', 'A85'])} >>", c)
        elif fel == "predictor":
            col = R.choice([1, 4, 7])
            linii = b""
            prev = bytes(col)
            for k in range(0, len(c), col):
                ln = c[k:k + col].ljust(col, b" ")
                tip = R.choice([0, 1, 2, 3, 4])
                enc = bytearray()
                for j in range(col):
                    a = ln[j - 1] if j else 0
                    b = prev[j]
                    cc = prev[j - 1] if j else 0
                    pr = {0: 0, 1: a, 2: b, 3: (a + b) // 2}.get(tip)
                    if tip == 4:
                        pa, pb, pc = abs(b - cc), abs(a - cc), abs(a + b - 2 * cc)
                        pr = a if pa <= pb and pa <= pc else b if pb <= pc else cc
                    enc.append((ln[j] - pr) & 0xFF)
                linii += bytes([tip]) + bytes(enc)
                prev = ln
            z = zlib.compress(linii)
            ref = pdf.add(f"<< /Length {len(z)} /Filter /FlateDecode /DecodeParms << /Predictor 12 /Columns {col} >> >>", z)
        elif fel == "lungime_rea":
            ref = pdf.add(f"<< /Length {R.choice([len(c) + 5, 3, -2, 0])} >>", c)
        else:
            ref = pdf.add(f"<< /Length {len(c)}{filtre} >>", c)
        continuturi.append(ref)
        if fel == "mai_multe_fluxuri":
            ref2 = pdf.add_flux(b"BT /F1 10 Tf 300 50 Td " + sir_pdf(fonturi[0][1].scrie(text())) + b" Tj ET")
            ref_c = R.choice([f"[{ref} 0 R {ref2} 0 R]", f"{pdf.add('[' + str(ref) + ' 0 R ' + str(ref2) + ' 0 R]')} 0 R"])
        elif fel == "true_ref":
            ref_c = f"[{ref} true R]"                     # Python: `true` e întreg → Ref({ref})
        else:
            ref_c = f"{ref} 0 R"
        if fel == "cheie_dubla":
            ref_c = f"999 0 R /Rotate 0 /Contents {ref_c}"  # cheia repetată: ultima valoare câștigă
        pagini.append(ref_c)
    # arborele de pagini
    n_pag = len(pdf.ob) + 1
    kids = []
    moste = fel == "mostenire"
    for k, ref_c in enumerate(pagini):
        r_pag = "" if moste else f" /Resources {res}"
        kids.append(pdf.add(f"<< /Type /Page /Parent {n_pag + len(pagini) + 0} 0 R /MediaBox [0 0 612 792] /Contents {ref_c}{r_pag} >>"))
    pages = pdf.add(f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)}"
                    f"{' /Resources ' + res if moste else ''} >>")
    if fel == "fara_arbore":
        root = pdf.add("<< /Type /Catalog >>")
    elif fel == "fara_pagini":
        root = pdf.add(f"<< /Type /Catalog /Pages {pages + 10} 0 R >>")
        for k in kids:
            d, f, x = pdf.ob[k - 1]
            pdf.ob[k - 1] = (d.replace(b"/Type /Page ", b"/Type /Pagina "), f, x)
    else:
        root = pdf.add(f"<< /Type /Catalog /Pages {pages} 0 R >>")
    if fel == "objstm":                              # o parte din obiecte (fonturile) mutate într-un flux de obiecte
        ids = [r for _n, _f, r in fonturi]
        corp = b""
        antet = []
        for r in ids:
            antet.append(f"{r} {len(corp)}")
            corp += pdf.ob[r - 1][0] + b"\n"
            pdf.ob[r - 1] = (b"null", None, {})
        a = " ".join(antet).encode() + b"\n"
        date = a + corp
        z = zlib.compress(date)
        pdf.add(f"<< /Type /ObjStm /N {len(ids)} /First {len(a)} /Length {len(z)} /Filter /FlateDecode >>", z)
        # obiectele vechi (null) trebuie să lipsească, altfel Python ține „null”: le scoatem din fișier
    if fel == "objstm_first_mare":                   # /First dincolo de date: Python cere un jeton în plus
        date = R.choice([b"77 0", b"77 0 5", b"77", b"77 0 "])
        pdf.add(f"<< /Type /ObjStm /N 1 /First {R.choice([100, len(date) + 1, len(date)])} /Length {len(date)} >>", date)
    trailer = ""
    crip = None
    if fel in ("rc4", "aes", "parola", "rc4_fara_lungime"):
        id0 = bytes(R.randrange(256) for _ in range(16))
        r = R.choice([2, 3, 4]) if fel == "rc4" else 4
        lb = R.choice([40, 128]) if r == 2 else R.choice([40, 128, 56])
        enc, crip = cripteaza(pdf, id0, r, lb if r != 4 else 128, fel == "aes", fel != "parola", R.random() < 0.7)
        trailer = f"/Encrypt {enc} 0 R /ID [<{id0.hex()}> <{id0.hex()}>] "
        if fel == "rc4_fara_lungime":                # /Length indirect: fluxul merge până la endstream, fără \n \r de la capăt
            for k in continuturi:
                d, f, x = pdf.ob[k - 1]
                if f is None or b"/Filter" in d:
                    continue
                for _ in range(3000):
                    if crip(k, f)[-1:] in (b"\n", b"\r"):
                        break
                    f = b" " + f
                pdf.ob[k - 1] = (b"<< /Length 999 0 R >>", f, x)
    b = pdf.construieste(root, trailer, crip)
    if fel == "objstm":
        for r in [r for _n, _f, r in fonturi]:
            b = b.replace(f"\n{r} 0 obj\nnull\nendobj\n".encode(), b"\n")
    if fel == "actualizare":
        n = len(pdf.ob)
        pg2 = n + 1
        cat_nou = n + 2
        kids2 = list(reversed(kids))
        b += (f"{cat_nou} 0 obj\n<< /Type /Catalog /Pages {pages} 0 R >>\nendobj\n"
              f"{pg2} 0 obj\n<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids2)}] /Count {len(kids2)} >>\nendobj\n"
              f"{root} 0 obj\n<< /Type /Catalog /Pages {pg2} 0 R >>\nendobj\n").encode()
    if fel == "nu_e_pdf":
        b = R.choice([b" " + b, b"%PDX" + b[4:], b""])
    if fel == "cmap_rau":
        b = b.replace(b"endbfchar", b"<0041> <004>\nendbfchar", 1) if b"endbfchar" in b else b
    if fel == "stricat_octeti":
        b = bytearray(b)
        for _ in range(R.randint(1, 8 if not STRICAT else 60)):
            x = R.random()
            k = R.randrange(len(b))
            if x < 0.6:
                b[k] = R.randrange(256)
            elif x < 0.8:
                del b[k:k + R.randint(1, 20)]
            else:
                b[k:k] = R.choice([b" ", b"(", b")", b"<", b">", b"[", b"]", b"/", b"%", b"\\", b"obj", b"endstream", b"0 R",
                                   b"<<", b">>", b"stream\n", b" 7 0 obj ", b"BI", b"EI", b"ID"])
        b = bytes(b)
    return f"pdf-{i:03d}-{fel}", b


def ruleaza(b: bytes) -> tuple[str, str]:
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as t:
        t.write(b)
    try:
        return "T", pdftext.citeste_pdf(Path(t.name))
    except pdftext.PdfNecitit as e:
        return "N", str(e)
    except Exception as e:  # noqa: BLE001
        return "E", type(e).__name__
    finally:
        Path(t.name).unlink()


def main() -> int:
    assert sys.version_info[:2] == (3, 12)
    linii = []
    feluri: dict = {}
    for i in range(CATE):
        nume, b = caz(i)
        k, t = ruleaza(b)
        try:
            th = t.encode("utf-8").hex()
        except UnicodeEncodeError:
            k, th = "S", ""                        # surogat singur în text: limită declarată
        linii.append(f"{nume}\t{b.hex()}\t{k}\t{th}")
        feluri[(nume.split("-", 2)[2], k)] = feluri.get((nume.split("-", 2)[2], k), 0) + 1
    parti = []
    bucata: list[str] = []
    marime = 0
    for ln in linii:
        if marime + len(ln) > 950_000 and bucata:
            parti.append(bucata)
            bucata, marime = [], 0
        bucata.append(ln)
        marime += len(ln) + 1
    parti.append(bucata)
    for k, p in enumerate(parti, 1):
        f = IESIRE.parent / f"{IESIRE.stem}_{k}{IESIRE.suffix}"
        f.write_text("\n".join(p) + "\n", encoding="ascii")
        print(f.name, f.stat().st_size, "octeți,", len(p), "cazuri")
    for k, v in sorted(feluri.items()):
        print(k, v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
