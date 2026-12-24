#!/usr/bin/env python3
"""The control code, off as handed over; the page has `COD_CONTROL = true` only here. `cargo build --release`, then:

  python3 proba_cod.py [--doar oprit|vazut|incercari|avertizare|urme] [--poze DIR]

The predictions: ../predictii/T2d.md, K3 - K8; K1 and K2: `cargo test` in ../cod. The codes are made for the run.
"""
import argparse
import glob
import os
import re
import secrets
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, commands, connect, state, until
from proba_azi import shown
from proba_t2c import LYING, MEASURE, OPEN, PAGE, TRAINING, UP, switched

ASKED = "!document.getElementById('r-codul').hidden"
PASSWORD = "!document.getElementById('r-parola').hidden"


class Coded:
    """The stand-in OS with a control code set at its keyboard, and a page."""

    def __init__(self, browser, *args, page=None, code=True, known=True, phone=None, folder=None, key=None):
        self.dir = folder or tempfile.mkdtemp(prefix="telecomanda-cod-")
        self.file, self.keyboard, self.running = (os.path.join(self.dir, n) for n in ("cod", "tastatura", "rulare"))
        self.list = os.path.join(self.dir, "raport-lista")
        open(self.keyboard, "w").close()
        self.now("liber")
        os.environ["TELECOMANDA_PAGINA"] = page or ON
        self.s = Setup("--scena", "liniste", "--spune", "--tastatura", self.keyboard, "--rulare", self.running, "--raport-lista", self.list, "--jurnal", os.path.join(self.dir, "jurnal"),
                       *(["--cod", self.file] if known else []), *args, key=key)
        self.said, put = [], self.s.os.lines.put
        self.s.os.lines.put = lambda ln: (self.said.append(ln), put(ln))
        if not hasattr(self, "code"):
            self.code = secrets.token_hex(5) + "z7"
        if code and known and not folder:
            self.press("cod pune " + self.code)
            self.s.os.wait("Codul de control e pus")
        size = phone or {"width": 1280, "height": 900}
        self.context = browser.new_context(viewport=size, **({"device_scale_factor": 2, "is_mobile": True, "has_touch": True} if phone else {}))
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        connect(self.page, self.s)
        state(self.page, "conectat")
        until(self.page, "cifre.nou !== null && cifre.cadre.length > 0")

    def now(self, line):
        with open(self.running + ".nou", "w") as f:
            f.write(line)
        os.replace(self.running + ".nou", self.running)

    def press(self, line):
        with open(self.keyboard, "a") as f:
            f.write(line + "\n")

    def ask(self):
        commands(self.page)
        self.page.click("#b-control")

    def hold(self):
        until(self.page, OPEN, 5)
        b = self.page.locator("#b-tine").bounding_box()
        self.page.mouse.move(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
        self.page.mouse.down()
        time.sleep(1.7)
        self.page.mouse.up()

    def give(self, code):
        until(self.page, ASKED, 5)
        self.page.fill("#codul", code)
        self.page.click("#b-codul")

    def password(self):
        until(self.page, PASSWORD, 5)
        self.page.fill("#parola", [ln for ln in self.said if "parola " in ln][-1].split()[-1])
        self.page.click("#b-parola")

    def has(self, seconds=5):
        end = time.time() + seconds
        while time.time() < end:
            if self.page.evaluate("document.body.classList.contains('control')"):
                return True
            time.sleep(0.05)
        return False

    def tries(self):
        return self.page.evaluate("cifre.coduri")

    def rows(self, *words):
        return [ln[len("os-de-proba: rand "):] for ln in self.said if ln.startswith("os-de-proba: rand ") and ln.split()[2] in words]

    def end(self):
        self.page.evaluate("document.getElementById('b-gata').click()")
        time.sleep(0.4)
        check("  nicio eroare in pagina", not self.errors, self.errors or "")
        self.context.close()
        self.s.stop()


def off(browser, pictures):
    # As handed over: the page does not know the code.
    b = Coded(browser, page=PAGE, known=False)
    b.ask()
    b.password()
    check("K3 oprit in amandoua: controlul ca azi, nimic nou pe fir", b.has() and b.rows("control", "cod") == ["control"], b.rows("control", "cod"))
    b.end()
    b = Coded(browser, known=False)
    b.ask()
    b.password()
    check("K3 pagina aprinsa, OS-ul fara cod: ca azi, nimic nou pe fir", b.has() and b.rows("control", "cod") == ["control"] and not b.tries(), b.rows("control", "cod"))
    b.end()
    b = Coded(browser, page=PAGE)
    b.ask()
    until(b.page, "!document.getElementById('vorba').hidden")
    said = shown(b.page)
    check("K3 OS-ul cu cod, pagina stinsa: refuzat, cu motivul", "nu stie sa ceara codul" in said and not b.page.evaluate(ASKED) and not any("parola " in ln for ln in b.said), said)
    b.end()
    # The OS has the switch, but no code was set.
    b = Coded(browser, code=False)
    b.ask()
    b.password()
    check("K3 niciun cod pus la calculator: ca azi", b.has() and not b.tries())
    b.end()


def seen(browser, pictures):
    for name, phone in [("telefon", UP), ("telefon-mic", {"width": 360, "height": 640}), ("culcat", LYING), ("calculator", None)]:
        b = Coded(browser, phone=phone)
        b.ask()
        until(b.page, ASKED, 5)
        time.sleep(0.2)
        size = phone or {"width": 1280, "height": 900}
        boxes = [b.page.locator(q).bounding_box() for q in ("#codul", "#b-codul", "#codul-text")]
        top = b.page.evaluate("document.getElementById('comenzi').getBoundingClientRect().top")
        bottom = b.page.evaluate("document.getElementById('comenzi').getBoundingClientRect().bottom")
        fits = all(x["y"] >= top - 0.5 and x["y"] + x["height"] <= bottom + 0.5 and x["x"] >= 0 and x["x"] + x["width"] <= size["width"] + 0.5 for x in boxes)
        low = min(x["height"] for x in boxes[:2])
        if pictures:
            b.page.screenshot(path=os.path.join(pictures, f"cod-{name}.png"))
        check(f"K4 {name}: campul, butonul si cate incercari mai sunt se vad deodata", fits and (not phone or low >= 44) and "5 încercări" in b.page.inner_text("#codul-text"),
              f"inaltime {low:.0f}; panoul {top:.0f}-{bottom:.0f}; campul la {boxes[0]['y']:.0f}")
        b.end()


def tries(browser, pictures):
    b = Coded(browser)
    b.ask()
    b.give(b.code.upper()[:5] + " " + b.code[5:])      # as a phone may write it
    b.password()
    check("K5 codul bun (cu majuscule si un spatiu), apoi parola: control", b.has() and b.tries() == [5], b.tries())
    # K7: ended and asked for again.
    commands(b.page)
    b.page.click("#b-vedere")
    until(b.page, "!document.body.classList.contains('control')")
    b.ask()
    until(b.page, ASKED, 5)
    check("K7 controlul cerut din nou in aceeasi sesiune: iar codul", b.tries() == [5, 5] and not b.page.evaluate(PASSWORD))
    # The password without the code.
    known = [ln for ln in b.said if "parola " in ln][-1].split()[-1]
    b.page.evaluate("p => { document.getElementById('parola').value = p; document.getElementById('b-parola').click(); }", known)
    time.sleep(0.4)
    check("K5 parola buna fara cod: refuzat", not b.has(0.5) and "cere din nou" in shown(b.page), shown(b.page))
    b.ask()
    b.give("ab")                                       # not a code: not counted
    until(b.page, "cifre.coduri.length === 4", 5)
    for left in (4, 3, 2, 1):
        b.give("gresit" + str(left) + "xy")
        until(b.page, f"cifre.coduri.at(-1) === {left}", 5)
        if left == 1:
            text = b.page.inner_text("#codul-text")
    b.give("gresit0xy")
    until(b.page, "document.getElementById('r-codul').hidden && !document.getElementById('vorba').hidden")
    time.sleep(0.3)
    said = shown(b.page)
    check("K5 greselile: spune cate mai sunt; a cincea inchide, cu motivul", b.tries()[3:] == [5, 4, 3, 2, 1] and "o singură" in text and "nu e bun" in text and "e inchis" in said, (b.tries(), said))
    b.ask()
    time.sleep(0.4)
    check("K5 inchis: codul nici nu se mai cere", b.page.evaluate("document.getElementById('r-codul').hidden"))
    folder, code = b.dir, b.code
    b.end()
    b = Coded.__new__(Coded)
    b.code = code
    b.__init__(browser, folder=folder)
    b.ask()
    time.sleep(0.4)
    shut = b.page.evaluate("document.getElementById('r-codul').hidden") and "e inchis" in shown(b.page)
    b.press("cod deschide")
    b.s.os.wait("5 din 5")
    b.ask()
    b.give(code)
    b.password()
    check("K5 repornit: tot inchis; deschis de la tastatura calculatorului: merge", shut and b.has())
    b.end()
    # The computer sets another code while the page is asked.
    b = Coded(browser)
    b.ask()
    until(b.page, ASKED, 5)
    b.press("cod pune alt9cod5nou")
    time.sleep(0.3)
    b.give(b.code)
    until(b.page, "cifre.coduri.length === 2", 5)
    b.give("alt9cod5nou")
    b.password()
    check("K5 alt cod pus intre timp: cel vechi nu mai merge, cel nou da", b.has() and b.tries() == [5, 4], b.tries())
    b.end()
    # A damaged file.
    folder = tempfile.mkdtemp(prefix="telecomanda-cod-")
    open(os.path.join(folder, "cod"), "w").write("CYBER-COD 1\n00")
    b = Coded(browser, folder=folder)
    b.ask()
    time.sleep(0.4)
    check("K5 fisierul codului stricat: inchis, nu „fara cod”", "e inchis" in shown(b.page) and not any("parola " in ln for ln in b.said), shown(b.page))
    b.end()


def warned(browser, pictures):
    b = Coded(browser, "--avertizare")
    b.now(TRAINING)
    time.sleep(0.2)
    b.ask()
    b.hold()
    until(b.page, ASKED, 5)
    order = b.rows("control", "stiu", "cod", "parola")
    before = any("parola " in ln for ln in b.said)
    b.give(b.code)
    b.password()
    got = b.has()
    order = [r.split()[0] for r in b.rows("control", "stiu", "cod", "parola")]
    check("K6 avertizare, cod, parola, in ordinea asta; parola nu apare pe monitor inainte de cod", got and not before and order == ["control", "stiu", "cod", "parola"] and b.rows("control") == ["control avertizare cod"], order)
    check("K6 raportul listei: randul de inceput", len(open(b.list).read().splitlines()) == 1)
    b.end()
    b = Coded(browser, "--avertizare")
    b.now(TRAINING)
    time.sleep(0.2)
    b.ask()
    b.hold()
    until(b.page, ASKED, 5)
    b.now(MEASURE)
    time.sleep(0.2)
    b.give(b.code)
    b.password()
    got = b.has(1.0)
    check("K6 rand nou cat scriai codul: refuzat, „cere din nou”", not got and "cere din nou" in shown(b.page), shown(b.page))
    b.end()


def traces(browser, pictures):
    b = Coded(browser, "--avertizare")
    b.ask()
    wrong = "gresit" + secrets.token_hex(3)
    b.give(wrong)
    until(b.page, "cifre.coduri.length === 2", 5)
    b.give(b.code)
    b.password()
    b.has()
    # Written, then left without sending.
    commands(b.page)
    b.page.click("#b-vedere")
    until(b.page, "!document.body.classList.contains('control')")
    b.ask()
    until(b.page, ASKED, 5)
    b.page.fill("#codul", b.code)
    page = b.page.evaluate("""() => JSON.stringify([document.documentElement.outerHTML, cifre, Object.entries(localStorage), Object.entries(sessionStorage), document.cookie,
        [...document.querySelectorAll('input:not(#codul), textarea')].map((e) => e.value)])""")
    b.ask()
    left = b.page.evaluate("document.getElementById('codul').value")
    b.end()
    os_side = "\n".join(b.said)
    for f in glob.glob(b.dir + "/*") + glob.glob(b.s.dir + "/*"):
        if f != b.keyboard:                            # what is pressed at the "computer" is the test's own
            os_side += open(f, encoding="utf-8", errors="replace").read()
    for name, text in [("pagina si ce tine minte navigatorul", page), ("tot ce scrie OS-ul de proba, releul, fisierul codului", os_side)]:
        check(f"K8 {name}: nici codul, nici cel gresit", len(text) > 500 and not any(w in text for w in (b.code, wrong)), f"{len(text)} semne cautate")
    check("K8 scris si netrimis: campul se goleste la o noua cerere", left == "")
    ms = [int(re.search(r"in (\d+) ms", ln).group(1)) for ln in b.said if "cod incercat" in ln]
    print(f"proba: o incercare in OS-ul de proba: {ms} ms")


def main():
    global ON
    ap = argparse.ArgumentParser()
    parts = {"oprit": off, "vazut": seen, "incercari": tries, "avertizare": warned, "urme": traces}
    ap.add_argument("--doar", choices=list(parts))
    ap.add_argument("--poze")
    a = ap.parse_args()
    ON = switched("const COD_CONTROL = false;", "const COD_CONTROL = true;")
    if a.poze:
        os.makedirs(a.poze, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, part in parts.items():
            if a.doar in (None, name):
                part(browser, a.poze)
        browser.close()
    print("proba:", "OK" if proba.ok_all else "NU")
    raise SystemExit(not proba.ok_all)


if __name__ == "__main__":
    main()
