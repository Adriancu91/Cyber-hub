#!/usr/bin/env python3
"""The proof of T5, the page's part: the page as an application, only looking, the list of the sessions, the sign on the
OS's screen. `cargo build --release`, then:

  xvfb-run -a -s "-screen 0 1280x1024x24" python3 proba_t5.py [--doar PART] [--poze DIR]

The setup is the one of proba.py. `icon` puts the page as a real application in a real Chromium window (that is why it wants
a screen) and starts it from there. The predictions: ../predictii/T5.md.
"""
import argparse
import json
import os
import re
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import OS_BIN, HERE, Program, Setup, check, commands, connect, control, port, state, until

PAGE = os.path.join(HERE, "..", "pagina", "telecomanda.html")
MAY = {"salut", "nume", "legari", "primit", "ritm", "viu", "cadru-intreg", "verifica", "stare", "gata"}
LOOKS = "conectat, doar privești"


def start(page, setup, only=True, name=None):
    """Connects; `only` = the box "doar privesc"."""
    page.goto(setup.url)
    page.fill("#cheie", setup.key)
    page.set_checked("#doar", only)
    if name:
        page.fill("#nume", name)
    page.click("#conecteaza")
    state(page, LOOKS if only else "conectat (doar vedere)")
    until(page, "cifre.cadre.length > 0")


def close(page, setup, sessions):
    page.evaluate("document.getElementById('b-gata').click()")
    for _ in range(50):
        if len(setup.reports()) >= sessions:
            return setup.reports()[-1]
        time.sleep(0.1)
    raise SystemExit("proba: OS-ul de proba nu a scris raportul")


