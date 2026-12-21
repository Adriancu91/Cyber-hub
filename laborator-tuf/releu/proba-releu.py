#!/usr/bin/env python3
"""Local test of the relay (C-198 2.3, lab side): the relay on 127.0.0.1 with short timers, a fake OS and fake
phones. Nothing leaves the machine. Exit code 0 = every check passed.

Checks:
 1. GET /os with the Upgrade -> 101 + ASTEPT; ping -> pong both ways.
 2. A second OS while the first answers -> 409.
 3. A phone (plain TCP) -> the OS gets PERECHE; bytes pass both ways unchanged (64 KiB + 200 KiB); a pong sent by the
    OS just before PERECHE does not reach the phone.
 4. After the session the place is free: the OS dials again and is let in.
 5. A phone over WebSocket (masked frames, a ping) -> PERECHE; bytes pass both ways.
 6. A phone with no OS -> refused (503).
 7. An OS that stops answering ping is replaced by a new GET /os; one that stays silent is dropped after the
    no-pong time.
 8. Wrong requests: GET / -> 404, GET /os without the Upgrade -> 426.
"""
import asyncio
import base64
import hashlib
import os
import socket
import struct
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ok_all = True


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def check(what, cond, detail=""):
    global ok_all
    print(f"proba-releu: {what} {'da' if cond else 'GRESIT'}{(' (' + detail + ')') if detail and not cond else ''}",
          flush=True)
    ok_all &= bool(cond)


async def os_dial(port, upgrade=True, path="/os"):
    r, w = await asyncio.open_connection("127.0.0.1", port)
    extra = "Upgrade: cyber-releu/1\r\nConnection: Upgrade\r\n" if upgrade else ""
    w.write(f"GET {path} HTTP/1.1\r\nHost: releu.test\r\n{extra}\r\n".encode())
    await w.drain()
    status = (await asyncio.wait_for(r.readuntil(b"\r\n\r\n"), 5)).split(b"\r\n")[0].decode()
    return r, w, status


async def line(r, t=5):
    return (await asyncio.wait_for(r.readline(), t)).strip().decode()


