#!/usr/bin/env python3
"""What the page still lacked after the proof on the workstation: the dangerous buttons apart, the mode always in words, a drag past
the edge of the enlarged picture, a small map, the same place after a fall. `cargo build --release`, then:

  python3 proba_t5b.py [--doar grele|mod|margine|harta|cazut|oprita] [--poze DIR]

The predictions: ../predictii/T5b.md, N1 - N5 and B8.
"""
import argparse
import os
import random
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, connect, control, state, until
from proba_azi import shown
from proba_t2 import held, of
from proba_t3 import FILES, LYING, UP, Phone

BUTTONS = """[...document.querySelectorAll('button, input, textarea, summary, #cod')].map(b => [b.id || b.textContent, b.getBoundingClientRect(), b])
  .filter(([, r, b]) => r.width && r.height && b.checkVisibility()).map(([n, r]) => [n, r.left, r.top + document.getElementById('comenzi').scrollTop, r.right, r.bottom + document.getElementById('comenzi').scrollTop])"""
BAD = ("b-antrenare", "b-reporneste")


def gap(a, b):
    return max(a[1] - b[3], b[1] - a[3], a[2] - b[4], b[2] - a[4])


def dangerous(browser, pictures):
    for name, size in [("in picioare", UP), ("culcat", LYING)]:
        p = Phone(browser, size=size)
        asked = []
        p.page.on("dialog", lambda d: (asked.append(d.message), d.dismiss()))
        p.page.tap("#b-comenzi")
        time.sleep(0.2)
        hidden = all(p.page.locator("#" + b).is_hidden() for b in BAD)
        # Everything on the panel and in the bars is touched, wherever; the panel is moved up and down between the touches.
        dice, taps = random.Random(9), 0
        for _ in range(200):
            box = p.page.evaluate("(() => { const r = document.getElementById('comenzi').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; })()")
            if not box[2]:
                p.page.evaluate("document.getElementById('b-comenzi').click()")
                continue
            x, y = box[0] + dice.random() * box[2], box[1] + dice.random() * box[3]
            what = p.page.evaluate(f"(() => {{ const e = document.elementFromPoint({x}, {y}); return e && (e.closest('#grele') || e.closest('summary, button') || {{}}).id || (e && e.tagName); }})()")
            # The drawer of the two is not "the rest of the page".
            if what in ("grele", "b-trimite", "b-vedere", "b-gata", "b-iese"):  # the file chooser; these end the control, not what is asked here
                continue
            p.page.touchscreen.tap(x, y)
            taps += 1
            if taps % 7 == 0:
                p.page.evaluate(f"document.getElementById('comenzi').scrollTop = {dice.random() * 900}")
        opened = p.page.evaluate("document.getElementById('grele').open")
        check(f"N1 {name}: nu se vad la deschiderea panoului; {taps} de atingeri la intamplare nu cer niciun cod", hidden and not asked and taps > 100,
              f"sertarul lor deschis la sfarsit: {opened}")
        p.page.evaluate("document.getElementById('b-comenzi').click(), document.getElementById('comenzi').hidden && document.getElementById('b-comenzi').click()")
        closed = not p.page.evaluate("document.getElementById('grele').open")
        p.page.evaluate("document.querySelector('#grele summary').scrollIntoView()")
        p.page.tap("#grele summary")
        time.sleep(0.2)
        p.page.evaluate("document.getElementById('comenzi').scrollTop = 0")
        inside = [b for b in p.page.evaluate(BUTTONS)]
        bar = {"b-tastatura", "b-comenzi", "b-marime", "b-plin", "b-gata"}
        least = min(gap(a, b) for a in inside if a[0] in BAD for b in inside if b[0] != a[0] and b[0] not in bar)
        p.page.evaluate("document.getElementById('comenzi').scrollTop = 1e6")
        time.sleep(0.1)
        if pictures:
            p.page.screenshot(path=os.path.join(pictures, f"t5b-grele-{name.replace(' ', '-')}.png"))
        # Against what does not move with the panel, where the two can really come: scrolled to the end.
        fixed = p.page.evaluate("""(() => { const g = (id) => document.getElementById(id).getBoundingClientRect(), c = g('comenzi'), a = g('b-reporneste');
          return c.bottom - Math.min(a.bottom, c.bottom); })()""")
        p.page.tap("#b-reporneste")
        time.sleep(0.2)
        check(f"N1 {name}: inchis din nou la fiecare deschidere; la >= 24 de pixeli de orice alt buton; tot cu cod", closed and least >= 24 and fixed >= 24 and len(asked) == 1,
              f"{least:.0f} px intre ele si fata de restul, {fixed:.0f} px pana la bara")
        p.end()


