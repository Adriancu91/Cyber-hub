#!/usr/bin/env python3
"""Test of the phone page (C-198 2.6, lab side), in a real browser (Firefox, headless), on 127.0.0.1 only.

  python3 laborator-tuf/releu/proba-pagina.py [--unelte ~/proiecte/cyber-universe/tools] [--os-real PORT]

1. The relay (releu.py) serves the page; Firefox opens proba.html#vectori: the official vectors of SHA-256, HKDF,
   X25519, ChaCha20-Poly1305 and the vectors shared with tools/telecomanda-client.py.
2. A whole session through the relay's WebSocket: a stand-in OS (Python, the OS's side of CYBER-ECRAN built from
   tools/remote-client.py's cryptography) dials the relay, the page joins, logs in with the key, receives a CEC2 frame
   (raw tiles and runs, edges not a multiple of 64), sends `atingere` / `text` / `verifica`, and its copy of the screen
   must give the OS's hash.
3. The same with a wrong key: the stand-in OS answers GRESIT and the page must say so.
4. With --os-real PORT: instead of the stand-in, the real OS's `telecomanda` on 127.0.0.1:PORT (QEMU with a forwarded
   port): a small bridge dials the relay as the OS and, on PERECHE, connects to that port. The page must log in, get
   the real screen and verify it. The key is read from --cheie-fisier (default: the test key of the QEMU run).

Nothing leaves the machine. Firefox gets a fresh profile in a temporary folder; the page's console lines are read from
its stdout (devtools.console.stdout.content). Exit code 0 = every check passed.
"""
import argparse
import asyncio
import importlib.util
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
KEY = "cheie-de-proba-pentru-pagina-0123"
ok_all = True