# ----- F1 - F4: the icon -----
def icon(pw, pictures):
    setup = Setup("--scena", "liniste")
    link = port()
    context = pw.chromium.launch_persistent_context(tempfile.mkdtemp(prefix="telecomanda-profil-"), channel="chromium", headless=False,
                                                    args=[f"--remote-debugging-port={link}"], no_viewport=True)
    page = context.pages[0]
    page.goto(setup.url)
    time.sleep(1.5)
    cdp = context.new_cdp_session(page)
    got = cdp.send("Page.getAppManifest")
    wrong = cdp.send("Page.getInstallabilityErrors")["installabilityErrors"]
    check("F1 manifestul din pagina, sub antetul de siguranta: 0 piedici la instalare", got.get("data") and not got["errors"] and not wrong and
          page.locator("#b-pictograma").is_visible(), wrong or got["errors"] or "")
    # The proof of the proof: without the manifest the browser does say so.
    page.evaluate("document.getElementById('manifest').removeAttribute('href')")
    time.sleep(0.5)
    check("  fara manifest: Chromium o spune", len(cdp.send("Page.getInstallabilityErrors")["installabilityErrors"]) > 0)

    seen = page.evaluate("""async () => {
      const out = [];
      for (const l of document.querySelectorAll('link[rel="icon"], link[rel="apple-touch-icon"]')) {
        const i = new Image();
        i.src = l.href;
        await i.decode();
        const n = i.naturalWidth, c = document.createElement('canvas');
        c.width = c.height = n;
        const x = c.getContext('2d');
        x.drawImage(i, 0, 0);
        const d = x.getImageData(0, 0, n, n).data;
        let far = 0, other = 0;
        for (let k = 0; k < n * n; k++) {
          if (Math.abs(d[4 * k] - d[0]) + Math.abs(d[4 * k + 1] - d[1]) + Math.abs(d[4 * k + 2] - d[2]) < 12) continue;
          other++;
          far = Math.max(far, Math.hypot(k % n + 0.5 - n / 2, Math.floor(k / n) + 0.5 - n / 2) / n);
        }
        out.push([l.sizes.value, n, i.naturalHeight, far, other / n / n]);
      }
      return out;
    }""")
    check("F2 pictograma: marimile spuse, desenul in cercul de 80 %", [s[1:3] for s in seen] == [[192, 192], [512, 512], [180, 180]] and
          all(s[0] == f"{s[1]}x{s[1]}" and 0.05 < s[4] and s[3] <= 0.4 for s in seen), ", ".join(f"{s[1]}: raza {s[3]:.2f}" for s in seen))

    # Put for real, started from there with the key kept on this device.
    page.goto(setup.url)
    page.fill("#cheie", setup.key)
    page.check("#tine")
    page.click("#conecteaza")
    state(page, "conectat (doar vedere)")
    close(page, setup, 1)
    app = setup.url
    cdp.send("PWA.install", {"manifestId": app})
    # The browser's own dialog puts it so by itself; this way of installing wants to be told.
    cdp.send("PWA.changeAppUserSettings", {"manifestId": app, "displayMode": "standalone"})
    other = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{link}")

    def launch(url=None):
        before = {id(p) for p in pages()}
        time.sleep(0.8)  # the stand-in OS dials the relay again
        cdp.send("PWA.launch", {"manifestId": app, **({"url": url} if url else {})})
        for _ in range(100):
            new = [p for p in pages() if id(p) not in before]
            if new:
                return new[0]
            page.wait_for_timeout(100)  # not `time.sleep`: Playwright hears of the new window only meanwhile
        raise SystemExit("proba: aplicatia nu a pornit")

    def pages():
        return [p for c in other.contexts for p in c.pages]

    window = launch()
    until(window, "document.readyState === 'complete'")
    is_app, bars = window.evaluate("[matchMedia('(display-mode: standalone)').matches, outerHeight - innerHeight]")
    tab = page.evaluate("[matchMedia('(display-mode: standalone)').matches, outerHeight - innerHeight]")
    check("F3 pusa ca aplicatie si pornita: fereastra ei, fara bara navigatorului", is_app and not tab[0] and bars < tab[1] - 40,
          f"aplicatie: {is_app}; in jurul paginii {bars} pixeli, in navigator {tab[1]}")
    until(window, "cifre.cadre.length > 0", 10)
    first = window.evaluate("cifre.cadre[0]")
    check("F4 deschisa de pe pictograma, cu cheia tinuta minte: imaginea in <= 3 s, nicio apasare", first <= 3000, f"{first:.0f} ms")
    if pictures:
        window.screenshot(path=os.path.join(pictures, "aplicatie.png"))
    close(window, setup, 2)
    time.sleep(4)
    check("F4 „Inchide” ramane inchis", window.evaluate("cifre.legari") == 1 and window.locator("#intrare").is_visible())
    window.close()

    window = launch(app + "#doar-privit")
    state(window, LOOKS)
    close(window, setup, 3)
    window.close()
    page.reload()
    check("F4 „Doar privesc” din meniul pictogramei: doar pentru data aceea", not page.is_checked("#doar") and "doar-vedere" not in setup.url)
    page.evaluate("localStorage.removeItem('telecomanda.cheie')")
    window = launch()
    time.sleep(1.5)
    check("F4 fara cheie: o cere", window.locator("#cheie").is_visible() and window.evaluate("cifre.legari") == 0)
    other.close()
    context.close()
    setup.stop()


