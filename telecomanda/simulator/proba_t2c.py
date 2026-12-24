#!/usr/bin/env python3
"""Control while the GPU works: the warning, the second yes, the end by itself, the lines for the list's report. The page is
the one that is handed over, with `AVERTIZARE = true` (step T2-d); only W2 also takes one with it off. `cargo build --release`, then:

  python3 proba_t2c.py [--doar oprita|vazut|apasat|taste|comenzi|singur|rand|raport|fisiere] [--poze DIR]

The predictions: ../predictii/T2c.md, W2 - W10; W1: `cargo test` in ../avertizare.
"""
import argparse
import os
import random
import re
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import HERE, Setup, check, commands, connect, state, until
from proba_azi import shown
from proba_t2 import of

PAGE = os.environ.get("TELECOMANDA_PAGINA") or os.path.join(HERE, "..", "pagina", "telecomanda.html")
TRAINING = "antrenare 3/6 5040 340 1 2240 antrenare model-513 din pachetul de proba, 170000 de pasi"
MEASURE = "masuratoare 4/6 0 - 0 3600 test-placa de proba"
OPEN = "document.getElementById('intreb').open"
UP, LYING = {"width": 390, "height": 844}, {"width": 844, "height": 390}


def switched(old, new):
    """Another page, with one word of it changed."""
    text = open(PAGE, encoding="utf-8").read()
    assert text.count(old) == 1
    path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-avertizare-"), "telecomanda.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.replace(old, new))
    return path


