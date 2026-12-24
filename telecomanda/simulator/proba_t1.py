#!/usr/bin/env python3
"""The proof of T1, the page's part: the link taken up again after a fall, the picture fitted to the screen, the state of
the link. `cargo build --release && python3 proba_t1.py [--poze DIR]`. The setup is the one of proba.py."""
import argparse
import math
import os
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, commands, connect, control, state, until

IDENTIC = "cifre.verificat.length > 0 && cifre.verificat[cifre.verificat.length - 1]"


def verify(page):
    commands(page)
    before = page.evaluate("cifre.verificat.length")
    page.click("#b-verifica")
    until(page, f"cifre.verificat.length > {before}")
    return page.evaluate(IDENTIC)


BACK = "cifre.reluat.length > 0"


def back(page, seconds):
    """Waits until the page is linked again and has drawn; gives ms from the fall it saw to the new picture."""
    until(page, BACK, seconds)
    # The picture is of a new link, not the last one of the old, drawn late (found on 24 Dec: it was shown as alive).
    check("imaginea vine dintr-o legatura noua", page.evaluate("cifre.legari") >= 2)
    return page.evaluate("cifre.reluat[0] - cifre.cazut[0]")


def links(browser, pictures):
    # L1: cut.
    s = Setup("--scena", "derulare", "--pica", "3")
    page = browser.new_page()
    connect(page, s)
    state(page, "conectat")
    s.os.wait("tai legatura")
    t = time.time()
    back(page, 20)
    took = time.time() - t
    check("L1 legatura taiata: reluata singura, imaginea noua in <= 3 s", took <= 3, f"{took:.2f} s")
    state(page, "conectat (doar vedere)")
    check("L1 dupa reluare: copia identica", verify(page))
    until(page, "document.getElementById('legatura').className === 'bine'", 12)
    if pictures:
        page.screenshot(path=os.path.join(pictures, "t1-comenzi.png"))
    # `Închide` ends it: no new try.
    before = page.evaluate("cifre.legari")
    page.click("#b-gata")
    page.wait_for_selector("#intrare:not([hidden])")
    time.sleep(4)
    check("L5 dupa Inchide: nicio reluare", page.evaluate("cifre.legari") == before and page.locator("#ecran").is_hidden())
    page.close()
    s.stop()

    # L5: a wrong key.
    s = Setup("--scena", "liniste")
    page = browser.new_page()
    connect(page, s, "alta-cheie-de-proba-0123456789")
    state(page, "deconectat: cheie greșită")
    time.sleep(4)
    check("L5 cheie gresita: o singura incercare", page.evaluate("cifre.legari") == 1)
    page.close()
    s.stop()

    # L3: a frame lost.
    s = Setup("--scena", "derulare", "--pierde", "20")
    page = browser.new_page()
    connect(page, s)
    s.os.wait("pierd cadrul 20")
    time.sleep(1.5)
    check("L3 cadru pierdut: cerut intreg, aceeasi sesiune, copia identica", verify(page) and page.evaluate("cifre.legari") == 1
          and "cer un cadru întreg" in page.inner_text("#mesaje"))
    page.close()
    s.stop()

    # L2: frozen.
    s = Setup("--scena", "derulare", "--ingheata", "4")
    page = browser.new_page(viewport={"width": 390, "height": 844})
    connect(page, s)
    state(page, "conectat")
    time.sleep(4)
    last = page.evaluate("cifre.cadre[cifre.cadre.length - 1]")
    until(page, "document.getElementById('legatura').textContent.startsWith('tăcere')", 20)
    if pictures:
        page.screenshot(path=os.path.join(pictures, "t1-tacere.png"))
    until(page, "cifre.cazut.length > 0", 30)
    if pictures:
        page.screenshot(path=os.path.join(pictures, "t1-reluare.png"))
    seen = (page.evaluate("cifre.cazut[0]") - last) / 1000
    took = seen + back(page, 20) / 1000
    check("L2 legatura inghetata: vazuta in <= 27 s, imaginea noua in <= 31 s", seen <= 27 and took <= 31, f"{seen:.1f} s, {took:.1f} s")
    page.close()
    s.stop()

    # L4: the phone locked: the page's scripts stop, the link stays. Six at once: the fall must meet a drawing on its way.
    locked = []
    for _ in range(6):
        s = Setup("--scena", "derulare")
        page = browser.new_page()
        connect(page, s)
        state(page, "conectat")
        time.sleep(1)
        cdp = page.context.new_cdp_session(page)
        cdp.send("Debugger.enable")
        cdp.send("Debugger.pause")
        locked.append((s, page, cdp))
    for s, _, _ in locked:
        s.os.wait("30 s fara niciun rand", 45)
    time.sleep(3)
    took = []
    for s, page, cdp in locked:
        t = time.time()
        cdp.send("Debugger.resume")
        cdp.send("Debugger.disable")
        back(page, 20)
        took.append(time.time() - t)
        page.close()
        s.stop()
    check("L4 pagina oprita peste 30 s, de 6 ori: OS-ul inchide singur; la trezire imaginea noua in <= 4 s", max(took) <= 4,
          ", ".join(f"{t:.2f}" for t in took) + " s")


