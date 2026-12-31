#!/usr/bin/env python3
"""The proof of T1-h: a window dragged with the mouse, against the real OS in QEMU: how many bytes a frame has, and whether the
page's copy is the OS's screen afterwards.

  python3 proba_t1h.py --os DIR [--mare] [--mutare] [--doar "y1 y4 y7 x6"] [--poze DIR]

DIR as in proba_t1g.py. `--mare`: the OS at 1920 x 1080, else 1280 x 800. `--mutare`: the OS has predare/T1h-mutare.diff, so a
frame of the drag must be small; without it the figures are only told. The paths of the mouse are the same at every run.
The predictions: ../predictii/T1h.md.
"""
import argparse
import math
import os
import sys
import time

from playwright.sync_api import sync_playwright

import proba
from proba import check, pct
from proba_t1g import Page, RealOs
from proba_t3b import MODEL, buttons, differ
from proba_t3c import heard, still

SMALL = 2500                                   # bytes of a middle frame of the drag, with the hint (Y2)


def frames(page, t0):
    """The bytes of the frames since the page's time `t0`."""
    return page.evaluate(f"cifre.octeti.filter(x => x[0] > {t0}).map(x => x[1])")


def told(name, sizes, seconds):
    return f"{name}: {len(sizes) / seconds:.1f} cadre / s; octeti pe cadru: mediana {pct(sizes, 0.5):.0f}, p95 {pct(sizes, 0.95):.0f}, cel mai mare {max(sizes)}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--os", required=True)
    ap.add_argument("--poze")
    ap.add_argument("--mare", action="store_true")
    ap.add_argument("--mutare", action="store_true")
    ap.add_argument("--doar", default="y1 y4 y7 x6")
    a = ap.parse_args()
    parts, repo = a.doar.lower().split(), os.path.abspath(a.os)
    w, h = (1920, 1080) if a.mare else (1280, 800)
    size = ["-vga", "none", "-device", "bochs-display,xres=1920,yres=1080,vgamem=64M"] if a.mare else []
    real = RealOs(repo, extra=["-m", "1G", "-cpu", "max", *size], stick=[(os.path.join(repo, *MODEL), "/kronos/" + MODEL[-1])])
    real.width, real.height = real.picture()[:2]
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            print(f"proba: Chromium {browser.version}, OS {real.width} x {real.height}", flush=True)
            s = Page(browser, real)
            page = s.page
            at = lambda x, y: s.spot(x, y, w, h)

            def shot(name):
                if a.poze:
                    page.screenshot(path=os.path.join(a.poze, f"t1h-{name}.png"))

            def program(name):
                page.mouse.click(*at(134, h - 15))
                time.sleep(1.5)
                page.keyboard.type(name, delay=60)
                time.sleep(1)
                page.keyboard.press("Enter")
                time.sleep(4)

            def drag(x, y, path, seconds):
                """The button held at (x, y), then the mouse along `path(0..1)` (how far from there); the frames' bytes."""
                page.mouse.move(*at(x, y))
                time.sleep(0.5)
                page.mouse.down()
                time.sleep(0.3)
                t0, start = page.evaluate("performance.now()"), time.time()
                while (t := (time.time() - start) / seconds) < 1:
                    dx, dy = path(t)
                    page.mouse.move(*at(x + dx, y + dy))
                    time.sleep(0.016)
                got = frames(page, t0)
                page.mouse.up()
                time.sleep(1)
                return got
            s.link()
            s.control()
            page.mouse.click(*at(640, 300))    # the window of the first start
            page.keyboard.press("Escape")
            time.sleep(1.5)
            program("kronos")
            (x, y), = buttons(real)
            grab = x - 150, y + 8              # its title, left of the buttons
            if "y1" in parts:
                turn = lambda t: (130 * math.sin(6 * math.pi * t), 60 * math.sin(10 * math.pi * t))
                before = still(real)
                got = drag(*grab, turn, 8)
                shot("tras")
                good = s.same()
                page.mouse.move(*at(*grab))
                now = differ(before, still(real))
                check("Y1 / Y2 fereastra Kronos trasa peste desktop" + (f": mediana <= {SMALL} de octeti" if a.mutare else " (doar cifrele)"), len(got) > 20 and (not a.mutare or pct(got, 0.5) <= SMALL), told("trasa", got, 8))
                check("Y3 dupa tras: copia identica", good is True, f"ecranul fata de inainte: {now}")
            if "y4" in parts:
                program("editor")
                page.keyboard.type("un rand scris inainte de tras", delay=30)
                time.sleep(1)
                # The editor is in front: its close button is the one that is not Kronos's.
                old = buttons(real)
                mine = max(old, key=lambda b: abs(b[0] - x) + abs(b[1] - y))
                right, down = w - mine[0] + 100, h - mine[1] - 60
                over = lambda t: (right * math.sin(math.pi * t) ** 2 - 200 * math.sin(4 * math.pi * t) ** 2, down * math.sin(2 * math.pi * t) ** 2)
                refused = page.inner_text("#mesaje").count("REFUZAT")
                got = drag(mine[0] - 150, mine[1] + 8, over, 8)
                middle = drag(mine[0] - 150, mine[1] + 8, lambda t: (right * t, down * t), 2)
                shot("margine")
                check("Y4 trasa peste alta si pana dincolo de margini: copia identica, nimic refuzat", s.same() is True and page.evaluate("cifre.legari") == 1
                      and page.inner_text("#mesaje").count("REFUZAT") == refused and len(got) > 20, told("trasa", got, 8) + f"; pana dincolo de colt: mediana {pct(middle, 0.5):.0f}")
            if "y7" in parts:
                page.mouse.move(*at(300, 300))
                time.sleep(1)
                t0, start = page.evaluate("performance.now()"), time.time()
                while (t := (time.time() - start) / 6) < 1:
                    page.mouse.move(*at(300 + 250 * math.sin(6 * math.pi * t), 300 + 200 * math.sin(10 * math.pi * t)))
                    time.sleep(0.016)
                mouse = frames(page, t0)
                t0 = page.evaluate("performance.now()")
                page.keyboard.type("litera cu litera, fara graba", delay=200)
                keys = frames(page, t0)
                check("Y7 mouse-ul miscat si scrisul (doar cifrele)", len(mouse) > 10 and len(keys) > 10 and s.same() is True, told("mouse", mouse, 6) + " | " + told("scris", keys, 28 * 0.2))
            if "x6" in parts:
                bx, by = min(buttons(real))    # Kronos (the editor, if it is there, is past the corner of the screen)
                page.mouse.click(*at(bx - 12, by + 8))
                time.sleep(1.5)
                page.mouse.move(*at(w // 2, h // 2))
                before, n = still(real), len(real.log())
                page.mouse.click(*at(30, h - 16))
                opened = heard(real, n, "desktop: meniu deschis")
                page.mouse.move(*at(w // 2, h // 2))
                box = differ(before, still(real))
                shot("meniu")
                page.mouse.click(*at(w // 2, h // 2))
                left = differ(before, still(real))
                check("X6 Kronos pe tot ecranul, Start: meniul se vede; un clic alaturi il inchide", opened and box is not None and box[2] - box[0] > 100
                      and box[0] < 60 and (left is None or left[2] - left[0] < 40) and s.same() is True, f"meniul {box}; dupa: {left}")
            check("nicio eroare in pagina", not s.errors, s.errors or "")
            s.close()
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
