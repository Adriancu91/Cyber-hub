#!/usr/bin/env python3
"""The pairing, from the square on the "monitor" to the picture on the phone; the list of the devices; when control is given.
The page has `IMPERECHERE = true` only here: as it is handed over, it is off (proba_t5b.py, B8). `cargo build --release`, then:

  python3 proba_imperechere.py [--doar chei|drum|moare|iphone|control] [--poze DIR]

The predictions: ../predictii/T5b.md, B2 - B5 and B9; B1: proba_patrat.py; B6, B7: `cargo test` in ../imperechere.
"""
import argparse
import hashlib
import os
import re
import secrets
import subprocess
import tempfile
import time

import numpy as np
from playwright.sync_api import sync_playwright

import proba
from proba import HERE, Setup, check, state, until
from proba_azi import shown
from proba_patrat import TOOL, picture, read

PAGE = os.environ.get("TELECOMANDA_PAGINA") or os.path.join(HERE, "..", "pagina", "telecomanda.html")
LETTERS = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
DEVICE = "#cifrele b"


def switched_on():
    text = open(PAGE, encoding="utf-8").read()
    assert text.count("const IMPERECHERE = false;") == 1
    path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-pereche-"), "telecomanda.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.replace("const IMPERECHERE = false;", "const IMPERECHERE = true;"))
    os.environ["TELECOMANDA_PAGINA"] = path


class Pair:
    """The stand-in OS with a code on its monitor, a keyboard, a list of devices; browsers that come to it."""

    def __init__(self, browser, *args, work=None):
        self.browser = browser
        self.dir = tempfile.mkdtemp(prefix="telecomanda-aparate-")
        self.keyboard, self.devices, self.work = (os.path.join(self.dir, n) for n in ("tastatura", "aparate", "lucru"))
        open(self.keyboard, "w").close()
        if work:
            self.now(work)
        self.s = Setup("--scena", "mouse", "--aparate", self.devices, "--tastatura", self.keyboard, "--impereche", "https://exemplu.test/telecomanda.html",
                       *(["--lucru", self.work] if work else []), *args)
        self.contexts = []
        self.code()

    def code(self):
        self.text = self.s.os.wait("os-de-proba: cod ").split()[-1]
        rows = self.s.os.wait("os-de-proba: patrat ").split()[-1].split("/")
        self.square = np.array([[c == "1" for c in r] for r in rows])
        return self.text

    def now(self, line):
        with open(self.work + ".nou", "w") as f:
            f.write(line)
        os.replace(self.work + ".nou", self.work)

    def press(self, key):
        with open(self.keyboard, "a") as f:
            f.write(key + "\n")

    def device(self, before="", phone=True):
        c = self.browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True) if phone else self.browser.new_context()
        self.contexts.append(c)
        p = c.new_page()
        if before:
            p.add_init_script(before)
        p.errors, p.asked = [], []
        p.on("pageerror", lambda e: p.errors.append(str(e)))
        p.on("request", lambda r: p.asked.append(r.url))
        p.on("websocket", lambda w: p.asked.append(w.url))
        return p

    def begin(self, p, code=None, name="telefon Adrian"):
        """Writes the code by hand and waits for the 4 digits."""
        p.goto(self.s.url)
        p.fill("#cod", code or self.text)
        p.fill("#nume", name)
        p.click("#b-pereche")

    def listed(self):
        return [ln.split(" ", 6) for ln in open(self.devices).read().splitlines()[1:]] if os.path.exists(self.devices) else []

    def end(self):
        ok = all(not p.errors for c in self.contexts for p in c.pages)
        check("  nicio eroare in pagina", ok, "" if ok else [p.errors for c in self.contexts for p in c.pages])
        for c in self.contexts:
            c.close()
        self.s.stop()


