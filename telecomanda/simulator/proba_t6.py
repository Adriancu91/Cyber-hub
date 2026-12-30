#!/usr/bin/env python3
"""The proof of T6, the page's part: the GPU works, the frames become fewer or stop, the page says so.
`cargo build --release`, then:

  python3 proba_t6.py [--doar PART] [--poze DIR]

The setup is the one of proba.py. The "training" is a thread of the stand-in OS that does real work on the processor
(src/antrenare.rs), told by a file when to begin, how long a step is, and how much a frame costs it on purpose.
The predictions: ../predictii/T6.md (G7, G8, a part of G10).
"""
import argparse
import os
import statistics
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, commands, connect, control, pct, state, until

MAY = {"salut", "nume", "legari", "primit", "ritm", "viu", "cadru-intreg", "poza", "verifica", "stare", "gata"}
LAST = "cifre.placa.length ? cifre.placa[cifre.placa.length - 1][1] : ''"


class Board:
    def __init__(self):
        self.path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-placa-"), "placa")
        self.say("0")

    def say(self, text):
        with open(self.path + ".nou", "w") as f:
            f.write(text)
        os.replace(self.path + ".nou", self.path)


def waits(page, what, seconds):
    """How long until the page hears `what` from the OS."""
    t = time.time()
    until(page, f"({LAST}) === '{what}'", seconds)
    return time.time() - t


def rate(page, seconds):
    """Frames in a second, only over the time in which the OS made them (`lucreaza`, `liber`)."""
    t0 = page.evaluate("performance.now()")
    time.sleep(seconds)
    now, frames, told = page.evaluate("[performance.now(), cifre.cadre, cifre.placa]")
    spans, was, since = [], None, t0
    for t, what, _ in told + [[now, None, 0]]:
        if t > t0:
            if was != "masoara":
                spans.append((since, t))
            since = t
        was = what
    long = sum(b - a for a, b in spans)
    # The end of a pause is told a little before the frames come again.
    return sum(1 for t in frames if any(a <= t < b for a, b in spans)) / (long / 1000), long / (now - t0)


def clicks(page, n):
    page.evaluate("cifre.clic.length = 0")
    box = page.locator("#panza").bounding_box()
    for i in range(n):
        page.mouse.click(box["x"] + 60 + i * 37 % (box["width"] - 120), box["y"] + 40 + i * 53 % (box["height"] - 80))
        time.sleep(0.31 + 0.017 * (i % 7))
    time.sleep(0.5)
    return page.evaluate("cifre.clic")


def errors(page):
    out = []
    page.on("pageerror", lambda e: out.append(str(e)))
    page.on("console", lambda m: m.type in ("error", "warning") and out.append(m.text))
    return out


# ----- G7: it begins, works, ends -----
def works(browser, pictures):
    board = Board()
    setup = Setup("--scena", "mouse", "--placa", board.path)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    wrong = errors(page)
    connect(page, setup)
    state(page, "conectat")
    until(page, "cifre.cadre.length > 0")
    control(page, setup)
    commands(page)
    page.click("#b-comenzi")
    free, _ = rate(page, 5)
    board.say("1 70 0")
    began = waits(page, "lucreaza", 5)
    slow, part = rate(page, 15)
    click = clicks(page, 24)
    # In the short pauses in which the training is measured the header has other words: it may take a moment.
    said = "document.getElementById('cifre').textContent.indexOf('placa lucrează, cel mult') >= 0"
    end = time.time() + 5
    while not page.evaluate(said) and time.time() < end:
        time.sleep(0.05)
    header = page.inner_text("#cifre")
    if pictures:
        page.screenshot(path=os.path.join(pictures, "lucreaza.png"))
    lowest = page.evaluate("Math.min(...cifre.placa.filter((p) => p[1] === 'lucreaza').map((p) => p[2]))")
    board.say("0")
    ended = waits(page, "liber", 5)
    again, _ = rate(page, 5)
    check("G7 inainte si dupa: >= 14 cadre / s", free >= 14 and again >= 14, f"{free:.1f}; {again:.1f}")
    check("G7 pagina afla in <= 1 s ca placa a inceput / a terminat", began <= 1 and ended <= 1, f"{began:.2f} s; {ended:.2f} s")
    check("G7 cat lucreaza: 9 - 10,5 cadre / s", 9 <= slow <= 10.5, f"{slow:.1f}, masurat {part * 100:.0f} % din timp; treapta cea mai de jos {lowest}")
    check("G7 clic -> imagine: mediana <= 200 ms", len(click) >= 20 and statistics.median(click) <= 200, f"mediana {statistics.median(click):.0f} ms, p95 {pct(click, 0.95):.0f}, {len(click)} clicuri")
    check("G7 antetul o spune; nicio eroare in pagina", "placa lucrează, cel mult" in header and not wrong, wrong or header)
    page.close()
    setup.stop()


def stopped(page, board):
    """The harm made on purpose brings it down to no frames at all."""
    board.say("1 30 500")
    return waits(page, "oprit", 60)


DIM = "getComputedStyle(document.getElementById('panza')).opacity"