# ----- F5, F6: only looking -----
def everything(page, touch):
    """All that a person can do in the page, and more: also the buttons that are not shown."""
    page.on("dialog", lambda d: d.accept((re.findall(r"Scrie (\d+)", d.message) or [""])[0]) if d.type == "prompt" else d.accept())
    page.evaluate("""() => {
      const lasa = ['b-gata', 'b-iese', 'conecteaza', 'b-reia', 'b-plin', 'b-pictograma', 'iesire', 'b-trimite'];
      document.getElementById('text').value = 'text de proba';
      document.getElementById('parola').value = '123456';
      document.getElementById('clip').value = 'copiat';
      for (const b of document.querySelectorAll('button')) if (!lasa.includes(b.id)) b.click();
    }""")
    if page.locator("#comenzi").is_visible():
        page.click("#b-comenzi")
    box = page.locator("#panza").bounding_box()
    x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    if touch:
        page.touchscreen.tap(x, y)
    page.mouse.click(x, y)
    page.mouse.click(x, y, button="right")
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x + 60, y + 30, steps=5)
    page.mouse.up()
    page.mouse.wheel(0, 240)
    page.evaluate("document.getElementById('panza').focus()")
    for k in ["a", "Enter", "Escape", "Tab", "Backspace", "ArrowLeft", "F1", "F5", "Home", "Delete", "Shift+B", "Control+c", "Control+v", "Alt+F4",
              "Control+a", "PageDown", "Space", "Meta+d", "1", "ț"]:
        page.evaluate("document.getElementById('panza').focus()")
        if len(k) == 1 and k > "~":
            page.keyboard.insert_text(k)
        elif k != "F5":  # reloads the page, as it should: nothing of it goes to the OS
            page.keyboard.press(k)
    page.evaluate("""() => {
      const d = new DataTransfer();
      d.items.add(new File(['abc'], 'fisier.txt'));
      window.dispatchEvent(new DragEvent('drop', {dataTransfer: d, bubbles: true, cancelable: true}));
      const p = new DataTransfer();
      p.setData('text/plain', 'lipit');
      document.dispatchEvent(new ClipboardEvent('paste', {clipboardData: p, bubbles: true, cancelable: true}));
      const s = document.getElementById('scris');
      s.value += 'scris';
      s.dispatchEvent(new Event('input'));
    }""")
    time.sleep(0.6)


def only(browser, pictures):
    kinds = [("OS nou", []), ("OS de dinainte", ["--vechi"])]
    for name, args in kinds:
        for touch in (False, True):
            came = {}
            for looks in (True, False):
                setup = Setup("--scena", "liniste", *args)
                context = browser.new_context(has_touch=touch, is_mobile=touch, viewport={"width": 1000, "height": 800})
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                start(page, setup, looks)
                time.sleep(3.3 if args else 0.3)  # the page has found that the OS is one from before
                everything(page, touch)
                came[looks] = (close(page, setup, 1)["cuvinte"], errors)
                context.close()
                setup.stop()
            extra, free = set(came[True][0]) - MAY, set(came[False][0]) - MAY
            check(f"F5 {name}, {'degete' if touch else 'mouse si taste'}: doar privesc, tot ce se poate face -> 0 randuri in afara celor de privit; altfel vin",
                  not extra and "control" in free and len(free) >= 4 and not came[True][1], f"{sorted(extra) or 0}; fara „doar privesc”: {', '.join(sorted(free))} {came[True][1] or ''}")

    # The OS keeps its word too, whatever the page says: a page whose own guard was taken out.
    with open(PAGE, encoding="utf-8") as f:
        text = f.read()
    spoiled = re.sub(r"const DE_PRIVIT = .*;", "const DE_PRIVIT = /^/;", text)
    assert spoiled != text
    path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-stricata-"), "p.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(spoiled)
    os.environ["TELECOMANDA_PAGINA"] = path
    setup = Setup("--scena", "liniste")
    del os.environ["TELECOMANDA_PAGINA"]
    page = browser.new_page()
    start(page, setup)
    page.evaluate("document.getElementById('b-control').click()")
    until(page, "document.getElementById('mesaje').textContent.includes('REFUZAT')")
    r = close(page, setup, 1)
    check("F5 si OS-ul de proba refuza controlul in sesiunea de privit (pagina cu paza scoasa)", r["cuvinte"].get("control") == 1 and page.locator("#r-parola").is_hidden())
    page.close()
    setup.stop()


