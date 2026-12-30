#!/usr/bin/env python3
"""The proof of T4, the page's part: copied text, files, the quality after the link. `cargo build --release`, then:

  python3 proba_t4.py [--doar PART] [--poze DIR]

The setup is the one of proba.py and proba_t2.py; the stand-in OS keeps its files in a folder made for the run, copies at
`Ctrl + C` what a file says, and adds what is pasted to what was typed. The predictions: ../predictii/T4.md.
"""
import argparse
import hashlib
import json
import os
import random
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import Setup, check, pct, state, until
from proba_t2 import SLOW, Session
from proba_t3 import Phone

VERY_SLOW = ["--kib", "100", "--ms", "80"]
TEXTS = ["salut", "ă â î ș ț Ă Â Î Ș Ț", "un rând\nalt rând\n\tși un tab\n", "🚀 și 👩‍🚀, 𝒳", " spații la capete ", "a" * 199 + "ț" * 3, "\n", "“ghilimele” — „românești”",
         "C:\\cale\\fisier.txt \"x\" 'y' `z` $HOME %d", "țară nouă\n" * 18000]


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Desk(Session):
    """A session with a folder and with what `Ctrl + C` copies in the OS."""

    def __init__(self, browser, *os_args, **kw):
        self.dir = tempfile.mkdtemp(prefix="telecomanda-dosar-")
        self.copy = os.path.join(tempfile.mkdtemp(prefix="telecomanda-copie-"), "text")
        self.dialogs = []
        super().__init__(browser, "--dosar", self.dir, "--copie", self.copy, *os_args, **kw)
        self.page.on("dialog", lambda d: (self.dialogs.append(d.type), d.accept()))

    def os_copies(self, text):
        with open(self.copy, "w", encoding="utf-8", newline="") as f:
            f.write(text)

    def keys(self, combination):
        self.page.evaluate("document.getElementById('panza').focus()")
        self.page.keyboard.press(combination)

    def here(self, text=None):
        """The clipboard of this computer; with a text: as if copied in another program."""
        if text is None:
            return self.page.evaluate("navigator.clipboard.readText()")
        self.page.evaluate("t => { window.dispatchEvent(new Event('blur')); return navigator.clipboard.writeText(t); }", text)

    def written(self):
        with open(self.s.report + ".scris", encoding="utf-8", newline="") as f:
            return f.read()

    def clip(self):
        with open(self.s.report + ".copiat", encoding="utf-8", newline="") as f:
            return f.read()

    def figures(self):
        return self.page.evaluate("({schimb: cifre.schimb, copiat: cifre.copiat, fereastra: cifre.fereastra, buget: cifre.buget})")

    def panel(self, show=True):
        if self.page.locator("#comenzi").is_hidden() == show:
            self.page.click("#b-comenzi")

    def message(self, what, seconds=15):
        until(self.page, f"document.getElementById('mesaje').textContent.includes({json.dumps(what)})", seconds)

    def files(self):
        return sorted(os.listdir(self.dir))


def allowed(browser):
    """A new context whose pages may use the clipboard (as Chromium does at the first question)."""
    def new_context(**kw):
        c = real(**kw)
        c.grant_permissions(["clipboard-read", "clipboard-write"])
        return c
    real = browser.new_context
    return type("B", (), {"new_context": staticmethod(new_context)})()


