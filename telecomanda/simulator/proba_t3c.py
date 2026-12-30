#!/usr/bin/env python3
"""The proof of T3-c: the phone (made by Chromium, only fingers) and the OS's new desktop: the labels of the open windows on
the taskbar, the edge of the screen, the corner of a window, and the OS at the workstation's 1920 x 1080.

  python3 proba_t3c.py --os DIR [--doar s4] [--poze DIR] [--mare]

DIR as in proba_t1g.py; the phone is the one of proba_t3b.py. `--mare`: the OS at 1920 x 1080 (S8-S10), else 1280 x 800
(S3-S7, S11, S12). `--meniu`: the OS has predare/T3c-meniu.diff: the edge of the bar answers, and the Start menu is above the
windows with the keys; without it the proof expects the OS as it was on 30 December 2026.
What the OS did is read from its own log and its own screen, not from the page. The predictions: ../predictii/T3c.md.
"""
import argparse
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright

import proba
import proba_t3b
from proba import check, pct, state
from proba_t1g import RealOs
from proba_t3b import MODEL, RealPhone, buttons, differ

FIRST, LABEL, BAR = 194, 180, 32              # the first label's x, their widest, the bar's height (user/src/bin/desktop.rs)
RAISED = "desktop: eticheta -> fereastra in fata"
FINGER = 6                                    # page pixels a finger misses by, up or down: supposed, not measured


def labels(real):
    """How many labels the taskbar has and which one is in front (from 1), as the OS last said."""
    said = re.findall(r"desktop: bara: (\d+) etichete \(in fata: (?:a (\d+)-a|niciuna)\)", real.log())
    return (int(said[-1][0]), int(said[-1][1] or 0)) if said else (0, 0)


def label(i):
    """A point on label `i` (from 1), when no notice is on the bar and the labels have room."""
    return FIRST + LABEL * (i - 1) + 60


def walk(p, x, y):
    """The enlarged picture, moved with one finger until the OS's point (x, y) is well in sight."""
    for _ in range(25):
        p.look()
        (bx, by), (mx, my) = p.css(x, y), p.middle()
        if p.loc["x"] + 24 < bx < p.loc["x"] + p.loc["width"] - 24 and p.loc["y"] + 2 < by < p.loc["y"] + p.loc["height"] - 2:
            return bx, by
        dx, dy = max(-140, min(140, mx - bx)), max(-100, min(100, my - by))
        p.down(0, mx - dx / 2, my - dy / 2)
        for i in range(1, 13):
            p.move(a=(mx - dx / 2 + dx * i / 12, my - dy / 2 + dy * i / 12))
            time.sleep(0.016)
        time.sleep(0.05)
        p.up()
        time.sleep(0.2)
    raise SystemExit(f"proba: ({x}, {y}) nu ajunge la vedere: {p.css(x, y)}, locul {p.loc}")


def heard(real, at, what, seconds=2.5):
    """Whether the OS's log says `what` after its first `at` characters, soon."""
    end = time.time() + seconds
    while time.time() < end:
        if what in real.log()[at:]:
            return True
        time.sleep(0.05)
    return False


def still(real):
    """The OS's screen once it no longer changes."""
    old = real.picture()
    for _ in range(20):
        time.sleep(0.7)
        new = real.picture()
        if differ(old, new) is None or max(differ(old, new)[2] - differ(old, new)[0], differ(old, new)[3] - differ(old, new)[1]) < 40:
            return new                         # only a caret blinks
        old = new
    raise SystemExit("proba: ecranul OS-ului nu se linisteste")


def back_label(real):
    n, front = labels(real)
    return 1 if front != 1 else 2


