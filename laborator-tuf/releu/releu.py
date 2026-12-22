#!/usr/bin/env python3
"""C-198 2.3 (lab side): the remote-screen relay on TUF.

The OS (Cyber Universe) dials out to the relay and waits; Adrian's phone opens a page in the tailnet and joins it; from
then on the relay only passes bytes both ways. The screen stays encrypted end to end (CYBER-ECRAN, the key is only in
the OS and the phone): the relay never holds a key and never reads what it passes.

The OS side follows the OS session's form (hub `integrare/cyber-universe/C-198_2.2_telecomanda_os.md`, section 2):
  OS -> relay:  GET /os HTTP/1.1 / Upgrade: cyber-releu/1 / Connection: Upgrade
                (with --semn: only GET /os/<sign>, P6-567; plain /os and a wrong sign get 404 like any stranger)
  relay -> OS:  HTTP/1.1 101 Switching Protocols, then text lines: ASTEPT, ping every 25 s (OS answers pong; an OS
                ping gets a pong), and PERECHE when a phone joins. After PERECHE: raw bytes both ways.
  One OS place. A second GET /os: the relay pings the first one; it answers within 5 s -> the new one gets 409;
  it does not -> the first one is closed and the new one takes the place.
  No pong within 20 s of a ping -> the OS link is dead and is closed (the OS dials again).
The phone side: a WebSocket at /telefon (binary frames = the bytes of the session), for the page of step 2.6 (served
on the same port: /, the scripts and /proba.html, from ./pagina); and, for
tests and the lab's own client, plain TCP (`--telefon-tcp`). A phone with no OS waiting, or while a session runs, is
refused.

Local mode (the default): everything listens on 127.0.0.1 only; nothing changes in the network. On TUF, Tailscale
Funnel sends the public HTTPS port to the OS port (TLS ends at Funnel) and the phone port is reached in the tailnet
(`tailscale serve`); the addresses are given at run time and never written in the hub or the repo.

The log (`--jurnal`, default ~/releu/jurnal.txt, outside the hub): every GET /os and every phone, the time, the
duration, the bytes. No content and no addresses.

Written from scratch for the OS. Standards: RFC 7230 section 6.7 (Upgrade), RFC 6455 (WebSocket). Python stdlib only.
"""
import argparse
import asyncio
import base64
import hashlib
import hmac
import os
import re
import struct
import sys
import time

import punte

WS_GUID = b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11"  # RFC 6455 section 1.3
MAX_HEAD = 8192


class Log:
    def __init__(self, path):
        self.path = path
        if path:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)

    def __call__(self, text):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {text}"
        print(line, flush=True)
        if self.path:
            with open(self.path, "a") as f:
                f.write(line + "\n")


async def read_head(reader, timeout):
    """The request line and the headers (lower-case names), or None."""
    try:
        raw = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), timeout)
    except (asyncio.TimeoutError, asyncio.IncompleteReadError, asyncio.LimitOverrunError, ConnectionError):
        return None
    if len(raw) > MAX_HEAD:
        return None
    lines = raw.decode("latin-1").split("\r\n")
    head = {}
    for ln in lines[1:]:
        if ":" in ln:
            k, v = ln.split(":", 1)
            head[k.strip().lower()] = v.strip()
    return lines[0], head


def close(writer):
    try:
        writer.close()
    except Exception:
        pass


async def answer(writer, status, text):
    body = (text + "\n").encode()
    writer.write(f"HTTP/1.1 {status}\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n".encode() + body)
    try:
        await writer.drain()
    except ConnectionError:
        pass
    close(writer)


# The phone page (step 2.6), served only on the phone port (reached in the tailnet, never through Funnel).
# A fixed list of files: no path from the request ever reaches the file system.
PAGE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pagina")
PAGE_FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/cripto.js": ("cripto.js", "text/javascript; charset=utf-8"),
    "/ecran.js": ("ecran.js", "text/javascript; charset=utf-8"),
    "/pagina.js": ("pagina.js", "text/javascript; charset=utf-8"),
    "/proba.js": ("proba.js", "text/javascript; charset=utf-8"),
    "/proba.html": ("proba.html", "text/html; charset=utf-8"),
}


