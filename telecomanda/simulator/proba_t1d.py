#!/usr/bin/env python3
"""The proof of T1-d: a file begun while the page was seen comes to its end although the page is hidden; the control does not
wait for it, and nothing new begins. `cargo build --release`, then:

  python3 proba_t1d.py                         the page told that it is hidden, with short limits: 20 s and 50 s
  xvfb-run -a python3 proba_t1d.py fereastra   a real window behind another tab, the true 10 minutes, a file of ~13 minutes

TELECOMANDA_PAGINA = another page in the place of this one. The predictions: ../predictii/T1d.md. [--doar Q3]
"""
import argparse
import os
import queue
import random
import re
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, connect, control, state, until
from proba_t1 import verify
from proba_t1b import Window, sha
from proba_t1c import INPUT, opened, rows, seconds
from proba_t2 import Session

FIRST, SECOND = 20, 50
SLOW = ["--kib", "100", "--ms", "40"]
BEGIN = {"pune", "ia", "lista"}


def page_with(*limits):
    """The page with its two limits made shorter, in a file of its own."""
    with open(os.environ.get("TELECOMANDA_PAGINA") or os.path.join(proba.HERE, "..", "pagina", "telecomanda.html"), encoding="utf-8") as f:
        html = f.read()
    for was, sec in zip(["10 * 60000", "60 * 60000"], limits):
        assert html.count(" " + was) == 1, was
        html = html.replace(" " + was, f" {sec * 1000}")
    path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-pagina-"), "p.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


class Case:
    """A session with control and a folder; the page has the short limits."""

    def __init__(self, browser, *args, first=FIRST):
        before = os.environ.get("TELECOMANDA_PAGINA")
        os.environ["TELECOMANDA_PAGINA"] = page_with(first, SECOND)
        self.dir = tempfile.mkdtemp(prefix="telecomanda-dosar-")
        self.args = args
        self.s = opened(browser, Session, "--dosar", self.dir, *args)
        if before is None:
            del os.environ["TELECOMANDA_PAGINA"]
        else:
            os.environ["TELECOMANDA_PAGINA"] = before
        self.page = self.s.page
        self.page.evaluate("faraTaste = true")
        proba.commands(self.page)
        self.got = []
        self.down = []
        self.page.on("download", lambda d: self.down.append(d))

    def send(self, **sizes):
        """Chooses files of these sizes, all at once."""
        up = tempfile.mkdtemp(prefix="telecomanda-trimis-")
        self.up = {}
        for name, size in sizes.items():
            path = os.path.join(up, name + ".bin")
            with open(path, "wb") as f:
                f.write(random.randbytes(size))
            self.up[name + ".bin"] = sha(path)
        self.page.set_input_files("#alege", [os.path.join(up, n) for n in self.up])

    def take(self, size):
        path = os.path.join(self.dir, "de-acolo.bin")
        with open(path, "wb") as f:
            f.write(random.randbytes(size))
        self.page.click("#b-dosar")
        self.page.wait_for_selector("#dosar button")
        self.page.click("#dosar button")
        return sha(path)

    def hide(self):
        rows(self.s.s)
        self.page.evaluate("ascunde(true)")
        self.t0 = time.time()

    def until_said(self, what, limit):
        """Reads what the OS says until `what`; keeps the rows it got. The seconds since the page was hidden, or None."""
        while time.time() - self.t0 < limit:
            try:
                ln = self.s.s.os.lines.get(timeout=0.2)
            except queue.Empty:
                self.page.evaluate("0")        # lets the downloads be seen
                continue
            if " rand " in ln:
                self.got.append((time.time() - self.t0, ln.split(" rand ", 1)[1]))
            if what in ln:
                return time.time() - self.t0
        return None

    def show(self):
        self.page.evaluate("ascunde(false)")
        sec = time.time() - self.t0
        until(self.page, "!document.getElementById('vorba').hidden", 15)
        return self.page.inner_text("#vorba"), sec

    def begun(self):
        return [r for _, r in self.got if r.split()[0] in BEGIN]

    def inputs(self):
        """The rows of input after the `sus` of the hiding; the pieces of a file are not input."""
        kinds = [r.split()[0] for _, r in self.got]
        after = self.got[kinds.index("sus") + 1:] if "sus" in kinds else self.got
        return [r for _, r in after if r.split()[0] in INPUT - {"b", "capat"} and not r.startswith("sus")]

    def has(self, name, want):
        path = os.path.join(self.dir, name)
        return os.path.exists(path) and sha(path) == want

    def files(self):
        return sorted(os.listdir(self.dir))

    def end(self):
        errors = self.s.errors
        check("  nicio eroare in pagina", not errors, errors or "")
        time.sleep(0.4)
        self.page.evaluate("document.getElementById('b-gata').click()")
        time.sleep(1)
        r = self.s.s.reports()[-1]
        self.s.context.close()
        self.s.s.stop()
        return r