def small(real, p, shot):
    page, parts = p.page, p.parts
    p.at(640, 300)
    p.keyboard()
    p.big("Esc")                               # the window of the first start
    time.sleep(1.5)
    p.keyboard(False)
    p.whole()
    empty = real.picture()
    at = len(real.log())
    p.program("kronos")
    ok = heard(real, at, "lansator: pornesc /bin/kronos-chat", 5)
    time.sleep(4)
    shot(p, "kronos")
    win = differ(empty, real.picture())
    log = [ln for ln in real.log()[at:].splitlines() if "lansator" in ln or "kronos" in ln]
    if "s3" in parts:
        check("S3 „kronos” + Enter de pe telefon: fereastra „Vorbeste cu Kronos”", ok and len(buttons(real)) == 1, f"{win} | {log[-3:]}")
    if "s7" in parts:
        p.keyboard(False)
        p.whole()
        gx, gy = win[2] - 5, win[3] - 5
        fx, fy = p.css(gx, gy)
        p.down(0, fx, fy)
        time.sleep(0.7)                        # held, then moved = a drag
        for i in range(1, 21):
            p.move(a=(fx - 1.5 * i, fy - i))
            time.sleep(0.03)
        time.sleep(0.3)
        p.up()
        p.at(700, 300)                         # the OS's arrow is in its picture too: away from the corner
        time.sleep(1)
        now = differ(empty, real.picture())
        want = (win[2] - 30 * p.scale, win[3] - 20 * p.scale)
        off = max(abs(now[2] - want[0]), abs(now[3] - want[1]))
        shot(p, "colt")
        check("S7 fereastra micsorata din colt cu degetul: cu cat s-a tras, +-4 puncte ale OS-ului", off <= 4 and now[:2] == win[:2], f"{win} -> {now}, abatere {off:.1f}")
    if not set(parts) & {"s4", "s5", "s6", "s11", "s12"}:
        return
    p.program("editor")
    shot(p, "doua-ferestre")
    p.keyboard(False)
    p.whole()
    if "s4" in parts:
        n, front = labels(real)
        i, at = back_label(real), len(real.log())
        before = real.picture()
        p.at(label(i), before[1] - BAR // 2)
        good = heard(real, at, RAISED)
        time.sleep(1.5)
        shot(p, "eticheta")
        check("S4 o atingere pe eticheta ferestrei din spate: vine in fata, controlul ramane", good and (n, front) != labels(real) and labels(real) == (n, i) and differ(before, real.picture()) is not None
              and page.inner_text("#stare").startswith("conectat, cu control"), f"{(n, front)} -> {labels(real)}, eticheta {i}")
    if "s5" in parts:
        def twenty(enlarged):
            hits = []
            for k in range(20):
                i, at = back_label(real), len(real.log())
                x, y = label(i), real.height - BAR // 2
                bx, by = walk(p, x, y) if enlarged else p.css(x, y)
                dy = -FINGER + 2 * FINGER * k / 19
                p.tap(bx + (k * 7 % 13 - 6), by + dy)
                hits.append((round(dy, 1), heard(real, at, RAISED, 1.2)))
                time.sleep(0.4)
            return hits
        p.look()
        size0 = 24 / p.scale
        a = twenty(False)
        page.tap("#b-marime")
        time.sleep(0.5)
        p.look()
        size1, name = 24 / p.scale, page.inner_text("#b-marime")
        b = twenty(True)
        shot(p, "citet")
        p.whole()
        na, nb = sum(h for _, h in a), sum(h for _, h in b)
        check(f"S5 20 de atingeri cu +-{FINGER} pixeli: incape tot (eticheta {size0:.1f} px) {'>= 16, cu diff-ul' if p.menu else '<= 14'}; „{name}” ({size1:.1f} px) 20", (na >= 16 if p.menu else na <= 14) and nb == 20,
              f"{na} si {nb}; ratate intai: {[d for d, h in a if not h]}; apoi: {[d for d, h in b if not h]}")
    if "s6" in parts:
        said = []
        h = real.height
        for name, x, what in (("Start", 30, "desktop: meniu deschis"), ("Cauta", 134, "lansator"), ("eticheta", None, RAISED)):
            for where in ("mijloc", "margine", "5 px sub", "12 px sub"):
                p.whole()
                at = len(real.log())
                tx = x if x is not None else label(back_label(real))
                bx, by = p.css(tx, h - 16)
                low = p.box["y"] + p.box["height"]
                by = {"mijloc": by, "margine": low - 0.4, "5 px sub": low + 5, "12 px sub": low + 12}[where]
                p.tap(bx, by)
                hit = heard(real, at, what, 2)
                said.append((name, where, hit))
                time.sleep(0.6)
                if hit and name == "Start":     # closed again
                    p.at(30, h - 16)
                    time.sleep(0.8)
                elif hit and name == "Cauta":
                    p.keyboard()
                    p.big("Esc")
                    time.sleep(0.8)
                    p.keyboard(False)
        shot(p, "margine")
        mid = all(h for _, w, h in said if w == "mijloc")
        edge = [h for _, w, h in said if w != "mijloc"]
        if p.menu:
            check("S6 marginea de jos, cu diff-ul: Start, Cauta si eticheta raspund peste tot", mid and all(edge), said)
        else:
            check("S6 marginea de jos a ecranului: Start, Cauta si eticheta nu raspund (asa e OS-ul azi)", mid and not any(edge), said)
    if "s12" in parts:
        p.whole()
        if labels(real)[1] != 1:
            p.at(label(1), real.height - 16)   # Kronos in front
            time.sleep(1)
        x, y = max(buttons(real), key=lambda b: -b[1])
        p.at(x - 20 + 8, y + 8)                # its button "maximize"
        before, at = still(real), len(real.log())
        p.at(30, real.height - 16)
        opened = heard(real, at, "desktop: meniu deschis")
        box = differ(before, still(real))
        shot(p, "start-marit")
        seen = box is not None and box[2] - box[0] > 100
        check("S12 fereastra pe tot ecranul, atins Start: meniul " + ("se vede" if p.menu else "e deschis, dar nu se vede (asa e OS-ul azi)"), opened and seen == p.menu, f"schimbat: {box}")
        if p.menu:
            p.at(1000, 300)                    # beside the menu, on the window
            box = differ(before, still(real))
            check("S12 o atingere alaturi, pe fereastra, inchide meniul", box is None or box[2] - box[0] < 40, f"schimbat: {box}")
        else:
            p.at(30, real.height - 16)
            time.sleep(1)
        x, y = max(buttons(real), key=lambda b: b[0])
        p.at(x - 20 + 8, y + 8)
        time.sleep(1.5)
    if "s11" in parts:
        p.whole()
        n, at = labels(real)[0], len(real.log())
        p.at(30, real.height - 16)
        opened = heard(real, at, "desktop: meniu deschis")
        p.keyboard()
        p.big("Esc")
        time.sleep(2)
        shot(p, "start-esc")
        left = labels(real)[0]
        check("S11 Start, apoi Esc, cu o fereastra deschisa: " + ("se inchide meniul" if p.menu else "se inchide fereastra, nu meniul (asa e OS-ul azi)"), opened and left == (n if p.menu else n - 1), f"ferestre {n} -> {left}")


def large(real, p, shot):
    page = p.page
    if "s8" in p.parts:
        time.sleep(4)
        check("S8 la 1920 x 1080: CEC3, niciun REFUZAT, copia identica", (real.width, real.height) == (1920, 1080) and page.evaluate("cifre.nou") is True
              and "REFUZAT" not in page.inner_text("#mesaje") and p.same() is True, f"{real.width} x {real.height}")
    p.at(960, 400)
    p.keyboard()
    p.big("Esc")
    time.sleep(1.5)
    p.program("editor")
    if "s8" in p.parts:
        want = "De pe telefon, la 1920 x 1080: ăâîșț"
        p.commit(want)
        time.sleep(1.5)
        got = p.back()
        shot(p, "mare-scris")
        check("S8 un rand scris de pe telefon si citit inapoi", got.rstrip("\n") == want and p.same() is True, repr(got))
    p.keyboard(False)
    p.whole()
    if "s9" in p.parts:
        n = page.evaluate("cifre.clic.length")
        for i in range(20):
            p.at(1890, 100 + 40 * i)
            time.sleep(0.6 + 0.013 * (i % 7))
        t = page.evaluate(f"cifre.clic.slice({n})")
        cadre = page.evaluate("cifre.cadre.length")
        check("S9 de la atingere la imagine, la 1920 x 1080: mediana <= 300 ms", len(t) >= 15 and pct(t, 0.5) <= 300, f"{len(t)} din 20; mediana {pct(t, 0.5) if t else 0:.0f} ms, p95 {pct(t, 0.95) if t else 0:.0f} ms; {cadre} cadre")
    if "s10" in p.parts:
        p.program("kronos")
        p.keyboard(False)
        p.whole()
        size0 = 24 / p.scale
        page.tap("#b-marime")
        time.sleep(0.5)
        p.look()
        size1, name = 24 / p.scale, page.inner_text("#b-marime")
        i, at = back_label(real), len(real.log())
        p.tap(*walk(p, label(i), 1080 - BAR // 2))
        good = heard(real, at, RAISED)
        time.sleep(1)
        shot(p, "mare-citet")
        check("S10 eticheta la 1920 x 1080: la „Citeț” >= 14 pixeli, nimerita din prima", good and size1 >= 14, f"{size0:.1f} px -> „{name}” {size1:.1f} px; {labels(real)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--os", required=True)
    ap.add_argument("--poze")
    ap.add_argument("--mare", action="store_true")
    ap.add_argument("--meniu", action="store_true")
    ap.add_argument("--doar", default="s3 s4 s5 s6 s7 s8 s9 s10 s11 s12")
    a = ap.parse_args()
    repo = os.path.abspath(a.os)
    w, h = (1920, 1080) if a.mare else (1280, 800)
    proba_t3b.W, proba_t3b.H, proba_t3b.SEARCH = w, h, (134, h - 15)
    size = ["-vga", "none", "-device", "bochs-display,xres=1920,yres=1080,vgamem=64M"] if a.mare else []
    real = RealOs(repo, extra=["-m", "1G", "-cpu", "max", *size], stick=[(os.path.join(repo, *MODEL), "/kronos/" + MODEL[-1])])
    real.width, real.height = real.picture()[:2]

    def shot(p, name):
        if a.poze:
            p.page.screenshot(path=os.path.join(a.poze, f"t3c-{name}.png"))
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            print(f"proba: Chromium {browser.version}, OS {real.width} x {real.height}", flush=True)
            p = RealPhone(browser, real)
            p.parts, p.menu = a.doar.lower().split(), a.meniu
            p.take()
            check("controlul, cu parola citita de pe ecranul OS-ului", p.page.inner_text("#stare").startswith("conectat, cu control"))
            (large if a.mare else small)(real, p, shot)
            check("nicio eroare in pagina", not p.errors, p.errors or "")
            browser.close()
    except BaseException:
        print("\n".join(real.log().splitlines()[-25:]))
        raise
    finally:
        with open(os.path.join(a.poze or real.dir, f"serial-t3c{'-mare' if a.mare else ''}.txt"), "w") as f:
            f.write(real.log())
        real.stop()
        print("proba: " + ("OK" if proba.ok_all else "GRESIT"), flush=True)


if __name__ == "__main__":
    main()
    sys.exit(0 if proba.ok_all else 1)
