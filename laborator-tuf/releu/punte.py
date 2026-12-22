"""C-202 (lab side, P6-TUF-119): the Claude <-> OS bridge in the relay on TUF.

    claude.ai --HTTPS 443 (Funnel)--> relay  POST /mcp (OAuth)  --one request on the link the OS holds--> OS
                                      relay  GET /punte <-- the OS dials out (cyber-punte/1)

Two parts, both off unless the relay is started with `--punte-cheie` and the addresses:

1. The link with the OS (`GET /punte`, `Upgrade: cyber-punte/1`), the form written by the OS session in the hub
   (`integrare/cyber-universe/C-202_legatura_releu.md`, P6-560): ASTEPT <nonce> / OS <nonce> <proof> / RELEU <proof> (or
   CHEIE), then CERERE <n> <head> <body> + bytes, answered RASPUNS <n> <status> <body> + bytes; ping / pong. The place is
   given only after a good proof; a new link never pushes out a proven one that is alive. One request at a time; a request
   cut in the middle is never sent again (it may already be done).

2. Who may send requests: OAuth 2.1 with PKCE (S256), the way claude.ai's custom connectors expect it (only a "Server URL"
   field in claude.ai, 20 Dec 2026): 401 + `WWW-Authenticate: Bearer resource_metadata=...` (RFC 9728), the authorization
   server's metadata (RFC 8414), dynamic client registration (RFC 7591, public clients, only the redirect addresses allowed
   at run time), the token endpoint (RFC 6749, codes for 60 s, access tokens for 1 h, refresh tokens for 30 days, rotated
   at every use), the audience bound to the MCP address (RFC 8707). The consent page ("Da, leaga") is served ONLY on the
   phone port, reached in the tailnet: from the internet nobody can say yes.

Only hashes of tokens and codes are kept (the file `--punte-stare`, outside the hub, mode 600). The log has the time, the
tool name at most (the `Mcp-Name` header), the status and the byte counts: never a body, a key or a token.

Written from scratch from the public specifications (RFC 6749, 7591, 7636, 8414, 8707, 9728; the MCP authorization page,
2025-11-25; Claude's connector authentication page, read 20 Dec 2026). Python stdlib only.
"""
import asyncio
import base64
import hashlib
import hmac
import html
import json
import os
import secrets
import time
import urllib.parse

UPGRADE = "cyber-punte/1"
LABEL_OS = b"cyber-punte/1 os\0"
LABEL_RELAY = b"cyber-punte/1 releu\0"
HEAD_MAX = 16 * 1024            # the head of one request sent to the OS
BODY_MAX = 1024 * 1024          # the body of one request sent to the OS
ANSWER_MAX = 8 * 1024 * 1024    # the body of one answer from the OS
PROOF_WAIT = 15.0               # the OS has this long to prove the key
REQUEST_WAIT = 900.0            # a long copy may take minutes; after this the link is given up
# The headers of claude.ai's request that reach the OS (Authorization and Cookie never do).
PASSED = ("Content-Type", "Accept", "Origin", "MCP-Protocol-Version", "Mcp-Method", "Mcp-Name")

CODE_LIFE = 60
ACCESS_LIFE = 3600
REFRESH_LIFE = 30 * 86400
ASK_LIFE = 600                  # an open consent page
CLIENTS_MAX = 50
PER_MINUTE = 30                 # registrations / token requests from the internet, all together
SCOPES = ["punte", "offline_access"]