def clipboard(browser, pictures):
    b = allowed(browser)
    for name, args, limit in [("local", [], 300), ("lenta", SLOW, 600)]:
        s = Desk(b, *args)
        good, took = 0, []
        for t in TEXTS:
            s.os_copies(t)
            before = len(s.figures()["copiat"])
            t0 = s.page.evaluate("performance.now()")
            s.keys("Control+c")
            until(s.page, f"cifre.copiat.length > {before}")
            if len(t) < 1000:
                took.append(s.figures()["copiat"][-1] - t0)
            good += s.here() == t
        check(f"C1 {name}: Ctrl + C in OS -> copiat aici, identic; mediana <= {limit} ms", good == len(TEXTS) and pct(took, 0.5) <= limit,
              f"{good} din {len(TEXTS)}, mediana {pct(took, 0.5):.0f} ms, cel mai lung {max(took):.0f} ms")

        # The letters typed right after the paste come after it.
        want = ""
        for i, t in enumerate(TEXTS):
            s.here(t)
            s.keys("Control+v")
            s.page.keyboard.type(f"x{i}y", delay=5)
            want += t + f"x{i}y"
            until(s.page, f"cifre.schimb.filter(x => x[0]).length === {i + 1}")
        s.end()
        check(f"C2 {name}: Ctrl + V -> lipit in OS, identic; ce s-a tastat dupa vine dupa", s.written() == want, f"{len(TEXTS)} texte, {len(want)} semne")


def last_wins(browser):
    b = allowed(browser)
    s = Desk(b)
    page = s.page

    def paste():
        s.keys("Control+v")
        time.sleep(0.6)
    s.here("de aici")
    paste()                                   # 1: copied here
    s.os_copies("din OS")
    s.keys("Control+c")
    until(page, "cifre.copiat.length === 1")
    paste()                                   # 2: copied in the OS, seen here too
    s.here("iar de aici")
    paste()                                   # 3: copied here again
    s.os_copies("din OS, a doua")
    page.evaluate("() => { navigator.clipboard.writeText = () => Promise.reject(new Error('nu')); }")
    s.keys("Control+c")
    s.message("nu mă lasă să copiez singur")
    paste()                                   # 4: copied in the OS, the browser did not let it come here
    s.end()
    check("C3 cine a copiat ultimul castiga: 4 cazuri", s.written() == "de aici" "din OS" "iar de aici" "din OS, a doua", repr(s.written()))

    # C4: without the permission, the text stays in the field and the button copies it.
    s = Desk(b)
    page = s.page
    page.evaluate("() => { Object.defineProperty(navigator, 'clipboard', {value: undefined, configurable: true}); }")
    s.os_copies("rămâne\nîn câmp")
    s.keys("Control+c")
    s.message("nu mă lasă să copiez singur")
    s.panel()
    kept = page.input_value("#clip")
    page.click("#b-aici")
    page.evaluate("() => { delete navigator.clipboard; }")
    copied = s.here()
    check("C4 fara voie de la navigator: textul in camp, butonul il copiaza", kept == copied == "rămâne\nîn câmp")
    # The buttons: put in the OS; put and paste; and letters typed in the field do not go to the OS.
    page.fill("#clip", "")
    page.type("#clip", "din câmp")
    page.click("#b-pune")
    s.message("textul e în memoria de copiere a OS-ului")
    page.fill("#clip", "lipit din câmp")
    page.click("#b-lipeste")
    s.message("lipit în OS")
    page.fill("#clip", "z" * 262145)
    page.click("#b-pune")
    s.message("prea lung")
    r = s.end()
    check("C2 butoanele: Pune in OS, Pune si lipeste; campul nu scrie in OS", s.written() == s.clip() == "lipit din câmp" and
          [f for f in r["fapte"] if f.startswith("tasta + ")] == ["tasta + ControlLeft 2", "tasta + KeyC 2", "tasta + ControlLeft 2", "tasta + KeyV 2"],
          r["fapte"])


def contents():
    rnd = random.Random(4)
    return [("gol.txt", b""), ("un octet", b"\0"), ("notițe ăâîșț 🚀.txt", "salut\n".encode() * 512), ("poză (1).png", rnd.randbytes(1_000_000)),
            ("mare.bin", rnd.randbytes(20_000_000))]