def same_keys(browser, pictures):
    """B2: Rust, the page, Python."""
    codes = ["".join(secrets.choice(LETTERS) for _ in range(12)) for _ in range(20)]
    pairs = [(secrets.token_hex(32), secrets.token_hex(32)) for _ in range(200)]
    out = subprocess.run([TOOL], input="".join(f"c {c}\n" for c in codes) + "".join(f"d {a} {b}\n" for a, b in pairs), capture_output=True, text=True, check=True).stdout.split("\n")
    python = [hashlib.pbkdf2_hmac("sha256", c.encode(), b"cyber-ecran imperechere 1", 10000).hex() for c in codes]
    s = Setup("--scena", "liniste")
    page = browser.new_page()
    page.goto(s.url)
    # `Ecran` is not in `window`, but a script of the page's own world can see it.
    mine = page.evaluate("async (codes) => { const o = []; for (const c of codes) o.push(await Ecran.cheieDinCod(c)); return o; }", codes)
    theirs = page.evaluate("(pairs) => pairs.map(([a, b]) => { const k = Ecran.cheieAparat({send: Cripto.fromHex(a), recv: Cripto.fromHex(b)}); return k.cheie + ' ' + k.cifre; })", pairs)
    wrong = sum(a != b or a != c for a, b, c in zip(out, mine, python)) + sum(a != b for a, b in zip(out[20:], theirs))
    written = page.evaluate("['73k3 9qtx-2gbw', 'OIL000000000', '73K3-9QTX-2GB', '73K3-9QTX-2GBU'].map(Ecran.codBun)")
    check("B2 cheia din cod (Rust, pagina, Python), cheia aparatului si cifrele (Rust, pagina)", wrong == 0 and written == ["73K39QTX2GBW", "011000000000", "", ""], f"{wrong} diferente in {len(codes)} + {len(pairs)} de cazuri")
    page.close()
    s.stop()


def way(browser, pictures):
    x = Pair(browser)
    link = read(picture(x.square, 6)).decode()
    p = x.device()
    t = time.time()
    p.goto(x.s.url + link[link.index("#"):])
    clean = p.evaluate("[location.hash, location.href.includes('cod'), document.getElementById('cod').value, history.length]")
    p.fill("#nume", "telefon Adrian")
    if pictures:
        p.screenshot(path=os.path.join(pictures, "b-cod.png"))
    p.tap("#b-pereche")
    p.wait_for_selector("#cifrele:not([hidden])")
    digits = p.inner_text(DEVICE)
    ask = x.s.os.wait("Il leg?")
    took = time.time() - t
    if pictures:
        p.screenshot(path=os.path.join(pictures, "b-cifre.png"))
    time.sleep(0.9)
    frames = p.evaluate("cifre.cadre.length")
    kept = p.evaluate("localStorage.getItem('telecomanda.cheie')")
    t = time.time()
    x.press("enter")
    state(p, "conectat")
    until(p, "cifre.cadre.length > 0")
    took += time.time() - t
    check("B3 de la codul scanat pana la imagine, fara timpul omului: <= 5 s; aceleasi 4 cifre pe monitor", took <= 5 and f"telefon Adrian, {digits}." in ask, f"{took:.1f} s; {ask.split('monitor: ')[-1]}")
    check("B5 inainte de Enter: niciun cadru, nimic tinut minte; in sesiunea de imperechere a plecat un singur rand", frames == 0 and kept is None and x.s.reports()[0]["randuri"] == ["impereche 1 telefon Adrian"], x.s.reports()[0]["randuri"])
    key = p.evaluate("localStorage.getItem('telecomanda.cheie')")
    listed = x.listed()
    check("B3 cheia din telefon = cea din lista OS-ului; doar vedere; alta decat cea veche", len(listed) == 1 and listed[0][5] == key and listed[0][4] == "v" and key != x.s.key and re.fullmatch("[0-9a-f]{64}", key), listed[0][6])
    journal = open(os.path.join(x.s.dir, "jurnal.txt")).read()
    plain = x.text.replace("-", "")
    asked = [u for u in p.asked if not u.startswith("data:")]
    seen = [w for w in (plain, x.text, key) if w in journal or any(w in u for u in asked)]
    check("B9 codul: scos din adresa si din istoric; nici codul, nici cheia la releu", clean[0] == "" and clean[1] is False and clean[2] == x.text and clean[3] <= 2 and not seen, f"cereri: {len(asked)}")
    # Again, as every day: the page opened anew, one press; the old key; the code a second time.
    p.reload()
    time.sleep(0.5)
    closed = not p.evaluate("document.getElementById('pereche').open")
    p.tap("#conecteaza")
    state(p, "conectat")
    p.click("#b-gata")
    p.wait_for_selector("#intrare:not([hidden])")
    time.sleep(0.6)
    check("B3 dupa reincarcare se leaga cu cheia lui, fara cod", closed)
    q = x.device(phone=False)
    q.goto(x.s.url)
    q.fill("#cheie", x.s.key)
    q.click("#conecteaza")
    state(q, "conectat")
    q.click("#b-gata")
    q.wait_for_selector("#intrare:not([hidden])")
    time.sleep(0.6)
    check("B3 cheia veche merge mai departe", True)
    x.begin(q)
    state(q, "codul nu e bun sau a expirat")
    check("B4 prima folosire: acelasi cod nu mai leaga pe nimeni", len(x.listed()) == 1)
    time.sleep(0.6)
    # A second device, with the right to control; then the first one is taken out while it looks.
    x.press("adauga")
    x.code()
    x.begin(q, name="laptop")
    q.wait_for_selector("#cifrele:not([hidden])")
    time.sleep(0.9)
    x.press("c")
    state(q, "conectat")
    check("B3 al doilea aparat, cu C: si control", [d[4] for d in x.listed()] == ["v", "c"] and "laptop" in x.listed()[1][6])
    q.click("#b-gata")
    q.wait_for_selector("#intrare:not([hidden])")
    time.sleep(0.6)
    p.tap("#conecteaza")
    state(p, "conectat")
    x.press("scoate 1")
    state(p, "deconectat: oprit de la calculator")
    time.sleep(0.8)
    p.tap("#conecteaza")
    state(p, "deconectat: cheie greșită")
    check("aparatul scos: legatura inchisa pe loc, cheia lui nu mai deschide nimic; celalalt ramane", [d[6] for d in x.listed()] == ["laptop"])
    x.end()


