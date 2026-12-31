#!/usr/bin/env python3
"""The proof of T3-b: the page on a phone (made by Chromium, only fingers) against the real OS in QEMU.

  python3 proba_t3b.py --os DIR [--doar f3] [--poze DIR] [--rotita]
  xvfb-run -a python3 proba_t3b.py --os DIR --minute 11     only F12: a real window, hidden behind another tab

DIR and `--rotita` as in proba_t1g.py, whose relay, bridge and QEMU are used here; the fingers and the phone's keyboard are those of proba_t3.py.
What the OS shows is read from its own screen (QEMU's monitor), not from the page. The predictions: ../predictii/T3b.md.
"""
import argparse
import os
import re
import socket
import sys
import time

from playwright.sync_api import sync_playwright

import proba
from proba import check, commands, pct, state, until
from proba_t1b import Window
from proba_t1d import control_off
from proba_t1g import RealOs
from proba_t3 import LYING, UP, Phone

W, H = 1280, 800
CLOSE = bytes((0xC0, 0x38, 0x38)) * 16        # the first row of a window's close button (kernel/src/ui/server.rs)
SEARCH = (134, 785)                           # "Cauta", on the OS's taskbar
MODEL = ("tests", "kronos", "mic_q8_0.kgr")   # the OS's own tiny test model: its words mean nothing


class RealPhone(Phone):
    """The phone of proba_t3.py, with the real OS behind it."""

    def __init__(self, browser, real, size=UP):
        self.real = real
        self.context = browser.new_context(viewport={"width": size[0], "height": size[1]}, device_scale_factor=3, is_mobile=True, has_touch=True)
        self.context.grant_permissions(["clipboard-read", "clipboard-write"])
        self.page = self.context.new_page()
        self.errors, self.asked = [], []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.page.on("console", lambda m: m.type in ("error", "warning") and "willReadFrequently" not in m.text and self.errors.append(m.text))
        self.page.on("dialog", self.answer)
        self.cdp = self.context.new_cdp_session(self.page)
        self.fingers = {}
        self.page.goto(real.url)
        self.page.fill("#cheie", real.key)
        self.page.tap("#conecteaza")
        state(self.page, "conectat", 60)
        until(self.page, "cifre.cadre.length > 0", 60)
        time.sleep(0.5)
        self.look()

    def answer(self, dialog):
        """Always a wrong code."""
        self.asked.append(dialog.message)
        dialog.accept("0000")

    def look(self):
        super().look()
        self.scale = W / self.box["width"]

    def panel(self, opened):
        if self.page.locator("#comenzi").is_visible() != opened:
            self.page.tap("#b-comenzi")
            time.sleep(0.2)
        self.look()

    def take(self):
        self.panel(True)
        self.page.tap("#b-control")
        self.page.wait_for_selector("#r-parola:not([hidden])", timeout=60000)
        self.page.fill("#parola", self.real.password())
        self.page.tap("#b-parola")
        state(self.page, "conectat, cu control", 60)
        self.panel(False)

    def same(self):
        n = self.page.evaluate("cifre.verificat.length")
        self.panel(True)
        self.page.tap("#b-verifica")
        until(self.page, f"cifre.verificat.length > {n}", 60)
        self.panel(False)
        return self.page.evaluate(f"cifre.verificat[{n}]")

    def at(self, x, y):
        """A tap on a point of the OS's screen."""
        self.look()
        self.tap(*self.css(x, y))

    def keyboard(self, opened=True):
        if (self.page.evaluate("document.activeElement.id") == "scris") != opened:
            self.page.tap("#b-tastatura")
            time.sleep(0.3)
        self.look()

    def big(self, title):
        self.page.tap(f"#rapide button[title='{title}']")

    def ctrl(self, letter):
        self.big("Ctrl")
        self.commit(letter)

    def whole(self):
        """The whole picture again, whatever its size was."""
        for _ in range(5):
            if self.page.inner_text("#b-marime") == "Încape":
                break
            self.page.tap("#b-marime")
            time.sleep(0.2)
        self.look()

    def program(self, name):
        """As a person would: the search of the taskbar, its name, Enter."""
        self.keyboard(False)
        self.whole()
        self.at(*SEARCH)
        time.sleep(1.5)
        self.keyboard()
        self.word(name, "")
        time.sleep(1)
        self.enter()
        time.sleep(3)

    def back(self):
        n = self.page.evaluate("cifre.copiat.length")
        self.ctrl("a")
        self.ctrl("c")
        until(self.page, f"cifre.copiat.length > {n}", 30)
        return self.page.evaluate("navigator.clipboard.readText()")

    def said(self):
        return self.page.inner_text("#vorba") if self.page.locator("#vorba").is_visible() else ""