def files(browser, pictures):
    s = Desk(browser)
    page = s.page
    s.panel()
    src = tempfile.mkdtemp(prefix="telecomanda-sursa-")
    asked = contents()
    for name, data in asked:
        with open(os.path.join(src, name), "wb") as f:
            f.write(data)
    t0 = time.time()
    page.set_input_files("#alege", [os.path.join(src, n) for n, _ in asked])
    if pictures:
        time.sleep(1)
        page.screenshot(path=os.path.join(pictures, "t4-fisiere.png"))
    until(page, f"cifre.schimb.length === {len(asked)}", 90)
    took = time.time() - t0
    same = all(sha(open(os.path.join(s.dir, n), "rb").read()) == sha(d) for n, d in asked)
    check("C5 5 fisiere trimise, 0 octeti - 20 MB: identice (SHA-256)", same and s.files() == sorted(n for n, _ in asked), f"{took:.1f} s, fereastra {s.figures()['fereastra']}")

    # The same name twice, names the OS does not take, a dropped file.
    page.set_input_files("#alege", {"name": "notițe ăâîșț 🚀.txt", "mimeType": "text/plain", "buffer": b"alta"})
    until(page, "cifre.schimb.length === 6")
    page.evaluate("""() => { const d = new DataTransfer();
        for (const n of ['a/b:c*?.txt', '..ascuns', 'capat. ', 'ț'.repeat(100) + '.tar', '...']) d.items.add(new File(['x' + n], n));
        for (const t of ['dragover', 'drop']) window.dispatchEvent(new DragEvent(t, {dataTransfer: d, bubbles: true, cancelable: true})); }""")
    until(page, "cifre.schimb.length === 11")
    new = sorted(set(s.files()) - {n for n, _ in asked})
    want = sorted(["notițe ăâîșț 🚀 (2).txt", "a_b_c__.txt", "_ascuns", "capat", "ț" * 58 + ".tar", "_"])
    kept = open(os.path.join(s.dir, "notițe ăâîșț 🚀.txt"), "rb").read() == asked[2][1]
    check("C5 acelasi nume: pus alaturi; nume nepermise: schimbate; fisiere trase pe pagina", new == want and kept, new if new != want else "")

    page.click("#b-dosar")
    page.wait_for_selector("#dosar li")
    if pictures:
        page.screenshot(path=os.path.join(pictures, "t4-dosar.png"))
    listed = page.eval_on_selector_all("#dosar li span", "l => l.map(e => e.title)")
    good, t0 = 0, time.time()
    for name, data in asked:
        with page.expect_download(timeout=60000) as d:
            page.locator("#dosar li").filter(has=page.get_by_title(name, exact=True)).get_by_role("button").click()
        good += d.value.suggested_filename == name and sha(open(d.value.path(), "rb").read()) == sha(data)
    check("C6 5 fisiere luate: identice (SHA-256), cu numele lor", good == 5 and sorted(listed) == s.files(), f"{good} din 5, {time.time() - t0:.1f} s")
    check("C6 descarcarea nu paraseste pagina", s.dialogs == [], s.dialogs or "")
    s.end()


