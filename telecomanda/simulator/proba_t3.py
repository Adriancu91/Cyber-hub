#!/usr/bin/env python3
"""The proof of T3, the page's part: the phone. `cargo build --release`, then:

  python3 proba_t3.py [--poze DIR]

Chromium set up as a phone (390 x 844, 3 pixels to one, only fingers), fingers and the phone's keyboard made through its
debugging protocol; the relay and the stand-in OS as in proba_t2.py, which writes what it got ("fapte"). It is not a real
phone: see README.md. The predictions: ../predictii/T3.md.
"""
import argparse
import math
import os
import random
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, connect, pct, state, until
from proba_t2 import SLOW, held, of

UP, LYING = (390, 844), (844, 390)
FILES = (1152 + 100, 594 + 10)  # in the title of the window "Fisiere", which is at (1152, 594)


class Phone:
    """The stand-in OS and a phone with control (`take=False`: only looking)."""

    def __init__(self, browser, *os_args, size=UP, take=True, scene="liniste", before=""):
        self.s = Setup("--scena", scene, *os_args)
        self.context = browser.new_context(viewport={"width": size[0], "height": size[1]}, device_scale_factor=3, is_mobile=True, has_touch=True)
        self.page = self.context.new_page()
        if before:
            self.page.add_init_script(before)
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.cdp = self.context.new_cdp_session(self.page)
        self.fingers = {}
        connect(self.page, self.s)
        state(self.page, "conectat")
        until(self.page, "cifre.cadre.length > 0")
        if take:
            self.page.tap("#b-comenzi")
            self.page.tap("#b-control")
            password = self.s.os.wait("parola ").split()[-1]
            self.page.wait_for_selector("#r-parola:not([hidden])")
            self.page.fill("#parola", password)
            self.page.tap("#b-parola")
            state(self.page, "conectat, cu control")
            self.page.tap("#b-comenzi")
        time.sleep(0.3)
        self.look()

    def look(self):
        """Where the picture and its place are now."""
        self.box = self.page.locator("#panza").bounding_box()
        self.loc = self.page.locator("#loc").bounding_box()
        self.scale = 1920 / self.box["width"]

    def css(self, x, y):
        return self.box["x"] + (x + 0.5) / self.scale, self.box["y"] + (y + 0.5) / self.scale

    def os(self, x, y):
        return (x - self.box["x"]) * self.scale, (y - self.box["y"]) * self.scale

    def middle(self):
        return self.loc["x"] + self.loc["width"] / 2, self.loc["y"] + self.loc["height"] / 2

    # ----- fingers -----
    def _send(self, kind):
        points = [{"x": x, "y": y, "id": i} for i, (x, y) in sorted(self.fingers.items())]
        self.cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": points})

    def down(self, finger, x, y):
        self.fingers[finger] = (x, y)
        self._send("touchStart")

    def move(self, **to):
        """move(a=(x, y), b=(x, y))"""
        for name, at in to.items():
            self.fingers["ab".index(name)] = at
        self._send("touchMove")

    def up(self, *which):
        """All of them, or the ones named (then the others stay)."""
        for f in which or list(self.fingers):
            del self.fingers[f]
        self._send("touchMove" if self.fingers else "touchEnd")

    def cancel(self):
        self.fingers.clear()
        self._send("touchCancel")

    def tap(self, x, y, hold=0.03):
        self.down(0, x, y)
        time.sleep(hold)
        self.up()

    def pinch(self, x, y, start, end, steps=20, shift=(0, 0)):
        self.down(0, x - start / 2, y)
        self.down(1, x + start / 2, y)
        for i in range(1, steps + 1):
            d, mx, my = start + (end - start) * i / steps, x + shift[0] * i / steps, y + shift[1] * i / steps
            self.move(a=(mx - d / 2, my), b=(mx + d / 2, my))
            time.sleep(0.016)
        time.sleep(0.05)
        self.up(1)
        self.up()
        time.sleep(0.1)
        self.look()

    # ----- the keyboard of a phone: a key without a name, then the text changes -----
    def _nameless(self, key="Unidentified"):
        self.cdp.send("Input.dispatchKeyEvent", {"type": "rawKeyDown", "windowsVirtualKeyCode": 229, "key": key, "code": ""})

    def compose(self, text):
        """The word in work is now `text` (the keyboard may still change it)."""
        self._nameless()
        self.cdp.send("Input.imeSetComposition", {"text": text, "selectionStart": len(text), "selectionEnd": len(text)})

    def commit(self, text):
        """The word in work (or nothing) becomes `text` for good."""
        self._nameless()
        self.cdp.send("Input.insertText", {"text": text})

    def word(self, text, end=" "):
        for i in range(1, len(text) + 1):
            self.compose(text[:i])
            time.sleep(0.01)
        self.commit(text + end)

    def delete(self):
        self.cdp.send("Input.dispatchKeyEvent", {"type": "rawKeyDown", "windowsVirtualKeyCode": 8, "key": "Backspace", "code": "", "commands": ["deleteBackward"]})
        self.cdp.send("Input.dispatchKeyEvent", {"type": "keyUp", "windowsVirtualKeyCode": 8, "key": "Backspace", "code": ""})

    def enter(self):
        self.cdp.send("Input.dispatchKeyEvent", {"type": "keyDown", "windowsVirtualKeyCode": 13, "key": "Enter", "code": "", "text": "\r"})
        self.cdp.send("Input.dispatchKeyEvent", {"type": "keyUp", "windowsVirtualKeyCode": 13, "key": "Enter", "code": ""})

    def quiet(self):
        """What a browser would do by itself with these fingers: enlarge or scroll the page."""
        return self.page.evaluate("[visualViewport.scale, scrollX, scrollY, document.documentElement.scrollHeight <= innerHeight,"
                                  " document.documentElement.scrollWidth <= innerWidth]") == [1, 0, 0, True, True]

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
        check("  nicio eroare in pagina, niciun rand refuzat", not self.errors and not [f for f in r["fapte"] if f.startswith("refuzat")],
              self.errors or [f for f in r["fapte"] if f.startswith("refuzat")] or "")
        self.context.close()
        self.s.stop()
        return r