def near(sec, limit):
    return sec is not None and limit - 0.5 <= sec <= limit + 6


def control_off(page):
    return not page.evaluate("document.body.classList.contains('control')")


def q1(browser):
    c = Case(browser, "--spune", *SLOW)
    theirs = c.take(2_400_000)
    c.send(lung=2_600_000)
    time.sleep(1)
    c.hide()
    gave = c.until_said("vedere termina la", FIRST + 10)
    check(f"Q1 controlul incheiat la limita ({FIRST} s), cu fisierele in drum", near(gave, FIRST) and control_off(c.page), f"{gave or 0:.1f} s")
    c.until_said("sesiune gata", SECOND + 10)
    closed = time.time() - c.t0
    last = max(t for t, r in c.got if r.split()[0] in {"capat", "pana"})
    done = c.page.evaluate("cifre.schimb")
    check("Q1 amandoua intregi, terminate dupa limita", [d[2] for d in done] == [True, True] and c.has("lung.bin", c.up["lung.bin"])
          and c.down and sha(c.down[0].path()) == theirs and last > FIRST, [f"{d[1]} {d[2]} {d[3]} {d[5] / 1000:.0f} s" for d in done])
    check("Q1 apoi sesiunea inchisa in cel mult 10 s, inainte de a doua limita", 0 <= closed - last <= 10 and closed < SECOND, f"ultimul rand de fisier la {last:.0f} s, inchisa la {closed:.0f} s")
    check("Q1 niciun rand de intrare, nimic nou inceput", not c.inputs() and not c.begun(), (c.inputs(), c.begun()))
    said, sec = c.show()
    check("Q1 la intoarcere spune cat, controlul si fisierele", abs(seconds(said) - sec) <= 2 and "controlul s-a încheiat" in said and "2 fișiere au ajuns întregi" in said, repr(said))
    state(c.page, "conectat (doar vedere)")
    check("Q1 controlul nu se reia singur", control_off(c.page))
    c.end()


def q2(browser):
    c = Case(browser, "--spune", *SLOW)
    c.send(lung=6_000_000)
    time.sleep(1)
    c.hide()
    c.until_said("vedere termina la", FIRST + 10)
    c.until_said("nimic", FIRST + 8)
    said, sec = c.show()
    check("Q2 la intoarcere: cat, controlul incheiat, fisierul in drum si cat din el", abs(seconds(said) - sec) <= 2 and "controlul s-a încheiat" in said
          and re.search(r"„lung.bin” e încă în drum \(\d+ %\)", said), repr(said))
    row = c.page.locator("#drumuri li").first
    a = row.inner_text()
    time.sleep(3)
    b = row.inner_text()
    check("Q2 aceeasi sesiune, fisierul merge mai departe la vedere, butoanele de trimis lipsesc",
          c.page.evaluate("cifre.legari") == 1 and a != b and "%" in b and not c.page.locator("#b-trimite").is_visible(), (a, b))
    # Whatever the page is asked for now. (A click without control is sent, as before, and the OS refuses it: judged there.)
    c.page.evaluate("ataca()")
    time.sleep(1)
    control(c.page, c.s.s)
    check("Q2 controlul cerut din nou, cu fisierul inca in drum", c.page.evaluate("cifre.schimb.length") == 0 and not control_off(c.page))
    until(c.page, "cifre.schimb.length === 1", 120)
    check("Q2 fisierul ajunge intreg", c.page.evaluate("cifre.schimb[0][2]") and c.has("lung.bin", c.up["lung.bin"]))
    r = c.end()
    done = [f for f in r["fapte"] if f.split()[0] in {"apasat", "tasta", "text", "lipit", "rotita"}]
    check("Q2 cat n-a mai fost control, in OS nu s-a intamplat nimic", not done and r["text"] == "", done[:3] or repr(r["text"]))


