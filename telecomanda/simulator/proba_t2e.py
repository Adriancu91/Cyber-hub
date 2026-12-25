#!/usr/bin/env python3
"""The warning (T2-c) and a hidden page (T1-c), together: control over a working GPU, and the page is left meanwhile.
`cargo build --release`, then:

  python3 proba_t2e.py [--doar s1,s2,...] [--poze DIR]     the page told that it is hidden, ~5 minutes
  xvfb-run -a python3 proba_t2e.py fereastra              a real Chromium window, really hidden for 6 minutes

TELECOMANDA_PAGINA = another page in the place of this one. The predictions: ../predictii/T2e.md, S1 - S8 and L5; L1 - L4 are
`proba_t1b.py fundal`, `fundal-fisiere` and `proba_t1d.py fereastra`.
"""
import argparse
import os
import queue
import re
import time

from playwright.sync_api import sync_playwright

import proba
from proba import check, until
from proba_t1 import verify
from proba_t1b import Window
from proba_t1c import INPUT, SCRIPT, rows, seconds
from proba_t2c import LYING, MEASURE, OPEN, TRAINING, UP, Busy, keys

CONTROL = "document.body.classList.contains('control')"
# Words that a person can read now: a window opened over the page (a modal dialog) covers and darkens all that is not in it.
READ = """
window.deCitit = () => {
  const d = document.getElementById("intreb"), v = document.getElementById("vorba");
  if (!d.open) return v.hidden ? "" : v.textContent;
  const r = (e) => e.getBoundingClientRect(), m = r(d);
  return [...d.querySelectorAll("p, li, b")].filter((e) => { const c = r(e); return c.height > 0 && c.top >= m.top && c.bottom <= m.bottom + 1; }).map((e) => e.textContent).join(" | ");
};
window.citit = null;
document.addEventListener("visibilitychange", () => {
  if (document.hidden) return;
  const de = performance.now();
  let vazuta = false;
  window.citit = null;
  const cadru = () => {
    if (vazuta) return void (window.citit = performance.now() - de);
    if (/ascuns/.test(window.deCitit())) vazuta = true;
    if (performance.now() - de < 3000) requestAnimationFrame(cadru);
  };
  requestAnimationFrame(cadru);
}, true);
"""


def busy(browser, *args, **kw):
    def new_context(**k):
        c = browser.new_context(**k)
        c.add_init_script(SCRIPT + READ)
        return c
    return Busy(type("B", (), {"new_context": staticmethod(new_context)})(), TRAINING, "--spune", *args, **kw)


def hide(b):
    b.page.keyboard.type("a")
    time.sleep(0.3)
    rows(b.s)
    b.page.evaluate("ascunde(true)")
    return time.time()


def show(b, t0):
    b.page.evaluate("ascunde(false)")
    return time.time() - t0


def quiet(name, b):
    """Nothing but `sus` since the page was hidden; no answer to a question either."""
    got = [g for g in rows(b.s) if g.split()[0] in INPUT | {"stiu", "da", "nu"} and not g.startswith("sus")]
    check(f"{name}: niciun rand de intrare si niciun raspuns cat pagina e ascunsa", got == [], got[:4])


def told(name, b, hidden_for, also=""):
    """The words about the hiding: where a person can read them, before the first key may go."""
    until(b.page, "cifre.intors.length > 0", 5)
    time.sleep(0.2)
    said, at, gate = b.page.evaluate("[deCitit(), citit, cifre.intors[cifre.intors.length - 1]]")
    check(f"{name}: la intoarcere se poate citi ca a fost ascunsa si cat" + (f", si „{also}”" if also else ""),
          at is not None and re.search("ascunsă", said) and abs(seconds(said) - hidden_for) <= 2 and also in said, f"{hidden_for:.1f} s; {said[:260]!r}")
    if b.page.evaluate("!!window.intoarcere"):
        # The keys that the test makes at the return: any key let go stops a button that is held.
        until(b.page, "window.intoarcere.taste.length >= 52")
        time.sleep(0.3)
    return said


def s1(browser, pictures):
    b = busy(browser, "--grabit", "10")
    t = hide(b)
    ended = None
    while time.time() - t < 36:
        if ended is None and not b.page.evaluate(CONTROL):
            ended = (time.time() - t) * 10
        time.sleep(0.1)
    quiet("S1", b)
    sec = show(b, t)
    check("S1 OS-ul incheie controlul la 5 minute, fara sa cada sesiunea", ended and abs(ended - 300) <= 8 and b.page.evaluate("cifre.legari") == 1, f"{ended and round(ended)} s (ceasul grabit de 10 ori)")
    told("S1", b, sec, "controlul s-a încheiat")
    check("S1 fara control, nicio fereastra", not b.page.evaluate(CONTROL) and not b.page.evaluate(OPEN))
    b.end()