def pressed(report):
    return [tuple(map(int, f[1:])) for f in of(report, "apasat")]


def near(asked, got, scale):
    limit = math.ceil(scale / 2)
    return len(asked) == len(got) and all(abs(a[0] - g[1]) <= limit and abs(a[1] - g[2]) <= limit for a, g in zip(asked, got))


def written(report):
    """The text an editor would hold after these keys and texts."""
    t = []
    for f in report["fapte"]:
        if f.startswith("text "):
            t += f[5:]
        elif f.startswith("tasta + Backspace"):
            del t[-1:]
        elif f.startswith("tasta + Enter"):
            t.append("\n")
    return "".join(t)


def taps(browser, pictures):
    for name, size, zoom in [("in picioare", UP, False), ("culcat", LYING, False), ("marit", UP, True)]:
        p = Phone(browser, size=size)
        if zoom:
            p.pinch(*p.middle(), 80, 330)
        # Among the places that can be seen.
        x0, y0 = max(p.box["x"], p.loc["x"]), max(p.box["y"], p.loc["y"])
        x1, y1 = min(p.box["x"] + p.box["width"], p.loc["x"] + p.loc["width"]), min(p.box["y"] + p.box["height"], p.loc["y"] + p.loc["height"])
        places = [(x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy) for fx, fy in [(0.03, 0.04), (0.9, 0.07), (0.5, 0.5), (0.08, 0.93), (0.96, 0.95)]]
        for at in places:
            p.tap(*at)
            time.sleep(0.5)
        if pictures:
            p.page.screenshot(path=os.path.join(pictures, f"t3-{name.replace(' ', '-')}.png"))
        if name == "in picioare":  # beside the picture: nothing
            p.tap(p.loc["x"] + 100, p.loc["y"] + 20)
        for at in places if name == "in picioare" else []:
            p.tap(*at, hold=0.7)
            time.sleep(0.1)
        quiet = p.quiet()
        r = p.end()
        got, up = pressed(r), of(r, "ridicat")
        asked = [p.os(*at) for at in places]
        check(f"P1 o atingere, {name}: 5 din 5 la pixelul cerut", near(asked, got[:5], p.scale) and all(g[0] == 1 for g in got[:5]) and quiet,
              f"1 pixel al paginii = {p.scale:.1f} ai OS-ului")
        if name == "in picioare":
            check("P2 tinut apasat: 5 din 5 clicuri dreapta, niciun clic in plus, si niciunul de langa imagine",
                  near(asked, got[5:], p.scale) and all(g[0] == 2 for g in got[5:]) and len(up) == 10)

    for name, args in [("locala", []), ("lenta + tremur", [*SLOW, "--tremur", "80"])]:
        p = Phone(browser, *args)
        rnd = random.Random(3)
        for i in range(20):
            x, y = p.css(100 + i * 85, 300 + 37 * i % 600)
            angle = rnd.random() * 2 * math.pi
            p.tap(x, y)
            time.sleep(0.12)
            p.tap(x + 12 * math.cos(angle), y + 12 * math.sin(angle))
            time.sleep(0.5)
        n = len(of(p.end(), "dublu"))
        check(f"P3 dubla atingere, {name}", n >= (19 if args else 20), f"{n} din 20")


