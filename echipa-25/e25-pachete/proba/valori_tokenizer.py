"""Pasul 4: simbolurile scrise de tokenizerul Python al lui Kronos (`module/tokenizer_bpe.py`, neschimbat, regulile „ws”,
încărcat din cheia `tokenizer.bpe` a fișierului public `integrare/kronos/vectori/mic_f32.kgr`) pentru:
- textele de control din `format_greutati.md`;
- bucăți din textele proiectului (fișiere din hub și din depozitul Kronos, scrise de proiect; date de probă);
- 1.500 de șiruri la întâmplare din caractere grele (spații Unicode, semne combinate, cifre din alte alfabete, „²”, „_”,
  apostrofuri, „<|endoftext|>” întreg și tăiat, alte planuri Unicode).
Plus SHA-256 peste clasa fiecărui caracter Unicode (alnum / zecimal / spațiu), ca testul Rust să verifice tabelele.
Scrie ../pachet_kronos/tests/aur/tokenizer.jsonl și tokenizer_clase.txt.

    python3.12 -I valori_tokenizer.py <clona cyberspace> <rădăcina hub-ului>
"""
import hashlib
import json
import random
import struct
import sys
import unicodedata
from pathlib import Path

KRONOS = Path(sys.argv[1]).resolve()
HUB = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(KRONOS))
from module.tokenizer_bpe import TokenizerBPE  # noqa: E402


def text_kgr1(cale: Path, cheie: str) -> str:
    b = cale.read_bytes()
    _, n, _ = struct.unpack_from("<IQQ", b, 4)
    p = 24
    for _ in range(n):
        (l,) = struct.unpack_from("<Q", b, p)
        k = b[p + 8:p + 8 + l].decode()
        p += 8 + l
        (f,) = struct.unpack_from("<I", b, p)
        p += 4
        if f == 3:
            (l,) = struct.unpack_from("<Q", b, p)
            v = b[p + 8:p + 8 + l].decode()
            p += 8 + l
            if k == cheie:
                return v
        else:
            p += 8
    raise SystemExit("lipsește " + cheie)


d = json.loads(text_kgr1(HUB / "integrare/kronos/vectori/mic_f32.kgr", "tokenizer.bpe"))
tok = TokenizerBPE(d["imbinari"], d["speciale"], d["reguli"])
assert tok.marime == 16384

texte = ["Ana are mere.", "Capitala României este", "def suma(a, b):", "<|endoftext|>Ana", "991 07",
         "x  = 1234;\n\n  y", "l'are don't", "a\u0301", "", " ", "\n", "  \n", "_x_", "1234567", "١٢٣٤", "x²+½",
         "they'll we've you're I'm it's he'd", "'S 'LL", "<|endoftext|><|endoftext|>", "<|endof<|endoftext|>text|>"]
for cale in [HUB / "integrare/kronos/PACHET_OS.md", HUB / "integrare/kronos/format_greutati.md",
             KRONOS / "unelte/pachet_os.py", KRONOS / "module/tokenizer_bpe.py"]:
    t = cale.read_text(encoding="utf-8")
    texte += [t[i:i + 3000] for i in range(0, min(len(t), 15000), 3000)]

POOL = (list(" \t\n\r\x0b\x0c\x1c\x1d\x1e\x1f\x85\xa0\u1680\u2000\u2005\u200a\u2028\u2029\u202f\u205f\u3000\u200b")
        + list("aZ09_'sdmtlvre.,;:!?()[]{}<|>-+=*/\\\"#@$%^&~`") + list("ăâîșțşţÁÉ") + ["\u0301", "\u0327"]
        + list("αβΩжЯ中文字日本") + list("٣٤۵߀०१๓") + list("²³½¼Ⅻⅰ①") + ["😀", "👍🏽", "\U0001d400", "\U00020000",
                                                                         "\U0002ebf0", "\ufeff", "\ufffd"]
        + ["<|endoftext|>", "<|endof", "'ll", "'ve", "'re", "'s", "  ", "123", "\r\n"])
r = random.Random(20261223)
for _ in range(1500):
    n = r.randint(1, 16)
    s = []
    for _ in range(n):
        if r.random() < 0.08:
            c = r.randint(0, 0x10FFFF)
            while 0xD800 <= c <= 0xDFFF:
                c = r.randint(0, 0x10FFFF)
            s.append(chr(c))
        else:
            s.append(r.choice(POOL))
    texte.append("".join(s))

aur = Path(__file__).resolve().parent / "../pachet_kronos/tests/aur"
with open(aur / "tokenizer.jsonl", "w", encoding="utf-8") as f:
    for t in texte:
        s = tok.codifica(t)
        assert tok.decodeaza(s) == t
        f.write(json.dumps({"text": t, "simboluri": s}, ensure_ascii=True) + "\n")

clase = bytearray()
for c in range(0x110000):
    if 0xD800 <= c <= 0xDFFF:
        clase.append(0)
        continue
    x = chr(c)
    clase.append(int(x.isalnum()) | int(x.isdecimal()) << 1 | int(x.isspace()) << 2)
(aur / "tokenizer_clase.txt").write_text(
    f"python {sys.version.split()[0]} unicode {unicodedata.unidata_version} sha256 {hashlib.sha256(clase).hexdigest()}\n",
    encoding="utf-8")
print(len(texte), "texte;", (aur / "tokenizer_clase.txt").read_text().strip())
