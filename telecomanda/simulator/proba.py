#!/usr/bin/env python3
"""The proof of T0-d: the page in a real browser (Chromium, headless) <-> the Laboratory's relay <-> the stand-in OS.

  cargo build --release && python3 proba.py [--scurt] [--poze DIR]

For each scene and link: the page connects, takes control with the password the stand-in OS prints, clicks 24 times, asks
for `verifica`. Read from the page (`window.cifre`): frames in a second, the time from a click to its picture on the canvas,
the cost of a frame. Everything on 127.0.0.1; the key is made for the run and thrown away. Exit code 0 = every check passed.
"""
import argparse
import json
import os
import queue
import secrets
import socket
import statistics
import subprocess
import sys
import tempfile
import threading
import time

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OS_BIN = os.path.join(HERE, "target", "release", "os-de-proba")
ok_all = True


def check(what, cond, detail=""):
    global ok_all
    print(f"proba: {what}: {'DA' if cond else 'NU'}{' (' + str(detail) + ')' if detail != '' else ''}", flush=True)
    ok_all &= bool(cond)


def port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Program:
    """A program of the test; its lines come through a queue; stopped by its own number at the end."""

    def __init__(self, *cmd):
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.lines = queue.Queue()
        threading.Thread(target=lambda: [self.lines.put(ln.rstrip()) for ln in self.p.stdout], daemon=True).start()

    def wait(self, what, seconds=15):
        end = time.time() + seconds
        seen = []
        while time.time() < end:
            try:
                ln = self.lines.get(timeout=0.2)
            except queue.Empty:
                continue
            seen.append(ln)
            if what in ln:
                return ln
        raise SystemExit(f"proba: nu a venit '{what}'; ultimele randuri: {seen[-5:]}")

    def stop(self):
        self.p.terminate()
        self.p.wait(5)


class Setup:
    """The relay and the stand-in OS, with a key for this run only."""

    def __init__(self, *os_args, key=None):
        self.dir = tempfile.mkdtemp(prefix="telecomanda-proba-")
        self.key = key or secrets.token_urlsafe(24)
        path = os.path.join(self.dir, "cheie")
        with open(path, "w") as f:
            f.write(self.key)
        self.report = os.path.join(self.dir, "raport")
        self.osp, self.telp = port(), port()
        self.relay = Program(sys.executable, os.path.join(HERE, "releu_proba.py"), "--os-port", str(self.osp),
                             "--telefon-port", str(self.telp), "--jurnal", os.path.join(self.dir, "jurnal.txt"))
        self.relay.wait("releu pornit")
        self.os = Program(OS_BIN, "--port", str(self.osp), "--cheie", path, "--raport", self.report, *os_args)
        self.relay.wait("astept un telefon")
        self.url = f"http://127.0.0.1:{self.telp}/telecomanda.html"

    def reports(self):
        # A line without its end is still being written.
        return [json.loads(ln) for ln in open(self.report) if ln.endswith("\n")] if os.path.exists(self.report) else []

    def stop(self):
        self.os.stop()
        self.relay.stop()


def until(page, what, seconds=30):
    """Waits for a JavaScript expression to be true (asked from outside: the page's CSP allows no eval, and stays on)."""
    end = time.time() + seconds
    while not page.evaluate(what):
        if time.time() > end:
            raise SystemExit(f"proba: nu s-a intamplat: {what}; pagina spune: {page.inner_text('#stare')} | {page.inner_text('#mesaje')[:300]}")
        time.sleep(0.03)


def connect(page, setup, key=None):
    page.goto(setup.url)
    page.fill("#cheie", key or setup.key)
    page.click("#conecteaza")


def state(page, start, seconds=10):
    until(page, f"document.getElementById('stare').textContent.startsWith({json.dumps(start)})", seconds)


def commands(page):
    """Opens the panel with the buttons."""
    if page.locator("#comenzi").is_hidden():
        page.click("#b-comenzi")


def control(page, setup):
    commands(page)
    page.click("#b-control")
    password = setup.os.wait("parola ").split()[-1]
    page.wait_for_selector("#r-parola:not([hidden])")
    page.fill("#parola", password)
    page.click("#b-parola")
    state(page, "conectat, cu control")


def pct(values, p):
    v = sorted(values)
    return v[min(len(v) - 1, int(len(v) * p))] if v else float("nan")


