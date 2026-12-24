#!/usr/bin/env python3
"""The proof of T1-b: the page in a tab behind another, a long text, a screen that changes its size in the middle of a
session. `cargo build --release`, then:

  python3 proba_t1b.py                                    the text and the size, without a screen
  xvfb-run -a python3 proba_t1b.py fundal --minute M      a real Chromium window with its usual brakes on hidden tabs, hidden
                                                          for M minutes: 8 (it holds), 11 (the page ends it at 10)
  xvfb-run -a python3 proba_t1b.py fundal-fisiere --minute 13     the same, with a file each way

The setup is the one of proba.py and proba_t2.py; the predictions: ../predictii/T1b.md. TELECOMANDA_PAGINA = another page
in the place of this one (the one from before, to see what the change does).
"""
import argparse
import hashlib
import json
import os
import queue
import random
import subprocess
import tempfile
import time
import urllib.request

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, connect, control, state, until
from proba_t1 import verify
from proba_t2 import SLOW, Session

# Runs in the page from its start: a clock of one second, and when the tab was hidden or seen again.
TICKS = """window.batai = []; window.vazut = [];
setInterval(() => window.batai.push(Math.round(performance.now())), 1000);
document.addEventListener("visibilitychange", () => window.vazut.push([performance.now(), document.visibilityState]));"""


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# ----- The hidden tab -----