def stopped(browser):
    """C7: what is refused or stopped leaves nothing behind, and the page says it."""
    big = {"name": "mare.bin", "mimeType": "application/octet-stream", "buffer": random.Random(7).randbytes(3_000_000)}
    HIDDEN = "document.getElementById('r-copiat').hidden && document.getElementById('r-fisiere').hidden"
    s = Desk(browser, take=False)
    hidden = s.page.evaluate(HIDDEN)
    s.page.evaluate("window.dispatchEvent(new DragEvent('drop', {dataTransfer: (() => { const d = new DataTransfer(); d.items.add(new File(['x'], 'x')); return d; })(), cancelable: true}))")
    s.message("fișierele merg doar cu control")
    s.end()
    check("C7 fara control: butoanele nu se vad, un fisier tras e refuzat", hidden and s.files() == [])

    for how, says in [("vedere", "controlul s-a încheiat"), ("oprit", "oprit de tine"), ("legatura", "legătura a căzut")]:
        s = Desk(browser, *SLOW)
        page = s.page
        with open(os.path.join(s.dir, "de luat.bin"), "wb") as f:
            f.write(big["buffer"])
        s.panel()
        page.click("#b-dosar")
        page.wait_for_selector("#dosar li")
        page.click("#dosar li button")
        page.set_input_files("#alege", big)
        time.sleep(2)
        going = page.eval_on_selector_all("#drumuri li span", "l => l.map(e => e.textContent)")
        part = os.path.exists(os.path.join(s.dir, ".parte"))
        if how == "vedere":
            page.click("#b-vedere")
        elif how == "oprit":
            for _ in range(2):
                page.click("#drumuri li button:text('Oprește')")
        else:
            s.s.os.p.kill()
        until(page, "cifre.schimb.length === 2", 20)
        why = page.evaluate("cifre.schimb.map(x => x[3])")
        text = page.inner_text("#mesaje")
        if how == "legatura":
            # The stand-in OS was killed, so nobody cleans up here; that is the OS's own start (see the handover).
            check("C7 legatura taiata la mijloc: pagina o spune", all(says in w for w in why), why)
            s.context.close()
            s.s.stop()
            continue
        time.sleep(0.5)
        ok = part and len(going) == 2 and all("%" in g for g in going) and why == [says] * 2 and s.files() == ["de luat.bin"] and text.count(says) == 2
        check(f"C7 {how} la mijloc, in ambele sensuri: oprit, spus, nimic ramas in dosar", ok, (going, why, s.files()) if not ok else "")
        if how == "oprit":
            page.locator("#drumuri li button", has_text="Din nou").first.click()
            until(page, "cifre.schimb.length === 3", 40)
            check("C7 'Din nou' il trimite intreg", s.files() == ["de luat.bin", "mare.bin"] and
                  sha(open(os.path.join(s.dir, "mare.bin"), "rb").read()) == sha(big["buffer"]))
        s.end()

    # The link cut by the way, the OS alive: it cleans up.
    s = Desk(browser, *SLOW, "--pica", "6")
    s.panel()
    s.page.set_input_files("#alege", big)
    s.s.os.wait("tai legatura")
    time.sleep(1.5)
    why = s.page.evaluate("cifre.schimb.map(x => x[3])")
    check("C7 legatura cazuta, OS-ul merge mai departe: nimic ramas in dosar", s.files() == [] and why == ["legătura a căzut"], (s.files(), why))
    s.context.close()
    s.s.stop()


# When the mark of a click (scena.rs, `click`: 10 x 10 pixels 0xFF4000 + 16 i from the place clicked) is on the canvas.
WATCH = """() => { window.urme = []; window.urma = null;
  const c = document.getElementById('panza').getContext('2d');
  const pas = () => { const u = window.urma;
    if (u) { const p = c.getImageData(u.x + 4, u.y + 4, 1, 1).data;
      if (p[0] === 255 && p[1] >= 0x40 && p[1] <= 0x41 && p[2] % 16 === 0) { window.urme.push(performance.now() - u.t); window.urma = null; } }
    requestAnimationFrame(pas); };
  pas(); }"""


def clicks(s, n=24, seed=1):
    """Clicks in fresh places; ms until each mark is seen. The places are away from windows' titles (nothing is dragged)."""
    rnd = random.Random(seed)
    s.page.evaluate(WATCH)
    for i in range(n):
        x, y = rnd.randrange(1070, 1880), rnd.randrange(140, 560) if i % 2 else rnd.randrange(640, 1000)
        x, y = [round(v) for v in s.css(x, y)]
        os_x, os_y = int((x - s.box["x"]) * s.scale), int((y - s.box["y"]) * s.scale)
        s.page.evaluate(f"window.urma = {{x: {os_x}, y: {os_y}, t: performance.now()}}")
        s.page.mouse.click(x, y)
        end = time.time() + 5
        while s.page.evaluate("window.urma !== null") and time.time() < end:
            time.sleep(0.02)
        if time.time() >= end:
            s.page.evaluate("window.urme.push(5000); window.urma = null")
        time.sleep(0.15 + 0.03 * (i % 7))
    return s.page.evaluate("window.urme")