def check(what, cond, detail=""):
    global ok_all
    print(f"proba-pagina: {what} {'da' if cond else 'GRESIT'}{(' (' + detail + ')') if detail and not cond else ''}",
          flush=True)
    ok_all &= bool(cond)


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Firefox:
    """Firefox, headless, on a fresh profile; yields the page's `proba-pagina:` console lines."""

    def __init__(self, url):
        # Firefox from a snap only sees folders it is allowed to: its own ~/snap/firefox/common.
        snap_home = os.path.expanduser("~/snap/firefox/common")
        self.dir = tempfile.mkdtemp(prefix="proba-pagina-ff-", dir=snap_home if os.path.isdir(snap_home) else None)
        with open(os.path.join(self.dir, "user.js"), "w") as f:
            for k, v in (("devtools.console.stdout.content", "true"), ("browser.shell.checkDefaultBrowser", "false"),
                         ("datareporting.policy.dataSubmissionEnabled", "false"), ("toolkit.telemetry.enabled", "false"),
                         ("app.update.enabled", "false"), ("browser.startup.homepage_override.mstone", '"ignore"'),
                         ("network.captive-portal-service.enabled", "false"), ("browser.aboutwelcome.enabled", "false"),
                         ("dom.allow_scripts_to_close_windows", "true")):
                f.write(f'user_pref("{k}", {v});\n')
        self.p = subprocess.Popen(["firefox", "--headless", "--no-remote", "--profile", self.dir, url],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    def lines(self, timeout):
        end = time.time() + timeout
        os.set_blocking(self.p.stdout.fileno(), False)
        buf = ""
        while time.time() < end:
            try:
                chunk = os.read(self.p.stdout.fileno(), 65536).decode("utf-8", "replace")
            except BlockingIOError:
                chunk = ""
            buf += chunk
            while "\n" in buf:
                ln, buf = buf.split("\n", 1)
                i = ln.find("proba-pagina:")
                if i >= 0:
                    # console.log lines come as `console.log: "proba-pagina: ..."`
                    yield ln[i:].rstrip().rstrip('"')
            if not chunk:
                time.sleep(0.05)
        yield "proba-pagina: timpul a expirat"

    def close(self):
        # The page closes its window when it is done (proba.js), so Firefox normally quits by itself.
        try:
            self.p.wait(15)
        except subprocess.TimeoutExpired:
            self.p.terminate()
        # A snap Firefox may not take signals from here: stop its systemd scope (only the ones on our profile).
        left = subprocess.run(["pgrep", "-f", "--", "--profile " + self.dir], capture_output=True, text=True).stdout
        for pid in left.split():
            try:
                cg = open(f"/proc/{pid}/cgroup").read().strip().rsplit("/", 1)[-1]
            except OSError:
                continue
            if cg.startswith("snap.firefox.") and cg.endswith(".scope"):
                subprocess.run(["systemctl", "--user", "stop", cg], capture_output=True)
        shutil.rmtree(self.dir, ignore_errors=True)


def run_page(url, what, timeout=90):
    """Opens the page, prints its lines, returns True when its last line is OK."""
    ff = Firefox(url)
    result = False
    try:
        for ln in ff.lines(timeout):
            print("  " + ln, flush=True)
            if ln in ("proba-pagina: OK", "proba-pagina: GRESIT") or ln.endswith("timpul a expirat"):
                result = ln == "proba-pagina: OK"
                break
    finally:
        ff.close()
    check(what, result)
    return result


# ---------- the stand-in OS (the OS's side of CYBER-ECRAN, as kernel/src/net/telecomanda.rs) ----------
class StandIn:
    def __init__(self, rc, tc, key, osp):
        self.rc, self.tc, self.key, self.osp = rc, tc, key.encode(), osp
        self.lines = []
        self.restart_asked = None
        self.gata_after = None
        self.result = None

    def frame(self):
        """A CEC2 frame 200x130: raw tiles and runs, the right and bottom edges not a multiple of 64."""
        w, h = 200, 130
        tiles = b""
        n = 0
        for ty in range(0, h, 64):
            for tx in range(0, w, 64):
                tw, th = min(64, w - tx), min(64, h - ty)
                head = struct.pack("<IIII", tx, ty, tw, th)
                if (tx // 64 + ty // 64) % 2 == 0:
                    px = [((tx + c) * 0x10101 + (ty + r) * 0x30507) & 0xFFFFFF for r in range(th) for c in range(tw)]
                    tiles += head + b"\x00" + struct.pack("<%dI" % len(px), *px)
                else:
                    half = tw * th // 2
                    tiles += head + b"\x01" + struct.pack("<I", 2) + struct.pack("<HI", half, 0x2050A0) \
                        + struct.pack("<HI", tw * th - half, 0xF0E0D0)
                n += 1
        return b"CEC2" + struct.pack("<IIII", 7, w, h, n) + tiles

    async def run(self):
        rc, tc = self.rc, self.tc
        r, w = await asyncio.open_connection("127.0.0.1", self.osp)
        w.write(b"GET /os HTTP/1.1\r\nHost: releu.test\r\nUpgrade: cyber-releu/1\r\nConnection: Upgrade\r\n\r\n")
        await w.drain()
        await r.readuntil(b"\r\n\r\n")
        while True:
            ln = (await r.readline()).strip()
            if ln == b"ping":
                w.write(b"pong\n")
                await w.drain()
            elif ln == b"PERECHE":
                break
            elif not ln and r.at_eof():
                self.result = "releul a inchis"
                return
        rnd = os.urandom(48)
        secret, hello = rnd[:32], rc.x25519_base(rnd[:32]) + rnd[32:48]
        w.write(b"CYBER-ECRAN 1\n" + hello)
        await w.drain()
        page_hello = await asyncio.wait_for(r.readexactly(48), 30)
        shared = rc.x25519(secret, page_hello[:32])
        import hashlib
        prk = rc.hkdf_extract(hashlib.sha256(b"cyber-ecran cheie\x00" + self.key).digest(), shared)
        th = hashlib.sha256(b"CYBER-ECRAN 1" + hello + page_hello).digest()
        c2s, s2c = rc.hkdf_expand(prk, b"c2s" + th, 32), rc.hkdf_expand(prk, b"s2c" + th, 32)
        seq = {"s": 0, "r": 0}

        def nonce(n):
            return b"\x00" * 4 + n.to_bytes(8, "big")

        async def record():
            ln = await asyncio.wait_for(r.readexactly(2), 30)
            body = await r.readexactly(int.from_bytes(ln, "big"))
            p = rc.aead_open(c2s, nonce(seq["r"]), ln, body)
            seq["r"] += 1
            return p

        def send_msg(body):
            data = struct.pack("<I", len(body)) + body
            out = b""
            for i in range(0, len(data), 4096):
                piece = data[i:i + 4096]
                ln = (len(piece) + 16).to_bytes(2, "big")
                out += ln + rc.aead_seal(s2c, nonce(seq["s"]), ln, piece)
                seq["s"] += 1
            w.write(out)

        if await record() != b"AUTH":
            w.write(b"GRESIT\n")
            await w.drain()
            w.close()
            self.result = "GRESIT trimis"
            return
        send_msg(b"TXT OK: OS-ul de proba (ecranul)")
        f = self.frame()
        screen = tc.Screen()
        screen.apply(f)
        send_msg(f)
        await w.drain()
        pending = b""
        while True:
            p = await record()
            if p is None:
                self.result = "record stricat"
                return
            pending += p
            while b"\n" in pending:
                line, pending = pending.split(b"\n", 1)
                line = line.decode()
                self.lines.append(line)
                if line == "verifica":
                    send_msg(b"HSH " + struct.pack("<IQ", 7, screen.hash()))
                elif line == "reporneste":
                    # As the OS (P6-509): TXT REPORNESC, then it waits for the client's `gata` (at most 5 s).
                    send_msg(b"TXT REPORNESC: calculatorul reporneste acum")
                    self.restart_asked = time.monotonic()
                elif line == "gata":
                    if self.restart_asked is not None:
                        self.gata_after = time.monotonic() - self.restart_asked
                    await w.drain()
                    w.close()
                    self.result = "gata"
                    return
                else:
                    send_msg(f"TXT PRIMIT: {line}".encode())
            await w.drain()


async def bridge(osp, real_port, done):
    """Dials the relay as the OS; on PERECHE connects to the real OS's telecomanda and passes bytes both ways."""
    r, w = await asyncio.open_connection("127.0.0.1", osp)
    w.write(b"GET /os HTTP/1.1\r\nHost: releu.test\r\nUpgrade: cyber-releu/1\r\nConnection: Upgrade\r\n\r\n")
    await w.drain()
    await r.readuntil(b"\r\n\r\n")
    while True:
        ln = (await r.readline()).strip()
        if ln == b"ping":
            w.write(b"pong\n")
            await w.drain()
        elif ln == b"PERECHE":
            break
        elif not ln and r.at_eof():
            return
    r2, w2 = await asyncio.open_connection("127.0.0.1", real_port)

    async def pipe(a, b):
        try:
            while True:
                d = await a.read(65536)
                if not d:
                    break
                b.write(d)
                await b.drain()
        except ConnectionError:
            pass
        b.close()

    await asyncio.gather(pipe(r, w2), pipe(r2, w))
    done.set()


def in_thread(coro_fn):
    import threading
    box = {}

    def go():
        box["v"] = asyncio.run(coro_fn())

    t = threading.Thread(target=go, daemon=True)
    t.start()
    return t, box


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--unelte", default=os.path.expanduser("~/proiecte/cyber-universe/tools"))
    ap.add_argument("--os-real", type=int, default=0, help="portul telecomenzii unui OS real (QEMU), pe 127.0.0.1")
    ap.add_argument("--cheie-fisier", default="", help="cheia OS-ului real")
    ap.add_argument("--doar-pagina", default="", help="doar sesiunea paginii, la adresa aceasta (releul de pe TUF, in tailnet)")
    a = ap.parse_args()
    if not shutil.which("firefox"):
        print("proba-pagina: lipseste firefox")
        sys.exit(2)
    if a.doar_pagina:
        # The relay running on TUF (the service, behind `tailscale serve`): only the page, with the real OS's key.
        key = open(a.cheie_fisier).read().strip()
        run_page(a.doar_pagina.rstrip("/") + "/proba.html#inchide&sesiune&cheie=" + key + "&secunde=90",
                 "sesiune cu OS-ul real prin releul de pe TUF", 120)
        print("proba-pagina: " + ("OK" if ok_all else "GRESIT"), flush=True)
        sys.exit(0 if ok_all else 1)
    rc = load("remote_client", os.path.join(a.unelte, "remote-client.py"))
    tc = load("telecomanda_client", os.path.join(a.unelte, "telecomanda-client.py"))
    osp, telp = free_port(), free_port()
    tmp = tempfile.mkdtemp(prefix="proba-pagina-")
    relay = subprocess.Popen([sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(osp),
                              "--telefon-port", str(telp), "--jurnal", os.path.join(tmp, "jurnal.txt")],
                             stdout=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{telp}"
    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", osp), 0.2).close()
                break
            except OSError:
                time.sleep(0.1)
        # The page itself is served, with the headers that keep the key safe.
        import urllib.request
        with urllib.request.urlopen(base + "/") as resp:
            body = resp.read().decode()
            check("pagina servita de releu (/)", resp.status == 200 and "Telecomanda" in body)
            check("antetele: fara cache, fara rame, CSP", resp.headers.get("Cache-Control") == "no-store"
                  and resp.headers.get("X-Frame-Options") == "DENY"
                  and "default-src 'self'" in (resp.headers.get("Content-Security-Policy") or ""))
        try:
            urllib.request.urlopen(base + "/../releu.py")
            check("alte fisiere -> 404", False)
        except Exception as e:
            check("alte fisiere -> 404", "404" in str(e), str(e))

        # 1. The vectors.
        run_page(base + "/proba.html#vectori&inchide", "vectorii in Firefox")

        # 2. A whole session with the stand-in OS.
        so = StandIn(rc, tc, KEY, osp)
        t, _ = in_thread(so.run)
        time.sleep(0.5)
        run_page(base + "/proba.html#inchide&sesiune&cheie=" + KEY + "&randuri=atingere 5 6|text salut ăîș&raspuns=PRIMIT: text",
                 "o sesiune intreaga prin releu (OS de proba)")
        t.join(10)
        check("OS-ul de proba a primit randurile paginii",
              so.lines[:3] == ["atingere 5 6", "text salut ăîș", "verifica"] and so.result == "gata",
              f"{so.lines} {so.result}")
        time.sleep(0.3)

        # 2b. Restart (P6-509): the page answers TXT REPORNESC with `gata` at once (the OS would wait up to 5 s).
        so = StandIn(rc, tc, KEY, osp)
        t, _ = in_thread(so.run)
        time.sleep(0.5)
        run_page(base + "/proba.html#inchide&sesiune&cheie=" + KEY + "&randuri=reporneste&asteapta=repornire",
                 "repornirea: pagina raspunde gata (OS de proba)")
        t.join(10)
        check("pagina a trimis gata imediat dupa REPORNESC",
              so.lines == ["reporneste", "gata"] and so.gata_after is not None and so.gata_after < 1.0,
              f"{so.lines} {so.gata_after}")
        time.sleep(0.3)

        # 3. A wrong key.
        so = StandIn(rc, tc, KEY, osp)
        t, _ = in_thread(so.run)
        time.sleep(0.5)
        run_page(base + "/proba.html#inchide&sesiune&cheie=alta-cheie-gresita-0123456789&asteapta=gresit",
                 "cheia gresita e refuzata (OS de proba)")
        t.join(10)
        check("OS-ul de proba a trimis GRESIT", so.result == "GRESIT trimis", str(so.result))
        time.sleep(0.3)

        # 4. The real OS.
        if a.os_real:
            key = open(a.cheie_fisier).read().strip()
            done = None

            async def go():
                ev = asyncio.Event()
                await bridge(osp, a.os_real, ev)

            t, _ = in_thread(go)
            time.sleep(0.5)
            run_page(base + "/proba.html#inchide&sesiune&cheie=" + key + "&secunde=90", "sesiune cu OS-ul real (QEMU)", 120)
            del done
        text = open(os.path.join(tmp, "jurnal.txt")).read()
        check("jurnalul releului fara continut", KEY not in text and "CEC2" not in text and "salut" not in text)
    except Exception as e:
        check("proba fara exceptii", False, repr(e))
    finally:
        relay.terminate()
        relay.wait(5)
        shutil.rmtree(tmp, ignore_errors=True)
    print("proba-pagina: " + ("OK" if ok_all else "GRESIT"), flush=True)
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