# ----- G8: too much harm -----
def harm(browser, pictures):
    for only in (False, True):
        name = "doar privesc" if only else "cu control"
        board = Board()
        setup = Setup("--scena", "mouse", "--placa", board.path)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        wrong = errors(page)
        page.goto(setup.url)
        page.fill("#cheie", setup.key)
        page.set_checked("#doar", only)
        page.click("#conecteaza")
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        if not only:
            control(page, setup)
            page.click("#b-comenzi")
        long = stopped(page, board)
        levels = page.evaluate("cifre.placa.filter((p) => p[1] === 'lucreaza').map((p) => p[2])")
        time.sleep(0.5)
        n = page.evaluate("cifre.cadre.length")
        time.sleep(3)
        check(f"G8 {name}: coboara treapta cu treapta pana la oprit, apoi niciun cadru", [v for i, v in enumerate(levels) if v not in levels[:i]] == [10, 5, 2] and
              page.evaluate("cifre.cadre.length") == n, f"{long:.0f} s; treptele {levels}")
        check(f"G8 {name}: pagina o spune, imaginea veche e stinsa", page.locator("#b-poza").is_visible() and page.evaluate(DIM) == "0.45" and
              "ecran oprit" in page.inner_text("#placa"), page.inner_text("#placa-text"))
        if pictures and not only:
            page.screenshot(path=os.path.join(pictures, "oprit.png"))
        t = time.time()
        page.click("#b-poza")
        until(page, "cifre.poze.length === 1", 5)
        came = time.time() - t
        check(f"G8 {name}: „O poza acum”: noua, luminata, cu ora ei, in <= 1 s", came <= 1 and page.evaluate(DIM) == "1" and "poză de la" in page.inner_text("#placa"),
              f"{came:.2f} s")
        if pictures and not only:
            page.screenshot(path=os.path.join(pictures, "poza.png"))
        commands(page)
        page.click("#b-verifica")
        until(page, "cifre.verificat.length > 0")
        check(f"G8 {name}: copia identica", page.evaluate("cifre.verificat[0]"))
        page.click("#b-comenzi")
        if not only:
            check("  dupa clic pe buton tastele merg din nou in OS", page.evaluate("document.activeElement.id") in ("panza", "b-comenzi"))
            t = time.time()
            page.click("#b-poza")
            page.click("#b-poza", force=True, no_wait_after=True, timeout=500) if page.is_enabled("#b-poza") else None
            until(page, "cifre.poze.length === 2", 15)
            check("  a doua poza: vine cand ii vine randul (10 s intre ele)", 5 <= time.time() - t <= 11, f"{time.time() - t:.1f} s")
            # Connected again while it is stopped: one picture comes by itself.
            page.evaluate("document.getElementById('b-gata').click()")
            time.sleep(0.8)
            page.fill("#cheie", setup.key)
            t = time.time()
            page.click("#conecteaza")
            until(page, "cifre.poze.length === 3", 15)
            check("  legat din nou cat e oprit: o poza vine singura", time.time() - t <= 11 and page.evaluate(DIM) == "1", f"{time.time() - t:.1f} s")
        board.say("0")
        freed = waits(page, "liber", 5)
        until(page, f"{DIM} === '1' && document.getElementById('placa').hidden", 5)
        speed, _ = rate(page, 3)
        check(f"G8 {name}: placa a terminat: imaginea vie din nou", speed >= 14 and freed <= 1 and not wrong, wrong or f"{speed:.1f} cadre / s")
        page.evaluate("document.getElementById('b-gata').click()")
        time.sleep(0.8)
        words = setup.reports()[-1]["cuvinte"]
        # On a screen that rests nothing else would light the picture again.
        check(f"  la iesirea din oprit pagina cere un cadru intreg, o data; {name}", words.get("cadru-intreg") == 1 and (not only or set(words) <= MAY), words)
        page.close()
        setup.stop()


# ----- The place of the message on a phone; an OS that does not know of it -----
def places(pw, browser, pictures):
    for size in ((360, 740), (740, 360), (1280, 800)):
        board = Board()
        setup = Setup("--scena", "mouse", "--placa", board.path)
        touch = size[0] < 1000
        context = browser.new_context(viewport={"width": size[0], "height": size[1]}, has_touch=touch, is_mobile=touch)
        page = context.new_page()
        connect(page, setup)
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        time.sleep(1.5)
        before = page.locator("#panza").bounding_box()
        stopped(page, board)
        after = page.locator("#panza").bounding_box()
        pill, button, loc = (page.locator(q).bounding_box() for q in ("#placa", "#b-poza", "#loc"))
        inside = pill["x"] >= loc["x"] and pill["y"] >= loc["y"] and pill["x"] + pill["width"] <= loc["x"] + loc["width"] and pill["y"] + pill["height"] <= loc["y"] + loc["height"]
        check(f"G8 {size[0]} x {size[1]}: mesajul incape peste imagine, butonul >= 44 pixeli, imaginea nu se misca", inside and button["height"] >= 44 and before == after,
              f"mesajul {pill['width']:.0f} x {pill['height']:.0f}")
        if pictures:
            page.screenshot(path=os.path.join(pictures, f"oprit-{size[0]}.png"))
        context.close()
        setup.stop()
    board = Board()
    setup = Setup("--scena", "mouse", "--placa", board.path, "--stie", "mouse,rotita,text,taste")
    page = browser.new_page()
    wrong = errors(page)
    connect(page, setup)
    state(page, "conectat")
    until(page, "cifre.cadre.length > 0")
    board.say("1 30 0")
    time.sleep(3)
    check("G10 un OS fara `placa` la salut: pagina ca inainte", page.evaluate("cifre.placa.length") == 0 and page.locator("#placa").is_hidden() and not wrong, wrong or "")
    page.close()
    setup.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doar", choices=["works", "harm", "places"])
    ap.add_argument("--poze")
    a = ap.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, part in (("works", lambda: works(browser, a.poze)), ("harm", lambda: harm(browser, a.poze)), ("places", lambda: places(pw, browser, a.poze))):
            if a.doar in (None, name):
                part()
        browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
