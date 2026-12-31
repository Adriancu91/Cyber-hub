#!/usr/bin/env python3
"""RO76-1 (e25-revizie-os, trecerea 76): modelul filtrului rotitei USB (kernel/src/drivers/usb/hid.rs, WheelFilter)
pe 989e2f72 (azi) si cu reparatia din RO76-1.diff. Scris de noi, dupa codul citit; nu e codul OS-ului."""

SAME_MAX = 64


def i8(b):
    return b - 256 if b >= 128 else b


class Azi:
    def __init__(self):
        self.last, self.same, self.off = 0, 0, False

    def take(self, byte, moved):
        n = i8(byte)
        if n == 0:
            self.off, self.same = False, 0
        elif n == self.last:
            self.same = min(self.same + 1, 65535)
        else:
            self.same = 1
        self.last = n
        if not self.off and self.same >= SAME_MAX:
            self.off = True
        return 0 if self.off or not (-8 <= n <= 8) else n


class Reparat(Azi):
    def take(self, byte, moved):
        n = i8(byte)
        if n == 0:
            self.off, self.same = False, 0
        elif not moved:
            return 0 if self.off or not (-8 <= n <= 8) else n
        elif n == self.last:
            self.same = min(self.same + 1, 65535)
        else:
            self.same = 1
        self.last = n
        if not self.off and self.same >= SAME_MAX:
            self.off = True
        return 0 if self.off or not (-8 <= n <= 8) else n


def run(cls, reports):
    f = cls()
    return sum(f.take(b, m) for b, m in reports), f.off


# (nume, rapoarte (octetul 4, mouse-ul se misca), asteptat: trepte, oprita)
CAZURI = [
    ("derulare lunga, mouse-ul nemiscat: 200 de trepte +1", [(1, False)] * 200, (200, False)),
    ("derulare lunga in jos: 150 de trepte -1", [(0xFF, False)] * 150, (-150, False)),
    ("fantoma: octetul 3 fix cu mouse-ul miscat, 84 de rapoarte", [(3, True)] * 84, (3 * (SAME_MAX - 1), True)),
    ("fantoma revine dupa un 0", [(3, True)] * 84 + [(0, True), (1, False)], (3 * (SAME_MAX - 1) + 1, False)),
    ("valori mari nu sunt trepte", [(1, True), (0xFF, True), (9, True), (0xF7, True), (8, True)], (8, False)),
    ("derulare cu mouse-ul miscat din cand in cand (0 intre)", ([(1, False)] * 30 + [(0, True)]) * 5, (150, False)),
]

toate = True
for cls in (Azi, Reparat):
    print(f"== {cls.__name__}")
    for nume, rap, astept in CAZURI:
        got = run(cls, rap)
        ok = got == astept
        print(f"  {'TRECE' if ok else 'PICA '}  {nume}: {got[0]} trepte, oprita={got[1]} (asteptat {astept[0]}, {astept[1]})")
        if cls is Reparat:
            toate &= ok
print("REPARAT: TOATE TREC" if toate else "REPARAT: CEVA PICA")