def buttons(real):
    """The close buttons on the OS's screen, (x, y) of their corners."""
    w, _, px = real.picture()
    got, at = [], px.find(CLOSE)
    while at >= 0:
        if at % 3 == 0:
            x, y = at // 3 % w, at // 3 // w
            if x + 16 <= w and not any(abs(x - a) < 16 and 0 <= y - b < 16 for a, b in got):
                got.append((x, y))
        at = px.find(CLOSE, at + 1)
    return got


def there(real, *rows):
    """What a person at the OS's own keyboard does, through QEMU's monitor."""
    with socket.socket(socket.AF_UNIX) as s:
        s.connect(real.monitor)
        for row in rows:
            s.sendall((row + "\n").encode())
            time.sleep(0.3)


def differ(a, b):
    """The box of what is not the same in two pictures of the OS, without what moves by itself (the clocks)."""
    w, h = a[0], a[1]
    xs, ys = [], []
    for y in range(h - 32):                                      # the taskbar has a clock
        end = w - 190 if 24 <= y < 70 else w                     # the desktop has a big one, top right
        ra, rb = a[2][3 * w * y:3 * (w * y + end)], b[2][3 * w * y:3 * (w * y + end)]
        if ra != rb:
            row = [x for x in range(end) if ra[3 * x:3 * x + 3] != rb[3 * x:3 * x + 3]]
            ys.append(y)
            xs += [row[0], row[-1]]
    return (min(xs), ys[0], max(xs), ys[-1]) if xs else None


def f12(browser_tool, real, minutes):
    w = Window(browser_tool)
    page = w.tie()
    page.goto(real.url)
    page.fill("#cheie", real.key)
    page.click("#conecteaza")
    state(page, "conectat", 60)
    until(page, "cifre.cadre.length > 0", 60)
    commands(page)
    page.click("#b-control")
    page.wait_for_selector("#r-parola:not([hidden])", timeout=60000)
    page.fill("#parola", real.password())
    page.click("#b-parola")
    state(page, "conectat, cu control", 60)
    at = len(real.log())
    w.untie()
    t0, ended = time.time(), None
    w.hide()
    while time.time() - t0 < minutes * 60:
        time.sleep(0.5)
        if ended is None and "telecomanda: sesiune inchisa" in real.log()[at:]:
            ended = time.time() - t0
    sec = time.time() - t0
    w.show()
    time.sleep(6)
    page = w.tie()
    state(page, "conectat", 40)
    said = page.inner_text("#vorba") + " | " + page.inner_text("#mesaje")[:500].replace("\n", " / ")
    gone = re.search(r"ascunsă (\d+) min(?: (\d+) s)?", said)
    told = gone and int(gone[1]) * 60 + int(gone[2] or 0)
    n = page.evaluate("cifre.verificat.length")
    commands(page)
    page.click("#b-verifica")
    until(page, f"cifre.verificat.length > {n}", 60)
    check(f"F12 ascunsa {minutes} minute adevarate, cu control: pagina inchide la 10, se leaga singura fara control si spune cat", ended is not None and 598 <= ended <= 610
          and control_off(page) and told is not None and abs(told - sec) <= 8 and page.evaluate(f"cifre.verificat[{n}]") is True, f"inchisa la {ended or 0:.0f} s | {said}")
    w.untie()
    w.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--os", required=True)
    ap.add_argument("--poze")
    ap.add_argument("--rotita", action="store_true")
    ap.add_argument("--minute", type=int)
    ap.add_argument("--doar", default="f1 f3 f4 f5 f6 f7 f8 f9 f10 f13 f11")
    a = ap.parse_args()
    parts = a.doar.lower().split()
    repo = os.path.abspath(a.os)
    real = RealOs(repo, extra=["-m", "1G", "-cpu", "max"], stick=[(os.path.join(repo, *MODEL), "/kronos/" + MODEL[-1])])

    real.wheel = a.rotita

    def shot(p, name):
        if a.poze:
            p.page.screenshot(path=os.path.join(a.poze, f"t3b-{name}.png"))
    try:
        with sync_playwright() as pw:
            if a.minute:
                f12(pw, real, a.minute)
                return
            browser = pw.chromium.launch()
            print(f"proba: Chromium {browser.version}", flush=True)
            phone(browser, real, parts, shot)
            browser.close()
    except BaseException:
        print("\n".join(real.log().splitlines()[-25:]))
        raise
    finally:
        with open(os.path.join(a.poze or real.dir, f"serial-t3b{'-minute' if a.minute else ''}.txt"), "w") as f:
            f.write(real.log())
        real.stop()
        print("proba: " + ("OK" if proba.ok_all else "GRESIT"), flush=True)