def fit(browser, pictures):
    for name, w, h, touch in [("calculator", 1920, 1080, False), ("laptop", 1280, 720, False), ("telefon", 390, 844, True), ("culcat", 844, 390, True)]:
        s = Setup("--scena", "liniste")
        page = browser.new_page(viewport={"width": w, "height": h}, has_touch=touch, device_scale_factor=3 if touch else 1)
        connect(page, s)
        control(page, s)
        page.click("#b-comenzi")
        time.sleep(0.3)
        if pictures:
            page.screenshot(path=os.path.join(pictures, f"t1-{name}.png"))
        asked, bounds = [], []
        for mode in range(3):
            box = page.locator("#panza").bounding_box()
            loc = page.locator("#loc").bounding_box()
            if mode == 0:
                inside = (box["x"] >= loc["x"] - 0.5 and box["y"] >= loc["y"] - 0.5 and box["x"] + box["width"] <= loc["x"] + loc["width"] + 0.5
                          and box["y"] + box["height"] <= loc["y"] + loc["height"] + 0.5)
                full = abs(box["width"] - loc["width"]) <= 1 or abs(box["height"] - loc["height"]) <= 1
                ratio = abs(box["width"] * 1080 / 1920 - box["height"]) <= 1
                scroll = page.evaluate("document.documentElement.scrollHeight > innerHeight || document.documentElement.scrollWidth > innerWidth")
                check(f"L6 {name} {w} x {h}: tot ecranul, proportia pastrata, fara derulare", inside and full and ratio and not scroll,
                      f"{box['width']:.0f} x {box['height']:.0f}")
            # Five places, among those that can be seen now.
            x0, y0 = max(box["x"], loc["x"]), max(box["y"], loc["y"])
            x1, y1 = min(box["x"] + box["width"], loc["x"] + loc["width"] - 16), min(box["y"] + box["height"], loc["y"] + loc["height"] - 16)
            for fx, fy in [(0.02, 0.03), (0.9, 0.05), (0.5, 0.5), (0.07, 0.93), (0.95, 0.96)]:
                x, y = round(x0 + (x1 - x0) * fx), round(y0 + (y1 - y0) * fy)
                scale = 1920 / box["width"]
                asked.append(((x - box["x"]) * scale, (y - box["y"]) * scale))
                bounds.append(math.ceil(scale / 2))
                page.mouse.click(x, y)
            page.click("#b-marime")
            time.sleep(0.2)
        check(f"L7 {name}: dupa trei apasari, din nou Incape", page.inner_text("#b-marime") == "Încape")
        page.click("#b-plin")
        time.sleep(0.3)
        hidden = page.locator("header").is_hidden() and page.locator("#bara").is_hidden()
        page.click("#iesire")
        time.sleep(0.2)
        check(f"L6 {name}: Tot ecranul ascunde barele si se intoarce", hidden and page.locator("#bara").is_visible())
        page.click("#b-gata")
        page.wait_for_selector("#intrare:not([hidden])")
        time.sleep(0.4)
        got = [tuple(map(int, r.split()[2:4])) for r in s.reports()[-1]["randuri"] if r.startswith("m ") and r.endswith(" 1")]
        off = max([max(abs(a[0] - g[0]), abs(a[1] - g[1])) - b for a, g, b in zip(asked, got, bounds)], default=99)
        check(f"L7 {name}: 15 clicuri, fiecare la pixelul cerut", len(got) == 15 and off <= 0, f"fata de limita: {off:+.2f}")
        page.close()
        s.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--poze")
    a = ap.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        fit(browser, a.poze)
        links(browser, a.poze)
        browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
