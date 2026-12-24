#!/usr/bin/env python3
"""The Laboratory's relay, unchanged, plus one page: `/telecomanda.html`. Only for tests, only on 127.0.0.1.

Shows also what the relay needs for the new page (`telecomanda/predare/T0-d-laborator-tuf.md`): the page is one file with
its script inside, so its Content-Security-Policy names the script by its SHA-256 (W3C CSP Level 3) instead of 'self'.
Takes the same arguments as releu.py.
"""
import asyncio
import base64
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "laborator-tuf", "releu"))
import releu  # noqa: E402

# TELECOMANDA_PAGINA: another file in its place, for the proofs that spoil the page.
PAGE = os.environ.get("TELECOMANDA_PAGINA") or os.path.join(HERE, "..", "pagina", "telecomanda.html")


def headers(body):
    scripts = re.findall(rb"<script>(.*?)</script>", body, re.S)
    marks = " ".join("'sha256-" + base64.b64encode(hashlib.sha256(s).digest()).decode() + "'" for s in scripts)
    # The page's own clock for a hidden tab (../predare/T1b-laborator-tuf.md); TELECOMANDA_FARA_FIR=1: a relay without it.
    worker = "" if os.environ.get("TELECOMANDA_FARA_FIR") else " worker-src blob:;"
    return ("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n"
            f"Content-Length: {len(body)}\r\nCache-Control: no-store\r\nX-Frame-Options: DENY\r\n"
            "Referrer-Policy: no-referrer\r\n"
            f"Content-Security-Policy: default-src 'none'; script-src {marks}; style-src 'unsafe-inline'; "
            f"connect-src 'self' ws: wss:; img-src 'self' data:; manifest-src data:;{worker} base-uri 'none'; form-action 'none'; "
            "frame-ancestors 'none'\r\nConnection: close\r\n\r\n").encode()


old = releu.serve_page_file


async def serve(writer, path):
    if path != "/telecomanda.html":
        await old(writer, path)
        return
    with open(PAGE, "rb") as f:
        body = f.read()
    writer.write(headers(body) + body)
    try:
        await writer.drain()
    except ConnectionError:
        pass
    releu.close(writer)


releu.serve_page_file = serve
releu.PAGE_FILES["/telecomanda.html"] = ("telecomanda.html", "text/html; charset=utf-8")

if __name__ == "__main__":
    try:
        asyncio.run(releu.main())
    except KeyboardInterrupt:
        pass
