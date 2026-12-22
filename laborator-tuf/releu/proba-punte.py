#!/usr/bin/env python3
"""The proof of the bridge in the relay (C-202, P6-TUF-119): the real releu.py on 127.0.0.1, a pretend OS that dials /punte
(the form of the hub's C-202_legatura_releu.md) and a pretend claude.ai that goes the whole OAuth way, then sends MCP requests.

    python3 proba-punte.py          prints one line per check; exit code 0 = all passed

Nothing leaves this computer: random free ports on 127.0.0.1, a key made here, a temporary state file.
"""
import base64
import hashlib
import hmac
import json
import os
import secrets
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
CALLBACK = "https://claude.ai/api/mcp/auth_callback"
problems = []


def check(ok, what):
    print(("OK      " if ok else "ESUAT   ") + what, flush=True)
    if not ok:
        problems.append(what)


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def http(port, method, path, body=b"", headers=None, keep=False):
    """-> (status, headers (lower-case), body). With keep: also the open socket (for /punte)."""
    if isinstance(body, dict):
        body = json.dumps(body).encode()
        headers = {"Content-Type": "application/json", **(headers or {})}
    s = socket.create_connection(("127.0.0.1", port), timeout=20)
    lines = [f"{method} {path} HTTP/1.1", "Host: proba"] + [f"{k}: {v}" for k, v in (headers or {}).items()]
    if body or method == "POST":
        lines.append(f"Content-Length: {len(body)}")
    s.sendall(("\r\n".join(lines) + "\r\n\r\n").encode() + body)
    raw = b""
    while b"\r\n\r\n" not in raw:
        d = s.recv(65536)
        if not d:
            break
        raw += d
    head, _, rest = raw.partition(b"\r\n\r\n")
    hl = head.decode("latin-1").split("\r\n")
    status = int(hl[0].split(" ")[1])
    h = {}
    for ln in hl[1:]:
        k, _, v = ln.partition(":")
        h[k.strip().lower()] = v.strip()
    if keep:
        return status, h, rest, s
    n = int(h.get("content-length", "0"))
    while len(rest) < n:
        d = s.recv(65536)
        if not d:
            break
        rest += d
    s.close()
    return status, h, rest


class FakeOs:
    """The OS side of /punte, played here."""

    def __init__(self, port, key, answer=None):
        self.key, self.port = key, port
        self.answer = answer or (lambda head, body: (200, json.dumps({"jsonrpc": "2.0", "id": 1, "result": {"ecou": body.decode()}}).encode()))
        self.seen = []
        self.buf = b""

    def dial(self):
        self.status, _, self.buf, self.s = http(self.port, "GET", "/punte", headers={"Upgrade": "cyber-punte/1", "Connection": "Upgrade"}, keep=True)
        return self.status

    def line(self, wait=20):
        self.s.settimeout(wait)
        while b"\n" not in self.buf:
            d = self.s.recv(65536)
            if not d:
                return None
            self.buf += d
        out, self.buf = self.buf.split(b"\n", 1)
        return out

    def exact(self, n):
        while len(self.buf) < n:
            d = self.s.recv(65536)
            if not d:
                raise ConnectionError
            self.buf += d
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def prove(self, key=None):
        """-> the relay's answer word (RELEU / CHEIE / None) and whether its proof is good."""
        words = self.line().split(b" ")
        assert words[0] == b"ASTEPT" and len(words[1]) == 64, words
        relay = bytes.fromhex(words[1].decode())
        mine = secrets.token_bytes(32)
        p = hmac.new(key or self.key, b"cyber-punte/1 os\0" + relay + mine, hashlib.sha256).hexdigest()
        self.s.sendall(b"OS " + mine.hex().encode() + b" " + p.encode() + b"\n")
        got = self.line(5)
        if not got:
            return None, False
        w = got.split(b" ")
        good = hmac.new(self.key, b"cyber-punte/1 releu\0" + relay + mine, hashlib.sha256).hexdigest().encode()
        return w[0].decode(), len(w) == 2 and w[1] == good

    def serve(self):
        """Answers requests and pings until the link ends (in a thread)."""
        try:
            while True:
                ln = self.line(120)
                if ln is None:
                    return
                w = ln.split(b" ")
                if w == [b"ping"]:
                    self.s.sendall(b"pong\n")
                elif w[0] == b"CERERE":
                    head, body = self.exact(int(w[2])), self.exact(int(w[3]))
                    self.seen.append((head, body))
                    status, out = self.answer(head, body)
                    self.s.sendall(b"RASPUNS %s %d %d\n" % (w[1], status, len(out)) + out)
        except (OSError, ValueError):
            return


