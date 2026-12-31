#!/usr/bin/env python3
"""The proof of T2-g: the wheel of a mouse, a touchpad and two fingers of a phone, against the real OS in QEMU: they scroll
the conversation in Kronos's window.

  python3 proba_t2g.py --os DIR [--doar calculator|telefon] [--poze DIR] [--azi]

DIR as in proba_t1g.py; the phone is the one of proba_t3b.py. The OS must have predare/T2g-rotita.diff; `--azi`: it does not
(as on 31 December 2026), and then nothing may move and the page must say why. A conversation of 12 questions waits on the
stick. How far it is scrolled is read from the OS's own log, not from the page. The predictions: ../predictii/T2g.md.
"""
import argparse
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright

import proba
from proba import check, commands, state
from proba_t1d import control_off
from proba_t1g import Page, RealOs, back
from proba_t3b import MODEL, SEARCH, RealPhone, buttons, differ
from proba_t3c import labels

PAIRS = 12
NEWEST = "istoricul inapoi la cele noi (rotita)"


def scrolls(real, at):
    """Every place of the conversation since the log's first `at` characters, in bubbles above the newest one."""
    rows = re.findall(r"kronos: fereastra: (?:rotita: (\d+) bule mai sus|" + re.escape(NEWEST) + ")", real.log()[at:])
    return [int(n or 0) for n in rows]


def after(real, do, seconds=1.2):
    """What `do` scrolled."""
    at = len(real.log())
    do()
    time.sleep(seconds)
    return scrolls(real, at)


def last(rows):
    return rows[-1] if rows else None


def on_kronos(real):
    """A point of the conversation: left of the window's close button and well below it."""
    x, y = buttons(real)[0]
    return x - 300, y + 250


def computer(browser, real, today, shot):
    s = Page(browser, real)
    s.link()
    page = s.page
    s.control()
    page.mouse.click(*s.spot(640, 300))        # the window of the first start
    page.keyboard.press("Escape")
    time.sleep(1.5)
    empty = real.picture()

    def program(name):
        page.mouse.click(*s.spot(*SEARCH))
        time.sleep(1.5)
        page.keyboard.type(name, delay=60)
        time.sleep(1)
        page.keyboard.press("Enter")
        time.sleep(4)
    program("kronos")
    shot(page, "kronos")
    x, y = on_kronos(real)
    page.mouse.move(*s.spot(x, y))
    time.sleep(0.5)
    before = real.picture()
    told = "nu știe încă de rotiță"
    if today:
        moved = after(real, lambda: [page.mouse.wheel(0, -100) for _ in range(3)])
        check("W1 OS-ul de azi: nimic nu se misca, pagina o spune o data, controlul ramane", moved == [] and differ(before, real.picture()) is None and s.messages().count(told) == 1
              and page.inner_text("#stare").startswith("conectat, cu control"), f"{moved} | {s.messages()[:120]!r}")
        check("nicio eroare in pagina", not s.errors, s.errors or "")
        s.close()
        return
    up = after(real, lambda: page.mouse.wheel(0, -100))
    box = differ(before, real.picture())
    down = after(real, lambda: page.mouse.wheel(0, 100))
    check("W3 o treapta in sus = o bula mai sus, una in jos = inapoi", up == [1] and down == [0] and box is not None, f"{up} {down}, schimbat {box}")
    # The page sends the wheel only to an OS whose `SAL ` has `rotita`; else it says so.
    check("W2 pagina stie ca OS-ul are rotita", up + down != [] and told not in s.messages(), s.messages()[:120].replace("\n", " / "))
    up = after(real, lambda: [page.mouse.wheel(0, -100) for _ in range(5)])
    shot(page, "cinci-sus")
    check("W4 cinci trepte repede: cinci bule", last(up) == 5 and s.same() is True, up)
    page.mouse.move(*s.spot(x, y))

    def pad():
        """As a touchpad gives them. Playwright's own `wheel` says a whole step (`wheelDelta` 120) however small the move."""
        for _ in range(12):
            page.evaluate("""([x, y]) => document.getElementById("panza").dispatchEvent(new WheelEvent("wheel",
                { clientX: x, clientY: y, deltaY: -16.667, wheelDeltaY: 50, bubbles: true, cancelable: true }))""", list(s.spot(x, y)))
            time.sleep(0.03)
    up = after(real, pad)
    check("W5 touchpad: 12 miscari de cate o sesime de treapta = 2 bule", last(up) == 7, up)
    after(real, lambda: [page.mouse.wheel(0, 100) for _ in range(9)])
    at0 = real.picture()
    program("editor")
    kr = differ(empty, at0)
    side = kr[0] + 40, (kr[1] + kr[3]) // 2    # Kronos's left edge: the editor opens to the right of it
    n = labels(real)
    page.mouse.move(*s.spot(*side))
    up = after(real, lambda: [page.mouse.wheel(0, -100) for _ in range(2)])
    shot(page, "alta-fereastra")
    page.keyboard.type("scris aici", delay=30)
    time.sleep(0.5)
    got = back(s).rstrip("\n")
    check("W6 rotita merge la fereastra de sub mouse, cea din fata ramane in fata si primeste tastele", last(up) == 2 and labels(real) == n and got == "scris aici", f"{up}, etichete {n} -> {labels(real)}, {got!r}")
    check("copia identica", s.same() is True)
    commands(page)
    page.click("#b-vedere")
    end = time.time() + 20
    while not control_off(page) and time.time() < end:
        time.sleep(0.2)
    off = control_off(page)
    page.mouse.move(*s.spot(*side))
    moved = after(real, lambda: [page.mouse.wheel(0, 100) for _ in range(2)])
    check("W10 fara control rotita nu misca nimic", off and moved == [], f"{page.inner_text('#stare')!r} {moved}")
    check("nicio eroare in pagina", not s.errors, s.errors or "")
    s.close()