class Window:
    """A browser started as at home: none of the test tool's switches, and the tool is not tied to it while the tab is
    hidden (tied, it makes every page believe that it is seen)."""

    def __init__(self, p):
        self.p = p
        self.port = proba.port()
        self.downloads = tempfile.mkdtemp(prefix="telecomanda-descarcari-")
        profile = tempfile.mkdtemp(prefix="telecomanda-profil-")
        os.makedirs(os.path.join(profile, "Default"))
        with open(os.path.join(profile, "Default", "Preferences"), "w") as f:
            json.dump({"download": {"default_directory": self.downloads, "prompt_for_download": False}}, f)
        self.program = subprocess.Popen([p.chromium.executable_path, f"--user-data-dir={profile}", f"--remote-debugging-port={self.port}", "--no-first-run",
                                         "--no-default-browser-check", "--no-sandbox", "--window-size=1200,800", "--window-position=0,0", "about:blank"],
                                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.browser = None

    def ask(self, what, method="GET"):
        with urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{self.port}/json/{what}", method=method), timeout=10) as r:
            return r.read().decode()

    def tie(self):
        for _ in range(50):
            try:
                self.browser = self.p.chromium.connect_over_cdp(f"http://127.0.0.1:{self.port}")
                break
            except Exception:
                time.sleep(0.2)
        return next(pg for pg in self.browser.contexts[0].pages if not pg.url.startswith("data:"))

    def untie(self):
        self.browser.close()     # only the tie; the browser goes on
        self.browser = None

    def hide(self):
        self.tab = next(t["id"] for t in json.loads(self.ask("list")) if t["type"] == "page")
        self.other = json.loads(self.ask("new?data:text/html,alta%20fila", "PUT"))["id"]
        self.ask("activate/" + self.other)

    def show(self):
        self.ask("activate/" + self.tab)
        self.ask("close/" + self.other)

    def stop(self):
        self.program.terminate()
        self.program.wait(10)


def pauses(page, start, end):
    """The longest silence between two ticks of a clock of one second, for each minute the tab was hidden."""
    t = page.evaluate("window.batai")
    worst = {}
    for a, b in zip(t, t[1:]):
        if start < b < end:
            m = int((b - start) / 60000)
            worst[m] = max(worst.get(m, 0), (b - a) / 1000)
    return " ".join(f"{m}:{w:.0f}s" for m, w in sorted(worst.items()))


def hidden(p, minutes, files):
    folder = tempfile.mkdtemp(prefix="telecomanda-dosar-")
    s = Setup("--scena", "liniste" if files else "scris", "--dosar", folder, *(["--kib", "100", "--ms", "40"] if files else []))
    w = Window(p)
    page = w.tie()
    page.add_init_script(TICKS)
    connect(page, s)
    state(page, "conectat")
    until(page, "cifre.cadre.length > 0")
    control(page, s)
    if files:
        # Over 6 minutes each way on this link.
        size = 30_000_000
        up = os.path.join(tempfile.mkdtemp(prefix="telecomanda-trimis-"), "de-aici.bin")
        for path in (up, os.path.join(folder, "de-acolo.bin")):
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
    fell, silent = None, False
    while time.time() - t0 < minutes * 60:
        try:
            ln = s.os.lines.get(timeout=1)
        except queue.Empty:
            continue
        if "sesiune gata" in ln and fell is None:
            fell = time.time() - t0
        silent |= "30 s fara" in ln
        if "30 s fara" in ln or "sesiune" in ln:
            print(f"proba:   la {time.time() - t0:.0f} s: {ln}", flush=True)
    w.show()
    time.sleep(4)
    page = w.tie()
    seen = page.evaluate("window.vazut")
    if [v[1] for v in seen] != ["hidden", "visible"]:
        raise SystemExit(f"proba: fila n-a fost ascunsa: {seen}")
    print("proba:   cea mai lunga pauza a ceasului paginii, pe minutul de cand e ascunsa:", pauses(page, seen[0][0], seen[1][0]))
    if files:
        done = page.evaluate("cifre.schimb")
        down = [os.path.join(w.downloads, f) for f in os.listdir(w.downloads)]
        same = [sha(x) == sha(y) for x, y in [(up, os.path.join(folder, "de-aici.bin")), (*(down or [up]), os.path.join(folder, "de-acolo.bin"))] if os.path.exists(y)]
        check(f"H3 fila ascunsa {minutes:.0f} minute: {size // 1_000_000} MB spre OS si {size // 1_000_000} MB de acolo, intregi, fara sa cada cat merg",
              same == [True, True] and all(d[2] and d[5] > 360_000 for d in done), [[d[0], d[2], d[3], f"{d[5] / 1000:.0f} s"] for d in done])
    else:
        print(f"proba:   sesiunea {'a tinut tot timpul' if fell is None else f's-a incheiat la {fell:.0f} s'}")
        if minutes < 10 and not os.environ.get("TELECOMANDA_FARA_FIR"):
            drawn = [t for t in page.evaluate("cifre.cadre") if t > seen[1][0]]
            check(f"H7 fila ascunsa {minutes:.1f} minute: aceeasi sesiune, controlul a ramas", fell is None and page.evaluate("cifre.legari") == 1
                  and page.evaluate("document.body.classList.contains('control')"))
            check("H7 inapoi la fila: imaginea noua in <= 1 s, copia identica", drawn and drawn[0] - seen[1][0] <= 1000 and verify(page),
                  f"{drawn[0] - seen[1][0]:.0f} ms" if drawn else "nimic")
            w.untie()
            w.stop()
            s.stop()
            return
        if minutes > 10:
            check("H8 pagina inchide singura, curat, la 10 minute", fell is not None and abs(fell - 600) <= 15 and not silent, f"{fell or 0:.0f} s")
        back = page.evaluate("cifre.reluat.length ? cifre.reluat[cifre.reluat.length - 1] : 1e9") - seen[1][0]
        said = page.inner_text("#vorba") if page.locator("#vorba").is_visible() else ""
        print("proba:   pagina spune:", repr(said), "|", page.inner_text("#stare"), "|", page.inner_text("#mesaje")[:300].replace("\n", " / "))
        check("H2 inapoi la fila: imaginea noua in <= 4 s", back <= 4000, f"{back / 1000:.1f} s")
        check("H2 controlul nu s-a reluat singur, iar pagina o spune mare", "controlul" in said and "ascuns" in said
              and not page.evaluate("document.body.classList.contains('control')"))
        check("H2 copia identica", verify(page))
    w.untie()
    w.stop()
    s.stop()


# ----- A long text -----

WORDS = "Ana are mere și Ștefan scrie în Țara Făgărașului, iar câinele înțelege totul; "


def holes(got, want):
    """Is `got` only the beginning of `want`?"""
    return not want.startswith(got)


def long_text(browser):
    # Each line says its number, so that a hole can be seen.
    want = "".join(f"{i:04} " + WORDS[: 25] for i in range(100))[:3000]
    for name, args, limit in [("local", [], 1), ("lenta", SLOW, 3)]:
        s = Session(browser, *args)
        page = s.page
        page.click("#b-comenzi")
        page.fill("#text", want)
        t0 = time.time()
        page.click("#b-text")
        # Pressed at once, while the text is on its way.
        page.evaluate("document.getElementById('panza').focus()")
        page.keyboard.type("xyz")
        page.keyboard.press("Enter")
        until(page, "!cifre.texte || cifre.texte.length === 1", 20)
        took = time.time() - t0
        r = s.end()
        check(f"H5 {name}: 3000 de semne si ce s-a apasat dupa ele, intregi si in ordine, in <= {limit} s", r["text"].rstrip("\n") == want + "xyz" and took <= limit,
              f"{took:.2f} s, {len(r['text'])} semne")

    for name, pause in [("se opreste de tot", 60), ("se opreste 2,5 s, apoi ia iar", 2.5)]:
        s = Session(browser, "--ia-taste", f"700:{pause}")
        page = s.page
        page.click("#b-comenzi")
        page.fill("#text", want)
        page.click("#b-text")
        page.evaluate("document.getElementById('panza').focus()")
        page.keyboard.type("xyz")
        page.keyboard.press("Enter")
        time.sleep(1.6)
        said = page.inner_text("#vorba") if page.locator("#vorba").is_visible() else ""
        time.sleep(18 if pause > 10 else 5)
        page.evaluate("document.getElementById('b-gata').click()")
        r = s.report()
        text = r["text"]
        enter = [f for f in r["fapte"] if f.startswith("tasta + Enter")]
        check(f"H4 programul {name}: doar inceputul, fara gauri; Enter-ul de dupa nu a ajuns", len(text) == 760 and not holes(text, want) and not enter,
              f"{len(text)} semne, {'cu' if holes(text, want) else 'fara'} gauri, {len(enter)} Enter")
        check("H4 pagina spune cat a intrat", "primele 600, cel mult 800 din 3000 de semne" in said, repr(said))
        check("H4 nimic tinut la sfarsit, nicio eroare", r["fapte"][-1] == "ramase 0" and not s.errors, s.errors or "")
        s.context.close()
        s.s.stop()

    # A short text, or a key: the page says it too.
    s = Session(browser, "--ia-taste", "5:60")
    s.page.keyboard.type("a" * 70, delay=5)
    until(s.page, "!document.getElementById('vorba').hidden", 5)
    check("H4 taste apasate intr-un program oprit: pagina o spune", "nu mai ia taste" in s.page.inner_text("#vorba"), repr(s.page.inner_text("#vorba")))
    s.context.close()
    s.s.stop()


# ----- A screen that changes its size -----

def clicks(s, w, h):
    """10 clicks among the places seen now: where each should fall, the most it may miss, how far the picture moved."""
    page = s.page
    asked, moved, before = [], 0, None
    for i in range(10):
        # Asked each time: in a narrow window the first click changes the words above the picture, and so its place.
        box, loc = page.locator("#panza").bounding_box(), page.locator("#loc").bounding_box()
        moved = max(moved, abs(box["y"] - before["y"]) if before else 0)
        before = box
        x0, y0 = max(box["x"], loc["x"]) + 2, max(box["y"], loc["y"]) + 2
        x1, y1 = min(box["x"] + box["width"], loc["x"] + loc["width"]) - 18, min(box["y"] + box["height"], loc["y"] + loc["height"]) - 18
        x, y = round(x0 + (x1 - x0) * (i * 7 % 10) / 9), round(y0 + (y1 - y0) * i / 9)
        asked.append(((x - box["x"]) * w / box["width"], (y - box["y"]) * h / box["height"]))
        page.mouse.click(x, y)
        time.sleep(0.05)
    print(f"proba:   {w} x {h}: imaginea s-a mutat in pagina cu cel mult {moved:.1f} pixeli")
    return asked, w / box["width"] / 2 + 1


def size(browser):
    sizes = [(1920, 1080), (1280, 720), (2560, 1440)]
    for name, view, enlarged in [("calculator", (1280, 900), False), ("telefon, marit", (390, 844), True)]:
        setup = Setup("--scena", "derulare", "--marimi", "9:1280x720,18:2560x1440")
        page = browser.new_page(viewport={"width": view[0], "height": view[1]})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        s = Session.__new__(Session)
        s.s, s.page, s.errors = setup, page, errors
        connect(page, setup)
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        control(page, setup)
        page.click("#b-comenzi")
        asked = []
        for i, (w, h) in enumerate(sizes):
            if i:
                setup.os.wait(f"ecranul are {w} x {h}", 15)
            until(page, f"document.getElementById('panza').width === {w} && document.getElementById('panza').height === {h}", 5)
            if enlarged:
                while page.inner_text("#b-marime") != "Mărime 1:1":
                    page.click("#b-marime")
                    time.sleep(0.05)
            time.sleep(0.3)
            asked.append(clicks(s, w, h))
        check(f"H6 {name}: aceeasi sesiune, copia identica", verify(page) and page.evaluate("cifre.legari") == 1)
        page.click("#b-gata")
        r = s.report()
        got, now = {0: []}, 0
        for f in r["fapte"]:
            if f.startswith("marime"):
                now += 1
                got[now] = []
            elif f.startswith("apasat 1"):
                got[now].append(tuple(map(int, f.split()[2:4])))
        for i, (want, most) in enumerate(asked):
            off = max([max(abs(a[0] - g[0]), abs(a[1] - g[1])) for a, g in zip(want, got.get(i, []))], default=99)
            check(f"H6 {name}, {sizes[i][0]} x {sizes[i][1]}: 10 clicuri la pixelul cerut", len(got.get(i, [])) == 10 and off <= most, f"cel mult {off:.2f} pixeli, limita {most:.2f}")
        check(f"H6 {name}: nicio eroare in pagina", not errors, errors or "")
        page.close()
        setup.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ce", nargs="?", default="fara-ecran", choices=["fara-ecran", "fundal", "fundal-fisiere"])
    ap.add_argument("--minute", type=float, default=10)
    a = ap.parse_args()
    with sync_playwright() as p:
        if a.ce == "fara-ecran":
            browser = p.chromium.launch()
            long_text(browser)
            size(browser)
            browser.close()
        else:
            hidden(p, a.minute, a.ce == "fundal-fisiere")
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