def rate(s, since):
    now = s.page.evaluate("performance.now()")
    return sum(1 for t in s.page.evaluate("cifre.cadre") if since < t <= now) / ((now - since) / 1000)


def busy(browser):
    """C9: a file on its way, on the slow link."""
    data = random.Random(9).randbytes(8_000_000)
    for way in ("spre OS", "din OS"):
        s = scene(browser, "fereastra", *SLOW)
        with open(os.path.join(s.dir, "mare.bin"), "wb") as f:
            f.write(data)
        s.panel()
        if way == "spre OS":
            s.page.set_input_files("#alege", {"name": "x.bin", "mimeType": "application/octet-stream", "buffer": data})
        else:
            s.page.click("#b-dosar")
            s.page.wait_for_selector("#dosar li")
            s.page.click("#dosar li button")
        s.panel(False)
        time.sleep(3)
        s.box = s.page.locator("#panza").bounding_box()
        s.scale = 1920 / s.box["width"]
        t0, a = s.page.evaluate("performance.now()"), progress(s)
        seen = clicks(s, 16, 3)
        fps = rate(s, t0)
        t1, b = s.page.evaluate("performance.now()"), progress(s)
        speed = (b - a) / 100 * len(data) / 1024 / ((t1 - t0) / 1000)
        check(f"C9 un fisier {way}, legatura lenta, fereastra trasa: urma clicului <= 300 ms (mediana), >= 10 cadre / s, >= 160 KiB / s",
              pct(seen, 0.5) <= 300 and fps >= 10 and speed >= 160, f"{pct(seen, 0.5):.0f} ms, p95 {pct(seen, 0.95):.0f} ms, {fps:.1f} cadre / s, {speed:.0f} KiB / s")
        s.end()


def progress(s):
    """Percent done, as the page says it (it renews the list twice a second)."""
    s.panel()
    time.sleep(0.6)
    t = s.page.inner_text("#drumuri li span")
    s.panel(False)
    time.sleep(0.4)  # the picture is large again only at the next drawing
    return int(t.split("%")[0].split()[-1]) if "%" in t else 100


def scene(browser, name, *os_args):
    """As Desk, with another scene (`--scena` is read once: the first one counts)."""
    real = Setup.__init__

    def init(self, *a, **k):
        real(self, *(["--scena", name] + list(a[2:])), **k)
    Setup.__init__ = init
    try:
        return Desk(browser, *os_args)
    finally:
        Setup.__init__ = real


def quality(browser):
    for nr, name, link, fps_min, med, p95 in [("C10", "lenta", SLOW, 10, 300, 600), ("C11", "foarte lenta", VERY_SLOW, 7, 500, None)]:
        s = scene(browser, "poza", *link)
        time.sleep(4)
        s.box = s.page.locator("#panza").bounding_box()
        s.scale = 1920 / s.box["width"]
        t0 = s.page.evaluate("performance.now()")
        seen = clicks(s)
        fps, f = rate(s, t0), s.figures()
        good = fps >= fps_min and pct(seen, 0.5) <= med and (p95 is None or pct(seen, 0.95) <= p95)
        check(f"{nr} poze, legatura {name}: >= {fps_min} cadre / s, urma clicului: mediana <= {med} ms" + (f", p95 <= {p95} ms" if p95 else ""), good,
              f"{fps:.1f} cadre / s, {pct(seen, 0.5):.0f} ms, p95 {pct(seen, 0.95):.0f} ms, cifra 'clic' {pct(s.page.evaluate('cifre.clic'), 0.5):.0f} ms, cadru de {f['buget']} octeti")
        s.end()


