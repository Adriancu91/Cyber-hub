#!/usr/bin/env python3
"""The page has no control code any more (the user's decision, 25 Dec 2026). `cargo build --release`, then:

  python3 proba_cod.py [--dinainte PAGE]

--dinainte = the page of before, for F5 (the same look). The predictions: ../predictii/T2f.md, F1 - F5. The parked idea stays
in ../cod, with its own tests, and in the stand-in OS (`--cod`): here it plays an OS that asks for a code all the same.
"""
import argparse
import os
import re
import secrets
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, commands, connect, state, until
from proba_azi import shown
from proba_t1 import verify
from proba_t2c import LYING, PAGE, TRAINING, UP, Busy, switched

PASSWORD = "!document.getElementById('r-parola').hidden"
# Where everything that can be seen in the page is, by its name or its words.
PLACES = """() => [...document.querySelectorAll('body *')].filter((e) => e.getClientRects().length && !e.closest('#cifre, #vorba, #jurnal'))
    .map((e) => { const r = e.getBoundingClientRect(); return [e.tagName, e.id, r.x, r.y, r.width, r.height].join(' '); })"""


class Run:
    """The stand-in OS, with or without a control code set at its keyboard, and a page."""

    def __init__(self, browser, *args, page=None, code=False, phone=None):
        self.dir = tempfile.mkdtemp(prefix="telecomanda-cod-")
        self.keyboard = os.path.join(self.dir, "tastatura")
        open(self.keyboard, "w").close()
        os.environ["TELECOMANDA_PAGINA"] = page or PAGE
        self.s = Setup("--scena", "liniste", "--spune", *(["--tastatura", self.keyboard, "--cod", os.path.join(self.dir, "cod")] if code else []), *args)
        self.said, put = [], self.s.os.lines.put
        self.s.os.lines.put = lambda ln: (self.said.append(ln), put(ln))
        if code:
            with open(self.keyboard, "a") as f:
                f.write("cod pune " + secrets.token_hex(5) + "z7\n")
            self.s.os.wait("Codul de control e pus")
        size = phone or {"width": 1280, "height": 900}
        self.context = browser.new_context(viewport=size, **({"device_scale_factor": 2, "is_mobile": True, "has_touch": True} if phone else {}))
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        connect(self.page, self.s)
        state(self.page, "conectat")
        until(self.page, "cifre.nou !== null && cifre.cadre.length > 0")

    def ask(self):
        commands(self.page)
        self.page.click("#b-control")

    def password(self):
        until(self.page, PASSWORD, 5)
        end = time.time() + 5
        while not any("parola " in ln for ln in self.said) and time.time() < end:
            time.sleep(0.02)
        self.page.fill("#parola", [ln for ln in self.said if "parola " in ln][-1].split()[-1])
        self.page.click("#b-parola")
        until(self.page, "document.body.classList.contains('control')", 5)

    def rows(self):
        rows = [ln[len("os-de-proba: rand "):] for ln in self.said if ln.startswith("os-de-proba: rand ")]
        return [r for r in rows if r.split()[0] in ("control", "cod")]

    def end(self):
        check("  nicio eroare in pagina", not self.errors, self.errors or "")
        self.context.close()
        self.s.stop()


def gone():
    text = open(PAGE, encoding="utf-8").read()
    left = re.findall(r'id="(?:r-|b-)?codul|codul-text|coduri|COD_CONTROL|cereCodul|ascundeCodul|trimiteCodul|"COD "|"cod "|" cod"|codul tău de control', text)
    check("F1 in pagina n-a ramas nimic din codul de control", not left, left or "")


def as_before(browser):
    for name, args in [("OS-ul de azi", ["--vechi"]), ("OS-ul nou", [])]:
        r = Run(browser, *args)
        r.ask()
        r.password()
        check(f"F2 {name}: `control`, parola de azi, controlul", r.rows() == ["control"], r.rows())
        r.end()
    b = Busy(browser, TRAINING, "--spune", take=False)
    told, put = [], b.s.os.lines.put
    b.s.os.lines.put = lambda ln: (told.append(ln), put(ln))
    b.ask()
    b.asked()
    b.hold()
    b.password()
    until(b.page, "document.body.classList.contains('control')", 5)
    rows = [ln.split("rand ", 1)[1] for ln in told if "rand control" in ln or "rand cod" in ln]
    check("F2 OS-ul cu avertizare: `control avertizare`, „stiu”, parola de azi, controlul", rows == ["control avertizare"], rows)
    b.end()


def asks_anyway(browser):
    r = Run(browser, code=True)
    r.ask()
    until(r.page, "!document.getElementById('vorba').hidden")
    said = shown(r.page)
    time.sleep(0.4)
    check("F3 un OS care cere cod: refuzat, cu motivul; parola nu apare nicaieri", "nu stie sa ceara codul" in said and r.rows() == ["control"]
          and not r.page.evaluate(PASSWORD) and not any("parola " in ln for ln in r.said), said)
    check("F3 privitul merge", verify(r.page))
    r.end()
    # A page that does ask for it, so that the OS sends `COD 5`: the page of now does not know the message.
    r = Run(browser, code=True, page=switched('trimite("control" + (', 'trimite("control cod" + ('))
    r.ask()
    time.sleep(1)
    check("F4 mesajul COD: trecut cu vederea, legatura si imaginea merg", r.rows() == ["control cod"] and verify(r.page)
          and not r.page.evaluate(PASSWORD)
          and r.page.evaluate("[cifre.legari, cifre.cazut.length]") == [1, 0], (r.rows(), r.page.evaluate("[cifre.legari, cifre.cazut]")))
    r.end()


def same_look(browser, old):
    for name, phone in [("telefon", UP), ("telefon mic", {"width": 360, "height": 640}), ("culcat", LYING), ("calculator", None)]:
        got = []
        for page in (old, PAGE):
            r = Run(browser, page=page, phone=phone)
            r.ask()
            until(r.page, PASSWORD, 5)
            r.page.locator("#parola").blur()
            time.sleep(0.5)
            got.append(r.page.evaluate(PLACES))
            r.end()
        other = [p for p in zip(*got) if p[0] != p[1]]
        check(f"F5 {name}: aceleasi locuri si marimi ca pe pagina dinainte", len(got[0]) == len(got[1]) > 20 and not other, f"{len(got[1])} de lucruri vazute {other[:3] or ''}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dinainte")
    a = ap.parse_args()
    gone()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        as_before(browser)
        asks_anyway(browser)
        if a.dinainte:
            same_look(browser, a.dinainte)
        browser.close()
    print("proba:", "OK" if proba.ok_all else "NU")
    raise SystemExit(not proba.ok_all)


if __name__ == "__main__":
    main()