def s2(browser, pictures):
    for name, phone in [("calculator", None), ("telefon", UP), ("telefon mic", {"width": 360, "height": 640}), ("telefon culcat", LYING)]:
        b = busy(browser, phone=phone)
        t = hide(b)
        time.sleep(1)
        b.now(MEASURE)
        time.sleep(26)
        b.page.evaluate("ataca()")
        time.sleep(0.3)
        quiet(f"S2 {name}", b)
        sec = show(b, t)
        said = told(f"S2 {name}", b, sec)
        behind = b.page.evaluate("document.getElementById('vorba').textContent")     # seen again when the question is gone
        check(f"S2 {name}: nicaieri nu spune ca tastele merg", "controlul" not in behind and "ascunsă" in behind, behind)
        if pictures:
            b.page.screenshot(path=os.path.join(pictures, f"t2e-{name.replace(' ', '-')}.png"))
        seen = b.page.evaluate("""() => { const d = document.getElementById("intreb"), h = innerHeight;
          return [d.scrollHeight <= d.clientHeight + 1, ...["b-renunt", "b-tine"].map((i) => { const r = document.getElementById(i).getBoundingClientRect(); return r.top >= 0 && r.bottom <= h && r.height >= 44; })]; }""")
        check(f"S2 {name}: intrebarea intreaga, fara derulare", seen == [True, True, True], seen)
        b.page.keyboard.type("x")
        time.sleep(0.3)
        before = [g for g in rows(b.s) if g.startswith("k ")]
        b.hold()
        time.sleep(0.4)
        words = b.page.evaluate("deCitit()")
        b.page.keyboard.type("c")
        time.sleep(0.3)
        r = b.end()
        check(f"S2 {name}: nimic pana la un nou „stiu, vreau”, apoi merge", before == [] and r["text"] == "ac", f"{r['text']} {words[:120]!r}")


def s3(browser, pictures):
    b = busy(browser)
    t = hide(b)
    b.now(MEASURE)
    time.sleep(64)
    quiet("S3", b)
    sec = show(b, t)
    told("S3", b, sec, "controlul s-a încheiat")
    check("S3 fara control, nicio fereastra ramasa", not b.page.evaluate(CONTROL) and not b.page.evaluate(OPEN))
    b.end()


def s4(browser, pictures):
    for wait, late in [(8, False), (34, True)]:
        b = busy(browser)
        b.page.keyboard.press("Escape")
        b.asked()
        time.sleep(0.3)
        rows(b.s)
        b.page.evaluate("ascunde(true)")
        t = time.time()
        time.sleep(wait)
        quiet(f"S4 dupa {wait} s", b)
        sec = show(b, t)
        said = told(f"S4 dupa {wait} s", b, sec, "Esc")
        if late:
            check("S4 tarziu: nicio fereastra, iar pagina spune ca Esc n-a plecat", not b.page.evaluate(OPEN) and "n-a plecat Esc" in said, said)
        else:
            check("S4 devreme: intrebarea e inca acolo", b.page.evaluate(OPEN))
            b.hold()
            time.sleep(0.3)
        r = b.end()
        check(f"S4 dupa {wait} s: Esc {'niciodata' if late else 'o data, dupa „da”'}", keys(r).count("Escape 0") == (0 if late else 1), keys(r))


def s5(browser, pictures):
    b = busy(browser)
    b.page.keyboard.press("Escape")
    b.asked()
    at = b.page.locator("#b-tine").bounding_box()
    b.page.mouse.move(at["x"] + 20, at["y"] + 20)
    b.page.mouse.down()              # held, and the page goes away before it is full
    time.sleep(0.7)
    rows(b.s)
    b.page.evaluate("ascunde(true)")
    t = time.time()
    time.sleep(2)
    b.page.evaluate("ataca(); document.getElementById('b-tine').dispatchEvent(new PointerEvent('pointerdown', { pointerId: 9, isPrimary: true, bubbles: true, buttons: 1 }))")
    time.sleep(2)
    quiet("S5 „da” tinut apasat la ascundere si apasat de un program", b)
    b.page.mouse.up()
    show(b, t)
    time.sleep(0.5)
    check("S5 intrebarea asteapta mai departe", b.page.evaluate(OPEN))
    r = b.end()
    check("S5 Esc n-a ajuns in OS", "Escape 0" not in keys(r), keys(r))