def phone(browser, real, today, shot):
    p = RealPhone(browser, real)
    page = p.page
    p.take()
    p.at(640, 300)
    p.keyboard()
    p.big("Esc")
    time.sleep(1.5)
    p.program("kronos")
    time.sleep(2)
    p.keyboard(False)
    p.whole()
    shot(page, "telefon-kronos")
    x, y = on_kronos(real)

    def two(dy, cx, cy):
        """Two fingers side by side, moved together."""
        p.down(0, cx - 40, cy)
        p.down(1, cx + 40, cy)
        for i in range(1, 21):
            p.move(a=(cx - 40, cy + dy * i / 20), b=(cx + 40, cy + dy * i / 20))
            time.sleep(0.016)
        p.up(1)
        p.up()

    def one(dx, dy, cx, cy):
        p.down(0, cx, cy)
        for i in range(1, 13):
            p.move(a=(cx + dx * i / 12, cy + dy * i / 12))
            time.sleep(0.016)
        p.up()
    cx, cy = p.css(x, y)
    if today:
        moved = after(real, lambda: two(90, cx, cy))
        check("W1 pe telefon, OS-ul de azi: nimic nu se misca, pagina o spune", moved == [] and "nu știe încă de rotiță" in page.inner_text("#mesaje"), moved)
        p.context.close()
        return
    up, down = after(real, lambda: two(91, cx, cy)), after(real, lambda: two(-91, cx, cy))
    single = after(real, lambda: one(0, 60, cx, cy))
    check("W8 doua degete in jos 90 de pixeli: 3 bule mai sus; in sus: inapoi; un deget: nimic", last(up) == 3 and last(down) == 0 and single == [], f"{up} {down} {single}")
    page.tap("#b-marime")
    time.sleep(0.5)
    p.look()
    name, (mx, my) = page.inner_text("#b-marime"), p.middle()
    one(-60, 0, mx, my)                        # the picture is on its way over the window
    time.sleep(0.5)
    p.look()
    ox, oy = p.os(mx, my)
    b = buttons(real)[0]
    inside = b[0] - 900 < ox < b[0] and b[1] + 20 < oy < b[1] + 500
    up = after(real, lambda: two(61, mx, my))
    shot(page, "telefon-marit")
    p.look()
    before = p.box
    pan = after(real, lambda: one(-50, 0, mx, my))
    p.look()
    walked = before["x"] - p.box["x"]
    size = p.box["width"]
    big = after(real, lambda: p.pinch(mx, my, 80, 130))
    check(f"W9 la „{name}”: doua degete deruleaza, un deget plimba, departate maresc", inside and last(up) == 2 and pan == [] and walked > 20 and big == [] and p.box["width"] > 1.2 * size,
          f"degetele peste ({ox:.0f}, {oy:.0f}); {up}; plimbat {walked:.0f} px {pan}; marit x {p.box['width'] / size:.2f} {big}")
    p.whole()
    check("copia identica, controlul a ramas", p.same() is True and page.inner_text("#stare").startswith("conectat, cu control"))
    check("nicio eroare in pagina", not p.errors, p.errors or "")
    p.context.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--os", required=True)
    ap.add_argument("--poze")
    ap.add_argument("--azi", action="store_true")
    ap.add_argument("--doar", default="calculator telefon")
    a = ap.parse_args()
    repo = os.path.abspath(a.os)
    for name, part in (("calculator", computer), ("telefon", phone)):
        if name not in a.doar.split():
            continue
        history = os.path.join(a.poze or "/tmp", f"conversatie-{os.getpid()}.txt")
        with open(history, "w") as f:
            f.write("".join(f"Intrebare: intrebarea {i}\nRaspuns: raspunsul {i}, de proba.\n\n" for i in range(1, PAIRS + 1)))
        real = RealOs(repo, extra=["-m", "1G", "-cpu", "max"], stick=[(os.path.join(repo, *MODEL), "/kronos/" + MODEL[-1]), (history, "/kronos/conversatie.txt")])
        os.remove(history)

        def shot(page, what):
            if a.poze:
                page.screenshot(path=os.path.join(a.poze, f"t2g-{what}.png"))
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                part(browser, real, a.azi, shot)
                browser.close()
        except BaseException:
            print("\n".join(real.log().splitlines()[-25:]))
            raise
        finally:
            real.stop()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"), flush=True)


if __name__ == "__main__":
    main()
    sys.exit(0 if proba.ok_all else 1)
