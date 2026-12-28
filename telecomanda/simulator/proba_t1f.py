#!/usr/bin/env python3
"""The proof of T1-f: the remote control on the OS's new look, with its own captures. `cargo build --release`, then:

  python3 proba_t1f.py [--doar codor|curge|margine] [--dinainte PAGE] [--poze DIR]

--dinainte = the page of before, for N9 and N10. The captures: rezultate/2026-12-28-infatisare/ (from QEMU, 1280 x 800); what
moves on them is made by the stand-in OS (src/capturi.rs). The predictions: ../predictii/T1f.md, N1 - N10.
"""
import argparse
import io
import os
import statistics
import subprocess
import sys
import tempfile
import time

from PIL import Image
from playwright.sync_api import sync_playwright

import proba
from proba import HERE, Setup, check, connect, control, pct, state, until

SHOTS = os.path.join(HERE, "..", "..", "rezultate", "2026-12-28-infatisare")
NAMES = {"1-chat-kronos": "chat", "2-desktop-meniu": "intuneric", "3-tema-luminoasa-neschimbata": "lumina"}
PAGE = os.path.join(HERE, "..", "pagina", "telecomanda.html")
VIEWS = {
    "telefon in picioare": dict(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True),
    "telefon culcat": dict(viewport={"width": 844, "height": 390}, device_scale_factor=3, is_mobile=True, has_touch=True),
    "calculator": dict(viewport={"width": 1280, "height": 900}),
}