def q3(browser):
    # Which of them goes first is not said: the one that the browser has read first.
    c = Case(browser, "--spune", *SLOW)
    c.send(unu=500_000, doi=500_000, trei=500_000)
    time.sleep(1)
    c.hide()
    c.until_said("nimic", 15)
    first = c.files()
    check("Q3 ascunsa: primul ajunge, al doilea nu porneste", len(first) == 1 and first[0] in c.up and not c.begun(), (first, c.begun()))
    said, _ = c.show()
    check("Q3 la intoarcere inainte de limita spune ce a ramas la rand", f"„{first[0]}” a ajuns întreg" in said and "2 fișiere au rămas la rând" in said and "Ai în continuare controlul" in said, repr(said))
    c.page.click("#b-porneste")        # since T1-e only the user starts them
    until(c.page, "cifre.schimb.length === 3", 30)
    check("Q3 ajung toate trei", all(c.has(n, h) for n, h in c.up.items()), c.files())
    c.end()

    c = Case(browser, "--spune", *SLOW)
    c.send(unu=2_400_000, doi=2_400_000)
    time.sleep(1)
    c.hide()
    c.until_said("sesiune gata", SECOND + 10)
    first = c.files()
    check("Q3 dupa limita: primul intreg, al doilea neinceput", len(first) == 1 and c.has(first[0], c.up[first[0]]) and not c.begun(), (first, c.begun()))
    other = next(n for n in c.up if n not in first)
    said, _ = c.show()
    check("Q3 pagina le spune pe amandoua", f"„{first[0]}” a ajuns întreg" in said and f"„{other}” n-a ajuns (n-a mai pornit" in said, repr(said))
    state(c.page, "conectat (doar vedere)")
    control(c.page, c.s.s)
    c.page.locator("#drumuri li", has_text=other).get_by_text("Din nou").click()
    until(c.page, f"cifre.schimb.some((x) => x[1] === '{other}' && x[2])", 60)
    check("Q3 `Din nou` il trimite", c.has(other, c.up[other]))
    c.end()


def q4(browser):
    c = Case(browser, "--spune", *SLOW)
    c.send(lung=12_000_000)
    time.sleep(1)
    c.hide()
    closed = c.until_said("sesiune gata", SECOND + 15)
    time.sleep(0.5)
    check(f"Q4 inchisa la a doua limita ({SECOND} s), nimic ramas in dosar", near(closed, SECOND) and c.files() == [], (f"{closed or 0:.1f} s", c.files()))
    said, _ = c.show()
    check("Q4 pagina spune de ce", "„lung.bin” n-a ajuns (oprit: pagina a stat ascunsă prea mult)" in said, repr(said))
    c.end()


def q5(browser):
    c = Case(browser, "--spune", *SLOW, "--stie", "mouse,dreapta,rotita,text,taste,copiere,fisiere,legari,placa", first=30)
    c.send(lung=6_000_000)
    time.sleep(1)
    c.hide()
    closed = c.until_said("sesiune gata", 45)
    time.sleep(0.5)
    asked = [r for _, r in c.got if r.startswith("vedere")]
    check("Q5 un OS fara `termina`: totul se inchide la prima limita, fara randul nou", near(closed, 30) and c.files() == [] and not asked, (f"{closed or 0:.1f} s", c.files(), asked))
    said, _ = c.show()
    check("Q5 pagina spune de ce", "controlul s-a încheiat" in said and "„lung.bin” n-a ajuns (oprit" in said, repr(said))
    c.end()