def scene(browser, name, link, old=False, clicks=24, picture=None):
    args = ["--scena", name] + (["--kib", "320", "--ms", "40"] if link == "lenta" else []) + (["--vechi"] if old else [])
    setup = Setup(*args)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type in ("error", "warning") and errors.append(m.text))
    try:
        connect(page, setup)
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        if old:
            time.sleep(10)
        else:
            control(page, setup)
            time.sleep(2)
        t0 = page.evaluate("performance.now()")
        box = page.locator("#panza").bounding_box()
        for i in range(0 if old else clicks):
            page.mouse.click(box["x"] + 60 + i * 37 % (box["width"] - 120), box["y"] + 40 + i * 53 % (box["height"] - 80))
            time.sleep(0.31 + 0.017 * (i % 7))
        if old:
            time.sleep(10)
        c = page.evaluate("cifre")
        now = page.evaluate("performance.now()")
        frames = [t for t in c["cadre"] if t0 < t <= now]
        row = {"scena": name, "legatura": link, "format": "CEC2" if old else "CEC3", "cadre_s": len(frames) / ((now - t0) / 1000),
               "octeti_cadru": statistics.mean([b for t, b in c["octeti"] if t > t0] or [0]),
               "clic_med": pct(c["clic"], 0.5), "clic_p95": pct(c["clic"], 0.95), "clicuri": len(c["clic"]),
               "cost": pct(c["cost"][1:], 0.5), "cost_primul": c["cost"][0]}
        commands(page)
        page.click("#b-verifica")
        until(page, "cifre.verificat.length > 0")
        row["identic"] = page.evaluate("cifre.verificat[0]")
        if picture:
            page.screenshot(path=picture)
        page.click("#b-gata")
        page.wait_for_selector("#intrare:not([hidden])")
        time.sleep(0.3)
        row["os"] = setup.reports()[-1]
        rows = row["os"]["randuri"]
        # Since T2 the moves between the clicks come too: every number once, and as many presses and releases as clicks.
        facts = [f.split()[0] for f in row["os"]["fapte"]]
        row["randuri_bune"] = old or ([int(r.split()[1]) for r in rows] == list(range(1, len(rows) + 1))
                                      and facts.count("apasat") == facts.count("ridicat") == clicks and "refuzat" not in facts)
        row["erori"] = errors
        return row
    finally:
        page.close()
        setup.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scurt", action="store_true", help="doar doua scene (dupa o schimbare in pagina)")
    ap.add_argument("--poze", help="dosarul in care se pun pozele paginii")
    ap.add_argument("--json", help="fisierul cu toate cifrele")
    a = ap.parse_args()
    usual = ["mouse", "scris", "derulare", "fereastra"]
    plan = [(s, k, False) for k in ("locala", "lenta") for s in usual] + [("poza", "lenta", False), ("tot", "locala", False),
                                                                        ("derulare", "lenta", True), ("mouse", "lenta", True)]
    if a.scurt:
        plan = [("derulare", "locala", False), ("mouse", "locala", True)]
    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        print(f"proba: Chromium {browser.version}")
        for name, link, old in plan:
            pic = os.path.join(a.poze, f"{name}-{link}{'-vechi' if old else ''}.png") if a.poze else None
            r = scene(browser, name, link, old, clicks=70 if name == "tot" else 24, picture=pic)
            rows.append(r)
            print("| {scena} | {legatura} | {format} | {cadre_s:.1f} | {octeti_cadru:.0f} | {clic_med:.0f} | {clic_p95:.0f} | {cost:.1f} | {cost_primul:.0f} |".format(**r), flush=True)
            check(f"{name}, {link}, {r['format']}: copia identica (verifica)", r["identic"])
            check(f"{name}, {link}, {r['format']}: randurile au ajuns toate, in ordine; nicio eroare in pagina", r["randuri_bune"] and not r["erori"], r["erori"] or "")
        # A wrong key is refused, and the page says so.
        setup = Setup("--scena", "liniste")
        page = browser.new_page()
        connect(page, setup, "alta-cheie-de-proba-0123456789")
        state(page, "deconectat: cheie greșită")
        check("cheia gresita: refuzata, pagina o spune", True)
        page.close()
        time.sleep(0.6)
        # View only for the whole session: the page does not offer control (that the OS refuses it too: proba_t5.py).
        page = browser.new_page()
        page.goto(setup.url)
        page.fill("#cheie", setup.key)
        page.check("#doar")
        page.click("#conecteaza")
        state(page, "conectat, doar privești")
        until(page, "cifre.nou === true")
        commands(page)
        check("doar privit: pagina nu are butonul de control", page.locator("#b-control").is_hidden())
        page.click("#b-iese")
        state(page, "conectat (doar vedere)")
        commands(page)
        # The buttons of today's page: the state, and the two with a code (a wrong code sends nothing).
        page.click("#b-stare")
        until(page, "document.getElementById('mesaje').textContent.includes('STARE:')")
        page.once("dialog", lambda d: d.accept("0000"))
        page.click("#grele summary")
        page.click("#b-antrenare")
        until(page, "document.getElementById('mesaje').textContent.includes('NU a fost oprită')")
        check("starea si codul de confirmare: ca in pagina de azi", True)
        page.close()
        setup.stop()
        browser.close()
    if a.json:
        with open(a.json, "w") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)
    if not a.scurt:
        near = [r for r in rows if r["legatura"] == "locala"]
        check("regula: legatura locala, >= 10 cadre / s si mediana de la clic la imagine <= 300 ms",
              all(r["cadre_s"] >= 10 and r["clic_med"] <= 300 for r in near if r["scena"] != "tot"))
    print("proba: " + ("OK" if ok_all else "GRESIT"))
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
