#!/usr/bin/env python3
"""The proof of T2, the page's part: the mouse and the keys of a computer. `cargo build --release`, then:

  python3 proba_t2.py fara-ecran                  the page in Chromium without a screen: mouse, wheel, keys, times
  xvfb-run -a python3 proba_t2.py navigator       a real Chromium window on a virtual screen, with keys and buttons pressed
                                                  at the system's level (XTEST): only there the browser has its own keys

The stand-in OS writes the rows it got and what its desktop did with them ("fapte"); this compares them with what was asked
for. The setup is the one of proba.py; the predictions: ../predictii/T2.md. [--poze DIR]
"""
import argparse
import ctypes
import math
import os
import subprocess
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, commands, connect, control, pct, state, until

SLOW = ["--kib", "320", "--ms", "40"]
PUNCTUATION = {"Space": "  ", "Minus": "-_", "Equal": "=+", "BracketLeft": "[{", "BracketRight": "]}", "Backslash": "\\|", "Semicolon": ";:",
               "Quote": "'\"", "Backquote": "`~", "Comma": ",<", "Period": ".>", "Slash": "/?"}
US = {**{f"Key{c}": c.lower() + c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}, **{f"Digit{i}": f"{i}{c}" for i, c in enumerate(")!@#$%^&*(")}, **PUNCTUATION}
NAMED = ["Enter", "Escape", "Tab", "Backspace", "Delete", "Insert", "Home", "End", "PageUp", "PageDown", "ArrowUp", "ArrowDown", "ArrowLeft",
         "ArrowRight", *[f"F{i}" for i in range(1, 13)], "ContextMenu", "Pause"]


class Session:
    """The stand-in OS and a page with control; `end()` gives what the OS wrote."""

    def __init__(self, browser, *os_args, take=True):
        self.s = Setup("--scena", "liniste", *os_args)
        if callable(browser):  # a window on the virtual screen
            self.context = browser()
            self.page = self.context.pages[0]
        else:
            self.context = browser.new_context(viewport={"width": 1280, "height": 900})
            self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        connect(self.page, self.s)
        state(self.page, "conectat")
        until(self.page, "cifre.cadre.length > 0")
        if take:
            control(self.page, self.s)
            self.page.click("#b-comenzi")
            time.sleep(0.3)
            self.page.evaluate("document.getElementById('panza').focus()")
        self.box = self.page.locator("#panza").bounding_box()
        self.scale = 1920 / self.box["width"]

    def css(self, x, y):
        """OS pixel -> a point of the page, in the middle of it."""
        return self.box["x"] + (x + 0.5) / self.scale, self.box["y"] + (y + 0.5) / self.scale

    def report(self):
        for _ in range(50):
            if self.s.reports():
                return self.s.reports()[-1]
            time.sleep(0.1)
        raise SystemExit("proba: OS-ul de proba nu a scris raportul")

    def end(self, close=True):
        if close:
            time.sleep(0.4)
            self.page.evaluate("document.getElementById('b-gata').click()")
        r = self.report()
        check("  nicio eroare in pagina, niciun rand refuzat", not self.errors and not [f for f in r["fapte"] if f.startswith("refuzat")], self.errors or "")
        self.context.close()
        self.s.stop()
        return r


def of(report, *kinds):
    return [f.split() for f in report["fapte"] if f.split()[0] in kinds]


def held(report):
    """What the facts leave pressed before the end of the session, and what the OS says is left after it."""
    keys, buttons = set(), set()
    for f in report["fapte"]:
        w = f.split()
        if w[0] == "tasta":
            (keys.discard if w[1] == "-" else keys.add)(w[2])
        elif w[0] in ("apasat", "ridicat"):
            (buttons.add if w[0] == "apasat" else buttons.discard)(w[1])
        elif w[0] == "sfarsit:":
            return len(keys) + len(buttons), int(w[2]), int(report["fapte"][-1].split()[1])
    raise SystemExit("proba: raport fara sfarsit")