def mode(browser, pictures):
    word = "document.getElementById('iesire').textContent"
    p = Phone(browser, take=False)
    p.tap(*p.middle())
    time.sleep(0.8)
    why = shown(p.page)
    check("N2 telefon, fara control: o atingere spune de ce nu se intampla nimic", "controlul" in why, why)
    time.sleep(6.5)
    p.page.evaluate("document.getElementById('vorba').hidden = true")
    p.end()
    p = Phone(browser, take=False)
    x, y = p.middle()
    p.tap(x, y)
    time.sleep(0.12)
    p.tap(x, y)
    time.sleep(0.8)
    p.look()
    check("N2 doua atingeri: mareste, fara nicio vorba", p.box["width"] > 500 and not shown(p.page), shown(p.page))
    p.page.tap("#b-plin")
    time.sleep(0.4)
    plain = p.page.evaluate(word)
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "t5b-plin-vedere.png"))
    p.end()

    p = Phone(browser)
    heights = p.page.evaluate("document.querySelector('header').offsetHeight")
    p.page.tap("#b-plin")
    time.sleep(0.4)
    mine = p.page.evaluate(word)
    colour = p.page.evaluate("getComputedStyle(document.getElementById('iesire')).backgroundColor")
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "t5b-plin-control.png"))
    p.page.evaluate("document.getElementById('b-vedere').click()")
    until(p.page, f"{word}.includes('doar vedere')")
    p.page.tap("#iesire")
    time.sleep(0.3)
    same = p.page.evaluate("document.querySelector('header').offsetHeight") == heights
    r = p.end()
    check("N2 tot ecranul, telefon: cuvinte pentru vedere si pentru control, alta culoare la control; antetul nu-si schimba inaltimea",
          "doar vedere" in plain and "ai controlul" in mine and colour == "rgb(47, 123, 232)" and same and held(r)[1] == 0, f"{plain!r}, {mine!r}")

    s = Setup("--scena", "mouse", "--pica", "3")
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.goto(s.url)
    page.fill("#cheie", s.key)
    page.check("#doar")
    page.click("#conecteaza")
    state(page, "conectat, doar privești")
    page.click("#b-plin")
    time.sleep(0.4)
    only = page.evaluate(word)
    page.mouse.click(600, 400)
    time.sleep(0.8)
    why = shown(page)
    until(page, f"{word}.includes('fără legătură')", 8)
    until(page, f"{word}.includes('doar privești')", 8)
    check("N2 calculator, tot ecranul: doar privesc, legatura cazuta si reluata, in cuvinte; clicul spune de ce", "doar privești" in only and "doar privești" in why, f"{only!r}, {why!r}")
    page.close()
    s.stop()

    s = Setup("--scena", "liniste")
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    connect(page, s)
    state(page, "conectat (doar vedere)")
    until(page, "cifre.nou === true && cifre.cadre.length > 0")
    page.mouse.click(600, 300)
    time.sleep(0.8)
    page.evaluate("document.getElementById('vorba').hidden = true")
    time.sleep(8)
    page.keyboard.type("a")
    time.sleep(0.8)
    typed = shown(page)
    control(page, s)
    page.click("#b-comenzi")
    page.mouse.click(600, 300)
    page.keyboard.type("b")
    time.sleep(0.8)
    check("N2 calculator: si o litera scrisa fara control spune de ce; cu control nu mai spune nimic", "controlul" in typed and "n-ai" not in shown(page), typed)
    page.close()
    s.stop()


def edge(browser, pictures):
    for name, size, to in [("spre stanga", UP, "left"), ("in sus, culcat", LYING, "up")]:
        p = Phone(browser, size=size)
        p.pinch(*p.css(*FILES), 60, 300)
        x, y = p.css(*FILES)
        x, y = min(max(x, p.loc["x"] + 60), p.loc["x"] + p.loc["width"] - 60), min(max(y, p.loc["y"] + 60), p.loc["y"] + p.loc["height"] - 60)
        grabbed = [int(v) for v in p.os(x, y)]
        # The finger must be on the title: the picture is walked there first if it is not.
        if abs(grabbed[1] - FILES[1]) > 8 or abs(grabbed[0] - FILES[0]) > 60:
            p.page.evaluate(f"(() => {{ const l = document.getElementById('loc'), s = {1 / p.scale}; l.scrollLeft = {FILES[0]} * s - {p.loc['width'] / 2}; l.scrollTop = {FILES[1]} * s - {p.loc['height'] / 2}; }})()")
            time.sleep(0.2)
            p.look()
            x, y = p.css(*FILES)
            grabbed = list(FILES)
        seen = p.loc["width" if to == "left" else "height"] * p.scale
        time.sleep(0.2)
        p.down(0, x, y)
        time.sleep(0.6)
        ex, ey = (p.loc["x"] + 6, y) if to == "left" else (x, p.loc["y"] + 6)
        for i in range(1, 21):
            p.move(a=(x + (ex - x) * i / 20, y + (ey - y) * i / 20))
            time.sleep(0.012)
        n = p.page.evaluate("cifre.miscari.length")
        time.sleep(1.0 if to == "left" else 0.5)
        told = p.page.evaluate("cifre.miscari.length") - n  # the finger rests, the window must go on
        if pictures:
            p.page.screenshot(path=os.path.join(pictures, f"t5b-margine-{to}.png"))
        back = (ex + 60, ey) if to == "left" else (ex, ey + 60)
        for i in range(1, 11):
            p.move(a=(ex + (back[0] - ex) * i / 10, ey + (back[1] - ey) * i / 10))
            time.sleep(0.012)
        time.sleep(0.3)
        p.look()
        want = [w + v - g for w, v, g in zip((1152, 594), p.os(*back), grabbed)]
        p.up()
        r = p.end()
        end = [tuple(map(int, f[2:])) for f in of(r, "lasata")]
        off = max(abs(a - b) for a, b in zip(end[0], want)) if len(end) == 1 else 9999
        way = abs(end[0][0] - 1152) if to == "left" else abs(end[0][1] - 594)
        check(f"N3 trasa dincolo de margine, {name}: locul de sub deget, nimic tinut", off <= 1.5 and held(r)[0] == 0 and told >= 15 and way > (seen if to == "left" else 150),
              f"abatere {off:.1f} px ai OS-ului; dusa {way} px, se vedeau {seen:.0f}; {told} mutari cat degetul sta")