def way_out(browser, pictures):
    setup = Setup("--scena", "liniste")
    context = browser.new_context(viewport={"width": 1280, "height": 800})
    page = context.new_page()
    page.add_init_script("""window.veghe = [];
      Object.defineProperty(navigator, 'wakeLock', {value: {request: async () => { veghe.push('da'); return {released: false, release: async () => { veghe.push('nu'); }}; }}});""")
    start(page, setup)
    commands(page)
    shown = page.evaluate("[...document.querySelectorAll('#comenzi button, #comenzi input')].filter((e) => e.offsetParent).map((e) => e.id)")
    if pictures:
        page.screenshot(path=os.path.join(pictures, "doar-privesc.png"))
    awake = page.evaluate("veghe.join()")
    close(page, setup, 1)
    page.reload()
    kept = page.is_checked("#doar")
    time.sleep(0.6)
    start(page, setup)
    commands(page)
    page.click("#b-iese")
    t0 = time.time()
    state(page, "conectat (doar vedere)")
    took = time.time() - t0
    control(page, setup)
    page.reload()
    check("F6 „doar privesc”: tinut minte, scris in antet, doar butoanele care fac ceva; ecranul nu se stinge", kept and awake == "da" and
          shown == ["b-iese", "b-verifica", "b-stare", "b-legari"], f"{shown}, {awake}")
    check("F6 iesirea: o apasare, legat din nou, controlul se cere si se primeste", took < 5 and not page.is_checked("#doar"), f"{took:.1f} s")
    context.close()
    setup.stop()


# ----- F7, F9, F10: the list, the stop, the sign -----
def journal(browser, pictures):
    file = os.path.join(tempfile.mkdtemp(prefix="telecomanda-jurnal-"), "legari.txt")
    setup = Setup("--scena", "liniste", "--jurnal", file)
    want = []  # [from, seconds, control seconds, how, name], in the order they were

    def os_again(*args):
        setup.os = Program(OS_BIN, "--port", str(setup.osp), "--cheie", os.path.join(setup.dir, "cheie"), "--raport", setup.report, "--scena", "liniste",
                           "--jurnal", file, *args)
        setup.relay.wait("astept un telefon")

    def opened(name):
        page = browser.new_page()
        start(page, setup, False, name)
        want.append([time.time(), 0, 0, "", name])
        return page

    def done(how, held=0):
        want[-1][1:4] = [time.time() - want[-1][0], held, how]
        time.sleep(0.8)
    page = opened("telefon")
    time.sleep(3)
    page.click("#b-gata")
    done("om")
    page.close()
    page = opened("calculatorul  de\tacasă")
    control(page, setup)
    t0 = time.time()
    time.sleep(3)
    page.click("#b-vedere")
    held = time.time() - t0
    time.sleep(2)
    page.click("#b-gata")
    done("om", held)
    page.close()
    page = opened("telefon")
    time.sleep(2)
    page.close(run_before_unload=False)  # the page is gone without a word
    done("cazut")
    setup.os.stop()
    os_again("--opreste", "3")
    page = opened("telefon")
    state(page, "deconectat: oprit de la calculator")
    done("oprit")
    page.close()
    page = opened("telefon")
    time.sleep(2)
    setup.os.p.kill()
    done("pana")
    page.close()
    os_again()
    first = time.time()
    for i in range(3):
        page = browser.new_page()
        connect(page, setup, "alta-cheie-de-proba-0123456789")
        state(page, "deconectat: cheie greșită")
        page.close()
        time.sleep(0.8)
    wrong = [first, time.time()]
    page = opened("<b>eu</b>")
    commands(page)
    page.click("#b-legari")
    until(page, "cifre.lista !== ''")
    time.sleep(0.2)
    want[-1][1:4] = [time.time() - want[-1][0], 0, "acum"]
    lines = page.evaluate("cifre.lista").strip().split("\n")
    shown = page.evaluate("[...document.querySelectorAll('#legari li')].map((l) => l.textContent)")
    if pictures:
        page.screenshot(path=os.path.join(pictures, "legari.png"))
    page.close()
    setup.stop()
    want[1][4] = "calculatorul de acasă"
    got = [ln.split(" ", 5) for ln in reversed(lines[1:]) if ln.startswith("s ")]
    near = all(abs(int(g[1]) - w[0]) <= 2 and (abs(int(g[2]) - w[1]) <= 2 or w[3] == "pana") and abs(int(g[3]) - w[2]) <= 2 and g[4] == w[3] and g[5] == w[4]
               for g, w in zip(got, want))
    x = [ln.split() for ln in lines if ln.startswith("x ")]
    check("F7 lista: 6 legari, in ordine, orele la <= 2 s, cum s-a incheiat fiecare", len(got) == len(want) == 6 and near, "" if near else (got, want))
    check("F7 cheia gresita de 3 ori: un rand", len(x) == 1 and x[0][3] == "3" and abs(int(x[0][1]) - wrong[0]) <= 2 and abs(int(x[0][2]) - wrong[1]) <= 3 and
          lines[2].startswith("x "), x)
    check("F7 pagina le arata pe toate, cu vorbe; un nume ramane text", len(shown) == 7 and "acum" in shown[0] and "<b>eu</b>" in shown[0] and "de 3 ori" in shown[1] and
          "brusc" in shown[2] and "oprit de la calculator" in shown[3] and "căzut" in shown[4] and "cu control" in shown[5], "\n    " + "\n    ".join(shown))