def mouse(browser, pictures):
    s = Session(browser)
    m, asked = s.page.mouse, []
    for button, name in [(1, "left"), (2, "right"), (4, "middle")]:
        for fx, fy in [(0.02, 0.03), (0.9, 0.05), (0.5, 0.5), (0.07, 0.93), (0.97, 0.96)]:
            x, y = round(s.box["x"] + s.box["width"] * fx), round(s.box["y"] + s.box["height"] * fy)
            asked.append((button, (x - s.box["x"]) * s.scale, (y - s.box["y"]) * s.scale))
            m.click(x, y, button=name)
            time.sleep(0.05)
    r = s.end()
    got = [tuple(map(int, f[1:])) for f in of(r, "apasat")]
    up = [tuple(map(int, f[1:])) for f in of(r, "ridicat")]
    limit = math.ceil(s.scale / 2)
    check("M1 15 clicuri, 3 butoane: fiecare la pixelul cerut, apasat si ridicat", got == up and len(got) == 15 and
          all(a[0] == g[0] and abs(a[1] - g[1]) <= limit and abs(a[2] - g[2]) <= limit for a, g in zip(asked, got)), f"limita {limit} px")

    # M2: "Fisiere", dragged by its title; then out of the picture and let go there.
    s = Session(browser)
    m = s.page.mouse
    x0, y0 = s.css(1152 + 100, 594 + 10)
    m.move(x0, y0)
    m.down()
    for i in range(1, 151):
        m.move(x0 - 2 * i, y0 - 1.2 * i)
        time.sleep(0.004)
    m.up()
    time.sleep(0.6)
    x1, y1 = x0 - 300, y0 - 180
    m.move(x1, y1)
    m.down()
    for i in range(1, 31):
        m.move(x1 + (1279 - x1) * i / 30, y1 + (899 - y1) * i / 30)
        time.sleep(0.01)
    m.up()
    m.move(x1, y1)
    time.sleep(0.3)
    moves = s.page.evaluate("cifre.miscari")
    r = s.end()
    down = [tuple(map(int, f[2:])) for f in of(r, "prinsa")]
    up = [tuple(map(int, f[2:])) for f in of(r, "lasata")]
    want = [(1152 - 300 * s.scale, 594 - 180 * s.scale), (1920 - 576, 1080 - 432)]
    off = [max(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(want, up)]
    rate = max(sum(1 for t in moves if a <= t < a + 1000) for a in moves)
    check("M2 fereastra trasa: exact cu cat s-a tras; ridicat afara din imagine: lasata la margine, nu mai e tinuta",
          len(down) == len(up) == 2 and max(off) <= math.ceil(s.scale) and held(r)[0] == 0, f"abateri {[round(o, 1) for o in off]} px")
    check("M2 cel mult 60 de miscari pe secunda (+5 %)", 30 < rate <= 63, f"{rate}")

    # M3: double clicks.
    for name, args in [("locala", []), ("lenta + tremur", [*SLOW, "--tremur", "80"])]:
        s = Session(browser, *args)
        for i in range(20):
            x, y = s.css(40 + i * 83, 1000)
            s.page.mouse.click(x, y)
            time.sleep(0.12)
            s.page.mouse.click(x, y)
            time.sleep(0.2)
        time.sleep(0.5)
        n = len(of(s.end(), "dublu"))
        check(f"M3 dublu clic, {name}", n >= (19 if args else 20), f"{n} din 20")

    # M4: the wheel.
    s = Session(browser)
    s.page.mouse.move(*s.css(300, 300))
    before = s.page.evaluate("[scrollX, scrollY, devicePixelRatio, visualViewport.scale, document.getElementById('loc').scrollTop]")
    for dx, dy, n in [(0, 120, 10), (0, -120, 5), (120, 0, 3)]:
        for _ in range(n):
            s.page.mouse.wheel(dx, dy)
            time.sleep(0.03)
    s.page.keyboard.down("Control")
    for _ in range(3):
        s.page.mouse.wheel(0, 120)
        time.sleep(0.03)
    s.page.keyboard.up("Control")
    time.sleep(0.3)
    after = s.page.evaluate("[scrollX, scrollY, devicePixelRatio, visualViewport.scale, document.getElementById('loc').scrollTop]")
    r = s.end()
    total = [sum(int(f[i]) for f in of(r, "rotita")) for i in (1, 2)]
    check("M4 rotita: suma exacta, pagina nu se misca", total == [360, 960] and before == after, f"{total}, asteptat [360, 960]")
    if pictures:
        s = Session(browser)
        commands(s.page)
        s.page.click("#lipite button >> nth=0")
        s.page.keyboard.type("Telecomanda, pasul T2")
        time.sleep(0.4)
        s.page.screenshot(path=os.path.join(pictures, "t2-comenzi.png"))
        s.end()


def keys(browser):
    s = Session(browser)
    k = s.page.keyboard
    want = ""
    for code, pair in US.items():
        k.press(code)
        k.press("Shift+" + code)
        want += pair
    for name in NAMED:
        k.press(name)
    r = s.end()
    want = "".join(want)
    # `Space` gives the same character with and without Shift: 95 different ones.
    check("M5 cele 95 de semne: textul identic", r["text"] == want and len(set(want)) == 95, f"{len(r['text'])} litere")
    # Once more by the rows: every key down once and up once, none again.
    each = {}
    for _, how, code, _ in of(r, "tasta"):
        each.setdefault(code, []).append(how)
    named = all(each.get(n) == ["+", "-"] for n in NAMED)
    chars = all(each.get(c) == ["+", "-"] * 2 for c in US)
    check("M5 28 de taste cu nume, 48 de taste cu semne: apasate si ridicate exact o data", named and chars and len(NAMED) == 28 and not of(r, "text"))

    # M10: without control.
    s = Session(browser, take=False)
    x, y = s.css(500, 500)
    s.page.mouse.move(x, y)
    s.page.mouse.move(x + 100, y + 50)
    s.page.mouse.wheel(0, 120)
    s.page.evaluate("document.getElementById('panza').focus()")
    s.page.keyboard.press("a")
    s.page.keyboard.press("F5")
    time.sleep(0.5)
    quiet = "REFUZAT" not in s.page.text_content("#mesaje") and s.page.evaluate("cifre.miscari.length") == 0
    s.page.mouse.click(x, y)
    until(s.page, "document.getElementById('mesaje').textContent.includes('REFUZAT')")
    r = s.end()
    check("M10 fara control: nimic nu pleaca; clicul e refuzat", quiet and not r["randuri"])

    # M9: held when the link is cut, and when the control is given back.
    for name, args in [("legatura cade", ["--pica", "6"]), ("Doar vedere", [])]:
        s = Session(browser, *args)
        s.page.mouse.move(*s.css(700, 500))
        s.page.keyboard.down("Shift")
        s.page.keyboard.down("KeyA")
        s.page.mouse.down()
        time.sleep(0.3)
        if args:
            s.s.os.wait("tai legatura")
            r = s.end(close=False)
            before, end, left = held(r)
            check(f"M9 {name}: 3 tinute la cadere, 0 ramase", before == end == 3 and left == 0)
        else:
            s.page.evaluate("document.getElementById('b-vedere').click()")
            time.sleep(0.4)
            r = s.end()
            check(f"M9 {name}: 0 tinute", held(r) == (0, 0, 0) and len(of(r, "tasta")) == 4 and len(of(r, "ridicat")) == 1)

    # M13: an OS from before.
    s = Session(browser, "--vechi")
    s.page.mouse.click(*s.css(500, 400))
    for key in ["Enter", "a", "Shift+B", "Control+c", "ArrowUp"]:
        s.page.keyboard.press(key)
    s.page.mouse.wheel(0, 120)
    r = s.end()
    # The click may fall one pixel aside (whole pixels of the page).
    first = r["randuri"][0].split()
    near = first[0] == "atingere" and abs(int(first[1]) - 500) <= 1 and abs(int(first[2]) - 400) <= 1
    check("M13 OS-ul de dinainte: randurile de azi", near and r["randuri"][1:] == ["tasta Enter", "tasta a", "tasta B", "tasta Ctrl-c", "tasta Sus"], r["randuri"])


def times(browser):
    for name, args, ms, fps in [("locala", [], 90, 13), ("lenta", SLOW, 200, 10)]:
        s = Session(browser, *args)
        for i in range(40):
            # Letters that the stand-in editor does not have: the same letter over the same letter changes no pixel, so there
            # is no frame to wait for.
            s.page.keyboard.press("hjkqvwyz"[i % 8])
            time.sleep(0.13 + 0.011 * (i % 7))
        time.sleep(0.5)
        typed = s.page.evaluate("cifre.taste")
        m = s.page.mouse
        x0, y0 = s.css(1152 + 100, 594 + 10)
        m.move(x0, y0)
        m.down()
        t0, i = s.page.evaluate("performance.now()"), 0
        while s.page.evaluate("performance.now()") < t0 + 6000:
            i += 1
            m.move(x0 - 250 + 250 * math.cos(i / 40), y0 - 120 + 100 * math.sin(i / 25))
            time.sleep(0.006)
        t1 = s.page.evaluate("performance.now()")
        frames = [t for t in s.page.evaluate("cifre.cadre") if t0 < t <= t1]
        m.up()
        rate = len(frames) / ((t1 - t0) / 1000)
        s.end()
        med, p95 = pct(typed, 0.5), pct(typed, 0.95)
        check(f"M11 {name}: tasta -> litera desenata, mediana <= {ms} ms; fereastra trasa cu mouse-ul >= {fps} cadre / s",
              len(typed) == 40 and med <= ms and rate >= fps, f"{med:.0f} ms, p95 {p95:.0f} ms, {rate:.1f} cadre / s")


# ----- the real window -----
# Where the keys are on a keyboard: X11 keycodes (Linux "evdev" + 8).
CODES = {"Escape": 9, "Tab": 23, "Enter": 36, "ControlLeft": 37, "ShiftLeft": 50, "AltLeft": 64, "Space": 65, "CapsLock": 66, "AltRight": 108,
         "Backspace": 22, "ArrowLeft": 113, "Minus": 20, "Equal": 21, "BracketLeft": 34, "BracketRight": 35, "Backslash": 51, "Semicolon": 47,
         "Quote": 48, "F11": 95, "F12": 96, "Home": 110, **{f"F{i}": 66 + i for i in range(1, 11)}, **{f"Digit{(i + 1) % 10}": 10 + i for i in range(10)},
         **{f"Key{c}": 24 + i for i, c in enumerate("QWERTYUIOP")}, **{f"Key{c}": 38 + i for i, c in enumerate("ASDFGHJKL")},
         **{f"Key{c}": 52 + i for i, c in enumerate("ZXCVBNM")}}


class System:
    """The keyboard and the mouse of the virtual screen."""

    def __init__(self):
        self.x, self.t = ctypes.CDLL("libX11.so.6"), ctypes.CDLL("libXtst.so.6")
        self.x.XOpenDisplay.restype = ctypes.c_void_p
        self.d = ctypes.c_void_p(self.x.XOpenDisplay(None))
        if not self.d:
            raise SystemExit("proba: fara ecran virtual (xvfb-run -a python3 proba_t2.py navigator)")

    def key(self, code, down):
        self.t.XTestFakeKeyEvent(self.d, CODES[code], int(down), 0)
        self.x.XFlush(self.d)
        time.sleep(0.03)

    def press(self, *codes):
        for c in codes:
            self.key(c, True)
        for c in reversed(codes):
            self.key(c, False)
        time.sleep(0.12)

    def button(self, n, down=None):
        for d in [True, False] if down is None else [down]:
            self.t.XTestFakeButtonEvent(self.d, n, int(d), 0)
            self.x.XFlush(self.d)
            time.sleep(0.04)

    def move(self, x, y):
        self.t.XTestFakeMotionEvent(self.d, 0, round(x), round(y), 0)
        self.x.XFlush(self.d)
        time.sleep(0.05)


def place(s):
    """Where the picture is on the virtual screen (its middle)."""
    x, y = s.page.evaluate("[screenX + outerWidth - innerWidth, screenY + outerHeight - innerHeight]")
    return x + s.box["x"] + s.box["width"] / 2, y + s.box["y"] + s.box["height"] / 2


def watch(page):
    """The signs that the browser did something of its own: the page lost the keyboard, was loaded again, changed size."""
    # The test tool makes every page believe that it has the keyboard; not here (asked again after each loading).
    page.context.new_cdp_session(page).send("Emulation.setFocusEmulationEnabled", {"enabled": False})
    page.evaluate("window.pierdut = 0; addEventListener('blur', () => window.pierdut++)")


def pages(page):
    """How many tabs and windows there are (asked through the page, so that the news of a new one has come in)."""
    page.evaluate("1")
    return len(page.context.pages)


def signs(page):
    return page.evaluate("[performance.timeOrigin, innerWidth, innerHeight, devicePixelRatio, window.pierdut, document.hasFocus(), document.visibilityState,"
                           " !!document.fullscreenElement, location.href, scrollY]") + [pages(page)]


def new_window(p):
    """A browser window as a person opens it, with a profile of its own."""
    return p.chromium.launch_persistent_context(tempfile.mkdtemp(prefix="telecomanda-profil-"), headless=False, no_viewport=True,
                                                args=["--window-size=1200,800", "--window-position=0,0"])


def window(browser, system, *args):
    s = Session(browser, *args)
    x, y = place(s)
    system.move(x, y)
    system.button(1)
    time.sleep(0.3)
    watch(s.page)
    if not s.page.evaluate("document.hasFocus()"):
        raise SystemExit("proba: fereastra nu are tastatura")
    return s, x, y


def layout(name):
    subprocess.run(["setxkbmap", *name.split()], check=True)
    time.sleep(0.3)


def layouts(browser, system):
    # M6: (layout, keys, what is written on them)
    shift, altgr = ("ShiftLeft",), ("AltRight",)
    plans = [
        # The two Romanian ones: the letters on their own keys, or on AltGr ("de programator", the usual one on Linux).
        ("ro", [(*altgr, "KeyA"), (*altgr, "KeyI"), (*altgr, "KeyQ"), (*altgr, "KeyS"), (*altgr, "KeyT"), (*altgr, *shift, "KeyA"),
                (*altgr, *shift, "KeyS"), (*altgr, *shift, "KeyT"), ("KeyA",), ("Semicolon",)], "ăîâșțĂȘȚa;"),
        ("ro std", [("BracketLeft",), ("BracketRight",), ("Backslash",), ("Semicolon",), ("Quote",), (*shift, "BracketLeft"), (*shift, "Semicolon"),
                (*shift, "Quote"), ("KeyA",), ("KeyY",), ("KeyZ",), ("Digit2",), (*shift, "Digit2")], "ăîâșțĂȘȚayz2@"),
        ("de", [("KeyY",), ("KeyZ",), (*shift, "KeyY"), ("Semicolon",), ("Quote",), ("Minus",), (*shift, "Digit7"), (*shift, "Digit2"),
                (*altgr, "KeyQ"), (*altgr, "KeyE"), ("KeyA",)], 'zyZöäß/"@€a'),
        ("us", [("CapsLock",), ("KeyA",), (*shift, "KeyB"), ("Digit1",), ("CapsLock",), ("KeyC",)], "Ab1c"),
    ]
    for name, presses, want in plans:
        s, _, _ = window(browser, system)
        layout(name)
        for p in presses:
            system.press(*p)
        # A shortcut follows the letter written on the key, too.
        if name == "de":
            system.press("ControlLeft", "KeyY")
        layout("us")
        r = s.end()
        check(f"M6 tastatura '{name}': se scrie ce e pe taste", r["text"] == want, f"{r['text']!r}, asteptat {want!r}")
        if name == "de":
            check("M6 'de': Ctrl + tasta pe care scrie Z", ["tasta", "+", "KeyZ", "2"] in of(r, "tasta"))
        check(f"M6 '{name}': nimic tinut la sfarsit", held(r) == (0, 0, 0))


ctrl = "ControlLeft"
PLAN = [("F1",), ("F3",), ("F5",), ("F6",), ("F7",), ("F11",), ("F12",), ("Tab",), ("Backspace",), ("AltLeft", "ArrowLeft"),
        *[(ctrl, f"Key{c}") for c in "ADFGHJLOPRSU"], (ctrl, "Equal"), (ctrl, "Minus"), (ctrl, "Digit0")]


def by_itself(browser, system):
    """What the browser does at the same keys when no page stops them: else M7 would say nothing."""
    seen = []
    for keys in PLAN:
        c = browser()
        page = c.pages[0]
        page.goto("data:text/html,<body style='height:300vh'>pagina goala")
        system.move(600, 500)
        system.button(1)
        time.sleep(0.2)
        watch(page)
        before = signs(page)
        system.press(*keys)
        time.sleep(0.4)
        try:
            after = signs(page)
        except Exception as e:  # loaded again under the question
            after = str(e)
        if before != after:
            seen.append("+".join(keys))
        c.close()
    check(f"M7 proba probei: fara pagina telecomenzii, navigatorul face ceva la {len(seen)} din {len(PLAN)}", len(seen) >= 12, ", ".join(seen))


def reserved(browser, system):
    s, x, y = window(browser, system)
    taken = []
    for keys in PLAN:
        before = signs(s.page)
        system.press(*keys)
        time.sleep(0.25)
        after = signs(s.page)
        if before != after:
            taken.append("+".join(keys))
            print("proba:   navigatorul a facut ceva la", "+".join(keys), before, after)
            system.press("Escape")
    # The right button, the middle one, and the real wheel: no menu, no scrolling of the browser's.
    before = signs(s.page)
    for b in (3, 2, 5, 5, 5, 4):
        system.button(b)
    time.sleep(0.4)
    quiet = signs(s.page) == before
    r = s.end()
    got = [f[2] for f in of(r, "tasta") if f[1] == "+"]
    missing = [k for k in PLAN if k[-1] not in got]
    check(f"M7 {len(PLAN)} de taste si combinatii: toate la OS, niciuna in navigator", not taken and not missing, f"luate {taken}, lipsa {missing}" if taken or missing else "")
    check("M7 clic dreapta si mijloc: fara meniul navigatorului", quiet and [f[1] for f in of(r, "apasat")][1:] == ["2", "4"])
    check("M4 rotita adevarata: 3 trepte in jos, 1 in sus", sum(int(f[2]) for f in of(r, "rotita")) == 240, of(r, "rotita"))
    check("M7 nimic tinut la sfarsit", held(r) == (0, 0, 0))

    # M8: the keys that a page cannot stop.
    s, x, y = window(browser, system)
    asked = []
    s.page.on("dialog", lambda d: (asked.append(d.type), d.dismiss()))
    for c in "TN":
        n = pages(s.page)
        system.press(ctrl, f"Key{c}")
        time.sleep(1)
        taken = pages(s.page) == n + 1
        check(f"M8 Ctrl + {c}: o ia navigatorul", taken)
        if taken:
            s.context.pages[-1].close()
        s.page.bring_to_front()
        time.sleep(0.4)
        system.move(x, y)
        system.button(1)
    system.press(ctrl, "KeyW")
    s.page.wait_for_timeout(800)  # the question comes in while waiting through the page
    check("M8 Ctrl + W: pagina intreaba inainte sa se inchida", asked == ["beforeunload"] and not s.page.is_closed(), asked)
    s.page.bring_to_front()
    system.key(ctrl, False)
    commands(s.page)
    for c in "WTN":
        s.page.click("#lipite button >> nth=0")
        system.press(f"Key{c}")
        time.sleep(0.2)
    one = pages(s.page) == 1
    r = s.end()
    ks = [f[1:] for f in of(r, "tasta")]
    want = [k for c in "WTN" for k in (["+", ctrl, "2"], ["+", f"Key{c}", "2"], ["-", f"Key{c}", "2"], ["-", ctrl, "0"])]
    check("M8 butonul Ctrl + W, T, N: ajung la OS, intregi si in ordine", ks[-12:] == want and one, "" if ks[-12:] == want else ks[-14:])
    check("M8 la sfarsit nimic tinut", held(r) == (0, 0, 0))

    # M9: another tab takes the keyboard while Shift, a key and a button are held.
    s, x, y = window(browser, system)
    system.key("ShiftLeft", True)
    system.key("KeyA", True)
    system.button(1, True)
    other = s.context.new_page()
    other.bring_to_front()
    time.sleep(0.5)
    system.button(1, False)
    system.key("KeyA", False)
    system.key("ShiftLeft", False)
    other.close()
    r = s.end()
    check("M9 fereastra isi pierde randul la tastatura: `sus`, 0 tinute", held(r)[0] == 0 and any(x.startswith("sus ") for x in r["randuri"])
          and ["tasta", "+", "KeyA", "1"] in of(r, "tasta"))

    # The whole screen, where the browser lets the page have every key (an address it trusts, as here).
    s, x, y = window(browser, system)
    s.page.click("#b-plin")
    time.sleep(1.5)
    full = s.page.evaluate("!!document.fullscreenElement")
    n = pages(s.page)
    for c in "TNW":
        system.press(ctrl, f"Key{c}")
        time.sleep(0.4)
    system.press("Escape")
    time.sleep(0.3)
    still = s.page.evaluate("!!document.fullscreenElement")
    same = pages(s.page) == n
    system.press(ctrl, "AltLeft", "Home")
    time.sleep(0.5)
    out = s.page.evaluate("[!!document.fullscreenElement, document.activeElement.id]")
    r = s.end()
    got = [f[2] for f in of(r, "tasta") if f[1] == "+"]
    check("in plus: Tot ecranul, pe o adresa sigura: Ctrl + T, N, W si Esc ajung la OS", full and still and same
          and {"KeyT", "KeyN", "KeyW", "Escape"} <= set(got), f"tot ecranul {full}, {got}")
    check("in plus: Ctrl + Alt + Home iese si da tastatura inapoi paginii", out == [False, "b-comenzi"] and "Home" not in got, out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ce", choices=["fara-ecran", "navigator"])
    ap.add_argument("--poze")
    a = ap.parse_args()
    with sync_playwright() as p:
        if a.ce == "navigator":
            system = System()
            layout("us")
            print("proba: Chromium, fereastra adevarata")
            by_itself(lambda: new_window(p), system)
            layouts(lambda: new_window(p), system)
            reserved(lambda: new_window(p), system)
        else:
            browser = p.chromium.launch()
            print(f"proba: Chromium {browser.version}")
            mouse(browser, a.poze)
            keys(browser)
            times(browser)
            browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
