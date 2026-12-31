#!/usr/bin/env python3
"""The proof of T1-g: the page against the real OS in QEMU (not the stand-in OS), on a test copy of the relay.

  python3 proba_t1g.py --os DIR [--doar o3] [--poze DIR] [--rotita]

DIR = a checkout of cyber-universe with `tools/build.sh` already run (build/cyber-universe.iso). Nothing is written in it.
QEMU gets copies of the test disk (a key made here, the automatic list `telecomanda 60` + `ramai`), a bridge calls the relay
as the OS does, and the one-time password is read from a picture of the OS's screen, as a person in front of it would.
`--rotita`: the OS has predare/T2g-rotita.diff, so the page must not say that it knows no wheel.
Everything on 127.0.0.1; the key and the disks are thrown away at the end. The predictions: ../predictii/T1g.md.
"""
import argparse
import hashlib
import json
import os
import queue
import random
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Program, check, commands, pct, port, state, until
from proba_t1c import SCRIPT
from proba_t1d import page_with

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = "telecomanda 60\nramai\nuptime\n"


def sh(*args):
    subprocess.run(args, env=dict(os.environ, MTOOLS_SKIP_CHECK="1"), capture_output=True, check=True)


class RealOs:
    """QEMU with the OS, the relay's test copy, and the bridge between them."""

    def __init__(self, repo, extra=(), stick=()):
        """`extra`: more arguments for QEMU; `stick`: (a file here, its path on the stick)."""
        self.extra = list(extra)
        self.repo, self.dir = repo, tempfile.mkdtemp(prefix="telecomanda-qemu-")
        self.key = hashlib.sha256(os.urandom(32)).hexdigest()[:40]
        self.os_port, self.osp, self.telp = port(), port(), port()
        self.serial, self.monitor = self.path("serial"), self.path("mon")
        self.disk, self.stick = self.path("disc.img"), self.path("stick.img")
        for name, text in (("cheie", self.key + "\n"), ("cyber.rw", "scriere permisa\n"), ("teste.txt", LIST)):
            with open(self.path(name), "w") as f:
                f.write(text)
        for image in (self.disk, self.stick):
            shutil.copy(os.path.join(repo, "build", "disk.img"), image)
            sh("mcopy", "-o", "-i", image + "@@1M", self.path("cyber.rw"), "::/cyber.rw")
        sh("mcopy", "-o", "-i", self.disk + "@@1M", self.path("cheie"), "::/telecomanda.cheie")
        sh("mmd", "-i", self.stick + "@@1M", "::/auto")
        for folder in dict.fromkeys(os.path.dirname(there) for _, there in stick):
            sh("mmd", "-i", self.stick + "@@1M", "::" + folder)
        for here, there in stick:
            sh("mcopy", "-o", "-i", self.stick + "@@1M", here, "::" + there)
        self.relay = self.qemu = None
        self.relay_page()
        self.url = f"http://127.0.0.1:{self.telp}/telecomanda.html"
        self.paired, self.over, self.delay = [], False, 0.0
        self.start()
        threading.Thread(target=self.bridge, daemon=True).start()

    def relay_page(self):
        """The relay (again): it takes the page named by TELECOMANDA_PAGINA when it starts."""
        if self.relay:
            self.relay.stop()
        self.relay = Program(sys.executable, os.path.join(HERE, "releu_proba.py"), "--os-port", str(self.osp),
                             "--telefon-port", str(self.telp), "--jurnal", self.path("jurnal"))
        self.relay.wait("releu pornit")
        if self.qemu:
            self.relay.wait("astept un telefon")   # the bridge has called again

    def path(self, name):
        return os.path.join(self.dir, name)

    def start(self):
        # The OS renames its list after it ran: the same one goes back before every start.
        sh("mcopy", "-o", "-i", self.stick + "@@1M", self.path("teste.txt"), "::/auto/teste.txt")
        script = f'source "{self.repo}/tools/qemu-common.sh"; BUILD="{self.dir}"; find_ovmf; export DISK_IMG="{self.disk}"; qemu_args "{self.repo}/build/cyber-universe.iso"'
        args = [a for a in subprocess.run(["bash", "-c", script], capture_output=True, text=True, check=True).stdout.split("\n") if a]
        open(self.serial, "w").close()
        self.qemu = subprocess.Popen(
            ["qemu-system-x86_64", *args, "-display", "none", "-serial", f"file:{self.serial}", "-device", "qemu-xhci",
             "-drive", f"if=none,id=stk,format=raw,snapshot=off,file={self.stick}", "-device", "usb-storage,drive=stk",
             "-monitor", f"unix:{self.monitor},server,nowait",
             "-nic", f"user,model=e1000e,hostfwd=tcp:127.0.0.1:{self.os_port}-:2324", *self.extra], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.said("telecomanda: pornit", 300)

    def log(self):
        with open(self.serial, encoding="utf-8", errors="replace") as f:
            return f.read().replace("\r", "")

    def said(self, what, seconds=30, after=0):
        """Waits for a text in the OS's log, `after` so many characters; returns the log's length."""
        end = time.time() + seconds
        while what not in self.log()[after:]:
            if time.time() > end or self.qemu.poll() is not None:
                raise SystemExit(f"proba: OS-ul nu a spus „{what}”; ultimele randuri:\n" + "\n".join(self.log().splitlines()[-12:]))
            time.sleep(0.2)
        return len(self.log())

    def kill(self):
        self.qemu.kill()
        self.qemu.wait()

    def bridge(self):
        """Calls the relay as the OS does; a pair = bytes both ways; then calls again."""
        while not self.over:
            try:
                r = socket.create_connection(("127.0.0.1", self.osp), 5)
                r.sendall(b"GET /os HTTP/1.1\r\nHost: releu.test\r\nUpgrade: cyber-releu/1\r\nConnection: Upgrade\r\n\r\n")
                r.settimeout(120)
                f = r.makefile("rb", buffering=0)
                while f.readline().strip():
                    pass
                while (ln := f.readline().strip()) != b"PERECHE":
                    if ln == b"ping":
                        r.sendall(b"pong\n")
                    elif not ln:
                        raise ConnectionError
                o = socket.create_connection(("127.0.0.1", self.os_port), 5)
                self.paired.append(time.time())
                r.settimeout(None), o.settimeout(None)

                def pipe(a, b):
                    late = queue.Queue()

                    def out():
                        while (item := late.get())[1]:
                            time.sleep(max(0, item[0] - time.time()))
                            try:
                                b.sendall(item[1])
                            except OSError:
                                return
                    t = threading.Thread(target=out, daemon=True)
                    t.start()
                    try:
                        while d := a.recv(65536):
                            late.put((time.time() + self.delay, d))
                    except OSError:
                        pass
                    late.put((0, b""))
                    t.join()
                    for s in (a, b):
                        try:
                            s.shutdown(socket.SHUT_RDWR)
                        except OSError:
                            pass
                t = threading.Thread(target=pipe, args=(r, o), daemon=True)
                t.start()
                pipe(o, r)
                t.join()
                r.close(), o.close()
            except (OSError, ConnectionError):
                time.sleep(0.5)

    def picture(self):
        """The OS's screen, as its monitor would show it: (width, height, rgb bytes)."""
        ppm = self.path("ecran.ppm")
        if os.path.exists(ppm):
            os.remove(ppm)
        s = socket.socket(socket.AF_UNIX)
        s.connect(self.monitor)
        s.sendall(f"screendump {ppm}\n".encode())
        end = time.time() + 20
        while time.time() < end:
            time.sleep(0.1)
            if os.path.exists(ppm):
                b = open(ppm, "rb").read()
                m = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", b)
                if m and len(b) == m.end() + 3 * int(m[1]) * int(m[2]):
                    s.close()
                    return int(m[1]), int(m[2]), b[m.end():]
        raise SystemExit("proba: nicio poza a ecranului din QEMU")

    def password(self):
        """The 8 digits of the password's window (4, a space, 4; the font drawn 3 times larger), read from the picture."""
        font = open(os.path.join(self.repo, "kernel", "src", "gfx", "font.rs")).read()
        digits = {}
        for d in "0123456789":
            rows = re.search(r"\[((?:0x[0-9A-F]{2},?){7,})\], // " + d + r"\n", font)[1]
            digits[tuple(int(x, 16) for x in rows.strip(",").split(","))[:7]] = d
        end = time.time() + 20
        while time.time() < end:
            w, h, px = self.picture()
            white = b"\xff\xff\xff"

            def glyph(x, y):
                return tuple(sum((px[3 * ((y + 3 * r + 1) * w + x + 3 * c + 1):][:3] == white) << (4 - c) for c in range(5)) for r in range(7))
            # The window's first row is all of its own color, 420 points; the digits start 129 points in, 43 down.
            at = px.find(b"\x20\x28\x30" * 420)
            if at >= 0 and at % 3 == 0:
                x, y = at // 3 % w + 129, at // 3 // w + 43
                got = [digits.get(glyph(x + 18 * i, y)) for i in range(9)]
                if got[4] is None and all(got[:4]) and all(got[5:]):
                    return "".join(g for g in got if g)
            time.sleep(0.5)
        raise SystemExit("proba: nu am gasit parola pe ecranul OS-ului")

    def stop(self):
        self.over = True
        self.kill()
        self.relay.stop()
        shutil.rmtree(self.dir, ignore_errors=True)


class Page:
    def __init__(self, browser, real, init=None, **kw):
        self.os = real
        self.context = browser.new_context(viewport={"width": 1280, "height": 900}, accept_downloads=True, **kw)
        self.context.grant_permissions(["clipboard-read", "clipboard-write"])
        self.page = self.context.new_page()
        if init:
            self.page.add_init_script(init)
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.page.on("console", lambda m: m.type in ("error", "warning") and self.errors.append(m.text))

    def link(self, look_only=False):
        self.page.goto(self.os.url)
        self.page.fill("#cheie", self.os.key)
        if look_only:
            self.page.check("#doar")
        self.page.click("#conecteaza")
        state(self.page, "conectat", 60)
        until(self.page, "cifre.cadre.length > 0", 60)

    def control(self):
        commands(self.page)
        self.page.click("#b-control")
        self.page.wait_for_selector("#r-parola:not([hidden])", timeout=60000)
        self.page.fill("#parola", self.os.password())
        self.page.click("#b-parola")
        state(self.page, "conectat, cu control", 60)

    def same(self):
        n = self.page.evaluate("cifre.verificat.length")
        commands(self.page)
        self.page.click("#b-verifica")
        until(self.page, f"cifre.verificat.length > {n}", 60)
        good = self.page.evaluate(f"cifre.verificat[{n}]")
        self.focus()
        return good

    def focus(self):
        """The keys go to the OS again (a button pressed in the page had them)."""
        self.page.evaluate("document.getElementById('panza').focus()")

    def letters(self, text, delay=0.04):
        """As a Romanian keyboard gives them: Playwright's own `type` sends no key for a letter outside the US layout."""
        places = {"ă": "BracketLeft", "î": "BracketRight", "ș": "Semicolon", "ț": "Quote", "â": "Backslash"}
        cdp = self.context.new_cdp_session(self.page)
        for c in text:
            code = places.get(c.lower())
            if code is None:
                self.page.keyboard.type(c)
            else:
                shift = 0 if c == c.lower() else 8
                for kind in ("keyDown", "keyUp"):
                    cdp.send("Input.dispatchKeyEvent", {"type": kind, "code": code, "key": c, "modifiers": shift, **({"text": c} if kind == "keyDown" else {})})
            time.sleep(delay)

    def spot(self, x, y, w=1280, h=800):
        """A point of the OS's screen, in the page."""
        b = self.page.locator("#panza").bounding_box()
        return b["x"] + (x + 0.5) * b["width"] / w, b["y"] + (y + 0.5) * b["height"] / h

    def messages(self):
        return self.page.inner_text("#mesaje")

    def close(self):
        self.context.close()


def editor(s, real):
    """The OS's editor, opened from the search of its taskbar; what is typed in it can be copied back whole."""
    page = s.page
    page.mouse.click(*s.spot(640, 300))       # the window of the first start has the keys
    page.keyboard.press("Escape")
    time.sleep(1)
    page.mouse.click(*s.spot(134, 785))
    time.sleep(1.5)
    page.keyboard.type("editor", delay=60)
    time.sleep(1)
    page.keyboard.press("Enter")
    time.sleep(3)


def back(s):
    """The whole text of the editor, through `Ctrl + A`, `Ctrl + C` in the OS and the copied text of the page."""
    n = s.page.evaluate("cifre.copiat.length")
    s.page.keyboard.press("Control+a")
    s.page.keyboard.press("Control+c")
    until(s.page, f"cifre.copiat.length > {n}", 30)
    return s.page.evaluate("navigator.clipboard.readText()")


def hidden_tab(browser, real, shot):
    """O7: the page hidden with files on their way, on an OS that does not know `vedere termina`; the limits made short."""
    for name, limit, size, whole in (("scurt", 60, 2_000_000, True), ("lung", 4, 12_000_000, False)):
        time.sleep(2)
        os.environ["TELECOMANDA_PAGINA"] = page_with(limit, 3 * limit)
        real.relay_page()
        try:
            s = Page(browser, real, init=SCRIPT)
            s.link()
            s.control()
            s.page.evaluate("faraTaste = true")
            files = [real.path(f"{name}-{i}.bin") for i in (1, 2)]
            for f in files:
                with open(f, "wb") as out:
                    out.write(random.Random(size).randbytes(size))
            at = len(real.log())
            s.page.set_input_files("#alege", files)
            until(s.page, "document.getElementById('drumuri').textContent.length > 0", 20)
            time.sleep(0.3)
            s.page.evaluate("ascunde(true)")
            time.sleep(12)
            s.page.evaluate("ascunde(false)")
            time.sleep(4)
            state(s.page, "conectat", 40)
            shot(s, "ascunsa-" + name)
            log, words = real.log()[at:], s.page.inner_text("#vorba") + " | " + s.messages()[:700].replace("\n", " / ")
            came = [f"{name}-{i}.bin" for i in (1, 2) if f"fisier primit: /usb/primite/{name}-{i}.bin" in log]
            if whole:
                ok = len(came) == 1 and s.page.inner_text("#stare").startswith("conectat, cu control") and s.page.locator("#ramase div").is_visible()
                check("O7 ascunsa putin: fisierul inceput ajunge, al doilea asteapta, controlul a ramas", ok, f"{came} | {words}")
            else:
                ok = came == [] and "fisierul inceput a fost sters" in log and not s.page.inner_text("#stare").startswith("conectat, cu") and "ascuns" in words
                check("O7 ascunsa peste limita: OS-ul sterge fisierul inceput, pagina spune, nimic agatat", ok, f"{came} | {words}")
            check(f"O7 {name}: nicio eroare in pagina", not s.errors, s.errors or "")
            s.close()
        finally:
            del os.environ["TELECOMANDA_PAGINA"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--os", required=True)
    ap.add_argument("--poze")
    ap.add_argument("--rotita", action="store_true")
    ap.add_argument("--doar", default="o1 o2 o3 o4 o5 o6 o7 o8 o9 o10 o11")
    a = ap.parse_args()
    parts = a.doar.lower().split()

    def shot(s, name):
        if a.poze:
            s.page.screenshot(path=os.path.join(a.poze, f"t1g-{name}.png"))
    real = RealOs(os.path.abspath(a.os))
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            print(f"proba: Chromium {browser.version}; OS-ul la {subprocess.run(['git', '-C', a.os, 'log', '-1', '--format=%h'], capture_output=True, text=True).stdout.strip()}", flush=True)
            s = Page(browser, real)
            s.link()
            page = s.page
            if "o1" in parts:
                time.sleep(4)
                known = page.evaluate("cifre.nou")
                check("O1 legarea: CEC3, niciun REFUZAT", known is True and "REFUZAT" not in s.messages() and "primul cadru CEC3" in real.log(), s.messages().replace("\n", " ")[:160])
            s.control()
            editor(s, real)
            shot(s, "editor")
            if "o3" in parts:
                text = "Salut din pagină: ă â î ș ț Ă Â Î Ș Ț, 123 (a+b)*c = ?"
                s.letters(text)
                page.keyboard.press("Enter")
                page.keyboard.type("al doilea rand", delay=40)
                time.sleep(1)
                got = back(s)
                shot(s, "scris")
                check("O3 clic, text, Enter, cu parola de pe ecran: ajung in editorul din OS", got.rstrip("\n") == text + "\nal doilea rand", repr(got))
            if "o2" in parts:
                good, n = [], page.evaluate("cifre.cadre.length")
                for i in range(3):
                    page.keyboard.press("End")
                    for _ in range(6):
                        page.keyboard.press("Enter")
                        page.keyboard.type(f"rand {i} de umplutura", delay=5)
                    good.append(s.same())
                    now = page.evaluate("cifre.cadre.length")
                    good.append(now > n + 5)
                    n = now
                check("O2 copia identica, de 3 ori, dupa schimbari", good == [True] * 6, good)
            if "o4" in parts:
                s.focus()
                x, y = s.spot(640, 400)
                page.mouse.move(x, y)
                page.mouse.wheel(0, 300)
                time.sleep(1)
                for k in ("F2", "PageUp", "Alt+x"):
                    page.keyboard.press(k)
                    time.sleep(0.7)
                shot(s, "nestiute")
                m = s.messages()
                told = page.evaluate("cifre.nestiute")
                check("O4 ce nu stie OS-ul: pagina o spune", ("rotiț" in m) != a.rotita and len(told) >= 3 and page.inner_text("#stare").startswith("conectat, cu control"), f"{told} | {m[:300]!r}")
            if "o5" in parts:
                want = "un rând\nalt rând\n„românești” — ăâîșț\n"
                page.evaluate("t => { window.dispatchEvent(new Event('blur')); return navigator.clipboard.writeText(t); }", want)
                s.focus()
                page.keyboard.press("Control+a")
                page.keyboard.press("Control+v")
                time.sleep(3)
                page.keyboard.type("x", delay=20)
                got = back(s)
                check("O5 text copiat, in ambele sensuri", got.rstrip("\n") == want + "x", repr(got))
            if "o6" in parts:
                data = random.Random(7).randbytes(300_000)
                n = page.evaluate("cifre.schimb.length")
                t0 = time.time()
                commands(page)
                page.set_input_files("#alege", {"name": "proba țară.bin", "mimeType": "application/octet-stream", "buffer": data})
                until(page, f"cifre.schimb.length > {n}", 120)
                sent, t1 = page.evaluate(f"cifre.schimb[{n}]"), time.time()
                page.click("#b-dosar")
                page.wait_for_selector("#dosar li", timeout=60000)
                with page.expect_download(timeout=120000) as d:
                    page.locator("#dosar li").filter(has=page.get_by_title("proba țară.bin", exact=True)).get_by_role("button").click()
                same = hashlib.sha256(open(d.value.path(), "rb").read()).digest() == hashlib.sha256(data).digest()
                shot(s, "fisiere")
                check("O6 fisier de 300 KB, dus si luat inapoi", sent[2] is True and same, f"{t1 - t0:.1f} s dus, {time.time() - t1:.1f} s intors; {sent}")
            if "o10" in parts:
                s.focus()
                page.keyboard.type("masor litera cu litera, fara graba", delay=250)
                keys = page.evaluate("cifre.taste")
                t0 = page.evaluate("performance.now()")
                end = time.time() + 10
                while time.time() < end:
                    page.mouse.move(*s.spot(random.randrange(100, 1100), random.randrange(100, 700)))
                    time.sleep(0.02)
                n = page.evaluate(f"cifre.cadre.filter(t => t > {t0}).length")
                size = page.evaluate(f"cifre.octeti.filter(x => x[0] > {t0}).map(x => x[1])")
                check("O10 mouse-ul miscat 10 s: >= 4 cadre / s; de la tasta la imagine, mediana <= 1 s", n >= 40 and keys and pct(keys, 0.5) <= 1000,
                      f"{n / 10:.1f} cadre / s, {sum(size) / max(1, len(size)):.0f} octeti pe cadru; tasta: mediana {pct(keys, 0.5):.0f} ms, p95 {pct(keys, 0.95):.0f} ms, {len(keys)} taste")
            errors = s.errors
            if "o9" in parts:
                real.kill()
                until(page, "!document.getElementById('b-reia').hidden", 60)
                before = page.evaluate("cifre.legari")
                real.start()
                t0 = time.time()
                until(page, f"cifre.legari > {before}", 60)
                state(page, "conectat", 30)
                took = time.time() - t0
                until(page, "cifre.reluat.length > 0", 60)
                shot(s, "reluat")
                check("O9 QEMU oprit si pornit: legata singura, in <= 15 s, fara control", took <= 15 and s.same() and not page.inner_text("#stare").startswith("conectat, cu"),
                      f"{took:.1f} s; {page.inner_text('#stare')}")
            check("nicio eroare in pagina", not errors, errors or "")
            s.close()
            if "o11" in parts:
                time.sleep(2)
                real.delay = 0.7
                at = len(real.log())
                s = Page(browser, real)
                s.link()
                until(s.page, "cifre.nou === true", 40)
                time.sleep(4)
                s.control()
                good = s.same()
                log = real.log()[at:]
                shot(s, "lenta")
                old = re.search(r"primul cadru: ecranul.*", log)
                check("O11 700 ms pe sens: un cadru vechi, apoi singura pe CEC3; copia identica, controlul merge", good and bool(old) and not s.errors,
                      f"{old and old[0]} | {s.messages()[:400]!r} | {s.errors or ''}")
                s.close()
                real.delay = 0.0
            if "o7" in parts:
                hidden_tab(browser, real, shot)
            if "o8" in parts:
                time.sleep(2)
                s = Page(browser, real)
                s.link(look_only=True)
                at = len(real.log())
                s.page.mouse.click(*s.spot(640, 300))
                s.page.keyboard.type("nu ajung")
                time.sleep(2)
                commands(s.page)
                hidden = s.page.locator("#b-control").is_hidden()
                check("O8 doar privesc: fara buton de control, nimic cerut OS-ului", hidden and "control" not in real.log()[at:].lower(), s.page.inner_text("#stare"))
                s.close()
            browser.close()
    except BaseException:
        print("\n".join(real.log().splitlines()[-25:]))
        raise
    finally:
        with open(os.path.join(a.poze or real.dir, "serial-t1g.txt"), "w") as f:
            f.write(real.log())
        real.stop()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    sys.exit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
