#!/usr/bin/env python3
"""The page with an OS that can do less than the protocol (what the integrator found in today's OS), and what Adrian's try on the
workstation asked for: text that can be read on a phone, a refused control that says why. `cargo build --release`, then:

  python3 proba_azi.py [--doar taste|text|citet|refuz] [--poze DIR]

The predictions: ../predictii/imperechere.md, Z1 - Z6.
"""
import argparse
import os
import time

from playwright.sync_api import sync_playwright

import proba
from proba import check, until
from proba_t2 import Session, of
from proba_t3 import Phone
from proba_t4 import Desk, allowed

WORDS = "mouse,text,taste,copiere,fisiere,legari,placa"
SAID = "cifre.nestiute.map(x => x[1])"


def shown(page):
    return "" if page.locator("#vorba").is_hidden() else page.inner_text("#vorba")


def keys(browser, pictures):
    s = Session(browser, "--taste-azi", "--stie", WORDS)
    p = s.page
    took = []
    for key, name in [("F5", "tasta F5"), ("PageUp", "tasta Page Up"), ("Shift+ArrowLeft", "tasta Shift + săgeata stânga"), ("Control+ArrowLeft", "tasta Ctrl + săgeata stânga")]:
        t0 = p.evaluate("performance.now()")
        for _ in range(3):
            p.keyboard.press(key)
        until(p, f"{SAID}.includes('{name}')")
        took.append(p.evaluate(f"cifre.nestiute.find(x => x[1] === '{name}')[0]") - t0)
    p.keyboard.press("Alt+ArrowLeft")
    until(p, f"{SAID}.includes('tasta Alt')")
    text = shown(p)
    p.keyboard.type("abc XYZ 123")
    for key in ["Enter", "Backspace", "Tab", "Escape", "ArrowLeft", "Home", "End", "Delete", "F1", "Control+s"]:
        p.keyboard.press(key)
    time.sleep(0.4)
    said = p.evaluate(SAID)
    off = p.evaluate("[...document.querySelectorAll('button.nestiut')].map(b => b.dataset.tasta).sort()")
    r = s.end()
    known = [f[2] for f in of(r, "tasta") if f[1] == "+" and not f[2].startswith(("Key", "Digit", "Shift", "Space"))]
    check("Z1 taste nestiute: spuse o data fiecare, <= 1 s", len(said) == len(set(said)) == 5 and max(took) <= 1000 and "Alt" in text, f"{said}; cel mai tarziu {max(took):.0f} ms")
    check("Z1 butoanele lor sunt stinse, si numai ale lor", off == ["AltLeft", "AltLeft", "F5", "PageUp"], off)
    check("Z1 tastele stiute merg", r["text"] == "abc XYZ 123" and known == 3 * ["ControlLeft"] + ["Enter", "Backspace", "Tab", "Escape", "ArrowLeft", "Home", "End", "Delete", "F1", "ControlLeft"], known)

    s = Session(browser, "--stie", WORDS)
    x, y = s.css(600, 500)
    for _ in range(3):
        s.page.mouse.click(x, y, button="right")
        s.page.mouse.wheel(0, 120)
        time.sleep(0.05)
    s.page.mouse.click(x, y)
    until(s.page, f"{SAID}.length === 2")
    said = s.page.evaluate(SAID)
    if pictures:
        s.page.screenshot(path=os.path.join(pictures, "azi-rotita.png"))
    r = s.end()
    check("Z2 clic dreapta si rotita: spuse o data; clicul din stanga merge", sorted(said) == ["dreapta", "rotita"] and len([f for f in of(r, "apasat") if f[1] == "1"]) == 1, said)

    # An OS that can do everything is told about nothing.
    s = Session(browser)
    s.page.mouse.click(x, y, button="right")
    s.page.mouse.wheel(0, 120)
    s.page.keyboard.press("F5")
    time.sleep(0.4)
    said = s.page.evaluate(SAID)
    s.end()
    check("Z1, Z2 la un OS care le stie: niciun cuvant", said == [], said)

    p = Phone(browser, "--taste-azi", "--stie", WORDS)
    b = p.page.locator("#rapide button[data-tasta=PageDown]")
    b.scroll_into_view_if_needed()
    b.tap()
    until(p.page, f"{SAID}.length === 1")
    box = p.page.locator("#vorba").bounding_box()
    inside = box["x"] >= 0 and box["x"] + box["width"] <= 390 and box["y"] >= p.loc["y"]
    check("Z1 pe telefon: scris peste imagine, butonul stins", inside and "Page Down" in shown(p.page) and "nestiut" in b.get_attribute("class"), shown(p.page))
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "azi-tasta-telefon.png"))
    p.end()