def dies(browser, pictures):
    for name, args, act, want in [
        ("la Esc", [], lambda x, p: x.press("esc"), "nelegat: refuzat de la calculator"),
        ("la 5 minute (ceasul de 100 de ori mai repede)", ["--grabit", "100"], lambda x, p: None, "nelegat: codul a expirat"),
        ("la legatura cazuta inainte de Enter", [], lambda x, p: (p.click("#b-pereche"), time.sleep(0.4), x.press("enter")), "renunțat"),
    ]:
        x = Pair(browser, *args)
        p = x.device()
        x.begin(p)
        p.wait_for_selector("#cifrele:not([hidden])")
        time.sleep(0.9)
        act(x, p)
        state(p, want)
        time.sleep(0.6)
        again = x.device()
        x.begin(again)
        state(again, "codul nu e bun sau a expirat")
        check(f"B4 codul moare {name}; pagina spune de ce; nimic in lista", not x.listed() and p.evaluate("localStorage.getItem('telecomanda.cheie')") is None, p.inner_text("#stare"))
        x.end()

    x = Pair(browser)
    p = x.device()
    said = []
    for i in range(3):
        x.begin(p, "0000-0000-000" + str(i))
        state(p, "codul nu e bun sau a expirat")
        said.append(p.inner_text("#stare"))
        time.sleep(0.6)
    x.begin(p)
    time.sleep(1.5)
    state(p, "codul nu e bun sau a expirat")
    check("B4 codul moare la 3 greseli: si cel bun e refuzat dupa ele", not x.listed(), said[0])
    p.fill("#cod", "73K3-9QTX")
    p.click("#b-pereche")
    check("B4 un cod prea scurt: pagina o spune fara sa sune", p.inner_text("#stare").startswith("codul are 12 semne"))
    x.end()

    # The list cannot be written: the phone must not think that it is paired.
    x = Pair(browser)
    os.makedirs(x.devices + ".nou")
    p = x.device()
    x.begin(p)
    p.wait_for_selector("#cifrele:not([hidden])")
    time.sleep(0.9)
    x.press("enter")
    state(p, "nelegat: OS-ul nu a putut")
    check("lista nu se poate scrie: nelegat in amandoua", not x.listed() and p.evaluate("localStorage.getItem('telecomanda.cheie')") is None)
    x.end()


def iphone(browser, pictures):
    x = Pair(browser)
    p = x.device("Object.defineProperty(Navigator.prototype, 'standalone', {get: () => false})")
    p.goto(x.s.url + "#cod=" + x.text.replace("-", ""))
    first = p.is_visible("#pictograma-intai") and p.is_visible("#b-cod")
    if pictures:
        p.screenshot(path=os.path.join(pictures, "b-iphone.png"))
    p.tap("#b-cod")
    copied = p.inner_text("#stare")
    app = x.device("Object.defineProperty(Navigator.prototype, 'standalone', {get: () => true})")
    app.goto(x.s.url)
    quiet = app.is_hidden("#pictograma-intai")
    app.fill("#cod", " " + x.text.lower().replace("-", " ") + " ")
    app.press("#cod", "Enter")
    app.wait_for_selector("#cifrele:not([hidden])")
    time.sleep(0.9)
    x.press("enter")
    state(app, "conectat")
    app.goto("about:blank")
    time.sleep(0.8)                       # until the OS waits for a page again
    app.goto(x.s.url)                     # the icon opened again: nothing to press
    state(app, "conectat")
    check("iPhone imitat: intai pictograma, codul se copiaza; scris acolo cu litere mici leaga; data viitoare se leaga singur", first and quiet and copied.startswith("copiat"), copied)
    x.end()