class Busy:
    """The stand-in OS with a list that works, and a page."""

    def __init__(self, browser, running=TRAINING, *args, on=True, page_on=True, phone=None, take=True):
        self.dir = tempfile.mkdtemp(prefix="telecomanda-lista-")
        self.file, self.list = os.path.join(self.dir, "rulare"), os.path.join(self.dir, "raport")
        self.now(running)
        os.environ["TELECOMANDA_PAGINA"] = PAGE if page_on else OFF
        self.s = Setup("--scena", "liniste", "--rulare", self.file, "--raport-lista", self.list, *(["--avertizare"] if on else []), *args)
        size = phone or {"width": 1280, "height": 900}
        self.context = browser.new_context(viewport=size, **({"device_scale_factor": 2, "is_mobile": True, "has_touch": True} if phone else {}))
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        connect(self.page, self.s)
        state(self.page, "conectat")
        until(self.page, ("cifre.nou === false" if "--vechi" in args else "cifre.nou") + " && cifre.cadre.length > 0")
        if take:
            self.take()

    def now(self, line):
        with open(self.file + ".nou", "w") as f:
            f.write(line)
        os.replace(self.file + ".nou", self.file)

    def ask(self):
        commands(self.page)
        self.page.click("#b-control")

    def asked(self):
        until(self.page, OPEN, 5)

    def hold(self, seconds=1.7):
        b = self.page.locator("#b-tine").bounding_box()
        self.page.mouse.move(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
        self.page.mouse.down()
        time.sleep(seconds)
        self.page.mouse.up()

    def password(self):
        password = self.s.os.wait("parola ").split()[-1]
        self.page.wait_for_selector("#r-parola:not([hidden])")
        self.page.fill("#parola", password)
        self.page.click("#b-parola")
        until(self.page, "document.body.classList.contains('control')", 5)
        self.page.click("#b-comenzi")
        time.sleep(0.2)
        self.page.evaluate("document.getElementById('panza').focus()")

    def take(self):
        self.ask()
        if not self.free():
            self.asked()
            self.hold()
        self.password()

    def free(self):
        return open(self.file).read() == "liber"

    def lines(self):
        return open(self.list).read().splitlines() if os.path.exists(self.list) else []

    def end(self):
        time.sleep(0.4)
        self.page.evaluate("document.getElementById('b-gata').click()")
        for _ in range(60):
            if self.s.reports():
                break
            time.sleep(0.1)
        r = self.s.reports()[-1]
        check("  nicio eroare in pagina, niciun rand gresit", not self.errors and not [f for f in r["fapte"] if f.startswith("refuzat")], self.errors or "")
        self.context.close()
        self.s.stop()
        return r


def keys(r):
    return [f"{f[2]} {f[3]}" for f in of(r, "tasta") if f[1] == "+"]


def orders(r):
    return [f[8:] for f in r["fapte"] if f.startswith("comanda ")]


def off(browser, pictures):
    # The page off, the OS on; as handed over, the OS off; both off.
    for page_on, on in [(False, True), (True, False), (False, False)]:
        b = Busy(browser, on=on, page_on=page_on, take=False)
        b.ask()
        until(b.page, "!document.getElementById('vorba').hidden")
        said, opened = shown(b.page), b.page.evaluate(OPEN)
        r = b.end()
        new = [w for w in r["cuvinte"] if w in ("stiu", "da", "nu")]
        check(f"W2 pagina {'aprinsa' if page_on else 'oprita'}, OS-ul {'pornit' if on else 'oprit'}: refuzat, ca azi; nimic nou",
              "refuzat" in said and "randul 3 din 6" in said and not opened and not new and b.lines() == [], said)
    # The page as handed over, with today's OS: its frames, its rows (A2 of step T2-d).
    b = Busy(browser, TRAINING, "--vechi", "--spune", on=False, take=False)
    lines, put = [], b.s.os.lines.put
    b.s.os.lines.put = lambda ln: (lines.append(ln), put(ln))
    b.ask()
    until(b.page, "!document.getElementById('vorba').hidden")
    said, opened = shown(b.page), b.page.evaluate(OPEN)
    b.end()
    asked = [ln for ln in lines if ln.startswith("os-de-proba: rand control")]
    check("A2 pagina aprinsa, OS-ul de azi (CEC2): refuzat, ca azi; randul „control” neschimbat", "randul 3 din 6" in said and not opened and asked == ["os-de-proba: rand control"], asked)
    b = Busy(browser, "liber", on=False, page_on=False)
    b.page.keyboard.press("Escape")
    r = b.end()
    check("W2 oprita, placa libera: controlul si Esc ca azi", keys(r) == ["Escape 0"] and b.lines() == [])


def seen(browser, pictures):
    for name, phone in [("telefon", UP), ("telefon-mic", {"width": 360, "height": 640}), ("culcat", LYING), ("calculator", None)]:
        for kind, running in [("antrenare", TRAINING), ("masuratoare", MEASURE)]:
            b = Busy(browser, running, phone=phone, take=False)
            b.ask()
            b.asked()
            time.sleep(0.2)
            box = b.page.locator("#intreb").bounding_box()
            size = phone or {"width": 1280, "height": 900}
            fits = box["x"] >= 0 and box["y"] >= 0 and box["x"] + box["width"] <= size["width"] + 0.5 and box["y"] + box["height"] <= size["height"] + 0.5
            whole = b.page.evaluate("(() => { const d = document.getElementById('intreb'); return d.scrollHeight - d.clientHeight <= 1; })()")
            buttons = [b.page.locator(q).bounding_box() for q in ("#b-renunt", "#b-tine")]
            text = b.page.inner_text("#intreb")
            what = ("antrenare model-513" in text and "1 h 24 min" in text and "5 min 40 s" in text) if kind == "antrenare" else ("test-placa" in text and "măsurătoare" in text)
            if pictures:
                b.page.screenshot(path=os.path.join(pictures, f"t2c-{kind}-{name}.png"))
            check(f"W3 {name}, {kind}: totul se vede deodata, butoane >= 44", fits and whole and what and "Esc" in text and min(min(x["width"], x["height"]) for x in buttons) >= 44,
                  f"{box['width']:.0f} x {box['height']:.0f}; butoane {min(x['height'] for x in buttons):.0f}")
            if kind == "antrenare":
                b.hold()
                b.password()
                head = b.page.evaluate("(() => { const s = document.getElementById('stare'); return [s.textContent, getComputedStyle(s).backgroundColor, s.scrollWidth <= s.clientWidth + 1]; })()")
                if pictures:
                    b.page.screenshot(path=os.path.join(pictures, f"t2c-control-{name}.png"))
                check(f"W3 {name}: cat ai controlul, antetul e rosu si spune ca placa lucreaza", "placa lucrează" in head[0] and head[2] and head[1] == "rgb(179, 38, 30)", head)
            b.end()


def pressed(browser, pictures):
    dice = random.Random(11)
    b = Busy(browser, phone=UP, take=False)
    b.ask()
    b.asked()
    taps = 0
    for i in range(200):
        if not b.page.evaluate(OPEN):
            b.ask()              # the tap fell on `Renunt`
            b.asked()
        if i % 2:
            q = b.page.locator("#b-tine").bounding_box()
            x, y = q["x"] + dice.random() * q["width"], q["y"] + dice.random() * q["height"]
        else:
            x, y = dice.random() * 390, dice.random() * 844
        b.page.touchscreen.tap(x, y)
        taps += 1
    if not b.page.evaluate(OPEN):
        b.ask()
        b.asked()
    for _ in range(20):
        b.hold(1.0)
        time.sleep(0.05)
    yes = "cifre.intrebari.filter(x => x[1] === 'da').length"
    before = b.page.evaluate(yes)
    b.hold(1.7)
    time.sleep(0.3)
    after = b.page.evaluate(yes)
    r = b.end()
    check("W4 200 de atingeri scurte si 20 de cate 1 s: niciun „stiu”; una de 1,5 s: unul", (before, after, r["cuvinte"].get("stiu")) == (0, 1, 1), f"{taps} atingeri; {before}, {after}, {r['cuvinte'].get('stiu')}")

    b = Busy(browser, take=False)
    b.ask()
    b.asked()
    b.page.keyboard.press("Enter")
    time.sleep(0.3)
    gone = not b.page.evaluate(OPEN)
    b.page.focus("#b-control")
    b.page.keyboard.press("Enter")
    b.asked()
    b.page.keyboard.press("Tab")
    b.page.keyboard.press("Enter")   # on the button, but short
    time.sleep(0.2)
    short = b.page.evaluate(OPEN)
    b.page.keyboard.down("Enter")
    time.sleep(1.7)
    b.page.keyboard.up("Enter")
    time.sleep(0.2)
    long = not b.page.evaluate(OPEN)
    r = b.end()
    check("W4 Enter din reflex = renunt; de la tastatura merge tinut apasat", gone and short and long and r["cuvinte"].get("stiu") == 1 and r["cuvinte"].get("nu") == 1, r["cuvinte"])


def dangerous(browser, pictures):
    b = Busy(browser)
    p = b.page
    p.keyboard.type("ab")
    p.keyboard.press("Escape")
    b.asked()
    if pictures:
        p.screenshot(path=os.path.join(pictures, "t2c-esc.png"))
    title = p.inner_text("#intreb-titlu")
    p.keyboard.type("xy")            # over the question
    time.sleep(0.2)
    b.hold()
    time.sleep(0.4)
    p.keyboard.type("c")
    p.keyboard.press("Control+c")
    b.asked()
    title2 = p.inner_text("#intreb-titlu")
    p.click("#b-renunt")
    time.sleep(0.2)
    said = shown(p)
    p.keyboard.type("d")
    p.keyboard.press("Escape")
    b.asked()
    p.keyboard.press("Escape")       # twice: the second one closes the question
    time.sleep(0.3)
    closed = not p.evaluate(OPEN)
    p.keyboard.type("e")
    r = b.end()
    got = keys(r)
    check("W5 Esc ajunge o data, dupa „da”; Ctrl + C si al doilea Esc, cu „Renunt”: niciodata", [k for k in got if not k.startswith("Key")] == ["Escape 0", "ControlLeft 2"] and "KeyC 2" not in got and closed, got)
    check("W5 ce s-a scris peste intrebare n-a ajuns; ce s-a scris dupa ea, da", r["text"] == "abcde" and "Esc poate opri" in title and "Ctrl + C" in title2 and "n-am trimis Ctrl + C" in said, r["text"])
    check("W5 nimic nu a ramas tinut", "sfarsit: tinute 0" in r["fapte"])

    # The page's buttons and the phone's keyboard.
    b = Busy(browser, phone=UP)
    p = b.page
    p.locator("#rapide button[data-tasta=Escape]").tap()
    b.asked()
    if pictures:
        p.screenshot(path=os.path.join(pictures, "t2c-esc-telefon.png"))
    b.hold()
    time.sleep(0.3)
    p.tap("#b-tastatura")
    p.locator("#rapide button[data-cod=ControlLeft]").tap()
    p.keyboard.insert_text("c")
    b.asked()
    b.hold()
    time.sleep(0.4)
    r = b.end()
    got = keys(r)
    check("W5 de pe telefon: Esc din buton si Ctrl + C, fiecare o data, dupa „da”", got.count("Escape 0") == 1 and got.count("KeyC 2") == 1, got)

    # Nobody answers: 30 seconds, the real ones.
    b = Busy(browser)
    b.page.keyboard.press("Escape")
    b.asked()
    t = time.time()
    until(b.page, "!" + OPEN, 40)
    took = time.time() - t
    said = shown(b.page)
    b.page.keyboard.type("z")
    r = b.end()
    check("W5 fara raspuns 30 s: inchisa, Esc nu pleaca, scrisul merge din nou", 28 <= took <= 32 and keys(r) == ["KeyZ 0"] and "n-am trimis Esc" in said, f"{took:.1f} s; {said}")


def stopping(browser, pictures):
    b = Busy(browser)
    p = b.page
    p.keyboard.type("ls")
    p.keyboard.press("Enter")
    p.keyboard.type("opreste lista")
    p.keyboard.press("Enter")
    b.asked()
    text = p.inner_text("#intreb")
    p.click("#b-renunt")
    p.keyboard.type("opreste lista")
    p.keyboard.press("Enter")
    b.asked()
    b.hold()
    time.sleep(0.3)
    p.on("dialog", lambda d: d.accept(re.search(r"Scrie (\d{4})", d.message).group(1)))
    p.click("#b-comenzi")
    p.click("#grele summary")
    p.click("#b-antrenare")
    b.asked()
    b.hold()
    time.sleep(0.2)
    p.click("#grele summary") if p.locator("#b-reporneste").is_hidden() else None
    p.click("#b-reporneste")
    time.sleep(0.4)
    journal = p.inner_text("#mesaje")
    r = b.end()
    check("W6 comanda de oprire din Terminal: o data, dupa „da”; „Opreste antrenarea”: la fel", orders(r) == ["ls", "opreste lista", "opreste-antrenarea"] and "opreste lista" in text, orders(r))
    check("W6 repornirea cat lucreaza placa: refuzata", "REFUZAT: placa lucreaza" in journal)


def alone(browser, pictures):
    speed = 20
    b = Busy(browser, TRAINING, "--grabit", str(speed))
    p = b.page
    p.keyboard.type("a")
    t = time.time()
    told = None
    i = 0
    while time.time() - t < 25:
        i += 1
        x, y = 300 + i % 200, 300 + i % 90
        p.mouse.move(x, y)           # only moves
        if told is None and "se încheie in" in shown(p):
            told = (time.time() - t) * speed
        if not p.evaluate("document.body.classList.contains('control')"):
            break
        time.sleep(0.02)
    ended = (time.time() - t) * speed
    said = shown(p)
    moved = p.evaluate("cifre.miscari.length")
    r = b.end()
    check("W7 numai miscari de mouse: se incheie la 300 s, anuntat la 270", abs(ended - 300) <= 2 + 0.1 * speed and told and abs(told - 270) <= 2 + 0.1 * speed and "5 minute" in said and moved > 100,
          f"anuntat la {told and round(told)} s, incheiat la {ended:.0f} s (ceasul grabit de {speed} de ori); {moved} miscari")
    b = Busy(browser, TRAINING, "--grabit", str(speed))
    for _ in range(4):
        time.sleep(10)               # 200 s each
        b.page.keyboard.type("a")
    still = b.page.evaluate("document.body.classList.contains('control')")
    b.end()
    check("W7 o tasta la 200 s il tine: dupa 800 s inca are controlul", still)


def another(browser, pictures):
    b = Busy(browser)
    p = b.page
    p.keyboard.type("a")
    x, y = 400, 400
    p.mouse.move(x, y)
    p.mouse.down()                   # held while the row changes
    time.sleep(0.1)
    b.now(MEASURE)
    b.asked()
    title = p.inner_text("#intreb-titlu")
    if pictures:
        p.screenshot(path=os.path.join(pictures, "t2c-alt-rand.png"))
    p.mouse.up()
    p.keyboard.type("bbb")
    time.sleep(0.2)
    b.hold()
    time.sleep(0.3)
    p.keyboard.type("c")
    time.sleep(0.2)
    b.now("liber")
    until(p, "!document.body.classList.contains('lucreaza')", 5)
    p.keyboard.press("Escape")
    time.sleep(0.3)
    quiet = not p.evaluate(OPEN) and p.evaluate("document.body.classList.contains('control')")
    b.now("antrenare 5/6 0 - 0 - alta antrenare")
    b.asked()
    p.click("#b-renunt")
    until(p, "!document.body.classList.contains('control')", 5)
    r = b.end()
    check("W8 alt rand: nimic pana la un nou „stiu, vreau”; butonul tinut s-a ridicat", r["text"] == "ac" and "altceva" in title and "sfarsit: tinute 0" in r["fapte"], r["text"])
    check("W8 placa libera: Esc fara intrebare; un rand nou si „Renunt”: controlul se incheie", quiet and keys(r)[-1] == "Escape 0")
    kinds = [re.sub(r"telecomanda: control cu placa ocupata: (\w+); randul (\d).*", r"\1 \2", ln) for ln in b.lines()]
    check("W8, W9 raportul: cate doua randuri pentru fiecare rand al listei atins", kinds == ["inceput 3", "incheiat 3", "inceput 4", "incheiat 4"] and "MASURATOARE ATINSA" in b.lines()[3] and "ATINSA" not in b.lines()[1], kinds)

    b = Busy(browser, TRAINING, "--grabit", "20")
    b.now(MEASURE)
    b.asked()
    t = time.time()
    until(b.page, "!document.body.classList.contains('control')", 8)
    took = (time.time() - t) * 20
    closed = not b.page.evaluate(OPEN)
    b.end()
    check("W8 fara raspuns: controlul se incheie in 60 s, intrebarea dispare", abs(took - 60) <= 4 and closed, f"{took:.0f} s (ceasul grabit de 20 de ori)")


def report(browser, pictures):
    secret = "parola mea secreta 12345"
    b = Busy(browser)
    b.page.keyboard.type(secret)
    b.page.keyboard.press("Enter")
    b.page.mouse.click(400, 400)
    b.page.keyboard.press("Escape")
    b.asked()
    b.hold()
    time.sleep(0.3)
    one = b.lines()
    commands(b.page)
    b.page.click("#b-vedere")
    until(b.page, "!document.body.classList.contains('control')")
    time.sleep(0.2)
    two = b.lines()
    b.end()
    check("W9 un rand la inceput, scris pe loc; unul la sfarsit", len(one) == 1 and len(two) == 2 and "inceput; randul 3 din 6" in one[0], two)
    check("W9 al doilea: cat, cate taste si clicuri, ce s-a confirmat; niciodata ce s-a scris", re.search(r"a tinut \d+ s, taste 25, clicuri 1; confirmate: Escape; de ce: vedere$", two[1]) and not any(w in ln for ln in two for w in ("secreta", "12345", "parola")))
    b = Busy(browser, TRAINING, "--pica", "8")
    b.page.keyboard.type("abc")
    until(b.page, "cifre.cazut.length > 0", 20)
    time.sleep(0.3)
    lines = b.lines()
    b.context.close()
    b.s.stop()
    check("W9 legatura taiata: randul de sfarsit e scris", len(lines) == 2 and "taste 3" in lines[1] and "legatura" in lines[1], lines[-1:])


def files(browser, pictures):
    folder = tempfile.mkdtemp(prefix="telecomanda-dosar-")
    copy = os.path.join(folder, "copiat")
    open(copy, "w").write("din OS")
    b = Busy(browser, TRAINING, "--dosar", folder, "--copie", copy)
    p = b.page
    commands(p)
    p.set_input_files("#alege", files=[{"name": "proba.txt", "mimeType": "text/plain", "buffer": b"salut"}])
    until(p, "cifre.schimb.length === 1")
    why = p.evaluate("cifre.schimb[0][3]")
    p.fill("#clip", "text de aici")
    p.click("#b-pune")
    until(p, "cifre.schimb.length === 2")
    ok = p.evaluate("cifre.schimb[1][2]")
    b.now("liber")
    until(p, "!document.body.classList.contains('lucreaza')", 5)
    p.set_input_files("#alege", files=[{"name": "proba.txt", "mimeType": "text/plain", "buffer": b"salut"}])
    until(p, "cifre.schimb.length === 3")
    later = p.evaluate("cifre.schimb[2][2]")
    b.end()
    check("W10 fisier cat lucreaza placa: refuzat, cu motivul; textul copiat merge; cu placa libera merge si fisierul", "placa lucreaza" in why and ok and later, why)


def main():
    global OFF
    ap = argparse.ArgumentParser()
    parts = {"oprita": off, "vazut": seen, "apasat": pressed, "taste": dangerous, "comenzi": stopping, "singur": alone, "rand": another, "raport": report, "fisiere": files}
    ap.add_argument("--doar", choices=list(parts))
    ap.add_argument("--poze")
    a = ap.parse_args()
    OFF = switched("const AVERTIZARE = true;", "const AVERTIZARE = false;")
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
