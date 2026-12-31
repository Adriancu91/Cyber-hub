#!/usr/bin/env python3
"""The proof of T1-i in the page: a window dragged over text that scrolls, 1920 x 1080. `cargo build --release`, then:

  python3 proba_t1i.py [--dinainte BIN] [--poze DIR]

--dinainte = the stand-in OS built with the encoder of before, for the bytes beside. The predictions: ../predictii/T1i.md.
"""
import argparse
import os
import statistics
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, commands, connect, pct, state, until


def look(browser, link, binary, picture=None):
    mine = proba.OS_BIN
    proba.OS_BIN = binary or mine
    s = Setup("--scena", "trasa", *(["--kib", "320", "--ms", "40"] if link == "lenta" else []))
    proba.OS_BIN = mine
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type in ("error", "warning") and errors.append(m.text))
    try:
        connect(page, s)
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        commands(page)
        time.sleep(1)
        n0, b0, t0 = page.evaluate("[cifre.cadre.length, cifre.octeti.length, performance.now()]")
        for i in range(5):                              # the copy is asked for while all of it moves
            time.sleep(2)
            page.click("#b-verifica")
            until(page, f"cifre.verificat.length > {i}")
        n1, t1 = page.evaluate("[cifre.cadre.length, performance.now()]")
        c = page.evaluate("cifre")
        if picture:
            page.screenshot(path=picture)
        return {"cadre_s": (n1 - n0) * 1000 / (t1 - t0), "octeti": statistics.mean(b for _, b in c["octeti"][b0:]),
                "cost": pct(c["cost"][1:], 0.5), "identice": c["verificat"], "erori": errors}
    finally:
        page.close()
        s.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dinainte")
    ap.add_argument("--poze")
    a = ap.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for link in ("locala", "lenta"):
            if a.dinainte:
                r = look(browser, link, os.path.abspath(a.dinainte))
                print(f"proba: codorul dinainte, {link}: {r['cadre_s']:.1f} cadre / s, {r['octeti']:.0f} octeti pe cadru", flush=True)
            r = look(browser, link, None, a.poze and os.path.join(a.poze, f"trasa-{link}.png"))
            check(f"Z10 fereastra trasa peste text derulat, {link}: copia identica de 5 ori, nicio eroare",
                  r["identice"] == [True] * 5 and not r["erori"],
                  f"{r['cadre_s']:.1f} cadre / s, {r['octeti']:.0f} octeti pe cadru, munca paginii {r['cost']:.1f} ms {r['erori'] or ''}")
        browser.close()
    print("proba:", "OK" if proba.ok_all else "NU")
    raise SystemExit(not proba.ok_all)


if __name__ == "__main__":
    main()