def drags(browser):
    p = Phone(browser)
    x, y = p.css(*FILES)
    p.down(0, x, y)
    for i in range(1, 41):
        p.move(a=(x - 3 * i, y - 1.5 * i))
        if i == 20:
            p.down(1, x - 200, y + 40)
        time.sleep(0.012)
    p.up(1)
    p.move(a=(x - 121, y - 61))
    p.up()
    r = p.end()
    end = [tuple(map(int, f[2:])) for f in of(r, "lasata")]
    want = (1152 - 121 * p.scale, 594 - 61 * p.scale)
    off = max(abs(end[0][0] - want[0]), abs(end[0][1] - want[1])) if len(end) == 1 else 9999
    check("P4 trasa direct, cu un al doilea deget pus pe drum", off <= math.ceil(p.scale) and held(r)[0] == 0 and not of(r, "rotita"), f"abatere {off:.1f} px, limita {math.ceil(p.scale)}")

    p = Phone(browser)
    p.pinch(*p.css(*FILES), 80, 200)
    x, y = p.css(*FILES)
    p.down(0, x, y)
    time.sleep(0.65)
    ring = p.page.locator("#inel").is_visible()
    for i in range(1, 41):
        p.move(a=(x - 2 * i, y - 1.5 * i))
        time.sleep(0.012)
    p.up()
    r = p.end()
    end = [tuple(map(int, f[2:])) for f in of(r, "lasata")]
    want = (1152 - 80 * p.scale, 594 - 60 * p.scale)
    off = max(abs(end[0][0] - want[0]), abs(end[0][1] - want[1])) if len(end) == 1 else 9999
    check("P4 trasa dupa tinut apasat, in imaginea marita", ring and off <= math.ceil(p.scale) and held(r)[0] == 0, f"abatere {off:.1f} px, limita {math.ceil(p.scale)}")