def stopped(browser, pictures):
    links = {}
    for how in ("--opreste", "--pica"):
        setup = Setup("--scena", "mouse", how, "3")
        page = browser.new_page()
        start(page, setup, False)
        time.sleep(9)
        links[how] = (page.evaluate("cifre.legari"), page.inner_text("#stare"))
        page.close()
        setup.stop()
    check("F9 oprit de la calculator: pagina nu mai suna; legatura taiata: se leaga singura", links["--opreste"] == (1, "deconectat: oprit de la calculator") and
          links["--pica"][0] == 2 and links["--pica"][1].startswith("conectat"), links)


def sign(browser, pictures):
    setup = Setup("--scena", "liniste", "--semn")
    page = browser.new_page()
    pixel = "[...document.getElementById('panza').getContext('2d').getImageData(960, 8, 1, 1).data].slice(0, 3).join()"
    blue, red = "47,123,232", "208,67,47"
    start(page, setup, False, "telefon")
    t0 = time.time()
    until(page, f"{pixel} === '{blue}'", 5)
    took = [time.time() - t0]
    control(page, setup)
    t0 = time.time()
    until(page, f"{pixel} === '{red}'", 5)
    took.append(time.time() - t0)
    has = setup.os.wait("semn: ")
    page.click("#b-vedere")
    t0 = time.time()
    until(page, f"{pixel} === '{blue}'", 5)
    took.append(time.time() - t0)
    if pictures:
        page.screenshot(path=os.path.join(pictures, "semn.png"))
    page.click("#b-gata")
    t0 = time.time()
    setup.os.wait("semn: (nimic)", 5)
    took.append(time.time() - t0)
    check("F10 semnul: albastru cat se priveste, rosu cat e control, dispare la sfarsit; fiecare in <= 1 s", max(took) <= 1 and "telefon are controlul" in has,
          ", ".join(f"{t:.2f} s" for t in took) + "; " + has)
    page.close()
    setup.stop()


