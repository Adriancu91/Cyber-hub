#!/usr/bin/env python3
"""The proof of T1-e: the files that waited for their turn when the page was hidden start only when the user says so.

  cargo build --release && python3 proba_t1e.py [--doar r1,r5] [--poze DIR]

TELECOMANDA_PAGINA = another page in the place of this one. The predictions: ../predictii/T1e.md.
"""
import argparse
import os
import tempfile
import time

from playwright.sync_api import sync_playwright

import proba
from proba import check, control, state, until
from proba_t1b import sha
from proba_t1c import INPUT, opened, rows
from proba_t1d import FIRST, SLOW, Case, control_off
from proba_t3 import LYING, UP, Phone

SMALL = 500_000                # ~5 s on the slow link
AT_ONCE = {"unu": SMALL, "doi": SMALL, "trei": SMALL}
WITHOUT = 10                   # seconds in which nobody presses anything
pictures = None


def strip(page):
    """What the row with the two buttons says; "" = it is not there."""
    return page.inner_text("#ramase-text") if page.locator("#ramase div").is_visible() else ""


def pune(c, sec=0.0):
    """The files begun, as the OS has seen them: since the last time asked, and in the next `sec` seconds."""
    time.sleep(sec)
    return [r for r in rows(c.s.s) if r.split()[0] in {"pune", "ia"}]


def waiting(browser, sec=8, **sizes):
    """Files chosen at once, the page hidden for a while and seen again."""
    c = Case(browser, "--spune", *SLOW)
    c.send(**(sizes or AT_ONCE))
    time.sleep(1)
    c.hide()
    c.until_said("nimic", sec)
    said, _ = c.show()
    return c, said


def row(c, name):
    return c.page.locator("#drumuri li", has_text=name)


def r1(browser):
    c, said = waiting(browser)
    first = c.files()
    check("R1 ascunsa: ajunge doar primul", len(first) == 1 and c.has(first[0], c.up[first[0]]) and not c.begun(), (first, c.begun()))
    check("R1 la intoarcere spune cate au ramas si ce e de apasat", "2 fișiere au rămas la rând: pornesc doar dacă apeși „Pornește”" in said, repr(said))
    pune(c)
    began = pune(c, WITHOUT)
    check(f"R1 {WITHOUT} s fara nicio apasare: nimic nu porneste, randul sta", not began and c.files() == first and strip(c.page) == "2 fișiere au rămas la rând", (began, strip(c.page)))
    c.page.click("#b-porneste")
    gone = strip(c.page)
    until(c.page, "cifre.schimb.length === 3", 30)
    check("R2 `Porneste`: ajung toate intregi, randul dispare", all(c.has(n, h) for n, h in c.up.items()) and gone == "", (c.files(), gone))
    c.end()


def r3(browser):
    c, _ = waiting(browser)
    first = c.files()
    pune(c)
    c.page.click("#b-renunta")
    began = pune(c, 4)
    check("R3 `Renunta`: nu pleaca nimic, randul dispare", not began and strip(c.page) == "" and c.files() == first, (began, strip(c.page)))
    others = [n for n in c.up if n not in first]
    words = [row(c, n).inner_text() for n in others]
    check("R3 in lista scrie de ce, cu `Din nou`", all("ai renunțat" in w and "Din nou" in w for w in words), words)
    row(c, others[0]).get_by_text("Din nou").click()
    until(c.page, "cifre.schimb.some((x) => x[2] && x[1] === '%s')" % others[0], 30)
    check("R3 `Din nou` il trimite pe acela, si numai pe acela", c.has(others[0], c.up[others[0]]) and others[1] not in c.files(), c.files())
    c.end()