def two(browser):
    p = Phone(browser)
    rnd, want, zoomed = random.Random(5), [], 0
    cx, cy = p.middle()
    for i in range(20):
        dx, dy = [(0, -1), (0, 1), (-1, 0), (1, 0)][i % 4]
        side = i // 4 % 2                      # the fingers beside one another, or one under the other
        gap, way, steps = 70 + 6 * i, 100 + 5 * i, 12 + i
        a0, b0 = ((cx - gap / 2, cy), (cx + gap / 2, cy)) if side else ((cx, cy - gap / 2), (cx, cy + gap / 2))
        p.down(0, *a0)
        time.sleep(0.02 if i % 3 else 0.06)
        p.down(1, *b0)
        for k in range(1, steps + 1):
            j = [rnd.uniform(-2, 2) if k < steps else 0 for _ in range(4)]
            m = way * k / steps
            p.move(a=(a0[0] + dx * m + j[0], a0[1] + dy * m + j[1]), b=(b0[0] + dx * m + j[2], b0[1] + dy * m + j[3]))
            time.sleep(0.014)
        time.sleep(0.04)
        p.up(i % 2)
        p.up()
        time.sleep(0.12)
        want.append([-dx * (way // 30) * 120, -dy * (way // 30) * 120])
        if p.page.inner_text("#b-marime") != "Încape":
            zoomed += 1
            p.page.tap("#b-marime")
        p.tap(cx, cy)                          # a mark between one gesture and the next
        time.sleep(0.05)
    quiet = p.quiet()
    r = p.end()
    each, now, whole = [], [0, 0], True
    for f in of(r, "rotita", "apasat"):
        if f[0] == "apasat":
            each.append(now)
            now = [0, 0]
        else:
            now = [now[0] + int(f[1]), now[1] + int(f[2])]
            whole &= int(f[1]) % 120 == int(f[2]) % 120 == 0
    good = sum(a == b for a, b in zip(each, want))
    check("P5 doua degete impreuna: 20 din 20 rotita, trepte intregi, suma ceruta la fiecare", zoomed == 0 and each == want and whole and quiet and all(any(w) for w in want),
          f"{good} din 20, mariri {zoomed}")


def zoom(browser, pictures):
    for name, take in [("P6 cu control", True), ("P11 doar privit", False)]:
        p = Phone(browser, take=take)
        x, y = p.box["x"] + p.box["width"] * 0.6, p.box["y"] + p.box["height"] * 0.4
        before = p.os(x, y)
        p.pinch(x, y, 60, 300, shift=(-30, 20))
        after = p.os(x - 30, y + 20)
        off = max(abs(a - b) for a, b in zip(before, after)) / p.scale
        big = p.box["width"] / p.loc["width"]
        if pictures and take:
            p.page.screenshot(path=os.path.join(pictures, "t3-marit.png"))
        cx, cy = p.middle()
        a = p.os(cx, cy)
        p.down(0, cx, cy)
        for i in range(1, 21):
            p.move(a=(cx + 4 * i, cy - i))
            time.sleep(0.014)
        time.sleep(0.05)
        p.up()
        time.sleep(0.1)
        p.look()
        walked = p.os(cx + 80, cy - 20)
        slip = max(abs(u - v) for u, v in zip(a, walked)) / p.scale
        # The first pixels tell a walk from a tap: they are lost.
        check(f"{name}: marirea tine locul de sub degete; un deget plimba", off <= 2 and 4.5 < big < 5.5 and slip <= 16 and p.quiet(),
              f"x {big:.2f}, abatere {off:.1f} px; plimbat, abatere {slip:.1f} px")
        if not take:
            p.down(0, cx, cy)
            time.sleep(0.6)
            for i in range(1, 15):
                p.move(a=(cx + 3 * i, cy))
                time.sleep(0.014)
            p.up()
            p.page.evaluate("document.getElementById('b-marime').click()")
            time.sleep(0.1)
            p.down(0, cx - 40, cy)
            p.down(1, cx + 40, cy)
            for i in range(1, 15):
                p.move(a=(cx - 40, cy - 6 * i), b=(cx + 40, cy - 6 * i))
                time.sleep(0.014)
            p.up()
            check("P11 fara control: fara butoane mari si fara tastatura", p.page.locator("#rapide").is_hidden() and p.page.locator("#b-tastatura").is_hidden())
        else:
            p.pinch(cx, cy, 300, 40)
            check("P6 apropiate: din nou tot ecranul", p.page.inner_text("#b-marime") == "Încape" and abs(p.box["width"] - 390) < 1)
        r = p.end()
        check(f"{name}: niciun rand de mouse, rotita sau taste la OS", not r["randuri"], r["randuri"][:3] or "")


def keyboard(browser, pictures):
    p = Phone(browser)
    p.page.tap("#b-tastatura")
    has = "document.activeElement.id === 'scris'"
    opened = p.page.evaluate(has)
    want = ""
    p.word("telecomanda")
    want += "telecomanda "
    for w in ("m", "me", "mer", "merg"):      # corrected by the keyboard when the word ends
        p.compose(w)
    p.commit("merge ")
    want += "merge "
    p.compose("tele")                          # chosen from the proposals
    p.commit("telefonul ")
    want += "telefonul "
    p.word("șase", " ")
    p.commit("ăâîșțĂÂÎȘȚ")
    want += "șase ăâîșțĂÂÎȘȚ"
    for _ in range(4):
        p.delete()
    want = want[:-4]
    p.enter()
    want += "\n"
    p.commit("ab")
    p.enter()
    want += "ab\n"
    for _ in range(3):                         # past what this field knows: the line end and `ab` go in the OS
        p.delete()
    want = want[:-3]
    p.commit("1 < 2 & \"x\" \\ {y}; ")
    want += "1 < 2 & \"x\" \\ {y}; "
    p.compose("cuvant")                       # a word in work, deleted letter by letter
    for i in range(5, 0, -1):
        p.compose("cuvant"[:i])
    p.commit("cu")
    want += "cu"
    p.commit("🙂")
    p.delete()
    r = p.end()
    got = written(r)
    check("P7 tastatura telefonului: textul din OS = textul din camp", opened and got == want, "" if got == want else f"{got!r}, asteptat {want!r}")

    # P8, P9: the big buttons, with the phone's keyboard open.
    p = Phone(browser)
    p.page.tap("#b-tastatura")
    small = p.page.evaluate("[...document.querySelectorAll('#rapide button, #bara button')].filter(b => b.offsetParent && b.offsetHeight < 48).map(b => b.textContent)")
    stays = []
    for i, _ in enumerate(["Esc", "Tab", "Ctrl"]):
        p.page.tap(f"#rapide button >> nth={i}")
        stays.append(p.page.evaluate(has))
    p.commit("c")
    p.page.tap("#rapide button >> nth=3")
    p.page.tap("#rapide button[title='Sus']")
    p.commit("x")
    p.tap(*p.css(400, 300))
    time.sleep(0.2)
    stays.append(p.page.evaluate(has))
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "t3-butoane.png"))
    b = p.page.locator("#rapide button[title='Jos']")
    b.scroll_into_view_if_needed()
    b = b.bounding_box()
    p.tap(b["x"] + 20, b["y"] + 20, hold=1.5)
    time.sleep(0.6)
    stays.append(p.page.evaluate(has))
    r = p.end()
    ks = [f"{f[1]}{f[2]}{f[3]}" for f in of(r, "tasta")]
    want = ["+Escape0", "-Escape0", "+Tab0", "-Tab0", "+ControlLeft2", "+KeyC2", "-KeyC2", "-ControlLeft0", "+AltLeft4", "+ArrowUp4", "-ArrowUp4", "-AltLeft0"]
    check("P8 butoanele: cel putin 48 px; Ctrl + c si Alt + sageata; tastatura ramane deschisa", not small and ks[:12] == want and all(stays) and written(r) == "x"
          and len(pressed(r)) == 1, "" if ks[:12] == want else (ks[:14], small, stays))
    n = ks.count("+ArrowDown0")
    check("P9 sageata tinuta 1,5 s: se repeta si se opreste", 10 <= n <= 20 and ks.count("-ArrowDown0") == n and held(r) == (0, 0, 0), f"de {n} ori")


def layout(browser, pictures):
    p = Phone(browser, size=LYING)
    most = min(844 / 1920, 390 / 1080) * 1920
    ratio = p.box["width"] / most
    inside = p.page.evaluate("[...document.querySelectorAll('#bara button')].every(b => b.offsetParent === null || b.getBoundingClientRect().bottom <= innerHeight)")
    check("P10 culcat: imaginea fata de cea mai mare care ar incapea pe tot ecranul", ratio >= 0.9 and p.quiet() and inside, f"{100 * ratio:.0f} %")
    p.end()
    # The keyboard open. A phone either makes the page smaller (as here, by its size), or only covers it (`visualViewport`).
    fake = """(() => { const v = new EventTarget(); Object.assign(v, {scale: 1, offsetTop: 0, height: innerHeight, width: innerWidth});
      Object.defineProperty(window, 'visualViewport', {value: v}); })()"""
    for name, size, height, covers in [("in picioare", UP, 500, False), ("in picioare, telefon mic", (360, 640), 340, False), ("culcat", LYING, 190, False),
                                       ("in picioare, tastatura acopera pagina", UP, 500, True)]:
        p = Phone(browser, size=size, before=fake if covers else "")
        p.pinch(*p.middle(), 80, 240)
        low = p.css(*p.os(p.middle()[0], p.loc["y"] + p.loc["height"] * 0.7))
        p.tap(*low)
        touched = p.os(*low)
        p.page.tap("#b-tastatura")
        if covers:
            p.page.evaluate(f"visualViewport.height = {height}; visualViewport.dispatchEvent(new Event('resize'))")
        else:
            p.page.set_viewport_size({"width": size[0], "height": height})
        time.sleep(0.4)
        p.look()
        boxes = [p.page.locator(q).bounding_box() for q in ("#rapide", "#b-tastatura")]
        seen = all(b and b["y"] >= 0 and b["y"] + b["height"] <= height + 0.5 for b in boxes) and p.loc["y"] + p.loc["height"] <= height + 0.5
        x, y = p.css(*touched)
        there = p.loc["x"] <= x <= p.loc["x"] + p.loc["width"] and p.loc["y"] <= y <= p.loc["y"] + p.loc["height"]
        still = p.page.evaluate("[scrollX, scrollY]") == [0, 0] and (covers or p.quiet())
        if pictures:
            p.page.screenshot(path=os.path.join(pictures, f"t3-tastatura-{name.replace(' ', '-').replace(',', '')}.png"))
        check(f"P10 tastatura deschisa, {name}: imaginea, butoanele si locul atins se vad", seen and there and still and p.loc["height"] >= 100,
              f"imaginea are {p.loc['width']:.0f} x {p.loc['height']:.0f}")
        p.end()


def bar(browser):
    """F15 (../predictii/T3b.md): with the phone's keyboard open, one tap is enough for the buttons of the bar."""
    for name, size in [("in picioare", UP), ("culcat", LYING)]:
        p = Phone(browser, size=size)
        p.page.tap("#b-tastatura")
        time.sleep(0.3)
        writing = p.page.evaluate("document.activeElement.id === 'scris'")
        p.page.tap("#b-comenzi")
        time.sleep(0.3)
        opened = p.page.locator("#comenzi").is_visible() and p.page.evaluate("document.activeElement.id !== 'scris'")
        if p.page.locator("#comenzi").is_visible():
            p.page.tap("#b-comenzi")
        p.page.tap("#b-tastatura")
        time.sleep(0.3)
        p.page.tap("#b-gata")
        time.sleep(0.5)
        closed = p.page.inner_text("#stare").startswith("deconectat")
        p.end(close=False)
        check(f"F15 tastatura deschisa, {name}: „Comenzi” si „Închide” din prima atingere", writing and opened and closed, (writing, opened, closed))


def left(browser):
    for name, args in [("legatura cade", ["--pica", "8"]), ("Doar vedere", []), ("gestul luat de telefon", []), ("pagina ascunsa", [])]:
        p = Phone(browser, *args)
        x, y = p.css(*FILES)
        p.down(0, x, y)
        for i in range(1, 21):
            p.move(a=(x - 3 * i, y - i))
            time.sleep(0.012)
        time.sleep(0.2)
        if args:
            p.s.os.wait("tai legatura")
            r = p.end(close=False)
            before, _, after = held(r)
            check(f"P12 {name}: 1 tinut la cadere, 0 ramase", before == 1 and after == 0)
            continue
        if name == "Doar vedere":
            p.page.evaluate("document.getElementById('b-vedere').click()")
        elif name == "pagina ascunsa":
            p.page.evaluate("Object.defineProperty(document, 'hidden', {value: true, configurable: true}); document.dispatchEvent(new Event('visibilitychange'));"
                            " Object.defineProperty(document, 'hidden', {value: false})")
        else:
            p.cancel()
        time.sleep(0.3)
        if p.fingers:
            p.move(a=(x - 90, y - 60))
            p.up()
        r = p.end()
        check(f"P12 {name}: 0 butoane tinute", held(r)[0] == 0 and len(of(r, "ridicat")) == 1 and len(pressed(r)) == 1, of(r, "apasat", "ridicat"))


def times(browser):
    for name, args, slower, limit in [("locala", [], 1, 90), ("lenta", SLOW, 1, 200), ("locala, procesor de 4 ori mai incet", [], 4, 300)]:
        p = Phone(browser, *args)
        p.cdp.send("Emulation.setCPUThrottlingRate", {"rate": slower})
        for i in range(24):
            p.tap(*p.css(100 + 71 * i, 150 + 53 * i % 800))
            time.sleep(0.31 + 0.017 * (i % 7))
        time.sleep(0.6)
        clicks = p.page.evaluate("cifre.clic")
        x, y = p.css(*FILES)
        p.down(0, x, y)
        t0, i = p.page.evaluate("performance.now()"), 0
        end = time.time() + 6
        while time.time() < end:
            i += 1
            p.move(a=(x - 50 + 50 * math.cos(i / 25), y - 30 + 25 * math.sin(i / 15)))
            time.sleep(0.012)
        t1 = p.page.evaluate("performance.now()")
        frames = [t for t in p.page.evaluate("cifre.cadre") if t0 < t <= t1]
        p.up()
        p.end()
        med, rate = pct(clicks, 0.5), len(frames) / ((t1 - t0) / 1000)
        check(f"P13 {name}: atingere -> imagine, mediana <= {limit} ms; fereastra trasa >= 10 cadre / s", len(clicks) == 24 and med <= limit and rate >= 10,
              f"{med:.0f} ms, p95 {pct(clicks, 0.95):.0f} ms, {rate:.1f} cadre / s")


def old(browser):
    p = Phone(browser, "--vechi")
    p.tap(*p.css(500, 400))
    p.page.tap("#b-tastatura")
    p.commit("ab ")
    p.delete()
    p.enter()
    p.page.tap("#rapide button >> nth=0")
    only = p.page.evaluate("[...document.querySelectorAll('#rapide button')].filter(b => b.offsetParent).map(b => b.title)")
    r = p.end()
    first = r["randuri"][0].split()
    at = first[0] == "atingere" and abs(int(first[1]) - 500) <= math.ceil(p.scale / 2) and abs(int(first[2]) - 400) <= math.ceil(p.scale / 2)
    check("P14 OS-ul de dinainte, cu degetul: randurile de azi", at and r["randuri"][1:] == ["text ab ", "tasta Backspace", "tasta Enter", "tasta Esc"]
          and "Ctrl" not in only and "F1" in only, r["randuri"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--poze")
    ap.add_argument("--doar", help="numele unei singure parti")
    a = ap.parse_args()
    parts = {"taps": lambda b: taps(b, a.poze), "drags": drags, "two": two, "zoom": lambda b: zoom(b, a.poze), "keyboard": lambda b: keyboard(b, a.poze),
             "layout": lambda b: layout(b, a.poze), "bar": bar, "left": left, "times": times, "old": old}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        print(f"proba: Chromium {browser.version}")
        for name, part in parts.items():
            if a.doar in (None, name):
                part(browser)
        browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