def small_map(browser, pictures):
    p = Phone(browser)
    before = p.page.locator("#harta").is_hidden()
    x, y = p.box["x"] + p.box["width"] * 0.7, p.box["y"] + p.box["height"] * 0.5
    p.pinch(x, y, 60, 300)
    data = p.page.evaluate("""(() => { const g = (e) => e.getBoundingClientRect(), h = document.getElementById('harta'), p = g(document.getElementById('panza')), l = g(document.getElementById('loc'));
      if (h.hidden) return null;
      const m = g(h), f = g(h.firstElementChild), k = m.width / p.width;
      return [m.left, m.top, m.right, m.bottom, Math.max(...[(f.left - m.left) - Math.max(0, l.left - p.left) * k, (f.right - m.left) - (Math.min(l.right, p.right) - p.left) * k,
        (f.top - m.top) - Math.max(0, l.top - p.top) * k, (f.bottom - m.top) - (Math.min(l.bottom, p.bottom) - p.top) * k].map(Math.abs))]; })()""")
    if pictures:
        p.page.screenshot(path=os.path.join(pictures, "t5b-harta.png"))
    inside = data and data[0] >= p.loc["x"] and data[2] <= p.loc["x"] + p.loc["width"] and data[3] <= p.loc["y"] + p.loc["height"]
    # A tap on the map is a tap on what is under it.
    tap = (data[0] + data[2]) / 2, (data[1] + data[3]) / 2
    visible = p.page.locator("#harta").is_visible()
    asked = p.os(*tap)
    p.tap(*tap)
    time.sleep(1.9)
    gone = p.page.locator("#harta").is_hidden()
    r = p.end()
    got = [tuple(map(int, f[2:])) for f in of(r, "apasat")]
    on_picture = asked[1] < 1080
    check("N4 harta: partea vazuta, la <= 2 pixeli; in locul ei; dispare", before and data and data[4] <= 2 and inside and gone, f"abatere {data[4]:.1f} px")
    check("N4 atingerea trece prin ea", visible and (not on_picture and not got or on_picture and len(got) == 1 and max(abs(a - b) for a, b in zip(asked, got[0])) <= 1.5),
          f"cerut {[round(v) for v in asked]}, ajuns {got}")


def fallen(browser, pictures):
    p = Phone(browser, "--pica", "6", take=False, scene="mouse")
    p.pinch(p.box["x"] + 280, p.box["y"] + 90, 60, 260)
    a = p.box
    until(p.page, "cifre.cazut.length > 0", 12)
    until(p.page, "cifre.reluat.length > 0", 12)
    time.sleep(0.3)
    p.look()
    off = max(abs(a[k] - p.box[k]) for k in a)
    check("N5 legatura taiata: acelasi loc, aceeasi marire", off <= 1 and a["width"] > 1000, f"abatere {off:.2f} px")
    p.context.close()
    p.s.stop()


def off(browser, pictures):
    """The page as it is handed over: nothing of the pairing."""
    s = Setup("--scena", "liniste", "--impereche", "http://127.0.0.1/telecomanda.html")
    page = browser.new_page()
    page.goto(s.url + "#cod=0123456789AB")
    text = page.inner_text("body")
    hidden = page.locator("#pereche").is_hidden() and "cod" not in text and "12 semne" not in text
    page.fill("#cheie", s.key)
    page.click("#conecteaza")
    state(page, "conectat")
    until(page, "cifre.nou === true && cifre.cadre.length > 0")
    page.click("#b-gata")
    page.wait_for_selector("#intrare:not([hidden])")
    time.sleep(0.4)
    words = set(s.reports()[-1]["cuvinte"])
    check("B8 oprita: nimic in pagina, niciun rand nou", hidden and words <= {"salut", "nume", "ritm", "viu", "primit", "gata"}, sorted(words))
    page.close()
    s.stop()


def main():
    ap = argparse.ArgumentParser()
    parts = {"grele": dangerous, "mod": mode, "margine": edge, "harta": small_map, "cazut": fallen, "oprita": off}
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