def q6(browser):
    c = Case(browser, *SLOW)
    c.send(lung=6_000_000)
    time.sleep(2)
    c.page.click("#b-vedere")
    until(c.page, "cifre.schimb.length === 1", 5)
    time.sleep(0.5)
    check("Q6 `Doar vedere` apasat de om: fisierul se opreste, ca inainte", c.page.evaluate("cifre.schimb[0][3]") == "controlul s-a încheiat" and c.files() == [], c.files())
    c.end()

    for hidden in (False, True):
        work = os.path.join(tempfile.mkdtemp(prefix="telecomanda-lucru-"), "lucru")
        with open(work, "w") as f:
            f.write("nu - 0 100\n")
        c = Case(browser, *SLOW, "--lucru", work)
        c.send(lung=6_000_000)
        time.sleep(1)
        c.hide()
        if hidden:      # the control given back, the file still going, and then the GPU gets work
            c.until_said("vedere termina la", FIRST + 10)
        else:
            c.page.evaluate("ascunde(false)")
        with open(work, "w") as f:
            f.write("nu - 0 -\n")
        until(c.page, "cifre.schimb.length === 1", 10)
        time.sleep(0.5)
        if hidden:
            check("Q6 placa ocupata dupa `vedere termina`: fisierul se opreste si atunci, in amandoua partile", c.page.evaluate("cifre.schimb[0][3]") == "controlul s-a încheiat" and c.files() == [], c.files())
            c.page.evaluate("ascunde(false)")
        else:
            check("Q6 OS-ul ia singur controlul: fisierul se opreste in amandoua partile", c.page.evaluate("cifre.schimb[0][3]") == "controlul s-a încheiat" and c.files() == [], c.files())
        c.end()


def window(p):
    folder = tempfile.mkdtemp(prefix="telecomanda-dosar-")
    s = Setup("--scena", "liniste", "--dosar", folder, "--kib", "80", "--ms", "40")
    w = Window(p)
    page = w.tie()
    connect(page, s)
    state(page, "conectat")
    until(page, "cifre.cadre.length > 0")
    control(page, s)
    up, there = os.path.join(tempfile.mkdtemp(prefix="telecomanda-trimis-"), "de-aici.bin"), os.path.join(folder, "de-acolo.bin")
    for path, size in ((up, 48_000_000), (there, 45_000_000)):     # the test tool gives a real window at most 50 MB
        with open(path, "wb") as f:
            f.write(random.randbytes(size))
    page.set_input_files("#alege", up)
    page.click("#b-dosar")
    page.wait_for_selector("#dosar button")
    page.click("#dosar button")
    time.sleep(1)
    w.untie()
    t0 = time.time()
    w.hide()
    gave = closed = None
    while time.time() - t0 < 20 * 60 and closed is None:
        try:
            ln = s.os.lines.get(timeout=1)
        except queue.Empty:
            continue
        if "vedere termina" in ln:
            gave = time.time() - t0
        if "sesiune gata" in ln:
            closed = time.time() - t0
    time.sleep(5)
    sec = time.time() - t0
    w.show()
    time.sleep(4)
    page = w.tie()
    done = page.evaluate("cifre.schimb")
    took = [f"{d[1]} {d[2]} {d[3]} {d[5] / 1000:.0f} s" for d in done]
    check("Q7 controlul incheiat la 10 minute adevarate", gave is not None and 600 <= gave <= 606, f"{gave or 0:.0f} s")
    down = [os.path.join(w.downloads, f) for f in os.listdir(w.downloads)]
    check("Q7 amandoua fisierele intregi, cel putin unul dupa minutul 10", [d[2] for d in done] == [True, True] and sha(up) == sha(os.path.join(folder, "de-aici.bin"))
          and [sha(d) for d in down] == [sha(there)] and max(d[5] for d in done) > 610_000, took)
    check("Q7 sesiunea inchisa in cel mult 10 s dupa ultimul", closed is not None and closed - max(d[5] for d in done) / 1000 <= 10, f"{closed or 0:.0f} s")
    said = page.inner_text("#vorba") if page.locator("#vorba").is_visible() else ""
    check("Q7 pagina spune cat, controlul si fisierele", abs(seconds(said) - sec) <= 3 and "controlul s-a încheiat" in said and "2 fișiere au ajuns întregi" in said, repr(said))
    check("Q7 legata din nou, fara control, copia identica", control_off(page) and verify(page))
    w.untie()
    w.stop()
    s.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ce", nargs="?", default="repede", choices=["repede", "fereastra"])
    ap.add_argument("--doar")
    a = ap.parse_args()
    with sync_playwright() as p:
        if a.ce == "fereastra":
            window(p)
        else:
            browser = p.chromium.launch()
            for f in (q1, q2, q3, q4, q5, q6):
                if not a.doar or f.__name__ in a.doar.lower().split(","):
                    f(browser)
            browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