def phone(browser, real, parts, shot):
    p = RealPhone(browser, real)
    page = p.page
    if "f1" in parts:
        time.sleep(4)
        check("F1 legarea pe telefon: CEC3, niciun REFUZAT, copia identica", page.evaluate("cifre.nou") is True and "REFUZAT" not in page.inner_text("#mesaje")
              and "primul cadru CEC3" in real.log() and p.same() is True)
        shot(p, "legat")
    p.take()
    check("F2 controlul, cu parola citita de pe ecranul OS-ului, doar cu degetul", page.inner_text("#stare").startswith("conectat, cu control"))
    p.at(640, 300)                             # the window of the first start has the keys
    p.keyboard()
    p.big("Esc")
    time.sleep(1.5)
    if set(parts) & {"f3", "f4", "f6"}:
        p.program("editor")
        shot(p, "editor")
    if "f3" in parts:
        p.word("Salut")
        for w in ("d", "di", "dim"):           # corrected by the keyboard when the word ends
            p.compose(w)
        p.commit("din ")
        p.word("telefon:")
        p.commit("ăâîșț ĂÂÎȘȚ ")
        p.word("gresit", "")
        for _ in range(6):
            p.delete()
        p.commit("(a+b)*c = 12")
        want = "Salut din telefon: ăâîșț ĂÂÎȘȚ (a+b)*c = 12"
        p.enter()
        p.word("al doilea rand", "")
        want += "\nal doilea rand"
        time.sleep(1.5)
        got = p.back()
        shot(p, "scris")
        check("F3 deschis un program si scris un rand de pe telefon: textul intreg in editorul din OS", got.rstrip("\n") == want, repr(got))
        p.big("End")
    if "f6" in parts:
        p.keyboard(False)
        p.whole()
        before = buttons(real)
        x, y = before[-1]
        fx, fy = p.css(x - 200, y + 8)
        p.down(0, fx, fy)
        for i in range(1, 31):
            p.move(a=(fx - i, fy + 0.7 * i))
            time.sleep(0.02)
        time.sleep(0.2)
        p.up()
        time.sleep(1)
        after = buttons(real)
        want = (x - 30 * p.scale, y + 21 * p.scale)
        off = max(abs(after[-1][0] - want[0]), abs(after[-1][1] - want[1])) if after else 9999
        shot(p, "trasa")
        check("F6 fereastra trasa de titlu cu degetul: cu cat s-a tras, +-4 puncte ale OS-ului", off <= 4, f"{before} -> {after}, abatere {off:.1f}")
    if "f4" in parts:
        p.keyboard(False)
        p.whole()
        x, y = buttons(real)[-1]
        time.sleep(1)
        before = real.picture()
        cx, cy = p.css(x + 8, y + 8)
        cx, cy = min(max(cx, 150), 240), cy
        p.pinch(cx, cy, 60, 240)
        mx, my = p.middle()
        p.down(0, mx, my)
        for i in range(1, 16):
            p.move(a=(mx + 2 * i, my - i))
            time.sleep(0.016)
        p.up()
        time.sleep(1)
        p.look()
        box = differ(before, real.picture())
        quiet = box is None or (box[2] - box[0] <= 24 and box[3] - box[1] <= 24)        # the editor's own caret
        big = p.box["width"] / p.loc["width"]
        for _ in range(12):                    # walked with a finger until the button is in sight
            p.look()
            bx, by = p.css(x + 8, y + 8)
            dx, dy = mx - bx, my - by
            if p.loc["x"] + 10 < bx < p.loc["x"] + p.loc["width"] - 10 and p.loc["y"] + 10 < by < p.loc["y"] + p.loc["height"] - 10:
                break
            dx, dy = max(-120, min(120, dx)), max(-80, min(80, dy))
            p.down(0, mx - dx / 2, my - dy / 2)
            for i in range(1, 13):
                p.move(a=(mx - dx / 2 + dx * i / 12, my - dy / 2 + dy * i / 12))
                time.sleep(0.016)
            time.sleep(0.05)
            p.up()
            time.sleep(0.2)
        shot(p, "marit")
        n = len(buttons(real))
        p.look()
        p.tap(*p.css(x + 8, y + 8))
        time.sleep(1.5)
        shot(p, "marit-dupa")
        left = buttons(real)
        if len(left) == n:                     # the editor asks once more when something is not saved
            p.tap(*p.css(x + 8, y + 8))
            time.sleep(1.5)
            left = buttons(real)
        check("F4 marit si plimbat: nimic in OS; atingerea nimereste x-ul ferestrei", quiet and big > 2 and len(left) == n - 1, f"marit x {big:.1f}, schimbat {box}, ferestre {n} -> {len(left)}")
        p.whole()
    if "f5" in parts:
        # The OS gives its programs only the left button (telecomanda/predare/T2b-cyber-universe.md): there is no menu to see.
        p.keyboard(False)
        p.whole()
        before = real.picture()
        p.tap(*p.css(700, 300), hold=0.8)
        time.sleep(1)
        box = differ(before, real.picture())
        shot(p, "tinut")
        words = p.said() + " | " + page.inner_text("#mesaje")
        check("F5 tinut apasat: OS-ul nu da programelor clicul dreapta, iar pagina o spune (predictia, un meniu: NU)", "clicul din stânga" in words
              and page.inner_text("#stare").startswith("conectat, cu control"), f"{p.said()!r}; schimbat: {box}")
    if "f7" in parts:
        cx, cy = p.middle()
        p.down(0, cx - 40, cy)
        p.down(1, cx + 40, cy)
        for i in range(1, 21):
            p.move(a=(cx - 40, cy - 5 * i), b=(cx + 40, cy - 5 * i))
            time.sleep(0.016)
        p.up(1)
        p.up()
        time.sleep(1)
        m = page.inner_text("#mesaje")
        check("F7 rotita cu doua degete: " + ("pagina nu mai spune ca OS-ul n-o stie" if real.wheel else "pagina spune ca OS-ul n-o stie") + "; controlul ramane", ("rotiț" in m) != real.wheel and page.inner_text("#stare").startswith("conectat, cu control"), m[:160].replace("\n", " / "))
    if set(parts) & {"f8", "f9"}:
        p.program("vorbeste")         # "Vorbeste cu Kronos"
        time.sleep(3)
        shot(p, "kronos-deschis")
    if "f8" in parts:
        p.keyboard()
        p.word("Ce este un sistem de operare?", "")
        time.sleep(0.5)
        at, kinds = len(real.log()), []
        p.enter()
        end = time.time() + 90
        while time.time() < end:
            page.evaluate(SEEN)
            if "kronos: fereastra: Kronos: " in real.log()[at:]:
                break
            time.sleep(0.02)
        time.sleep(1.5)
        page.evaluate(SEEN)
        kinds = page.evaluate("window.felurite.length")
        log = [ln for ln in real.log()[at:].splitlines() if "kronos" in ln]
        shot(p, "kronos-raspuns")
        good = p.same()
        check("F8 intrebarea scrisa de pe telefon, raspunsul creste pe telefon (>= 3 imagini diferite), copia identica", kinds >= 3 and good is True and any("Kronos: " in ln for ln in log), f"{kinds} imagini | {log[-3:]}")
    if "f9" in parts:
        p.keyboard(False)
        p.whole()
        first = p.scale
        page.tap("#b-marime")
        time.sleep(0.5)
        p.look()
        size = page.inner_text("#b-marime")
        shot(p, "kronos-citet")
        letters = 20 / p.scale                 # the window's font: 10 rows, drawn 2 times larger
        page.set_viewport_size({"width": LYING[0], "height": LYING[1]})
        time.sleep(0.6)
        p.whole()
        shot(p, "kronos-culcat")
        lying = p.box["width"], p.box["height"]
        page.tap("#b-plin")
        time.sleep(0.6)
        p.look()
        others = page.evaluate("['header', '#bara', '#comenzi', '#rapide'].filter(q => { const e = document.querySelector(q); return e && e.offsetParent !== null; })")
        shot(p, "kronos-tot-ecranul")
        full = p.box["width"], p.box["height"]
        page.tap("#iesire")
        time.sleep(0.4)
        page.set_viewport_size({"width": UP[0], "height": UP[1]})
        time.sleep(0.5)
        p.whole()
        check("F9 „Încape” apasat o data: literele Kronos >= 9 pixeli; culcat, „Tot ecranul” arata doar imaginea", size == "Citeț" and letters >= 9 and others == [] and full[1] >= 389,
              f"„{size}”, litere {20 / first:.1f} -> {letters:.1f} px; culcat {lying[0]:.0f} x {lying[1]:.0f}, tot ecranul {full[0]:.0f} x {full[1]:.0f}; altceva pe ecran: {others}")
    if "f10" in parts:
        p.panel(True)
        at = len(real.log())
        for b in ("#b-antrenare", "#b-reporneste"):
            page.evaluate("document.getElementById('grele').open = true")
            page.locator(b).scroll_into_view_if_needed()
            if b == "#b-antrenare":
                shot(p, "sertarul")
            page.tap(b)
            time.sleep(1)
        log = real.log()[at:]
        check("F10 oprirea si repornirea cer 4 cifre; cu cod gresit nimic nu pleaca", len(p.asked) == 2 and all(re.search(r"Scrie \d{4} ca", q) for q in p.asked)
              and "ceruta de la distanta" not in log and page.inner_text("#stare").startswith("conectat, cu control"), [q.replace("\n", " / ") for q in p.asked])
        p.panel(False)
    if "f13" in parts:
        p.keyboard(False)
        p.whole()
        n = page.evaluate("cifre.clic.length")
        for i in range(20):
            p.at(1250, 100 + 25 * i)           # the empty desktop: only the mouse of the OS moves
            time.sleep(0.5 + 0.013 * (i % 7))
        t = page.evaluate(f"cifre.clic.slice({n})")
        check("F13 de la atingere la imagine: mediana <= 250 ms", len(t) >= 15 and pct(t, 0.5) <= 250, f"{len(t)} din 20; mediana {pct(t, 0.5) if t else 0:.0f} ms, p95 {pct(t, 0.95) if t else 0:.0f} ms")
    check("nicio eroare in pagina", not p.errors, p.errors or "")
    if "f11" in parts:
        p.program("terminal")
        p.word("run editor /usb/auto/teste.txt", "")
        p.enter()
        time.sleep(4)
        p.word("uptime", "")
        time.sleep(0.5)
        shot(p, "lista-scrisa")
        t0 = time.time()
        p.ctrl("s")
        until(page, "document.getElementById('stare').textContent.indexOf('cu control') < 0", 30)
        took, said = time.time() - t0, p.said()
        shot(p, "control-luat")
        p.panel(True)
        page.tap("#b-control")
        state(page, "doar vedere; control refuzat", 20)
        time.sleep(0.5)
        why, field = p.said(), page.locator("#r-parola").is_visible()
        shot(p, "control-refuzat")
        good = p.same()
        n = page.evaluate("cifre.cadre.length")
        there(real, "sendkey a", "sendkey b", "sendkey c")
        time.sleep(2)
        alive = page.evaluate("cifre.cadre.length") > n
        check("F11 apare lista automata: OS-ul ia controlul in <= 3 s, pagina spune de ce", took <= 3 and "teste.txt" in said, f"{took:.1f} s | {said!r}")
        check("F11 „Cere control” din nou: refuzat, cu motivul, fara parola; privitul merge", "control refuzat de OS" in why and "teste.txt" in why and not field and good is True and alive and p.same() is True, (why, field, good, alive))
    p.context.close()


# In the page: how many different pictures of the chat were on the phone's screen (the part of the OS's screen with the window).
SEEN = """() => {
  const c = document.getElementById("panza"), d = c.getContext("2d").getImageData(160, 60, Math.min(960, c.width - 160), 480).data;
  let h = 0;
  for (let i = 0; i < d.length; i += 44) h = (h * 31 + d[i] + d[i + 1]) | 0;
  const f = window.felurite = window.felurite || [];
  if (f[f.length - 1] !== h) f.push(h);
}"""


if __name__ == "__main__":
    main()
    sys.exit(0 if proba.ok_all else 1)