def light(c):
    """The relative luminance of WCAG 2.2."""
    r, g, b = (v / 255 / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in c[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    a, b = sorted((light(a), light(b)))
    return (b + 0.05) / (a + 0.05)


def flows(browser, folder, pictures):
    for link, args, limit in [("locala", [], 100), ("lenta", ["--kib", "320", "--ms", "40"], 200)]:
        s = Setup("--scena", "kronos:" + folder, *args)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        connect(page, s)
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        control(page, s)
        time.sleep(2)
        box = page.locator("#panza").bounding_box()
        n0, t0 = page.evaluate("[cifre.cadre.length, performance.now()]")
        size = page.evaluate("cifre.octeti.length")
        for i in range(24):
            page.mouse.click(box["x"] + box["width"] * (0.1 + 0.03 * i), box["y"] + box["height"] * (0.3 + 0.2 * (i % 3)))
            time.sleep(0.4)
        n1, t1 = page.evaluate("[cifre.cadre.length, performance.now()]")
        rate = (n1 - n0) * 1000 / (t1 - t0)
        clicks = page.evaluate("cifre.clic")
        each = statistics.mean(b for _, b in page.evaluate("cifre.octeti")[size:])
        if pictures and link == "locala":
            page.screenshot(path=os.path.join(pictures, "kronos-calculator.png"))
        page.click("#b-verifica")
        until(page, "cifre.verificat.length > 0")
        same = page.evaluate("cifre.verificat[0]")
        middle = statistics.median(clicks) if clicks else float("nan")
        check(f"N8 raspunsul lui Kronos, legatura {link}: >= 14 cadre / s, clicul <= {limit} ms, copia identica",
              rate >= 14 and len(clicks) >= 20 and middle <= limit and same and not errors,
              f"{rate:.1f} cadre / s; {each:.0f} octeti pe cadru; {len(clicks)} clicuri, mediana {middle:.0f}, p95 {pct(clicks, 0.95):.0f} ms; identica: {same} {errors or ''}")
        page.close()
        s.stop()


def edges(page, scale):
    """On each side of the picture with room beside it: the most contrast between any two points at most 3 pixels from the
    edge, on a line across it. Under 1.5 nothing shows there where the OS's screen ends."""
    box, loc = page.locator("#panza").bounding_box(), page.locator("#loc").bounding_box()
    shot = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
    out = {}
    for side, room, at in [("sus", box["y"] - loc["y"], lambda k: (0.6, None, box["y"] + k)),
                           ("jos", loc["y"] + loc["height"] - box["y"] - box["height"], lambda k: (0.6, None, box["y"] + box["height"] - k)),
                           ("stanga", box["x"] - loc["x"], lambda k: (None, box["x"] + k, 0.6)),
                           ("dreapta", loc["x"] + loc["width"] - box["x"] - box["width"], lambda k: (None, box["x"] + box["width"] - k, 0.6))]:
        if room < 4:
            continue
        line = []
        for k in range(-int(3 * scale), int(3 * scale) + 1):
            fx, x, y = at(k / scale)
            x, y = (box["x"] + box["width"] * fx, y) if fx else (x, box["y"] + box["height"] * y)
            line.append(shot.getpixel((min(shot.width - 1, int(x * scale)), min(shot.height - 1, int(y * scale)))))
        out[side] = max(contrast(a, b) for a in line for b in line)
    return out


def places(page):
    """The picture (also without a border), its place, the bars, what can be scrolled. Not the header's words: their width goes with the milliseconds."""
    return page.evaluate("""['panza', 'loc', 'bara', 'rapide'].map(i => { const r = document.getElementById(i).getBoundingClientRect(); const e = document.getElementById(i);
        return [r.x, r.y, r.width, r.height, e.clientLeft, e.clientTop, e.clientWidth, e.clientHeight]; })
        .concat([[document.getElementById('loc').scrollWidth, document.getElementById('loc').scrollHeight, document.documentElement.scrollWidth, document.documentElement.scrollHeight]])""")


def margin(browser, folder, pictures, before):
    pages = ([("dinainte", before)] if before else []) + [("noua", PAGE)]
    for name, view in VIEWS.items():
        for theme in ["intuneric", "lumina"]:
            seen = {}
            for which, path in pages:
                os.environ["TELECOMANDA_PAGINA"] = os.path.abspath(path)
                s = Setup("--scena", f"{theme}:{folder}")
                context = browser.new_context(**view)
                page = context.new_page()
                connect(page, s)
                state(page, "conectat")
                until(page, "cifre.cadre.length > 0")
                time.sleep(1)
                got = [edges(page, view.get("device_scale_factor", 1)), [places(page)]]
                if pictures:
                    page.screenshot(path=os.path.join(pictures, f"margine-{which}-{theme}-{name.replace(' ', '-')}.png"))
                for _ in range(3):                      # the other sizes of the picture
                    page.click("#b-marime")
                    time.sleep(0.15)
                    got[1].append(places(page))
                seen[which] = got
                context.close()
                s.stop()
                del os.environ["TELECOMANDA_PAGINA"]
            told = lambda e: ", ".join(f"{k} {v:.2f}" for k, v in e.items())
            new = seen["noua"][0]
            check(f"N9 {name}, {theme}: marginea se vede, >= 3 la 1", new and min(new.values()) >= 3, told(new))
            if before:
                old = seen["dinainte"][0]
                if theme == "intuneric":
                    check(f"N9 {name}, {theme}: pe pagina dinainte nu se vedea, < 1,5 la 1", max(old.values()) < 1.5, told(old))
                check(f"N10 {name}, {theme}: aceleasi locuri si marimi, la toate asezarile", seen["dinainte"][1] == seen["noua"][1],
                      [(a, b) for x, y in zip(seen["dinainte"][1], seen["noua"][1]) for a, b in zip(x, y) if a != b][:4] or len(seen["noua"][1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doar", choices=["codor", "curge", "margine"])
    ap.add_argument("--dinainte")
    ap.add_argument("--poze")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory(prefix="telecomanda-capturi-") as folder:
        for png, ppm in NAMES.items():
            Image.open(os.path.join(SHOTS, png + ".png")).convert("RGB").save(os.path.join(folder, ppm + ".ppm"))
        if a.doar in (None, "codor"):
            r = subprocess.run([os.path.join(HERE, "target", "release", "capturi"), folder], stdout=subprocess.PIPE, text=True)
            print(r.stdout)
            check("N1 dus-intors, 0 pixeli diferiti", r.returncode == 0 and r.stdout.count(": 0 pixeli diferiti") == 2)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            if a.doar in (None, "curge"):
                flows(browser, folder, a.poze)
            if a.doar in (None, "margine"):
                margin(browser, folder, a.poze, a.dinainte)
            browser.close()
    print("proba:", "OK" if proba.ok_all else "NU")
    raise SystemExit(not proba.ok_all)


if __name__ == "__main__":
    sys.exit(main())