def adapts(browser):
    start = time.time()  # the session begins after this, so the time below is at most a little too long
    s = scene(browser, "poza", *SLOW, "--repede", "10")
    time.sleep(7)
    small = s.figures()["buget"]
    until(s.page, "cifre.buget === 65536", 25)
    took = time.time() - start - 10
    s.end()
    check("C12 legatura lenta: cadre mai mici; se face repede: iar intregi in <= 6 s", small < 40000 and took <= 6, f"{small} octeti, apoi 65536 dupa cel mult {took:.1f} s")

    s = scene(browser, "poza", "--plafon", "5")
    time.sleep(10)
    least = s.page.evaluate("cifre.buget")
    fps = rate(s, s.page.evaluate("performance.now()") - 5000)
    s.end()
    check("C13 plafonul OS-ului, legatura buna: pagina nu micsoreaza cadrele", least == 65536 and fps < 6, f"{fps:.1f} cadre / s, {least} octeti")


def before(browser):
    """C14: an OS that does not know the new words."""
    for args in (["--stie", "mouse,rotita,text,taste"], ["--vechi"]):
        s = Desk(browser, *args)
        s.panel()
        hidden = s.page.evaluate("document.getElementById('r-copiat').hidden && document.getElementById('r-fisiere').hidden")
        s.keys("Control+v")
        time.sleep(0.4)
        r = s.end()
        new = [x for x in r["randuri"] + r["fapte"] if x.split()[0] in ("lista", "ia", "pune", "b", "refuzat")]
        check(f"C14 {args[0]}: butoanele noi nu apar, nimic nou nu pleaca, Ctrl + V merge ca inainte", hidden and not new and any("V" in x or "v" in x for x in r["randuri"]), r["randuri"])


def phone(browser):
    p = Phone(browser, "--dosar", tempfile.mkdtemp(prefix="telecomanda-dosar-"))
    page = p.page
    page.tap("#b-comenzi")
    page.set_input_files("#alege", {"name": "poză.jpg", "mimeType": "image/jpeg", "buffer": b"1" * 200000})
    until(page, "cifre.schimb.length === 1")
    page.fill("#clip", "din telefon, ăâîșț")
    page.tap("#b-lipeste")
    until(page, "cifre.schimb.length === 2")
    time.sleep(0.3)
    fits = page.evaluate("document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll('#r-copiat button, #r-fisiere button')]"
                         ".every(b => b.offsetHeight >= 44)")
    page.tap("#b-comenzi")
    r = p.end()
    check("C2, C5 pe telefonul imitat: un fisier trimis, un text pus si lipit; butoanele incap", fits and r["text"] == "din telefon, ăâîșț", r["text"])


def order(browser):
    """F16 (../predictii/T3b.md): files chosen together leave in the order of the list, the largest first in it."""
    good, seen = 0, []
    for k in range(10):
        s = Desk(browser)
        src = tempfile.mkdtemp(prefix="telecomanda-ordine-")
        names = [f"{i}-{n}.bin" for i, n in enumerate((6_000_000, 300, 900_000, 20, 60_000))]
        for n in names:
            with open(os.path.join(src, n), "wb") as f:
                f.write(random.randbytes(int(n[2:-4])))
        s.page.set_input_files("#alege", [os.path.join(src, n) for n in names])
        until(s.page, "cifre.schimb.length === 5", 60)
        seen.append("".join(d[1][0] if d[1] else "?" for d in s.page.evaluate("cifre.schimb")))
        good += seen[-1] == "01234"
        s.end()
    check("F16 cinci fisiere alese deodata pleaca in ordinea din lista: 10 din 10", good == 10, " ".join(seen))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--poze")
    ap.add_argument("--doar", help="numele unei singure parti")
    a = ap.parse_args()
    parts = {"clipboard": lambda b: clipboard(b, a.poze), "last_wins": last_wins, "files": lambda b: files(b, a.poze), "stopped": stopped,
             "busy": busy, "quality": quality, "adapts": adapts, "before": before, "phone": phone, "order": order}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        print(f"proba: Chromium {browser.version}")
        for name, part in parts.items():
            if a.doar in (None, name):
                part(browser)
        browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