def r4(browser):
    c, said = waiting(browser, sec=4, unu=1_500_000, doi=1_500_000)
    check("R4 la intoarcere: primul in drum, al doilea la rand", "e încă în drum" in said and "a rămas la rând: pornește doar" in said, repr(said))
    pune(c)
    until(c.page, "cifre.schimb.length === 1", 40)
    first = c.files()
    began = pune(c, 5)
    check("R4 primul ajunge; la capatul lui al doilea nu porneste", len(first) == 1 and c.has(first[0], c.up[first[0]]) and not began, (first, began))
    other = next(n for n in c.up if n not in first)
    check("R4 cu unul singur, randul ii spune numele", strip(c.page) == f"„{other}” a rămas la rând", strip(c.page))
    c.page.click("#b-porneste")
    until(c.page, "cifre.schimb.length === 2", 40)
    check("R4 dupa apasare ajunge", c.has(other, c.up[other]))
    c.end()


def r5(browser):
    c, _ = waiting(browser)
    first, held = c.files(), dict(c.up)
    c.send(nou=SMALL)
    until(c.page, "cifre.schimb.length === 2", 30)
    began = pune(c, 4)
    check("R5 un fisier ales dupa intoarcere porneste singur si nu le trage dupa el pe cele tinute", c.has("nou.bin", c.up["nou.bin"]) and sorted(c.files()) == sorted(first + ["nou.bin"])
          and strip(c.page) == "2 fișiere au rămas la rând", (c.files(), began))
    # On some phones the list of files hides the page; what is chosen comes before or after the page is seen again.
    for name, before in (("inainte", True), ("dupa", False)):
        path = os.path.join(tempfile.mkdtemp(prefix="telecomanda-trimis-"), name + ".bin")
        with open(path, "wb") as f:
            f.write(os.urandom(SMALL))
        with c.page.expect_file_chooser() as fc:
            c.page.click("#b-trimite")
        c.page.evaluate("ascunde(true)")
        time.sleep(3)
        if before:
            fc.value.set_files(path)
            time.sleep(1)
            early = [r for r in pune(c)]
            check("R5 cat pagina e inca ascunsa, nici acesta nu porneste", not early, early)
            c.page.evaluate("ascunde(false)")
        else:
            c.page.evaluate("ascunde(false)")
            fc.value.set_files(path)
        until(c.page, f"cifre.schimb.some((x) => x[1] === '{name}.bin')", 30)
        check(f"R5 ales din lista care a ascuns pagina ({name} fata de intoarcere): porneste singur, celelalte raman", c.has(name + ".bin", sha(path)) and strip(c.page) == "2 fișiere au rămas la rând"
              and not any(n in c.files() for n in held if n not in first), c.files())
    c.end()


def r6(browser):
    c = Case(browser, "--spune", *SLOW)
    want = {}
    for n in ("unu.bin", "doi.bin"):
        path = os.path.join(c.dir, n)
        with open(path, "wb") as f:
            f.write(os.urandom(SMALL))
        want[n] = sha(path)
    c.page.click("#b-dosar")
    c.page.wait_for_selector("#dosar button")
    for i in range(2):
        c.page.locator("#dosar button").nth(i).click()
    time.sleep(1)
    c.hide()
    c.until_said("nimic", 9)
    said, _ = c.show()
    pune(c)
    began = pune(c, 6)
    check("R6 luate din OS: primul vine, al doilea sta la rand", "a rămas la rând" in said and not began and len(c.down) == 1, (repr(said), began, len(c.down)))
    c.page.click("#b-porneste")
    until(c.page, "cifre.schimb.length === 2", 30)
    time.sleep(0.5)
    check("R6 dupa apasare vine si al doilea, intreg", {d.suggested_filename: sha(d.path()) for d in c.down} == want)
    c.end()