def s6(browser, pictures):
    b = busy(browser, take=False)
    b.ask()
    b.asked()
    rows(b.s)
    b.page.evaluate("ascunde(true)")
    t = time.time()
    time.sleep(10)
    quiet("S6", b)
    show(b, t)
    time.sleep(0.5)
    check("S6 avertizarea inca deschisa, niciun control de la sine", b.page.evaluate(OPEN) and not b.page.evaluate(CONTROL))
    b.hold()
    b.password()
    b.page.keyboard.type("b")
    time.sleep(0.3)
    r = b.end()
    check("S6 dupa „stiu, vreau” si parola, controlul merge", r["text"] == "b", r["text"])


def s7(browser, pictures):
    b = busy(browser)
    t = hide(b)
    b.now("liber")
    time.sleep(28)
    quiet("S7", b)
    sec = show(b, t)
    told("S7", b, sec, "Ai în continuare controlul")
    check("S7 controlul a ramas, nicio fereastra", b.page.evaluate(CONTROL) and not b.page.evaluate(OPEN))
    b.page.keyboard.press("Escape")
    b.page.keyboard.type("b")
    time.sleep(0.3)
    r = b.end()
    check("S7 placa libera: Esc si literele merg fara intrebare", r["text"].startswith("a") and r["text"].endswith("b") and "Escape 0" in keys(r), r["text"])


def s8(browser, pictures):
    """The question comes a moment after the return: it must not cover the words either."""
    b = busy(browser)
    t = hide(b)
    time.sleep(27)
    sec = show(b, t)
    b.now(MEASURE)
    b.asked()
    told("S8", b, sec)
    b.page.click("#b-renunt")
    until(b.page, "!" + CONTROL, 5)
    # A question of a later time says nothing of it.
    b.now(TRAINING)
    b.take()
    time.sleep(6)
    b.page.keyboard.press("Escape")
    b.asked()
    check("S8 la o intrebare de mai tarziu nu mai scrie nimic despre asta", "ascuns" not in b.page.evaluate("deCitit()"))
    b.end()


def window(p):
    """L5: the real five minutes, a real window with its brakes."""
    w = Window(p)
    page = w.tie()
    # `Busy` makes its own page; here it gets the one of the window.
    context = type("C", (), {"new_page": staticmethod(lambda: page), "close": staticmethod(lambda: None)})()
    page.add_init_script(READ)
    b = Busy(type("B", (), {"new_context": staticmethod(lambda **k: context)})(), TRAINING, "--spune")
    page.keyboard.type("a")
    time.sleep(0.3)
    rows(b.s)
    w.untie()
    t0 = time.time()
    w.hide()
    ended, fell, got = None, None, []
    while time.time() - t0 < 6 * 60:
        try:
            ln = b.s.os.lines.get(timeout=1)
        except queue.Empty:
            continue
        if " rand " in ln:
            got.append(ln.split(" rand ", 1)[1])
        if "incheiat" in ln and "raport" in ln and ended is None:
            ended = time.time() - t0
        if "sesiune gata" in ln and fell is None:
            fell = time.time() - t0
    w.show()
    sec = time.time() - t0
    time.sleep(3)
    b.page = page = w.tie()
    got = [g for g in got if g.split()[0] in INPUT | {"stiu", "da", "nu"} and not g.startswith("sus")]
    check("L5 fereastra adevarata: controlul incheiat la 5 minute adevarate, sesiunea ramane", ended and abs(ended - 300) <= 3 and fell is None, f"{ended and round(ended)} s; sesiunea: {fell}")
    check("L5 niciun rand de intrare cat a fost ascunsa", got == [], got[:4])
    told("L5", b, sec, "controlul s-a încheiat")
    check("L5 copia identica", verify(page))
    w.untie()
    w.stop()
    b.s.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ce", nargs="?", default="repede", choices=["repede", "fereastra"])
    ap.add_argument("--doar")
    ap.add_argument("--poze")
    a = ap.parse_args()
    if a.poze:
        os.makedirs(a.poze, exist_ok=True)
    with sync_playwright() as p:
        if a.ce == "fereastra":
            window(p)
        else:
            browser = p.chromium.launch()
            for f in (s1, s2, s3, s4, s5, s6, s7, s8):
                if not a.doar or f.__name__ in a.doar.lower().split(","):
                    f(browser, a.poze)
            browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