async def ws_phone(port):
    r, w = await asyncio.open_connection("127.0.0.1", port)
    key = base64.b64encode(os.urandom(16)).decode()
    w.write(("GET /telefon HTTP/1.1\r\nHost: releu.test\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
             f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
    await w.drain()
    head = await asyncio.wait_for(r.readuntil(b"\r\n\r\n"), 5)
    if head.startswith(b"HTTP/1.1 101"):
        # The accept a browser checks (RFC 6455 section 4.2.2), computed here from the RFC's own definition.
        want = base64.b64encode(hashlib.sha1(key.encode() + b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").digest())
        check("Sec-WebSocket-Accept corect", b"Sec-WebSocket-Accept: " + want + b"\r\n" in head)
    return r, w, head.split(b"\r\n")[0].decode()


def ws_frame(op, data):
    mask = os.urandom(4)
    n = len(data)
    head = bytes([0x80 | op])
    head += bytes([0x80 | n]) if n < 126 else (bytes([0x80 | 126]) + struct.pack(">H", n) if n < 65536
                                               else bytes([0x80 | 127]) + struct.pack(">Q", n))
    return head + mask + bytes(b ^ mask[i & 3] for i, b in enumerate(data))


async def ws_read(r, want):
    out = b""
    while len(out) < want:
        h = await asyncio.wait_for(r.readexactly(2), 5)
        n = h[1] & 0x7F
        if n == 126:
            n = struct.unpack(">H", await r.readexactly(2))[0]
        elif n == 127:
            n = struct.unpack(">Q", await r.readexactly(8))[0]
        data = await r.readexactly(n)
        if h[0] & 0x0F == 2:
            out += data
    return out


async def run(osp, telp, tcpp, log):
    # The example of RFC 6455 section 1.3, so the GUID itself is checked.
    ex = base64.b64encode(hashlib.sha1(b"dGhlIHNhbXBsZSBub25jZQ==258EAFA5-E914-47DA-95CA-C5AB0DC85B11").digest())
    check("GUID-ul WebSocket (exemplul RFC 6455 1.3)", ex == b"s3pPLMBiTxaQ9kYGzzhZRbK+xOo=")
    relay_src = open(os.path.join(HERE, "releu.py")).read()
    check("releul foloseste acelasi GUID", "258EAFA5-E914-47DA-95CA-C5AB0DC85B11" in relay_src)
    # 8. wrong requests
    _, w, st = await os_dial(osp, path="/")
    check("GET / -> 404", st.startswith("HTTP/1.1 404"), st)
    w.close()
    _, w, st = await os_dial(osp, upgrade=False)
    check("GET /os fara Upgrade -> 426", st.startswith("HTTP/1.1 426"), st)
    w.close()

    # 6. phone with no OS
    _, w, st = await ws_phone(telp)
    check("telefon fara OS -> 503", st.startswith("HTTP/1.1 503"), st)
    w.close()

    # 1. the OS dials
    r1, w1, st = await os_dial(osp)
    check("GET /os -> 101 + ASTEPT", st.startswith("HTTP/1.1 101") and await line(r1) == "ASTEPT", st)
    w1.write(b"ping\n")
    await w1.drain()
    check("ping de la OS -> pong", await line(r1) == "pong")
    got = await line(r1, 4)
    check("ping de la releu", got == "ping", got)
    w1.write(b"pong\n")
    await w1.drain()

    # 2. a second OS while the first answers
    async def answer_pings(r, w):
        try:
            while True:
                if await r.readline() == b"ping\n":
                    w.write(b"pong\n")
                    await w.drain()
        except Exception:
            pass

    pinger = asyncio.create_task(answer_pings(r1, w1))
    _, w2, st = await os_dial(osp)
    check("al doilea OS cand primul raspunde -> 409", st.startswith("HTTP/1.1 409"), st)
    w2.close()
    pinger.cancel()
    await asyncio.sleep(0.05)

    # 3. a phone over TCP; the OS sends a pong just before it reads PERECHE
    w1.write(b"pong\n")
    await w1.drain()
    pr, pw = await asyncio.open_connection("127.0.0.1", tcpp)
    got = await line(r1)
    while got in ("ping",):
        got = await line(r1)
    check("telefon TCP -> PERECHE la OS", got == "PERECHE", got)
    a = os.urandom(64 * 1024)
    b = os.urandom(200 * 1024)
    w1.write(b"pong\n" + a)
    await w1.drain()
    pw.write(b)
    await pw.drain()
    got_a = await asyncio.wait_for(pr.readexactly(len(a)), 10)
    got_b = await asyncio.wait_for(r1.readexactly(len(b)), 10)
    check("octetii OS -> telefon neschimbati (64 KiB, fara pong-ul de dinainte)", got_a == a)
    check("octetii telefon -> OS neschimbati (200 KiB)", got_b == b)
    pw.close()
    eof = await asyncio.wait_for(r1.read(1), 5)
    check("telefonul inchide -> releul inchide si OS-ul", eof == b"")
    w1.close()
    await asyncio.sleep(0.1)

    # 4. the place is free again; 5. a WebSocket phone
    r1, w1, st = await os_dial(osp)
    check("OS-ul se leaga din nou dupa sesiune", st.startswith("HTTP/1.1 101") and await line(r1) == "ASTEPT", st)
    pr, pw, st = await ws_phone(telp)
    check("telefon WebSocket -> 101", st.startswith("HTTP/1.1 101"), st)
    got = await line(r1)
    while got == "ping":
        got = await line(r1)
    check("telefon WebSocket -> PERECHE la OS", got == "PERECHE", got)
    hello = b"CYBER-ECRAN 1\n" + os.urandom(48)
    w1.write(hello)
    await w1.drain()
    check("OS -> telefon prin WebSocket", await ws_read(pr, len(hello)) == hello)
    big = os.urandom(70_000)
    pw.write(ws_frame(9, b"x") + ws_frame(2, b"AUTH ") + ws_frame(2, big))
    await pw.drain()
    check("telefon -> OS prin WebSocket (cadre mascate, 70 000 octeti)",
          await asyncio.wait_for(r1.readexactly(5 + len(big)), 10) == b"AUTH " + big)
    _, w3, st = await ws_phone(telp)
    check("al doilea telefon in timpul sesiunii -> 503", st.startswith("HTTP/1.1 503"), st)
    w3.close()
    pw.write(ws_frame(8, b""))
    await pw.drain()
    check("telefonul WebSocket inchide -> OS-ul e inchis", await asyncio.wait_for(r1.read(1), 5) == b"")
    w1.close()
    await asyncio.sleep(0.1)

    # 7. a silent OS is replaced by a new one, and a silent one alone is dropped
    r1, w1, st = await os_dial(osp)
    await line(r1)
    t0 = time.monotonic()
    r2, w2, st = await os_dial(osp)
    check("OS tacut inlocuit de unul nou", st.startswith("HTTP/1.1 101") and await line(r2) == "ASTEPT",
          f"{st}, {time.monotonic() - t0:.1f} s")
    rest = await asyncio.wait_for(r1.read(), 5)
    check("cel vechi e inchis (dupa pingul fara raspuns)", set(rest.split(b"\n")) <= {b"ping", b""}, repr(rest))
    w1.close()
    t0 = time.monotonic()
    dropped = b"?"
    try:
        while True:
            dropped = await asyncio.wait_for(r2.readline(), 10)
            if not dropped:
                break
    except asyncio.TimeoutError:
        pass
    check("OS tacut singur e inchis dupa timpul fara pong", dropped == b"", f"{time.monotonic() - t0:.1f} s")
    w2.close()
    await asyncio.sleep(0.2)

    text = open(log).read()
    check("jurnalul are sesiunile si octetii", "sesiunea 1 incheiata" in text and "sesiunea 2 incheiata" in text
          and f"{len(a)} octeti spre telefon" in text)
    check("jurnalul nu are continut", hello.hex() not in text and "CYBER-ECRAN" not in text)


def sign_probe(tmp):
    """--semn (P6-567): only GET /os/<sign> takes the place; /os, a wrong sign or a longer one get 404; the sign is not logged."""
    sign = base64.urlsafe_b64encode(os.urandom(24)).decode().rstrip("=")
    sf, log = os.path.join(tmp, "os.semn"), os.path.join(tmp, "jurnal-semn.txt")
    with open(sf, "w") as f:
        f.write(sign + "\n")
    osp, telp = free_port(), free_port()
    relay = subprocess.Popen([sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(osp), "--telefon-port", str(telp),
                              "--semn", sf, "--jurnal", log], stdout=subprocess.DEVNULL)

    async def go():
        for path in ("/os", "/os/" + sign[:-1] + ("A" if sign[-1] != "A" else "B"), "/os/" + sign + "x", "/os/"):
            r, w, st = await os_dial(osp, path=path)
            check(f"cu --semn, {'/os' if path == '/os' else 'alt semn'} -> 404", st.startswith("HTTP/1.1 404"), st)
            w.close()
        r, w, st = await os_dial(osp, path="/os/" + sign)
        check("cu --semn, /os/<semn> -> 101", st.startswith("HTTP/1.1 101"), st)
        check("cu --semn, apoi ASTEPT", await line(r) == "ASTEPT")
        w.close()

    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", osp), 0.2).close()
                break
            except OSError:
                time.sleep(0.1)
        asyncio.run(asyncio.wait_for(go(), 30))
    except Exception as e:
        check("proba semnului fara exceptii", False, repr(e))
    finally:
        relay.terminate()
        relay.wait(5)
    check("semnul nu apare in jurnal", sign not in open(log).read())
    with open(sf, "w") as f:
        f.write("scurt\n")
    bad = subprocess.run([sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(free_port()), "--telefon-port", str(free_port()),
                          "--semn", sf, "--jurnal", log], capture_output=True, timeout=10)
    check("un semn prea scurt: releul nu porneste", bad.returncode != 0)


def main():
    osp, telp, tcpp = free_port(), free_port(), free_port()
    tmp = tempfile.mkdtemp(prefix="proba-releu-")
    log = os.path.join(tmp, "jurnal.txt")
    relay = subprocess.Popen([sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(osp),
                              "--telefon-port", str(telp), "--telefon-tcp", str(tcpp), "--ping", "1",
                              "--fara-pong", "1.5", "--preluare", "1", "--jurnal", log],
                             stdout=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", osp), 0.2).close()
                break
            except OSError:
                time.sleep(0.1)
        asyncio.run(asyncio.wait_for(run(osp, telp, tcpp, log), 60))
    except Exception as e:
        check("proba fara exceptii", False, repr(e))
    finally:
        relay.terminate()
        relay.wait(5)
    sign_probe(tmp)
    print("proba-releu: " + ("OK" if ok_all else "GRESIT"), flush=True)
    print("proba-releu: jurnalul: " + log)
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