async def send_page(writer, status, body, extra):
    """A page made in memory (the Dispatcher's, C-207), with the headers it asks for."""
    head = [f"HTTP/1.1 {status} {'OK' if status == 200 else 'Eroare'}", "Content-Type: text/html; charset=utf-8",
            f"Content-Length: {len(body)}", *extra, "Connection: close"]
    writer.write(("\r\n".join(head) + "\r\n\r\n").encode() + body)
    try:
        await writer.drain()
    except ConnectionError:
        pass
    close(writer)


async def serve_page_file(writer, path):
    name, kind = PAGE_FILES[path]
    try:
        with open(os.path.join(PAGE_DIR, name), "rb") as f:
            body = f.read()
    except OSError:
        await answer(writer, "404 Not Found", "nu e aici")
        return
    # The key is typed into this page: no caching, no framing by other sites, no scripts from anywhere else.
    writer.write((f"HTTP/1.1 200 OK\r\nContent-Type: {kind}\r\nContent-Length: {len(body)}\r\n"
                  "Cache-Control: no-store\r\nX-Frame-Options: DENY\r\nReferrer-Policy: no-referrer\r\n"
                  "Content-Security-Policy: default-src 'self'; connect-src 'self' ws: wss:; img-src 'self' data:; "
                  "style-src 'self' 'unsafe-inline'; frame-ancestors 'none'\r\n"
                  "Connection: close\r\n\r\n").encode() + body)
    try:
        await writer.drain()
    except ConnectionError:
        pass
    close(writer)


class OsLink:
    """The one OS waiting at the relay."""

    def __init__(self, reader, writer, relay):
        self.reader, self.writer, self.relay = reader, writer, relay
        self.since = time.monotonic()
        self.pong = asyncio.Event()
        self.paired = False
        self.closed = asyncio.Event()
        self.reader_task = self.ping_task = None

    def send(self, line):
        self.writer.write(line.encode() + b"\n")

    async def check_alive(self, wait):
        """Pings the OS; True if it answers within `wait` seconds."""
        if self.paired:
            return True
        self.pong.clear()
        self.send("ping")
        try:
            await asyncio.wait_for(self.pong.wait(), wait)
            return True
        except asyncio.TimeoutError:
            return False

    async def read_lines(self):
        """Lines from the OS while it waits. Cancelled by `pair` when a phone joins (what the OS sent after its last
        full line stays in the reader for the session)."""
        try:
            while True:
                line = await self.reader.readline()
                if not line:
                    break
                word = line.strip().decode("latin-1")
                if word == "pong":
                    self.pong.set()
                elif word == "ping":
                    self.send("pong")
        except ConnectionError:
            pass
        if not self.paired:
            self.end("inchis de OS")

    async def ping_loop(self):
        try:
            while not self.paired:
                await asyncio.sleep(self.relay.ping)
                if self.paired:
                    return
                if not await self.check_alive(self.relay.no_pong):
                    if not self.paired:
                        self.end(f"cazut (fara pong {self.relay.no_pong:g} s)")
                    return
        except (asyncio.CancelledError, ConnectionError):
            pass

    def end(self, why):
        if self.closed.is_set():
            return
        self.closed.set()
        if self.relay.os_link is self:
            self.relay.os_link = None
        self.relay.log(f"os: {why} dupa {time.monotonic() - self.since:.0f} s")
        close(self.writer)