def r7(browser):
    c, _ = waiting(browser)
    pune(c)
    c.hide()
    c.until_said("nimic", 6)
    said, _ = c.show()
    began = c.begun() + pune(c, 4)
    check("R7 ascunsa a doua oara fara raspuns: raman tinute, acelasi numar", "2 fișiere au rămas la rând" in said and strip(c.page) == "2 fișiere au rămas la rând" and not began, (repr(said), began))
    first = c.files()
    c.page.evaluate("ascunde(true)")            # seen again and hidden at once, before the gate opens
    c.page.evaluate("ascunde(false); ascunde(true); ascunde(false)")
    began = pune(c, 3)
    check("R7 plecat si intors de mai multe ori la rand: la fel", strip(c.page) == "2 fișiere au rămas la rând" and not began, (strip(c.page), began))
    c.s.context.set_offline(True)
    c.s.s.relay.stop()
    until(c.page, "!document.getElementById('b-reia').hidden", 40)
    time.sleep(0.7)
    words = [row(c, n).inner_text() if row(c, n).count() else "" for n in c.up if n not in first]
    check("R7 legatura taiata: randul dispare", strip(c.page) == "", strip(c.page))
    ends = c.page.evaluate("cifre.schimb.filter((x) => !x[2]).map((x) => x[3])")
    check("R7 si cele tinute s-au incheiat, cu motiv", len(ends) == 2 and all(ends), (ends, words))
    check("  nicio eroare in pagina", not c.s.errors, c.s.errors or "")
    c.s.context.close()
    c.s.s.os.stop()

    c = Case(browser, "--spune", *SLOW)
    c.send(unu=2_900_000, doi=2_900_000, trei=2_900_000)
    time.sleep(1)
    c.hide()
    c.until_said("vedere termina la", FIRST + 10)
    late = c.page.evaluate("cifre.schimb.filter((x) => !x[2]).length")
    c.until_said("sesiune gata", 60)
    said, _ = c.show()
    state(c.page, "conectat (doar vedere)")
    time.sleep(0.7)
    check("R7 dupa prima limita: cele tinute sunt incheiate, fara rand", strip(c.page) == "" and "2 fișiere n-au ajuns" in said and "au rămas la rând" not in said and control_off(c.page) and not c.begun(), (late, repr(said)))
    control(c.page, c.s.s)
    held = [n for n in c.up if n not in c.files()]
    row(c, held[0]).get_by_text("Din nou").click()
    until(c.page, "cifre.schimb.some((x) => x[2] && x[1] === '%s')" % held[0], 60)
    check("R7 `Din nou` il trimite", c.has(held[0], c.up[held[0]]))
    c.end()