def rights(browser, pictures):
    x = Pair(browser, "--grabit", "10", work="da 3/7 4 -")
    p = x.device()
    x.begin(p)
    p.wait_for_selector("#cifrele:not([hidden])")
    time.sleep(0.4)
    x.press("enter")
    state(p, "conectat")
    until(p, "cifre.nou === true")
    p.tap("#b-comenzi")
    said = []
    for work, right in [("da 3/7 4 -", "nu"), ("da 3/7 4 -", "da"), ("da - 4 900", "da"), ("da - 0 20", "da"), ("da - 0 900", "nu"), ("nu - 0 -", "da")]:
        x.now(work)
        x.press(f"control 1 {right}")
        time.sleep(0.15)
        p.evaluate("document.getElementById('vorba').hidden = true")
        p.tap("#b-control")
        until(p, "!document.getElementById('vorba').hidden")
        said.append(shown(p).split("OS: ")[-1])
    want = ["randul 3 din 7", "randul 3 din 7", "mai sunt 4 randuri", "peste 40 s", "doar sa priveasca", "placa video lucreaza"]
    check("regula controlului, cap la cap: 6 refuzuri, fiecare cu motivul lui peste imagine", all(w in s for w, s in zip(want, said)) and p.is_hidden("#r-parola"), said)
    x.now("da - 0 900")
    x.press("control 1 da")
    time.sleep(0.15)

    def take():
        p.evaluate("document.getElementById('vorba').hidden = true")
        p.tap("#b-control")
        password = x.s.os.wait("parola ").split()[-1]
        p.wait_for_selector("#r-parola:not([hidden])")
        p.fill("#parola", password)
        p.tap("#b-parola")
        state(p, "conectat, cu control")

    take()
    x.now("da - 1 900")
    until(p, "!document.getElementById('vorba').hidden")
    notice = shown(p)
    t = time.time()
    if pictures:
        p.screenshot(path=os.path.join(pictures, "b-se-incheie.png"))
    state(p, "conectat (doar vedere)", 12)
    took, ended = (time.time() - t) * 10, shown(p)
    check("lista gata si placa libera: controlul se da; cand vine lucru, se incheie singur peste 60 s, si pagina o spune", "în 60 s" in notice.replace("in 60", "în 60") and 50 <= took <= 75 and "porneste lucrul" in ended, f"{notice!r}, dupa {took:.0f} s {ended!r}")
    x.now("da - 0 900")
    take()
    t = time.time()
    state(p, "conectat (doar vedere)", 40)
    took = (time.time() - t) * 10
    check("5 minute fara nicio tasta: controlul se incheie singur", 280 <= took <= 330 and "5 minute" in shown(p), f"dupa {took:.0f} s; {shown(p)!r}")
    # The old key, with the list on the stick: looks, no control.
    p.click("#b-gata")
    p.wait_for_selector("#intrare:not([hidden])")
    time.sleep(0.6)
    q = x.device(phone=False)
    q.goto(x.s.url)
    q.fill("#cheie", x.s.key)
    q.click("#conecteaza")
    state(q, "conectat")
    q.click("#b-comenzi")
    q.click("#b-control")
    until(q, "!document.getElementById('vorba').hidden")
    old = shown(q)
    x.now("nu - 0 900")
    q.click("#b-control")
    q.wait_for_selector("#r-parola:not([hidden])")
    check("cheia veche: refuzata cu lista pe stick, ca azi fara ea", "imperecheat" in old, old)
    x.end()


def main():
    ap = argparse.ArgumentParser()
    parts = {"chei": same_keys, "drum": way, "moare": dies, "iphone": iphone, "control": rights}
    ap.add_argument("--doar", choices=list(parts))
    ap.add_argument("--poze")
    a = ap.parse_args()
    switched_on()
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