# ----- F11: what the Laboratory saw -----
def seen_by_lab(browser, pictures):
    setup = Setup("--scena", "liniste", "--vechi")
    page = browser.new_page()
    start(page, setup, False)
    until(page, "cifre.nou === false")
    time.sleep(1.5)
    said, still = page.text_content("#mesaje"), page.inner_text("#cifre")
    hidden = page.locator("#b-legari").is_hidden() and page.evaluate("document.getElementById('b-legari').hidden")
    commands(page)
    # Only the answer to the greeting is kept quiet: a real refusal is still said.
    page.evaluate("document.getElementById('b-reporneste').disabled")
    box = page.locator("#panza").bounding_box()
    page.mouse.click(box["x"] + 20, box["y"] + 20)
    until(page, "document.getElementById('mesaje').textContent.includes('REFUZAT')")
    r = close(page, setup, 1)
    text = page.inner_text("#intrare")
    page.close()
    setup.stop()
    setup = Setup("--scena", "mouse", "--vechi")
    page = browser.new_page()
    start(page, setup, False)
    time.sleep(2.2)
    moves = page.inner_text("#cifre")
    page.close()
    setup.stop()
    check("F11 OS de dinainte: niciun REFUZAT la legare, cifrele au inteles, textul cheii", "REFUZAT" not in said and "formatul vechi" in said and "nemișcat" in still and
          int(moves.split()[0]) >= 10 and "cea din fișierul „telecomanda.cheie” de pe stick" in text, f"„{still}”, „{moves}”")
    check("F13 OS-ul de dinainte: niciun rand nou, fara butonul „Legarile”", hidden and not {"nume", "legari"} & set(r["cuvinte"]), r["cuvinte"])


# ----- F12: the phone, also as an application -----
def phone(browser, pictures):
    bad = []
    for size in ((390, 844), (844, 390), (360, 640)):
        for app in (False, True):
            setup = Setup("--scena", "liniste")
            context = browser.new_context(viewport={"width": size[0], "height": size[1]}, device_scale_factor=3, is_mobile=True, has_touch=True)
            page = context.new_page()
            if app:
                page.add_init_script("Object.defineProperty(navigator, 'standalone', {value: true})")  # as on an iPhone
            where = f"{size[0]} x {size[1]}{', aplicatie' if app else ''}"

            def fits(what):
                w = page.evaluate("""() => [document.documentElement.scrollWidth - innerWidth, [...document.querySelectorAll('button, summary')].filter((b) => b.offsetParent &&
                  (b.offsetHeight < 44 || b.getBoundingClientRect().right > innerWidth + 1) && !b.closest('#rapide')).map((b) => b.id || b.textContent)]""")
                if w[0] > 0 or w[1]:
                    bad.append((where, what, w))
            page.goto(setup.url)
            if page.locator("#cum-pictograma").is_visible() == app:
                bad.append((where, "explicatia pictogramei"))
            if not app:
                page.tap("#cum-pictograma summary")
            fits("cheia")
            if page.input_value("#nume") != "telefon":
                bad.append((where, page.input_value("#nume")))
            if pictures:
                page.screenshot(path=os.path.join(pictures, f"cheia-{size[0]}{'-app' if app else ''}.png"))
            page.fill("#cheie", setup.key)
            page.check("#doar")
            page.tap("#conecteaza")
            state(page, LOOKS)
            until(page, "cifre.cadre.length > 0")
            fits("ecranul")
            page.tap("#b-comenzi")
            page.tap("#b-legari")
            until(page, "document.querySelectorAll('#legari li').length === 1")
            fits("lista")
            if pictures:
                page.screenshot(path=os.path.join(pictures, f"lista-{size[0]}{'-app' if app else ''}.png"))
            context.close()
            setup.stop()
    check("F12 telefonul imitat, 3 marimi, si ca aplicatie: totul incape, butoane >= 44 pixeli", not bad, bad or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--poze")
    ap.add_argument("--doar", help="numele unei singure parti")
    a = ap.parse_args()
    parts = {"only": only, "way_out": way_out, "journal": journal, "stopped": stopped, "sign": sign, "seen_by_lab": seen_by_lab, "phone": phone}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        print(f"proba: Chromium {browser.version}")
        if a.doar in (None, "icon"):
            icon(pw, a.poze)
        for name, part in parts.items():
            if a.doar in (None, name):
                part(browser, a.poze)
        browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