def r8(browser):
    def look(page, name):
        got = page.evaluate("""(() => { const g = (s) => document.querySelector(s).getBoundingClientRect(), d = g('#ramase div'), v = g('#vorba'), l = g('#loc');
          const b = ['#b-porneste', '#b-renunta'].map(g);
          return { d: [d.left, d.top, d.right, d.bottom], ecran: [innerWidth, innerHeight], loc: [l.top, l.bottom], vorba: v.height ? v.bottom : 0, butoane: b.map((r) => [r.width, r.height]),
            deasupra: ['#b-porneste', '#b-renunta'].every((s) => { const r = g(s); return document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2) === document.querySelector(s); }) }; })()""")
        if pictures:
            page.screenshot(path=os.path.join(pictures, f"t1e-{name.replace(' ', '-')}.png"))
        d, w = got["d"], got["ecran"]
        check(f"R8 {name}: intreg pe ecran, peste imagine, butoane de cel putin 44, sub vorba", d[0] >= 0 and d[2] <= w[0] and got["loc"][0] <= d[1] and d[3] <= got["loc"][1]
              and all(x >= 44 and y >= 44 for x, y in got["butoane"]) and got["deasupra"] and got["vorba"] <= d[1], got)

    def choose(page):
        up = tempfile.mkdtemp(prefix="telecomanda-trimis-")
        names = ["unu", "doi", "un nume foarte lung de fisier, cum pun telefoanele la pozele lor 20261224_173500"]
        for n in names:
            with open(os.path.join(up, n + ".bin"), "wb") as f:
                f.write(os.urandom(SMALL))
        page.set_input_files("#alege", [os.path.join(up, n + ".bin") for n in names])
        time.sleep(1)
        page.evaluate("ascunde(true)")
        time.sleep(8)
        page.evaluate("ascunde(false)")
        until(page, "!document.getElementById('vorba').hidden", 5)
        time.sleep(0.3)

    for name, size in (("telefon in picioare", UP), ("telefon culcat", LYING)):
        folder = tempfile.mkdtemp(prefix="telecomanda-dosar-")
        p = opened(browser, Phone, "--dosar", folder, *SLOW, size=size)
        p.page.evaluate("faraTaste = true")
        choose(p.page)
        look(p.page, name)
        p.page.tap("#b-plin")
        time.sleep(0.5)
        look(p.page, name + " tot ecranul")
        check(f"R8 {name}, tot ecranul: numai imaginea", p.page.evaluate("document.getElementById('loc').getBoundingClientRect().height === innerHeight && !document.getElementById('rapide').getClientRects().length"))
        rows(p.s)
        p.page.tap("#b-porneste")
        until(p.page, "cifre.schimb.length === 3", 40)
        time.sleep(0.5)
        got = [r for r in rows(p.s) if r.split()[0] in INPUT - {"pune", "b", "capat"}]
        check(f"R8 {name}: apasarea nu trimite nicio intrare in OS, fisierele ajung", not got and len(os.listdir(folder)) == 3, (got[:3], sorted(os.listdir(folder))))
        check("  nicio eroare in pagina", not p.errors, p.errors or "")
        p.context.close()
        p.s.stop()

    c = Case(browser, "--spune", *SLOW)
    c.page.click("#b-comenzi")
    choose(c.page)
    look(c.page, "calculator")
    rows(c.s.s)
    c.page.click("#b-renunta")
    time.sleep(0.3)
    got = [r for r in rows(c.s.s) if r.split()[0] in INPUT - {"b", "capat"} and r.split()[0] != "m"]
    c.page.keyboard.press("a")
    time.sleep(0.6)
    keys = [r for r in rows(c.s.s) if r.split()[0] == "k"]
    check("R8 calculator: apasarea nu trimite nimic, iar tastatura merge iar in OS", not got and len(keys) >= 1, (got, keys))
    c.end()


def r9(browser):
    c = Case(browser, "--spune", *SLOW)
    # A slow disk: the browser gives the file only after 3 s.
    c.page.evaluate("""(() => { const vechi = File.prototype.arrayBuffer;
      File.prototype.arrayBuffer = function () { return new Promise((r) => setTimeout(r, 3000)).then(() => vechi.call(this)); }; })()""")
    c.send(incet=SMALL)
    time.sleep(0.5)
    c.hide()
    c.until_said("nimic", 5)
    said, _ = c.show()
    began = c.begun() + pune(c, 4)
    check("R9 ales inainte, citit abia cu pagina ascunsa: nu porneste singur", not began and strip(c.page) == "„incet.bin” a rămas la rând" and "a rămas la rând" in said, (repr(said), began))
    c.page.click("#b-porneste")
    until(c.page, "cifre.schimb.length === 1", 30)
    check("R9 dupa apasare ajunge", c.has("incet.bin", c.up["incet.bin"]))
    c.send(alt=SMALL)          # hidden and seen again while it is still being read
    time.sleep(0.5)
    c.page.evaluate("ascunde(true)")
    time.sleep(0.5)
    c.page.evaluate("ascunde(false)")
    pune(c)
    began = pune(c, 5)
    check("R9 citit abia dupa intoarcere: la fel", not began and strip(c.page) == "„alt.bin” a rămas la rând", (began, strip(c.page)))
    c.end()


def main():
    global pictures
    ap = argparse.ArgumentParser()
    ap.add_argument("--doar")
    ap.add_argument("--poze")
    a = ap.parse_args()
    pictures = a.poze
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for f in (r1, r3, r4, r5, r6, r7, r8, r9):
            if not a.doar or f.__name__ in a.doar.lower().split(","):
                f(browser)
        browser.close()
    print("proba: " + ("OK" if proba.ok_all else "GRESIT"))
    raise SystemExit(0 if proba.ok_all else 1)


if __name__ == "__main__":
    main()
