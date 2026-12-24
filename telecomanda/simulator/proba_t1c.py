#!/usr/bin/env python3
"""The proof of T1-c: a hidden page sends no input, and when it is seen again it says so before it lets one go.
`cargo build --release`, then:

  python3 proba_t1c.py [repede]                the page told that it is hidden (quick, every kind of input, also a phone)
  python3 proba_t1c.py fisier                  a file still on its way when the limit comes (the limit made 60 s here)
  xvfb-run -a python3 proba_t1c.py fereastra   a real Chromium window, really hidden behind another tab

The minutes (8, 11) stay in proba_t1b.py `fundal`. TELECOMANDA_PAGINA = another page in the place of this one; with
TELECOMANDA_MASOARA=1 what comes is only counted (the page from before). The predictions: ../predictii/T1c.md. [--poze DIR]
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
from proba_t2 import Session
from proba_t3 import Phone
from proba_t4 import Desk, allowed

COUNT = bool(os.environ.get("TELECOMANDA_MASOARA"))
INPUT = {"m", "r", "k", "t", "sus", "atingere", "text", "tasta", "pune", "b", "capat", "ia", "control", "parola", "reporneste"}
LONG = "".join(f"{i:04} Ana are mere si Stefan scrie; " for i in range(100))[:3000]

# In the page from its start. `ascunde(da)` = what the browser does to a tab, said by hand. `ataca()` = everything that a
# finger, a mouse or a key left behind could still do. From the moment the page is seen again: a key every 5 ms, and at each
# picture whether the words are there (seen in one `requestAnimationFrame` = on the screen at the next one).
SCRIPT = """
window.ascunde = (da) => {
  Object.defineProperty(document, "hidden", { value: da, configurable: true });
  Object.defineProperty(document, "visibilityState", { value: da ? "hidden" : "visible", configurable: true });
  document.dispatchEvent(new Event("visibilitychange"));
};
window.apasaTasta = (cod, semn) => {
  for (const fel of ["keydown", "keyup"]) (document.activeElement || document.body).dispatchEvent(new KeyboardEvent(fel, { code: cod, key: semn, shiftKey: /^[A-Z]$/.test(semn), bubbles: true, cancelable: true }));
};
window.ataca = () => {
  const $ = (id) => document.getElementById(id), p = $("panza"), r = p.getBoundingClientRect();
  p.focus();
  apasaTasta("KeyQ", "q"); apasaTasta("Enter", "Enter");
  for (const pointerType of ["mouse", "touch"]) {
    const la = (fel, dx, buttons) => p.dispatchEvent(new PointerEvent(fel, { pointerType, isPrimary: true, pointerId: 77, buttons, button: 0, bubbles: true,
      clientX: r.left + 40 + dx, clientY: r.top + 40 }));
    la("pointerdown", 0, 1); la("pointermove", 30, 1); la("pointerup", 30, 0);
    p.dispatchEvent(new MouseEvent("click", { bubbles: true, clientX: r.left + 40, clientY: r.top + 40 }));
  }
  p.dispatchEvent(new WheelEvent("wheel", { deltaY: 120, bubbles: true, cancelable: true, clientX: r.left + 40, clientY: r.top + 40 }));
  $("text").value = "text scris cat pagina e ascunsa"; $("b-text").click();
  $("clip").value = "de lipit"; $("b-pune").click(); $("b-lipeste").click();
  $("scris").value += "telefon"; $("scris").dispatchEvent(new Event("input", { bubbles: true }));
  for (const b of document.querySelectorAll("#taste button, #rapide button, #lipite button")) b.click();
  $("b-control").click();
};
window.intoarcere = null;
document.addEventListener("visibilitychange", () => {
  if (document.hidden) return void (window.intoarcere = null);
  const i = window.intoarcere = { la: performance.now(), taste: [], pictat: 0, vorba: "" };
  let k = 0;
  const pas = () => {
    if (window.intoarcere !== i || k >= 52 || window.faraTaste) return;
    const mic = "abcdefghijklmnopqrstuvwxyz"[k % 26], semn = k < 26 ? mic : mic.toUpperCase();
    i.taste.push([semn, performance.now()]);
    apasaTasta("Key" + mic.toUpperCase(), semn);
    k++;
    setTimeout(pas, 5);
  };
  pas();
  let vazuta = false;
  const cadru = () => {
    if (window.intoarcere !== i) return;
    if (vazuta) return void (i.pictat = performance.now());
    const v = document.getElementById("vorba");
    if (v && !v.hidden && /ascuns/.test(v.textContent)) { vazuta = true; i.vorba = v.textContent; }
    requestAnimationFrame(cadru);
  };
  requestAnimationFrame(cadru);
}, true);
"""


def rows(setup):
    """What the OS said that it got since the last time asked."""
    got = []
    while True:
        try:
            ln = setup.os.lines.get_nowait()
        except queue.Empty:
            return got
        if " rand " in ln:
            got.append(ln.split(" rand ", 1)[1])


def judge(name, got, old=False):
    """`got` = the rows from the moment of hiding on: what was on its way, `sus`, and after it nothing.
    In a real window there may be two: one when the window loses the keys, one when the page is hidden."""
    got = [g for g in got if g.split()[0] in INPUT]
    kinds = [g.split()[0] for g in got]
    after = [g for g in got[kinds.index("sus"):] if not g.startswith("sus")] if "sus" in kinds else got
    if COUNT:
        print(f"proba:   {name}: {len(after)} randuri de intrare cu pagina ascunsa: {[g[:30] for g in after[:2] + after[-1:]]}", flush=True)
    else:
        check(f"{name}: niciun rand de intrare cat pagina e ascunsa", not after and kinds.count("sus") in ([0] if old else [1, 2]),
              [g[:30] for g in after[:4]] or f"{len(got)} randuri, ultimul: {got[-1] if got else 'niciunul'}")


def seconds(words):
    m = re.search(r"ascunsă (?:(\d+) min ?)?(?:(\d+) s)?", words)
    return int(m[1] or 0) * 60 + int(m[2] or 0) if m else -1


def back(name, page, setup, hidden_for):
    """J5, after 52 keys made by a program from the first moment on."""
    letters = "".join(g.split()[3][3:].lower() if g.split()[4] == "0" else g.split()[3][3:] for g in rows(setup) if re.match(r"k \d+ 1 Key", g))
    if COUNT:
        return None
    i, gate = page.evaluate("[window.intoarcere, cifre.intors[cifre.intors.length - 1]]")
    want, first = "".join(c for c, _ in i["taste"]), next((t for c, t in i["taste"] if letters and c == letters[0]), 0)
    check(f"{name}: la intoarcere pagina spune ca a fost ascunsa si cat", abs(seconds(i["vorba"]) - hidden_for) <= 2, f"{hidden_for:.1f} s; {i['vorba']!r}")
    check(f"{name}: prima tasta ajunsa in OS e de dupa ce vorba era pe ecran; de atunci ajung toate",
          i["pictat"] and first >= i["pictat"] - 0.2 and letters and want.endswith(letters) and gate[1] - gate[0] <= 100,
          f"pe ecran la {i['pictat'] - i['la']:.0f} ms, poarta la {gate[1] - gate[0]:.0f} ms, prima tasta la {first - i['la']:.0f} ms, {len(letters)} din {len(want)}")
    return i["vorba"]


# ----- The page only told that it is hidden -----

def opened(browser, kind, *args, **kw):
    """A session with control whose page has SCRIPT in it, and an OS that says what it gets."""
    def new_context(**k):
        c = browser.new_context(**k)
        c.add_init_script(SCRIPT)
        return c
    return kind(type("B", (), {"new_context": staticmethod(new_context)})(), "--spune", *args, **kw)


def hide(s, sec=3.0):
    rows(s.s)
    s.page.evaluate("ascunde(true)")
    t0 = time.time()
    for _ in range(2):
        time.sleep(0.8)
        if not COUNT:        # the page from before is judged only for what it does by itself
            s.page.evaluate("ataca()")
    time.sleep(max(0, sec - (time.time() - t0)))
    return t0, rows(s.s)


def show(s, t0):
    s.page.evaluate("ascunde(false)")
    sec = time.time() - t0
    until(s.page, "window.intoarcere.taste.length >= 52")
    time.sleep(1.2)
    return sec


def after(name, s):
    """J6: a mouse, a drag and the keys, as before."""
    page = s.page
    box, asked = page.locator("#panza").bounding_box(), []
    scale = 1920 / box["width"]
    rows(s.s)
    for fx, fy in [(0.2, 0.2), (0.8, 0.3), (0.5, 0.7)]:
        x, y = round(box["x"] + box["width"] * fx), round(box["y"] + box["height"] * fy)
        asked.append(((x - box["x"]) * scale, (y - box["y"]) * scale))
        page.mouse.click(x, y)
        time.sleep(0.05)
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x - 60, y - 40, steps=5)
    page.mouse.up()
    page.keyboard.type("dupa", delay=10)
    time.sleep(1)
    got = [g.split() for g in rows(s.s)]
    down = [(int(a[2]), int(a[3])) for b, a in zip([["m", "", "", "", "0"]] + got, got) if a[0] == "m" and a[4] == "1" and (b[0] != "m" or b[4] == "0")]
    keys = "".join(g[3][3:] for g in got if g[0] == "k" and g[2] == "1")
    near = len(down) == 4 and all(abs(a[0] - g[0]) <= scale / 2 + 1 and abs(a[1] - g[1]) <= scale / 2 + 1 for a, g in zip(asked + asked[-1:], down))
    check(f"J6 {name}: 3 clicuri si un tras la pixelul cerut, apoi tastele", near and keys == "DUPA", f"{down} {keys}")


def quick(browser, pictures):
    slow = ["--kib", "320", "--ms", "150"]

    s = opened(browser, Session)
    page = s.page
    page.mouse.move(*s.css(700, 500))
    page.mouse.down()
    page.keyboard.down("Shift")
    page.keyboard.down("ArrowRight")
    time.sleep(0.2)
    t0, got = hide(s, 4)
    judge("J2 taste si butonul mouse-ului tinute", got)
    back("J5 dupa taste tinute", page, s.s, show(s, t0))
    if pictures:
        page.screenshot(path=os.path.join(pictures, "intoarcere-calculator.png"))
    page.mouse.up()
    page.keyboard.up("ArrowRight")
    page.keyboard.up("Shift")
    after("dupa taste tinute", s)
    r = s.end()
    check("J2 nimic ramas apasat", r["fapte"][-1] == "ramase 0" and "sfarsit: tinute 0" in r["fapte"])

    s = opened(browser, Session, *slow)
    s.page.fill("#text", LONG) if s.page.locator("#text").is_visible() else s.page.evaluate("t => { document.getElementById('text').value = t; }", LONG)
    s.page.evaluate("document.getElementById('b-text').click()")
    s.page.evaluate("document.getElementById('panza').focus()")
    s.page.keyboard.type("xyz")
    time.sleep(0.9)
    t0, got = hide(s, 7)
    judge("J2 text de 3000 de semne in curs", got)
    said = back("J5 dupa textul taiat", s.page, s.s, show(s, t0))
    after("dupa textul taiat", s)
    r = s.end()
    n = next(k for k in range(len(LONG) + 1) if k == len(LONG) or r["text"][k:k + 1] != LONG[k])
    if said:
        a, b, tot = map(int, re.search(r"primele (\d+), cel mult (\d+) din (\d+)", said).groups())
        check("J2 textul: doar inceputul, fara gauri, iar pagina spune cat", n % 200 == 0 and a <= n <= b and tot == 3000 and 0 < n < 3000, f"{n} semne; spus: {a}-{b} din {tot}")
    else:
        print(f"proba:   textul: {n} semne din 3000 scrise", flush=True)

    big = "de lipit " * 6000     # 54 KB: over a second on this link
    s = opened(allowed(browser), Desk, "--kib", "20")
    s.here(big)
    s.keys("Control+v")
    s.page.keyboard.type("789")
    time.sleep(0.8)
    t0, got = hide(s, 8)
    judge("J2 lipire in curs (Ctrl + V)", [g for g in got if not g.startswith(("b ", "capat "))] if COUNT else got)
    said = back("J5 dupa lipirea taiata", s.page, s.s, show(s, t0))
    r = s.end()
    pasted = any(f.startswith("lipit") for f in r["fapte"])
    if said:
        check("J2 lipirea: nu s-a lipit nimic, nici ce s-a tastat dupa ea, si pagina o spune", not pasted and "lipirea" in said and "789" not in r["text"], repr(said[-60:]))
    else:
        print(f"proba:   lipirea: {'s-a facut' if pasted else 'nu s-a facut'}", flush=True)
    if COUNT:
        return

    s = opened(allowed(browser), Desk)
    s.here("de lipit")
    # In the first 150 ms the browser has not given the text yet: here it never does, and the clock runs while hidden.
    s.page.evaluate("document.addEventListener('paste', (e) => { e.stopImmediatePropagation(); e.preventDefault(); }, true)")
    rows(s.s)
    s.page.evaluate("""() => { document.getElementById("panza").focus();
      document.activeElement.dispatchEvent(new KeyboardEvent("keydown", { code: "KeyV", key: "v", ctrlKey: true, bubbles: true, cancelable: true })); ascunde(true); }""")
    t0 = time.time()
    time.sleep(1)
    judge("J3 Ctrl + V, ascunsa in aceeasi clipa", rows(s.s))
    show(s, t0)
    r = s.end()
    check("J3 nu s-a lipit nimic", not any(f.startswith("lipit") for f in r["fapte"]))

    # ----- the phone -----
    for name, start in [("un deget care trage", "tras"), ("butonul ⌫ tinut", "buton"), ("rotita cu doua degete", "rotita"), ("un cuvant neterminat pe tastatura", "cuvant")]:
        s = opened(browser, Phone)
        page, (x, y) = s.page, s.middle()
        if start == "tras":
            s.down(0, x, y)
            time.sleep(0.7)
            for i in range(10):
                s.move(a=(x + 3 * i, y + 2 * i))
                time.sleep(0.02)
        elif start == "buton":
            b = page.locator("#rapide button[title=Backspace]")
            b.scroll_into_view_if_needed()
            r = b.bounding_box()
            s.down(0, r["x"] + 10, r["y"] + 10)
            time.sleep(0.9)
        elif start == "rotita":
            s.down(0, x - 30, y)
            s.down(1, x + 30, y)
            for i in range(12):
                s.move(a=(x - 30, y - 6 * i), b=(x + 30, y - 6 * i))
                time.sleep(0.02)
        else:
            page.tap("#b-tastatura")
            s.compose("neterm")
            time.sleep(0.1)
        t0, got = hide(s)
        if s.fingers:
            s.up()
        time.sleep(0.2)
        judge(f"J3 telefon, {name}", got + rows(s.s))
        back(f"J5 telefon, {name}", page, s.s, show(s, t0))
        if pictures and start == "tras":
            page.screenshot(path=os.path.join(pictures, "intoarcere-telefon.png"))
        rows(s.s)
        s.look()
        px, py = s.middle()
        s.tap(px, py)
        time.sleep(0.4)
        got = [g.split() for g in rows(s.s) if g[0] == "m"]
        want = s.os(px, py)
        check(f"J6 telefon, {name}: o atingere, un clic acolo", [g[4] for g in got][-2:] == ["1", "0"] and abs(int(got[-1][2]) - want[0]) <= s.scale and
              abs(int(got[-1][3]) - want[1]) <= s.scale, got[-1])
        r = s.end()
        check(f"J3 telefon, {name}: nimic ramas apasat", r["fapte"][-1] == "ramase 0" and "sfarsit: tinute 0" in r["fapte"])

    # ----- an OS from before: no `sus`, the rows go as `text`, `tasta`, `atingere` -----
    setup = Setup("--scena", "liniste", "--vechi", "--spune")
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    context.add_init_script(SCRIPT)
    s = type("Old", (), {"s": setup, "page": context.new_page()})()
    connect(s.page, setup)
    until(s.page, "cifre.nou === false")
    control(s.page, setup)
    time.sleep(0.3)
    s.page.evaluate("faraTaste = true")
    rows(setup)
    s.page.evaluate("ataca()")
    time.sleep(0.5)
    alive = len([g for g in rows(setup) if g.split()[0] in INPUT])
    t0, got = hide(s)
    judge(f"J4 OS-ul de dinainte (aceleasi apasari, la vedere: {alive} randuri)", got, old=True)
    check("J4 la vedere trec", alive > 5)
    s.page.evaluate("ascunde(false)")
    time.sleep(0.3)
    rows(setup)
    s.page.evaluate("apasaTasta('KeyA', 'a')")
    time.sleep(0.4)
    said = s.page.inner_text("#vorba")
    check("J4 dupa intoarcere pagina o spune si tastele merg iar", "ascuns" in said and "tasta a" in rows(setup), repr(said))
    context.close()
    setup.stop()


# ----- A file longer than the limit -----

def file_over(browser):
    """The limit made 60 s, only here, so that a file is still on its way when it comes."""
    with open(os.path.join(proba.HERE, "..", "pagina", "telecomanda.html"), encoding="utf-8") as f:
        html = f.read()
    assert html.count("10 * 60000") == 1
    path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-pagina-"), "p.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html.replace("10 * 60000", "60000"))
    os.environ["TELECOMANDA_PAGINA"] = path
    folder = tempfile.mkdtemp(prefix="telecomanda-dosar-")
    # An OS that cannot let a file end without control: since T1-d only there does the file stop at the first limit.
    s = opened(browser, Session, "--dosar", folder, "--kib", "25", "--stie", "mouse,dreapta,rotita,text,taste,copiere,fisiere,legari,placa")
    del os.environ["TELECOMANDA_PAGINA"]
    s.page.evaluate("faraTaste = true")
    up = os.path.join(tempfile.mkdtemp(prefix="telecomanda-trimis-"), "lung.bin")
    with open(up, "wb") as f:
        f.write(random.randbytes(1_500_000))
    s.page.set_input_files("#alege", up)
    time.sleep(1)
    s.page.evaluate("ascunde(true)")
    t0 = time.time()
    s.s.os.wait("sesiune gata", 90)
    fell = time.time() - t0
    check("J8 sesiunea inchisa la limita, desi mergea un fisier", 58 <= fell <= 70, f"{fell:.0f} s")
    s.page.evaluate("ascunde(false)")
    sec = time.time() - t0
    until(s.page, "!document.getElementById('vorba').hidden", 15)
    said = s.page.inner_text("#vorba")
    check("J8 pagina spune cat, ca nu mai are controlul si ca fisierul s-a oprit", abs(seconds(said) - sec) <= 2 and "controlul" in said and "n-a ajuns" in said, repr(said))
    control(s.page, s.s)
    row = s.page.locator("#drumuri li").first
    row.get_by_text("Din nou").wait_for(timeout=3000)     # the list is drawn twice a second
    was = row.inner_text()
    row.get_by_text("Din nou").click()
    until(s.page, "cifre.schimb.some((x) => x[2])", 150)
    check("J8 lista il arata oprit; `Din nou` il trimite intreg", "stat ascunsă" in was and sha(up) == sha(os.path.join(folder, "lung.bin")), repr(was))
    s.context.close()
    s.s.stop()


# ----- A real window, really hidden -----

def window(p):
    for name, start in [("text de 3000 de semne in curs", "text"), ("taste si butonul mouse-ului tinute", "tinute")]:
        setup = Setup("--scena", "liniste", "--spune", "--kib", "320", "--ms", "300")
        w = Window(p)
        page = w.tie()
        page.add_init_script(SCRIPT)
        connect(page, setup)
        state(page, "conectat")
        until(page, "cifre.cadre.length > 0")
        control(page, setup)
        rows(setup)
        if start == "text":
            page.fill("#text", LONG)
            page.click("#b-text")
            page.evaluate("document.getElementById('panza').focus()")
        else:
            box = page.locator("#panza").bounding_box()
            page.mouse.move(box["x"] + 200, box["y"] + 200)
            page.mouse.down()
            page.keyboard.down("ArrowRight")
        time.sleep(0.5)
        w.untie()
        w.hide()
        t0 = time.time()
        time.sleep(20)
        judge(f"J2 fereastra adevarata, {name}", rows(setup))
        w.show()
        sec = time.time() - t0
        time.sleep(3)
        page = w.tie()
        back(f"J5 fereastra adevarata, {name}", page, setup, sec)
        if not COUNT:
            check("  aceeasi sesiune, controlul a ramas, copia identica", page.evaluate("cifre.legari") == 1 and page.evaluate("document.body.classList.contains('control')") and verify(page))
        page.evaluate("document.getElementById('b-gata').click()")
        time.sleep(1.5)
        r = setup.reports()[-1]
        check("  nimic ramas apasat, niciun rand refuzat", r["fapte"][-1] == "ramase 0" and not [f for f in r["fapte"] if f.startswith("refuzat")])
        if start == "text":
            print(f"proba:   textul: {len(r['text'])} semne in total", flush=True)
        w.untie()
        w.stop()
        setup.stop()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ce", nargs="?", default="repede", choices=["repede", "fisier", "fereastra"])
    ap.add_argument("--poze")
    a = ap.parse_args()
    if a.poze:
        os.makedirs(a.poze, exist_ok=True)
    with sync_playwright() as p:
        if a.ce == "fereastra":
            window(p)
        else:
            browser = p.chromium.launch()
            quick(browser, a.poze) if a.ce == "repede" else file_over(browser)
            browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