def b64url(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def digest(secret):
    return hashlib.sha256(secret.encode()).hexdigest()


def proof(label, key, relay_nonce, os_nonce):
    return hmac.new(key, label + relay_nonce + os_nonce, hashlib.sha256).digest()


def load_key(path):
    """The key out of `punte.cheie`: 32-256 visible characters, the spaces at the ends dropped (as the OS reads it)."""
    with open(path, "rb") as f:
        key = f.read().strip()
    if not (32 <= len(key) <= 256) or any(not 0x21 <= b < 0x7F for b in key):
        raise SystemExit("punte: cheia trebuie sa aiba 32-256 de caractere vizibile")
    return key


def response(status, body=b"", kind=None, extra=()):
    """The bytes of one whole HTTP answer, the connection closed after it."""
    if isinstance(body, (dict, list)):
        body, kind = json.dumps(body).encode(), "application/json"
    elif isinstance(body, str):
        body = body.encode()
    head = [f"HTTP/1.1 {status}", f"Content-Length: {len(body)}", "Connection: close"]
    if kind:
        head.append(f"Content-Type: {kind}")
    head += list(extra)
    return ("\r\n".join(head) + "\r\n\r\n").encode() + body


async def send(writer, data):
    writer.write(data)
    try:
        await writer.drain()
    except ConnectionError:
        pass
    try:
        writer.close()
    except Exception:
        pass


async def read_body(reader, head, limit):
    """The request's body (Content-Length or chunked); None when too large or broken."""
    try:
        if "chunked" in head.get("transfer-encoding", "").lower():
            out = b""
            while True:
                size = int((await asyncio.wait_for(reader.readline(), 30)).split(b";")[0].strip() or b"x", 16)
                if size == 0:
                    await asyncio.wait_for(reader.readline(), 30)
                    return out
                if len(out) + size > limit:
                    return None
                out += await asyncio.wait_for(reader.readexactly(size), 60)
                await asyncio.wait_for(reader.readline(), 30)
        n = int(head.get("content-length", "0") or "0")
        if n < 0 or n > limit:
            return None
        return await asyncio.wait_for(reader.readexactly(n), 60) if n else b""
    except (ValueError, asyncio.TimeoutError, asyncio.IncompleteReadError, ConnectionError):
        return None


class Link:
    """The one proven OS on the bridge."""

    def __init__(self, reader, writer, bridge):
        self.reader, self.writer, self.bridge = reader, writer, bridge
        self.since = time.monotonic()
        self.lock = asyncio.Lock()
        self.pong = asyncio.Event()
        self.waiting = None           # (number, future) of the request on its way
        self.closed = asyncio.Event()
        self.tasks = []

    def send(self, data):
        self.writer.write(data)

    @property
    def busy(self):
        return self.waiting is not None

    async def alive(self, wait):
        if self.closed.is_set():
            return False
        if self.busy:
            return True               # the OS answers no ping while it works
        self.pong.clear()
        self.send(b"ping\n")
        try:
            await asyncio.wait_for(self.pong.wait(), wait)
            return True
        except asyncio.TimeoutError:
            return not self.closed.is_set() and self.busy

    async def read_loop(self):
        why = "inchisa de OS"
        try:
            while True:
                line = await self.reader.readline()
                if not line:
                    break
                if len(line) > 200 or not line.endswith(b"\n"):
                    why = "rand prea lung de la OS"
                    break
                words = line.strip().split(b" ")
                if words == [b"pong"]:
                    self.pong.set()
                elif words == [b"ping"]:
                    self.send(b"pong\n")
                elif words[0] == b"RASPUNS" and len(words) == 4:
                    try:
                        number, status, size = int(words[1]), int(words[2]), int(words[3])
                    except ValueError:
                        why = "RASPUNS stricat"
                        break
                    if not self.waiting or number != self.waiting[0] or not 100 <= status <= 599 or not 0 <= size <= ANSWER_MAX:
                        why = "RASPUNS neasteptat"
                        break
                    body = await self.reader.readexactly(size)
                    fut = self.waiting[1]
                    if not fut.done():
                        fut.set_result((status, body))
                else:
                    pass              # a word of a newer OS: nothing to do
        except (ConnectionError, asyncio.IncompleteReadError):
            why = "legatura cazuta"
        self.end(why)

    async def ping_loop(self):
        try:
            while not self.closed.is_set():
                await asyncio.sleep(self.bridge.ping)
                if self.busy or self.closed.is_set():
                    continue
                if not await self.alive(self.bridge.no_pong):
                    self.end(f"cazuta (fara pong {self.bridge.no_pong:g} s)")
                    return
        except asyncio.CancelledError:
            pass

    async def request(self, head, body):
        """One request -> (status, body). Raises ConnectionError when the link goes in the middle."""
        async with self.lock:
            if self.closed.is_set():
                raise ConnectionError("legatura inchisa")
            self.bridge.number += 1
            number = self.bridge.number
            fut = asyncio.get_running_loop().create_future()
            self.waiting = (number, fut)
            try:
                self.send(b"CERERE %d %d %d\n" % (number, len(head), len(body)) + head + body)
                await self.writer.drain()
                gone = asyncio.ensure_future(self.closed.wait())
                done, _ = await asyncio.wait({fut, gone}, timeout=REQUEST_WAIT, return_when=asyncio.FIRST_COMPLETED)
                gone.cancel()
                if fut in done:
                    return fut.result()
                if not self.closed.is_set():
                    self.end(f"fara RASPUNS in {REQUEST_WAIT:g} s")
                raise ConnectionError("legatura cazuta in timpul cererii")
            finally:
                self.waiting = None

    def end(self, why):
        if self.closed.is_set():
            return
        self.closed.set()
        if self.bridge.link is self:
            self.bridge.link = None
        if self.waiting and not self.waiting[1].done():
            self.waiting[1].set_exception(ConnectionError(why))
        for t in self.tasks:
            if t is not asyncio.current_task():
                t.cancel()
        self.bridge.log(f"punte: OS-ul {why} dupa {time.monotonic() - self.since:.0f} s")
        try:
            self.writer.close()
        except Exception:
            pass


class OAuth:
    """The authorization server and the token check of the MCP address."""

    def __init__(self, public, consent_url, redirects, state_path, log, dispatcher=False):
        self.public = public.rstrip("/")
        self.mcp = self.public + "/mcp"
        # Each protected address (RFC 9728) and its name; a token is good only for the one it was given for.
        self.resources = {self.mcp: "Cyber Universe OS (puntea)"}
        if dispatcher:  # C-207: the Dispatcher's read-only tools, same authorization server
            self.resources[self.public + "/dispecer"] = "Dispecerul proiectului (doar citire)"
            # C-208: the commands are a separate resource, so a read token can never send a message
            self.resources[self.public + "/dispecer-comenzi"] = "Dispecerul (comenzi)"
        self.consent_url = consent_url
        self.redirects = set(redirects)
        self.path = state_path
        self.log = log
        self.codes = {}               # digest -> grant, in memory only
        self.asks = {}                # id -> open consent page
        self.window = []              # times of internet calls to /register and /token
        self.state = {"clients": {}, "access": {}, "refresh": {}}
        if state_path and os.path.exists(state_path):
            with open(state_path) as f:
                self.state.update(json.load(f))

    def save(self):
        now = time.time()
        for kind in ("access", "refresh"):
            self.state[kind] = {k: v for k, v in self.state[kind].items() if v["exp"] > now}
        if not self.path:
            return
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        tmp = self.path + ".nou"
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f:
            json.dump(self.state, f)
        os.replace(tmp, self.path)

    def too_many(self):
        now = time.monotonic()
        self.window = [t for t in self.window if now - t < 60]
        if len(self.window) >= PER_MINUTE:
            return True
        self.window.append(now)
        return False

    # ---- metadata ---------------------------------------------------------------------------------------------

    def resource_metadata(self, resource=None):
        resource = resource or self.mcp
        return {"resource": resource, "authorization_servers": [self.public], "scopes_supported": SCOPES,
                "bearer_methods_supported": ["header"], "resource_name": self.resources[resource]}

    def server_metadata(self):
        return {"issuer": self.public, "authorization_endpoint": self.consent_url,
                "token_endpoint": self.public + "/token", "registration_endpoint": self.public + "/register",
                "response_types_supported": ["code"], "grant_types_supported": ["authorization_code", "refresh_token"],
                "code_challenge_methods_supported": ["S256"], "token_endpoint_auth_methods_supported": ["none"],
                "scopes_supported": SCOPES}

    def challenge(self, error=None, resource=None):
        path = (resource or self.mcp)[len(self.public):]
        words = f'Bearer resource_metadata="{self.public}/.well-known/oauth-protected-resource{path}"'
        if error:
            words += f', error="{error}"'
        return f"WWW-Authenticate: {words}"

    # ---- the token of an MCP request --------------------------------------------------------------------------

    def check(self, head, resource=None):
        """-> (client id or None, error word for WWW-Authenticate or None)."""
        auth = head.get("authorization", "")
        if not auth:
            return None, None
        kind, _, token = auth.partition(" ")
        if kind.lower() != "bearer" or not token.strip():
            return None, "invalid_request"
        grant = self.state["access"].get(digest(token.strip()))
        if not grant or grant["exp"] <= time.time() or grant["resource"] != (resource or self.mcp):
            return None, "invalid_token"
        return grant["client"], None

    # ---- registration (RFC 7591) ------------------------------------------------------------------------------

    def register(self, body):
        if self.too_many():
            return 429, {"error": "slow_down"}
        try:
            req = json.loads(body)
            uris = req["redirect_uris"]
            assert isinstance(uris, list) and uris and all(isinstance(u, str) for u in uris)
        except (ValueError, KeyError, AssertionError, TypeError):
            return 400, {"error": "invalid_client_metadata", "error_description": "redirect_uris lipseste"}
        if any(u not in self.redirects for u in uris):
            self.log("punte: inregistrare refuzata (adresa de intoarcere nepermisa)")
            return 400, {"error": "invalid_redirect_uri"}
        method = req.get("token_endpoint_auth_method", "none")
        if method != "none":
            return 400, {"error": "invalid_client_metadata", "error_description": "doar clienti publici (none)"}
        name = str(req.get("client_name", ""))[:100]
        clients = self.state["clients"]
        if len(clients) >= CLIENTS_MAX:
            used = {g["client"] for kind in ("access", "refresh") for g in self.state[kind].values()}
            idle = sorted((c["created"], cid) for cid, c in clients.items() if cid not in used)
            if not idle:
                return 503, {"error": "temporarily_unavailable"}
            del clients[idle[0][1]]
        cid = "punte-" + secrets.token_urlsafe(18)
        now = int(time.time())
        clients[cid] = {"redirect_uris": uris, "name": name, "created": now}
        self.save()
        self.log(f"punte: client inregistrat ({len(clients)} acum)")
        return 201, {"client_id": cid, "client_id_issued_at": now, "redirect_uris": uris, "client_name": name,
                     "token_endpoint_auth_method": "none", "grant_types": ["authorization_code", "refresh_token"],
                     "response_types": ["code"]}

    # ---- the consent page (phone port only) -------------------------------------------------------------------

    def ask(self, query):
        """GET /authorize -> (status, body, extra headers)."""
        q = {k: v[0] for k, v in urllib.parse.parse_qs(query, keep_blank_values=True).items()}
        client = self.state["clients"].get(q.get("client_id", ""))
        redirect = q.get("redirect_uri", "")
        if not client or redirect not in client["redirect_uris"]:
            return 400, page("Cerere necunoscuta", "<p>Clientul sau adresa de intoarcere nu sunt cunoscute. Nimic nu s-a dat.</p>"), ()
        state = q.get("state", "")

        def back(error):
            return 302, b"", (f"Location: {join(redirect, error=error, state=state, iss=self.public)}",)
        challenge = q.get("code_challenge", "")
        if q.get("response_type") != "code" or q.get("code_challenge_method") != "S256" \
                or not 43 <= len(challenge) <= 128 or any(c not in URLSAFE for c in challenge):
            return back("invalid_request")
        resource = q.get("resource", self.mcp)
        if resource not in self.resources:
            return back("invalid_target")
        now = time.monotonic()
        self.asks = {k: v for k, v in self.asks.items() if v["exp"] > now}
        if len(self.asks) > 20:
            return back("temporarily_unavailable")
        ask_id = secrets.token_urlsafe(24)
        self.asks[ask_id] = {"client": q["client_id"], "redirect": redirect, "state": state, "challenge": challenge,
                             "scope": q.get("scope", ""), "resource": resource, "exp": now + ASK_LIFE}
        name = html.escape(client["name"] or "(fara nume)")
        where = html.escape(urllib.parse.urlsplit(redirect).netloc)
        if resource == self.mcp:
            what = "<b>puntea OS-ului</b> (uneltele din OS: citire, scriere doar sub <code>/disk/punte</code>)"
        elif resource.endswith("/dispecer-comenzi"):
            what = (f"<b>{html.escape(self.resources[resource])}</b> (scrie mesaje în <code>posta/</code> din hub și trezește "
                    "sesiunile; doar pentru centru; nu schimbă cod și nu aprobă nimic)")
        else:
            what = f"<b>{html.escape(self.resources[resource])}</b> (starea proiectului; nu scrie nimic)"
        body = (f"<p>Un client cere acces la {what}.</p><p>Clientul: <b>{name}</b><br>Se intoarce la: <b>{where}</b></p>"
                f"<p>Dati „Da” doar daca tocmai ati legat conectorul in claude.ai.</p>"
                f"<form method=post action=\"/authorize\"><input type=hidden name=cerere value=\"{ask_id}\">"
                f"<button name=raspuns value=da>Da, leaga</button> <button name=raspuns value=nu>Nu</button></form>")
        return 200, page("Puntea Claude - OS", body), (form_policy(redirect),)

    def answer(self, body):
        """POST /authorize from the consent page."""
        f = {k: v[0] for k, v in urllib.parse.parse_qs(body.decode("latin-1")).items()}
        ask = self.asks.pop(f.get("cerere", ""), None)
        if not ask or ask["exp"] <= time.monotonic():
            return 400, page("Cerere expirata", "<p>Cererea a expirat. Legati din nou conectorul din claude.ai.</p>"), ()
        if f.get("raspuns") != "da":
            self.log("punte: accesul refuzat pe pagina de acord")
            return 302, b"", (f"Location: {join(ask['redirect'], error='access_denied', state=ask['state'], iss=self.public)}",)
        code = secrets.token_urlsafe(32)
        self.codes = {k: v for k, v in self.codes.items() if v["exp"] > time.time()}
        self.codes[digest(code)] = {"client": ask["client"], "redirect": ask["redirect"], "challenge": ask["challenge"],
                                    "scope": ask["scope"], "resource": ask["resource"], "exp": time.time() + CODE_LIFE}
        self.log("punte: acces dat pe pagina de acord (cod pentru 60 s)")
        return 302, b"", (f"Location: {join(ask['redirect'], code=code, state=ask['state'], iss=self.public)}",)

    # ---- the token endpoint (RFC 6749 section 3.2) ------------------------------------------------------------

    def token(self, body):
        if self.too_many():
            return 429, {"error": "slow_down"}
        f = {k: v[0] for k, v in urllib.parse.parse_qs(body.decode("latin-1")).items()}
        kind = f.get("grant_type")
        client = f.get("client_id", "")
        if f.get("resource", self.mcp) not in self.resources:
            return 400, {"error": "invalid_target"}
        if kind == "authorization_code":
            grant = self.codes.pop(digest(f.get("code", "")), None)
            if not grant or grant["exp"] <= time.time() or grant["client"] != client or grant["redirect"] != f.get("redirect_uri"):
                self.log("punte: cod refuzat")
                return 400, {"error": "invalid_grant"}
            verifier = f.get("code_verifier", "")
            if not 43 <= len(verifier) <= 128 or not hmac.compare_digest(
                    b64url(hashlib.sha256(verifier.encode()).digest()), grant["challenge"]):
                self.log("punte: cod refuzat (PKCE)")
                return 400, {"error": "invalid_grant"}
            scope, resource = grant["scope"], grant.get("resource", self.mcp)
        elif kind == "refresh_token":
            # Checked before it is used up: someone else's client id must not burn the real client's refresh token.
            old = self.state["refresh"].get(digest(f.get("refresh_token", "")))
            if not old or old["exp"] <= time.time() or old["client"] != client:
                self.log("punte: reinnoire refuzata")
                return 400, {"error": "invalid_grant"}
            scope, resource = old["scope"], old.get("resource", self.mcp)
            if f.get("resource", resource) != resource:  # refused before it is used up, like a wrong client id
                return 400, {"error": "invalid_target"}
            del self.state["refresh"][digest(f.get("refresh_token", ""))]
        else:
            return 400, {"error": "unsupported_grant_type"}
        if client not in self.state["clients"]:
            return 400, {"error": "invalid_client"}
        if f.get("resource", resource) != resource:  # a token is only ever for the address it was granted for
            return 400, {"error": "invalid_target"}
        access, refresh, now = secrets.token_urlsafe(32), secrets.token_urlsafe(32), time.time()
        self.state["access"][digest(access)] = {"client": client, "exp": now + ACCESS_LIFE, "resource": resource}
        self.state["refresh"][digest(refresh)] = {"client": client, "exp": now + REFRESH_LIFE, "scope": scope, "resource": resource}
        self.save()
        self.log(f"punte: token dat ({'cod' if kind == 'authorization_code' else 'reinnoire'})")
        out = {"access_token": access, "token_type": "Bearer", "expires_in": ACCESS_LIFE, "refresh_token": refresh}
        if scope:
            out["scope"] = scope
        return 200, out


URLSAFE = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")


def join(base, **params):
    params = {k: v for k, v in params.items() if v}
    return base + ("&" if "?" in base else "?") + urllib.parse.urlencode(params)


def page(title, body):
    return ("<!doctype html><meta charset=utf-8><meta name=viewport content=\"width=device-width\">"
            f"<title>{title}</title><style>body{{font:17px sans-serif;max-width:34em;margin:2em auto;padding:0 1em}}"
            "button{font-size:18px;padding:.5em 1.2em;margin:.3em}</style>"
            f"<h1>{title}</h1>{body}").encode()


PAGE_CSP = "Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'"
PAGE_HEADERS = ("Cache-Control: no-store", "X-Frame-Options: DENY", "Referrer-Policy: no-referrer")


def form_policy(redirect):
    """The consent form posts to us, and we answer with a redirect to the client. Browsers apply form-action to that
    redirect too, so the client's origin must be allowed, or "Da" silently does nothing (seen 22 Dec on a phone)."""
    parts = urllib.parse.urlsplit(redirect)
    return f"{PAGE_CSP}; form-action 'self' {parts.scheme}://{parts.netloc}"


class Bridge:
    """Everything of C-202 in the relay: the /punte link, the OAuth endpoints, /mcp and the consent page."""

    def __init__(self, key, oauth, log, ping=25.0, no_pong=20.0, take_wait=5.0, dispatcher=None):
        self.key, self.oauth, self.log = key, oauth, log
        self.dispatcher = dispatcher  # C-207: the module mcp_dispecer, or None
        self.ping, self.no_pong, self.take_wait = ping, no_pong, take_wait
        self.link = None
        self.number = 0

    PUBLIC = ("/punte", "/mcp", "/token", "/register", "/.well-known/oauth-protected-resource",
              "/.well-known/oauth-protected-resource/mcp", "/.well-known/oauth-authorization-server",
              "/dispecer", "/.well-known/oauth-protected-resource/dispecer",
              "/dispecer-comenzi", "/.well-known/oauth-protected-resource/dispecer-comenzi")
    DISPATCH = {"/dispecer": ("dispecer", "answer"), "/dispecer-comenzi": ("dispecer-comenzi", "answer_commands")}

    # ---- the public port (Funnel) -----------------------------------------------------------------------------

    async def on_public(self, reader, writer, method, path, head):
        if path == "/punte":
            return await self.on_link(reader, writer, method, head)
        if path in ("/.well-known/oauth-protected-resource", "/.well-known/oauth-protected-resource/mcp"):
            return await send(writer, response("200 OK", self.oauth.resource_metadata()))
        if path == "/.well-known/oauth-authorization-server":
            return await send(writer, response("200 OK", self.oauth.server_metadata()))
        if path in ("/register", "/token"):
            if method != "POST":
                return await send(writer, response("405 Method Not Allowed", extra=("Allow: POST",)))
            body = await read_body(reader, head, 16 * 1024)
            if body is None:
                return await send(writer, response("413 Payload Too Large"))
            status, out = self.oauth.register(body) if path == "/register" else self.oauth.token(body)
            return await send(writer, response(STATUS.get(status, f"{status} Error"), out,
                                               extra=("Cache-Control: no-store", "Pragma: no-cache")))
        if path == "/mcp":
            return await self.on_mcp(reader, writer, method, head)
        if self.dispatcher is None:
            return await send(writer, response("404 Not Found"))
        prefix = "/.well-known/oauth-protected-resource"
        if path.startswith(prefix + "/") and path[len(prefix):] in self.DISPATCH:
            return await send(writer, response("200 OK", self.oauth.resource_metadata(self.oauth.public + path[len(prefix):])))
        if path in self.DISPATCH:
            return await self.on_dispatcher(reader, writer, method, head, path)
        return await send(writer, response("404 Not Found"))

    async def on_dispatcher(self, reader, writer, method, head, path="/dispecer"):
        """C-207 / C-208: the Dispatcher, answered here on TUF (nothing goes to the OS). `/dispecer` only reads;
        `/dispecer-comenzi` writes only to posta/ in the hub, behind its own token."""
        t0 = time.monotonic()
        name, fn = self.DISPATCH[path]
        resource = self.oauth.public + path
        client, error = self.oauth.check(head, resource)
        if client is None:
            self.log(f"{name}: fara token bun: 401")
            return await send(writer, response("401 Unauthorized", {"error": error or "invalid_request"},
                                               extra=(self.oauth.challenge(error, resource),)))
        if method != "POST":
            return await send(writer, response("405 Method Not Allowed", extra=("Allow: POST",)))
        body = await read_body(reader, head, 64 * 1024)
        if body is None:
            return await send(writer, response("413 Payload Too Large"))
        status, out = await getattr(self.dispatcher, fn)(head, body)
        what = head.get("mcp-name", "")[:40] or head.get("mcp-method", "")[:40] or "?"
        self.log(f"{name}: {what}: {status}, {time.monotonic() - t0:.1f} s")
        return await send(writer, response(STATUS.get(status, f"{status} Raspuns"), out if out is not None else b""))

    async def on_mcp(self, reader, writer, method, head):
        t0 = time.monotonic()
        client, error = self.oauth.check(head)
        if client is None:
            self.log(f"punte: /mcp fara token bun: 401")
            return await send(writer, response("401 Unauthorized", {"error": error or "invalid_request"},
                                               extra=(self.oauth.challenge(error),)))
        body = await read_body(reader, head, BODY_MAX)
        if body is None:
            self.log("punte: /mcp prea mare: 413")
            return await send(writer, response("413 Payload Too Large"))
        tool = head.get("mcp-name", "")[:40] or head.get("mcp-method", "")[:40] or method
        link = self.link
        if link is None or link.closed.is_set():
            self.log(f"punte: {tool}: niciun OS legat: 503")
            return await send(writer, response("503 Service Unavailable", {"error": "OS-ul nu e legat"},
                                               extra=("Retry-After: 30",)))
        lines = [method] + [f"{name}: {head[name.lower()]}" for name in PASSED if name.lower() in head]
        req_head = "".join(l.replace("\n", " ").replace("\r", " ") + "\n" for l in lines).encode("latin-1")
        if len(req_head) > HEAD_MAX:
            return await send(writer, response("431 Request Header Fields Too Large"))
        try:
            status, out = await link.request(req_head, body)
        except ConnectionError:
            self.log(f"punte: {tool}: legatura cazuta in timpul cererii: 502 (nu se retrimite)")
            return await send(writer, response("502 Bad Gateway", {"error": "legatura cu OS-ul a cazut"}))
        self.log(f"punte: {tool}: {status}, {len(body)} octeti in, {len(out)} octeti inapoi, {time.monotonic() - t0:.1f} s")
        return await send(writer, response(STATUS.get(status, f"{status} Raspuns"), out,
                                           "application/json" if out else None))

    async def on_link(self, reader, writer, method, head):
        if method != "GET" or head.get("upgrade", "").lower() != UPGRADE or "upgrade" not in head.get("connection", "").lower():
            self.log("punte: GET /punte fara Upgrade: cyber-punte/1: 426")
            return await send(writer, response("426 Upgrade Required", "Upgrade: cyber-punte/1\n"))
        old = self.link
        if old is not None and await old.alive(self.take_wait):
            self.log("punte: GET /punte, un OS dovedit tine locul: 409")
            return await send(writer, response("409 Conflict", "alt OS tine locul\n"))
        mine = secrets.token_bytes(32)
        writer.write(f"HTTP/1.1 101 Switching Protocols\r\nUpgrade: {UPGRADE}\r\nConnection: Upgrade\r\n\r\n".encode()
                     + b"ASTEPT " + mine.hex().encode() + b"\n")
        try:
            await writer.drain()
            line = await asyncio.wait_for(reader.readline(), PROOF_WAIT)
        except (asyncio.TimeoutError, ConnectionError, ValueError, asyncio.LimitOverrunError):
            self.log(f"punte: fara dovada in {PROOF_WAIT:g} s, inchisa")
            return await send(writer, b"")
        words = line.strip().split(b" ")
        try:
            ok = len(words) == 3 and words[0] == b"OS" and len(words[1]) == 64 and len(words[2]) == 64
            theirs, given = (bytes.fromhex(words[1].decode()), bytes.fromhex(words[2].decode())) if ok else (b"", b"")
        except ValueError:
            ok = False
        if not ok or not hmac.compare_digest(given, proof(LABEL_OS, self.key, mine, theirs)):
            self.log("punte: dovada OS-ului gresita: CHEIE, inchisa")
            return await send(writer, b"CHEIE\n")
        old = self.link
        if old is not None:
            if await old.alive(self.take_wait):
                self.log("punte: un OS dovedit tine deja locul: a doua legatura inchisa")
                return await send(writer, b"")
            old.end("inlocuita de o legatura noua dovedita")
        # The place first, then RELEU: once the OS reads it, every request goes to this link.
        link = Link(reader, writer, self)
        self.link = link
        writer.write(b"RELEU " + proof(LABEL_RELAY, self.key, mine, theirs).hex().encode() + b"\n")
        self.log("punte: OS-ul legat si dovedit")
        link.tasks = [asyncio.create_task(link.read_loop()), asyncio.create_task(link.ping_loop())]
        await link.closed.wait()

    # ---- the phone port (tailnet only): the consent page -------------------------------------------------------

    async def on_consent(self, reader, writer, method, target, head):
        if method == "GET":
            status, body, extra = self.oauth.ask(urllib.parse.urlsplit(target).query)
        elif method == "POST":
            data = await read_body(reader, head, 4096)
            if data is None:
                return await send(writer, response("413 Payload Too Large"))
            status, body, extra = self.oauth.answer(data)
        else:
            return await send(writer, response("405 Method Not Allowed", extra=("Allow: GET, POST",)))
        kind = "text/html; charset=utf-8" if body else None
        if not any(e.startswith("Content-Security-Policy:") for e in extra):
            extra = (PAGE_CSP + "; form-action 'none'",) + tuple(extra)
        await send(writer, response(STATUS.get(status, f"{status} Error"), body, kind, PAGE_HEADERS + tuple(extra)))


STATUS = {200: "200 OK", 201: "201 Created", 202: "202 Accepted", 204: "204 No Content", 302: "302 Found",
          400: "400 Bad Request", 401: "401 Unauthorized", 403: "403 Forbidden", 404: "404 Not Found",
          405: "405 Method Not Allowed", 409: "409 Conflict", 413: "413 Payload Too Large", 429: "429 Too Many Requests",
          500: "500 Internal Server Error", 503: "503 Service Unavailable"}