class Phone:
    """One side of a session: read() gives bytes (b'' at the end), write() sends them."""

    def __init__(self, reader, writer, ws):
        self.reader, self.writer, self.ws = reader, writer, ws

    async def read(self):
        if not self.ws:
            return await self.reader.read(65536)
        while True:
            head = await self.reader.readexactly(2)
            op, n = head[0] & 0x0F, head[1] & 0x7F
            if n == 126:
                n = struct.unpack(">H", await self.reader.readexactly(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", await self.reader.readexactly(8))[0]
            if n > 16 * 1024 * 1024:
                return b""
            mask = await self.reader.readexactly(4) if head[1] & 0x80 else b"\0\0\0\0"
            data = bytearray(await self.reader.readexactly(n))
            for i in range(n):
                data[i] ^= mask[i & 3]
            if op in (0, 1, 2):
                if data:
                    return bytes(data)
            elif op == 8:
                return b""
            elif op == 9:
                self.writer.write(self.frame(0xA, bytes(data)))

    @staticmethod
    def frame(op, data):
        n = len(data)
        if n < 126:
            head = bytes([0x80 | op, n])
        elif n < 65536:
            head = bytes([0x80 | op, 126]) + struct.pack(">H", n)
        else:
            head = bytes([0x80 | op, 127]) + struct.pack(">Q", n)
        return head + data

    def write(self, data):
        self.writer.write(self.frame(2, data) if self.ws else data)

    def finish(self):
        if self.ws:
            try:
                self.writer.write(self.frame(8, b""))
            except Exception:
                pass
        close(self.writer)


class Relay:
    def __init__(self, args):
        self.ping, self.no_pong, self.take_wait = args.ping, args.fara_pong, args.preluare
        self.log = Log(args.jurnal)
        self.os_link = None
        self.sessions = 0
        self.bridge = None
        self.dispatcher = self.page = None
        self.sign = None
        if args.semn:
            with open(args.semn, "rb") as f:
                sign = f.read().strip()
            if not re.fullmatch(rb"[A-Za-z0-9_-]{16,64}", sign):
                raise SystemExit("--semn: semnul are 16-64 de litere, cifre, - sau _")
            self.sign = sign
        if args.punte_cheie:  # C-202 (P6-TUF-119): the Claude <-> OS bridge, off unless asked for
            if not (args.punte_public and args.punte_acord):
                raise SystemExit("punte: --punte-cheie cere si --punte-public si --punte-acord")
            if args.dispecer:  # C-207 stage 1: read-only state, tool /dispecer for the centre, page for Adrian
                sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dispecer"))
                import mcp_dispecer
                import pagina
                self.dispatcher, self.page = mcp_dispecer, pagina
            oauth = punte.OAuth(args.punte_public, args.punte_acord,
                                args.punte_intoarcere or ["https://claude.ai/api/mcp/auth_callback"],
                                args.punte_stare, self.log, dispatcher=bool(args.dispecer))
            self.bridge = punte.Bridge(punte.load_key(args.punte_cheie), oauth, self.log, args.ping, args.fara_pong,
                                       args.preluare, dispatcher=self.dispatcher)

    # ---- OS side ----------------------------------------------------------------------------------------------

    def os_path_ok(self, path):
        """GET /os, or with --semn only GET /os/<sign> (P6-567): whoever does not know the sign cannot even take the place."""
        if self.sign is None:
            return path == "/os"
        return path.startswith("/os/") and hmac.compare_digest(path[4:].encode(), self.sign)

    async def on_os(self, reader, writer):
        got = await read_head(reader, 10)
        if not got:
            close(writer)
            return
        first, head = got
        parts = first.split(" ")
        if self.bridge and len(parts) == 3 and parts[1].split("?")[0] in punte.Bridge.PUBLIC:
            await self.bridge.on_public(reader, writer, parts[0], parts[1].split("?")[0], head)
            return
        if len(parts) != 3 or parts[0] != "GET" or not self.os_path_ok(parts[1]):
            self.log(f"os: cerere refuzata ({parts[0] if parts else '?'}): 404")
            await answer(writer, "404 Not Found", "nu e aici")
            return
        if head.get("upgrade", "").lower() != "cyber-releu/1" or "upgrade" not in head.get("connection", "").lower():
            self.log("os: GET /os fara Upgrade: cyber-releu/1: 426")
            await answer(writer, "426 Upgrade Required", "Upgrade: cyber-releu/1")
            return
        old = self.os_link
        if old is not None:
            if old.paired or await old.check_alive(self.take_wait):
                self.log("os: GET /os, locul e ocupat: 409")
                await answer(writer, "409 Conflict", "alt OS tine locul")
                return
            old.end(f"inlocuit (fara pong {self.take_wait:g} s)")
        writer.write(b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: cyber-releu/1\r\nConnection: Upgrade\r\n\r\n")
        link = OsLink(reader, writer, self)
        self.os_link = link
        link.send("ASTEPT")
        self.log("os: GET /os, legat; astept un telefon")
        link.reader_task = asyncio.create_task(link.read_lines())
        link.ping_task = asyncio.create_task(link.ping_loop())
        await link.closed.wait()

    # ---- phone side -------------------------------------------------------------------------------------------

    async def on_phone_tcp(self, reader, writer):
        await self.pair(Phone(reader, writer, False))

    async def on_phone_ws(self, reader, writer):
        got = await read_head(reader, 10)
        if not got:
            close(writer)
            return
        first, head = got
        parts = first.split(" ")
        if self.bridge and len(parts) == 3 and parts[1].split("?")[0] == "/authorize":
            await self.bridge.on_consent(reader, writer, parts[0], parts[1], head)
            return
        if self.bridge and self.page and len(parts) == 3 and parts[0] == "GET" and parts[1].split("?")[0] == "/dispecer":
            status, body, extra = await self.page.render(parts[1].partition("?")[2])
            await send_page(writer, status, body, extra)
            return
        if len(parts) == 3 and parts[0] == "GET" and parts[1].split("?")[0] in PAGE_FILES:
            await serve_page_file(writer, parts[1].split("?")[0])
            return
        if len(parts) != 3 or parts[0] != "GET" or parts[1] != "/telefon":
            await answer(writer, "404 Not Found", "nu e aici")
            return
        key = head.get("sec-websocket-key", "")
        if head.get("upgrade", "").lower() != "websocket" or not key:
            await answer(writer, "426 Upgrade Required", "Upgrade: websocket")
            return
        if self.os_link is None or self.os_link.paired:
            self.log("telefon: refuzat (" + ("niciun OS legat" if self.os_link is None else "o sesiune merge") + ")")
            await answer(writer, "503 Service Unavailable",
                         "OS-ul nu e legat" if self.os_link is None else "o sesiune merge deja")
            return
        accept = base64.b64encode(hashlib.sha1(key.encode() + WS_GUID).digest()).decode()
        writer.write(("HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                      f"Sec-WebSocket-Accept: {accept}\r\n\r\n").encode())
        await self.pair(Phone(reader, writer, True))

    async def pair(self, phone):
        link = self.os_link
        if link is None or link.paired or link.closed.is_set():
            self.log("telefon: refuzat (" + ("o sesiune merge" if link and link.paired else "niciun OS legat") + ")")
            phone.finish()
            return
        link.paired = True
        link.pong.set()
        for t in (link.reader_task, link.ping_task):
            t.cancel()
        await asyncio.gather(link.reader_task, link.ping_task, return_exceptions=True)
        link.send("PERECHE")
        self.sessions += 1
        n = self.sessions
        t0 = time.monotonic()
        waited = t0 - link.since
        self.log(f"sesiunea {n}: telefon {'WebSocket' if phone.ws else 'TCP'}, PERECHE dupa {waited:.0f} s")
        down = up = 0

        async def os_to_phone():
            nonlocal down
            # A pong (or ping) the OS sent before it read PERECHE is relay talk, not session bytes.
            while True:
                try:
                    first = await link.reader.readexactly(5)
                except asyncio.IncompleteReadError as e:
                    first = e.partial
                if first not in (b"pong\n", b"ping\n"):
                    break
            if first:
                down += len(first)
                phone.write(first)
            while True:
                data = await link.reader.read(65536)
                if not data:
                    return
                down += len(data)
                phone.write(data)
                await phone.writer.drain()

        async def phone_to_os():
            nonlocal up
            while True:
                data = await phone.read()
                if not data:
                    return
                up += len(data)
                link.writer.write(data)
                await link.writer.drain()

        tasks = [asyncio.create_task(os_to_phone()), asyncio.create_task(phone_to_os())]
        try:
            done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
            for t in pending:
                t.cancel()
            for t in done:
                if t.exception() is not None:
                    # Only the kind of error, never data.
                    self.log(f"sesiunea {n}: {'telefon -> OS' if t is tasks[1] else 'OS -> telefon'}: "
                             f"{type(t.exception()).__name__}")
        finally:
            phone.finish()
            link.end(f"sesiunea {n} incheiata: {time.monotonic() - t0:.0f} s, "
                     f"{down} octeti spre telefon, {up} octeti spre OS")


async def main():
    ap = argparse.ArgumentParser(description="Releul telecomenzii (C-198 2.3), partea TUF.")
    ap.add_argument("--os-host", default="127.0.0.1")
    ap.add_argument("--os-port", type=int, default=8470)
    ap.add_argument("--telefon-host", default="127.0.0.1")
    ap.add_argument("--telefon-port", type=int, default=8471, help="WebSocket /telefon (pagina 2.6)")
    ap.add_argument("--telefon-tcp", type=int, default=0, help="si TCP simplu pe acest port (probe), 0 = nu")
    ap.add_argument("--ping", type=float, default=25.0)
    ap.add_argument("--fara-pong", type=float, default=20.0)
    ap.add_argument("--preluare", type=float, default=5.0, help="cat asteapta pong-ul primului OS la un al doilea")
    ap.add_argument("--jurnal", default=os.path.expanduser("~/releu/jurnal.txt"))
    # C-202 (P6-TUF-119): the bridge. The addresses are given here, at run time, never written in the hub.
    ap.add_argument("--semn", help="fisierul cu semnul secret al OS-ului (16-64 de litere, cifre, - sau _); cu el, doar GET /os/<semn>")
    ap.add_argument("--punte-cheie", help="fisierul punte.cheie (aceeasi cheie ca in OS); fara el, puntea e oprita")
    ap.add_argument("--punte-public", help="adresa publica (Funnel), de ex. https://NUME; /mcp e conectorul")
    ap.add_argument("--punte-acord", help="adresa paginii de acord in tailnet, de ex. https://NUME:PORT/authorize")
    ap.add_argument("--punte-intoarcere", action="append", help="adresa de intoarcere permisa (implicit a claude.ai)")
    ap.add_argument("--punte-stare", default=os.path.expanduser("~/releu/punte-oauth.json"))
    ap.add_argument("--dispecer", action="store_true",
                    help="C-207: Dispecerul (doar citire): /dispecer public cu OAuth pentru centru, pagina /dispecer in tailnet")
    args = ap.parse_args()
    relay = Relay(args)
    servers = [await asyncio.start_server(relay.on_os, args.os_host, args.os_port),
               await asyncio.start_server(relay.on_phone_ws, args.telefon_host, args.telefon_port)]
    if args.telefon_tcp:
        servers.append(await asyncio.start_server(relay.on_phone_tcp, args.telefon_host, args.telefon_tcp))
    relay.log(f"releu pornit: OS pe portul {args.os_port}, telefon (WebSocket) pe {args.telefon_port}"
              + (f", TCP pe {args.telefon_tcp}" if args.telefon_tcp else "")
              + (", puntea Claude pornita (/punte, /mcp)" if relay.bridge else ""))
    await asyncio.gather(*(s.serve_forever() for s in servers))


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