def text(browser, pictures):
    s = Desk(allowed(browser), "--memorie", "65536")
    fits = "ă" * 32768
    s.here(fits)
    s.keys("Control+v")
    until(s.page, "cifre.schimb.length === 1")
    s.here(fits + "b")
    s.keys("Control+v")
    until(s.page, "cifre.schimb.length === 2")
    said = shown(s.page)
    s.page.keyboard.type("z")
    s.keys("Control+v")                      # now the page knows the limit: nothing is sent
    time.sleep(0.6)
    tries = s.page.evaluate("cifre.schimb.length")
    s.end()
    check("Z3 64 KiB: lipit identic; 64 KiB + 1: refuzat, nimic trunchiat, nimic lipit", s.written() == fits + "z" and s.clip() == fits, f"{len(s.written().encode())} octeti")
    check("Z3 pagina spune cat incape si ce e de facut; a doua oara nu mai trimite degeaba", "cel mult 64" in said and "ca fișier" in said and tries == 2, said)


def readable(browser, pictures):
    p = Phone(browser, take=False)
    p.page.tap("#b-marime")
    time.sleep(0.2)
    p.look()
    line = 16 / p.scale
    name = p.page.inner_text("#b-marime")
    cx, cy = p.middle()
    a = p.os(cx, cy)
    p.down(0, cx, cy)
    for i in range(1, 21):
        p.move(a=(cx - 5 * i, cy - 3 * i))
        time.sleep(0.014)
    time.sleep(0.05)
    p.up()
    time.sleep(0.1)
    p.look()
    b = p.os(cx, cy)
    walked = (b[0] - a[0]) / p.scale, (b[1] - a[1]) / p.scale
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "azi-citet.png"))
    names = [name]
    while names[-1] != "Încape" and len(names) < 6:
        p.page.tap("#b-marime")
        time.sleep(0.1)
        names.append(p.page.inner_text("#b-marime"))
    check("Z4 Citet: un rand de 16 pixeli din OS are >= 11 pixeli ai paginii; se plimba cu degetul", name == "Citeț" and line >= 11 and walked[0] > 80 and walked[1] >= 0,
          f"{line:.1f} px; plimbat {walked[0]:.0f}, {walked[1]:.0f} px din 100, 60")
    check("Z4 butonul ajunge inapoi la tot ecranul, fara pasi care nu schimba nimic", names == ["Citeț", "Mărime 1:1", "Încape"], names)

    p.look()
    x, y = p.box["x"] + p.box["width"] * 0.6, p.box["y"] + p.box["height"] * 0.5
    before = p.os(x, y)
    p.tap(x, y)
    time.sleep(0.1)
    p.tap(x, y)
    time.sleep(0.2)
    p.look()
    after, big = p.os(x, y), 16 / p.scale
    off = max(abs(u - v) for u, v in zip(before, after)) / p.scale
    time.sleep(0.5)
    p.tap(x, y)
    time.sleep(0.1)
    p.tap(x, y)
    time.sleep(0.2)
    p.look()
    check("Z5 doar vedere: doua atingeri maresc acolo; inca doua: tot ecranul", off <= 2 and big >= 11 and abs(p.box["width"] - 390) < 1 and p.quiet(), f"{big:.1f} px, abatere {off:.1f} px")
    r = p.end()
    check("Z5 niciun rand de mouse la OS", not r["randuri"], r["randuri"][:3] or "")

    p = Phone(browser)
    p.tap(x, y)
    time.sleep(0.1)
    p.tap(x, y)
    time.sleep(0.3)
    p.look()
    whole = abs(p.box["width"] - 390) < 1
    r = p.end()
    check("Z5 cu control: tot dublu clic, fara marire", whole and len(of(r, "dublu")) == 1)


def refused(browser, pictures):
    why = "lista automata de teste lucreaza (doar vedere)"
    p = Phone(browser, "--refuza", why, take=False, scene="mouse")
    p.page.tap("#b-comenzi")
    p.page.tap("#b-control")
    until(p.page, "!document.getElementById('vorba').hidden")
    said, head = shown(p.page), p.page.inner_text("#stare")
    n = p.page.evaluate("cifre.cadre.length")
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "azi-refuz.png"))
    time.sleep(1.5)
    more = p.page.evaluate("cifre.cadre.length") - n
    check("Z6 control refuzat: motivul peste imagine, urma in antet, privitul merge", why in said and "refuzat" in head and more >= 10 and p.page.locator("#r-parola").is_hidden(),
          f"{said!r}; {head!r}; {more} cadre in 1,5 s")
    time.sleep(5)
    check("Z6 vorba dispare singura", p.page.locator("#vorba").is_hidden())
    p.end()


def main():
    ap = argparse.ArgumentParser()
    parts = {"taste": keys, "text": text, "citet": readable, "refuz": refused}
    ap.add_argument("--doar", choices=list(parts))
    ap.add_argument("--poze")
    a = ap.parse_args()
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