def main():
    work = tempfile.mkdtemp()
    key = secrets.token_urlsafe(40).encode()
    with open(os.path.join(work, "punte.cheie"), "wb") as f:
        f.write(b"  " + key + b"\n")
    pub, phone = free_port(), free_port()
    public = f"https://proba-punte.exemplu"
    consent = f"https://proba-punte.tailnet:{phone}/authorize"
    relay = subprocess.Popen([sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(pub), "--telefon-port", str(phone),
                              "--jurnal", os.path.join(work, "jurnal.txt"), "--ping", "2", "--fara-pong", "2", "--preluare", "2",
                              "--punte-cheie", os.path.join(work, "punte.cheie"), "--punte-public", public,
                              "--punte-acord", consent, "--punte-stare", os.path.join(work, "stare.json")],
                             stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", pub), timeout=1).close()
                socket.create_connection(("127.0.0.1", phone), timeout=1).close()
                break
            except OSError:
                time.sleep(0.1)
        run(pub, phone, key, public, work)
    finally:
        relay.terminate()
        relay.wait(5)
    log = open(os.path.join(work, "jurnal.txt")).read()
    check(key.decode() not in log and "Bearer" not in log and "ecou" not in log, "jurnalul nu are cheia, tokenuri sau continut")
    st = open(os.path.join(work, "stare.json")).read()
    check(oct(os.stat(os.path.join(work, "stare.json")).st_mode & 0o777) == "0o600", "fisierul de stare are drepturile 600")
    check(all(t not in st for t in TOKENS), "fisierul de stare are doar amprentele tokenurilor")
    print("PUNTEA DIN RELEU: TOATE VERIFICARILE AU TRECUT" if not problems else f"PUNTEA DIN RELEU: {len(problems)} verificari esuate")
    sys.exit(1 if problems else 0)


TOKENS = []


def run(pub, phone, key, public, work):
    mcp = public + "/mcp"
    init = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}}
    # 1. Without a token: 401 and the way to the metadata.
    st, h, b = http(pub, "POST", "/mcp", init)
    check(st == 401 and f'resource_metadata="{public}/.well-known/oauth-protected-resource/mcp"' in h.get("www-authenticate", ""), f"fara token: 401 cu resource_metadata ({st})")
    st, h, b = http(pub, "POST", "/mcp", init, {"Authorization": "Bearer nu-e-bun"})
    check(st == 401 and 'error="invalid_token"' in h.get("www-authenticate", ""), "token gresit: 401 invalid_token")
    st, _, b = http(pub, "GET", "/.well-known/oauth-protected-resource/mcp")
    meta = json.loads(b)
    check(st == 200 and meta["resource"] == mcp and meta["authorization_servers"] == [public], f"metadatele resursei (RFC 9728): {meta['resource']}")
    st, _, b = http(pub, "GET", "/.well-known/oauth-authorization-server")
    asm = json.loads(b)
    check(st == 200 and asm["issuer"] == public and asm["code_challenge_methods_supported"] == ["S256"]
          and asm["token_endpoint_auth_methods_supported"] == ["none"] and asm["authorization_endpoint"].endswith(f":{phone}/authorize"),
          "metadatele serverului (RFC 8414): S256, client public, acordul in tailnet")
    st, _, _ = http(pub, "GET", "/authorize?x=1")
    check(st == 404, f"pagina de acord NU e pe portul public ({st})")

    # 2. Registration.
    st, _, b = http(pub, "POST", "/register", {"redirect_uris": ["https://rau.exemplu/cb"], "client_name": "rau"})
    check(st == 400, "inregistrare cu alta adresa de intoarcere: 400")
    st, _, b = http(pub, "POST", "/register", {"redirect_uris": [CALLBACK], "token_endpoint_auth_method": "client_secret_post"})
    check(st == 400, "inregistrare ca client confidential: 400")
    st, _, b = http(pub, "POST", "/register", {"redirect_uris": [CALLBACK], "client_name": "Claude <script>", "token_endpoint_auth_method": "none",
                                               "grant_types": ["authorization_code", "refresh_token"]})
    reg = json.loads(b)
    cid = reg.get("client_id", "")
    check(st == 201 and cid.startswith("punte-") and reg["token_endpoint_auth_method"] == "none", "inregistrarea claude.ai: 201")

    # 3. The consent page (phone port), PKCE.
    verifier = secrets.token_urlsafe(48)
    chal = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    q = {"response_type": "code", "client_id": cid, "redirect_uri": CALLBACK, "code_challenge": chal, "code_challenge_method": "S256",
         "state": "st-1", "resource": mcp, "scope": "punte offline_access"}
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode({**q, "redirect_uri": "https://rau.exemplu/cb"}))
    check(st == 400 and "location" not in h, "acord cu alta adresa de intoarcere: 400, fara redirectionare")
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode({**q, "code_challenge_method": "plain"}))
    check(st == 302 and "error=invalid_request" in h["location"] and h["location"].startswith(CALLBACK), "acord fara S256: inapoi cu invalid_request")
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode(q))
    page = b.decode()
    check(st == 200 and "Da, leaga" in page and "&lt;script&gt;" in page and "<script>" not in page and "frame-ancestors 'none'" in h.get("content-security-policy", ""),
          "pagina de acord: butonul, numele clientului scapat, fara rame")
    csp = h.get("content-security-policy", "")
    check(f"form-action 'self' https://claude.ai" in csp and csp.count("Content-Security-Policy") == 0 and "default-src 'none'" in csp,
          "pagina de acord: formularul poate trimite inapoi la claude.ai (altfel „Da” nu face nimic)")
    ask = page.split('name=cerere value="')[1].split('"')[0]
    st, h, b = http(phone, "POST", "/authorize", f"cerere={ask}&raspuns=nu".encode(), {"Content-Type": "application/x-www-form-urlencoded"})
    check(st == 302 and "error=access_denied" in h["location"] and "state=st-1" in h["location"], "„Nu” pe pagina de acord: access_denied")
    st, h, b = http(phone, "POST", "/authorize", f"cerere={ask}&raspuns=da".encode(), {"Content-Type": "application/x-www-form-urlencoded"})
    check(st == 400, "aceeasi cerere de acord a doua oara: refuzata")
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode(q))
    ask = b.decode().split('name=cerere value="')[1].split('"')[0]
    st, h, b = http(phone, "POST", "/authorize", f"cerere={ask}&raspuns=da".encode(), {"Content-Type": "application/x-www-form-urlencoded"})
    loc = urllib.parse.parse_qs(urllib.parse.urlsplit(h.get("location", "")).query)
    code = loc.get("code", [""])[0]
    check(st == 302 and code and loc.get("state") == ["st-1"] and loc.get("iss") == [public], "„Da”: inapoi la claude.ai cu codul, state si iss")

    # 4. The token endpoint.
    form = {"grant_type": "authorization_code", "code": code, "redirect_uri": CALLBACK, "client_id": cid, "resource": mcp}
    enc = lambda d: urllib.parse.urlencode(d).encode()
    ctype = {"Content-Type": "application/x-www-form-urlencoded"}
    st, _, b = http(pub, "POST", "/token", enc({**form, "code_verifier": secrets.token_urlsafe(48)}), ctype)
    check(st == 400 and json.loads(b)["error"] == "invalid_grant", "cod cu alt code_verifier: invalid_grant")
    st, h, b = http(pub, "POST", "/token", enc({**form, "code_verifier": verifier}), ctype)
    check(st == 400, "codul nu mai merge dupa o incercare gresita (e folosit o singura data)")
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode(q))
    ask = b.decode().split('name=cerere value="')[1].split('"')[0]
    st, h, b = http(phone, "POST", "/authorize", f"cerere={ask}&raspuns=da".encode(), ctype)
    code = urllib.parse.parse_qs(urllib.parse.urlsplit(h["location"]).query)["code"][0]
    st, h, b = http(pub, "POST", "/token", enc({**form, "code": code, "code_verifier": verifier}), ctype)
    tok = json.loads(b)
    check(st == 200 and tok["token_type"] == "Bearer" and tok["expires_in"] == 3600 and tok.get("refresh_token") and h.get("cache-control") == "no-store",
          "codul bun + PKCE: token de acces (1 h) si de reinnoire, fara cache")
    TOKENS.extend([tok["access_token"], tok["refresh_token"], code])
    st, _, b = http(pub, "POST", "/token", enc({**form, "code": code, "code_verifier": verifier}), ctype)
    check(st == 400 and json.loads(b)["error"] == "invalid_grant", "acelasi cod a doua oara: invalid_grant")
    auth = {"Authorization": "Bearer " + tok["access_token"]}

    # 5. MCP with no OS: 503.
    st, h, b = http(pub, "POST", "/mcp", init, auth)
    check(st == 503, f"token bun, niciun OS legat: 503 ({st})")

    # 6. The link: a wrong key, then the right one.
    bad = FakeOs(pub, key)
    check(bad.dial() == 101, "GET /punte: 101")
    word, _ = bad.prove(b"alta-cheie-" + key)
    check(word == "CHEIE" and bad.line(5) is None, "cheie gresita: CHEIE, apoi inchisa")
    st, _, _ = http(pub, "POST", "/mcp", init, auth)
    check(st == 503, "dupa o cheie gresita, locul ramane liber")
    silent = FakeOs(pub, key)
    silent.dial()
    t0 = time.time()
    check(silent.line(30) is not None and silent.line(30) is None and time.time() - t0 < 20, "fara dovada: inchisa in cel mult 15 s")
    os1 = FakeOs(pub, key)
    os1.dial()
    word, good = os1.prove()
    check(word == "RELEU" and good, "cheia buna: RELEU cu dovada buna a releului")
    threading.Thread(target=os1.serve, daemon=True).start()
    time.sleep(0.3)

    # 7. Requests through the link.
    st, h, b = http(pub, "POST", "/mcp", init, {**auth, "MCP-Protocol-Version": "2025-11-25", "Mcp-Method": "initialize", "Cookie": "c=1", "X-Altceva": "nu"})
    head, body = os1.seen[-1]
    hl = head.decode().split("\n")
    check(st == 200 and json.loads(b)["result"]["ecou"] == json.dumps(init) and h.get("content-type") == "application/json", "o cerere MCP ajunge la OS si raspunsul inapoi")
    check(hl[0] == "POST" and "Content-Type: application/json" in hl and "MCP-Protocol-Version: 2025-11-25" in hl and "Mcp-Method: initialize" in hl,
          f"antetele care trec: {hl[:-1]}")
    check(not any(x in head.decode().lower() for x in ("authorization", "bearer", "cookie", "x-altceva")), "Authorization, Cookie si restul NU trec la OS")
    os1.answer = lambda head, body: (202, b"")
    st, h, b = http(pub, "POST", "/mcp", {"jsonrpc": "2.0", "method": "notifications/initialized"}, auth)
    check(st == 202 and b == b"", "202 fara continut trece la fel")
    st, _, _ = http(pub, "POST", "/mcp", b"x" * (1024 * 1024 + 1), {**auth, "Content-Type": "application/json"})
    check(st == 413, "corp peste 1 MiB: 413, nu ajunge la OS")

    # 8. A second OS while the first is alive: 409; the first keeps the place.
    os2 = FakeOs(pub, key)
    check(os2.dial() == 409, "al doilea OS cat primul e viu: 409")
    os1.answer = lambda head, body: (200, b'{"ok":1}')
    st, _, b = http(pub, "POST", "/mcp", init, auth)
    check(st == 200 and b == b'{"ok":1}', "primul OS tine locul")
    time.sleep(5)
    st, _, b = http(pub, "POST", "/mcp", init, auth)
    check(st == 200, "legatura ramane peste ping-uri (ping la 2 s, pong dat)")

    # 9. A slow request: no ping cuts it; one request at a time.
    def slow(head, body):
        time.sleep(6)
        return 200, b'{"incet":1}'
    os1.answer = slow
    out = {}
    th = threading.Thread(target=lambda: out.update(r=http(pub, "POST", "/mcp", init, auth)))
    th.start()
    time.sleep(0.5)
    t0 = time.time()
    st2, _, b2 = http(pub, "POST", "/mcp", init, auth)
    th.join()
    check(out["r"][0] == 200 and out["r"][2] == b'{"incet":1}', "o cerere de 6 s nu e taiata de ping (ping la 2 s)")
    check(st2 == 200 and time.time() - t0 > 4, "a doua cerere asteapta dupa prima (una odata)")

    # 10. The link falls in the middle of a request: 502, not sent again.
    n = len(os1.seen)

    def drop(head, body):
        os1.s.close()
        raise OSError
    os1.answer = drop
    st, _, _ = http(pub, "POST", "/mcp", init, auth)
    check(st == 502 and len(os1.seen) == n + 1, "legatura cazuta in timpul cererii: 502, cererea nu se retrimite")
    time.sleep(0.3)
    st, _, _ = http(pub, "POST", "/mcp", init, auth)
    check(st == 503, "dupa cadere: 503 pana suna OS-ul din nou")

    # 11. A dead OS is replaced by a new proven one.
    dead = FakeOs(pub, key)
    dead.dial()
    dead.prove()   # proven, then silent: never answers a ping
    time.sleep(0.2)
    os3 = FakeOs(pub, key)
    check(os3.dial() == 101, "un OS nou cat cel vechi nu mai raspunde: 101")
    word, good = os3.prove()
    threading.Thread(target=os3.serve, daemon=True).start()
    st, _, _ = http(pub, "POST", "/mcp", init, auth)
    check(word == "RELEU" and good and st == 200, "noul OS dovedit ia locul")

    # 12. Refresh: rotated; the old one dies; a stolen access token of another resource does not exist.
    form = {"grant_type": "refresh_token", "refresh_token": tok["refresh_token"], "client_id": cid}
    st, _, b = http(pub, "POST", "/token", enc(form), ctype)
    new = json.loads(b)
    check(st == 200 and new["refresh_token"] != tok["refresh_token"] and new["access_token"] != tok["access_token"], "reinnoirea: tokenuri noi")
    TOKENS.extend([new["access_token"], new["refresh_token"]])
    st, _, b = http(pub, "POST", "/token", enc(form), ctype)
    check(st == 400 and json.loads(b)["error"] == "invalid_grant", "tokenul de reinnoire vechi nu mai merge (rotit)")
    st, _, b = http(pub, "POST", "/token", enc({**form, "refresh_token": new["refresh_token"], "client_id": "alt-client"}), ctype)
    check(st == 400, "tokenul de reinnoire al altui client: refuzat")
    st, _, _ = http(pub, "POST", "/mcp", init, {"Authorization": "Bearer " + new["access_token"]})
    check(st == 200, "noul token de acces merge")
    st, _, b = http(pub, "POST", "/token", enc({"grant_type": "password", "client_id": cid}), ctype)
    check(st == 400 and json.loads(b)["error"] == "unsupported_grant_type", "alt fel de cerere de token: unsupported_grant_type")


if __name__ == "__main__":
    main()
