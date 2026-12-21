#!/usr/bin/env python3
"""The joint probe of the Claude <-> OS bridge (C-202, P6-TUF-120): the REAL relay (releu.py with the bridge), a small TLS front
with the OS repository's test certificate (tls/tests/data, test.cyber.local), the REAL Cyber Universe OS in QEMU (the `punte-tine`
scenario of P6-562: the kernel only starts the bridge and holds it) and a pretend claude.ai that goes the whole OAuth way and
then calls the tools through /mcp: stare, listeaza, citeste, then scrie and copiaza.

    laborator-tuf/releu/proba-impreuna.py [--repo ~/proiecte/cyber-universe] [--secunde 180]   (run tools/build.sh there first)

Everything stays on this computer: random free ports on 127.0.0.1 (QEMU reaches the host as 10.0.2.2), a probe key made here
(a temporary file, never in the hub or the repo), a temporary OAuth state file. QEMU runs under the lab's port lock.
Prints one line per check; exit code 0 = all passed.
"""
import argparse
import base64
import hashlib
import importlib.util
import json
import os
import secrets
import socket
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("proba_punte", os.path.join(HERE, "proba-punte.py"))
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)
check, http, free_port, CALLBACK = pp.check, pp.http, pp.free_port, pp.CALLBACK
VERSION, MODERN = "2025-11-25", "2026-07-28"
LOCK = os.path.expanduser("~/laborator-ci/lucru/locks/ports.lock")


def tls_front(port, target, data):
    """TLS 1.3 on 127.0.0.1:port with the test certificate; every connection goes on, as plain bytes, to 127.0.0.1:target."""
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    ctx.load_cert_chain(os.path.join(data, "ec.pem"), os.path.join(data, "ec.key"))
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", port))
    srv.listen(8)
    seen = {"tls": 0}

    def pump(a, b):
        try:
            while True:
                d = a.recv(65536)
                if not d:
                    break
                b.sendall(d)
        except OSError:
            pass
        for s in (a, b):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

    def one(raw):
        try:
            raw.settimeout(20)
            conn = ctx.wrap_socket(raw, server_side=True)
            conn.settimeout(None)
            seen["tls"] += 1
            up = socket.create_connection(("127.0.0.1", target), timeout=10)
            up.settimeout(None)
        except (OSError, ssl.SSLError):
            raw.close()
            return
        threading.Thread(target=pump, args=(up, conn), daemon=True).start()
        pump(conn, up)

    def accept():
        while True:
            c, _ = srv.accept()
            threading.Thread(target=one, args=(c,), daemon=True).start()

    threading.Thread(target=accept, daemon=True).start()
    return seen


def oauth(pub, phone, mcp):
    """claude.ai's way in: registration, the consent page (answered "Da" here), the code for tokens. -> the access token."""
    st, _, b = http(pub, "POST", "/register", {"redirect_uris": [CALLBACK], "client_name": "Claude (proba)", "token_endpoint_auth_method": "none",
                                               "grant_types": ["authorization_code", "refresh_token"]})
    cid = json.loads(b).get("client_id", "")
    check(st == 201 and cid, "inregistrarea claude.ai de proba")
    verifier = secrets.token_urlsafe(48)
    chal = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    q = {"response_type": "code", "client_id": cid, "redirect_uri": CALLBACK, "code_challenge": chal, "code_challenge_method": "S256",
         "state": "impreuna", "resource": mcp, "scope": "punte offline_access"}
    form_type = {"Content-Type": "application/x-www-form-urlencoded"}
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode(q))
    ask = b.decode().split('name=cerere value="')[1].split('"')[0]
    st, h, b = http(phone, "POST", "/authorize", f"cerere={ask}&raspuns=da".encode(), form_type)
    code = urllib.parse.parse_qs(urllib.parse.urlsplit(h.get("location", "")).query).get("code", [""])[0]
    check(st == 302 and code, "„Da” pe pagina de acord: codul")
    st, _, b = http(pub, "POST", "/token", urllib.parse.urlencode({"grant_type": "authorization_code", "code": code, "redirect_uri": CALLBACK,
                                                                     "client_id": cid, "resource": mcp, "code_verifier": verifier}).encode(), form_type)
    tok = json.loads(b)
    check(st == 200 and tok.get("access_token"), "tokenul de acces")
    return tok.get("access_token", ""), tok.get("refresh_token", "")


class Claude:
    """The pretend claude.ai on /mcp (plain HTTP to the relay's public port, as Funnel hands it on). version: the 2025-11-25
    revision (opened by `initialize`, only MCP-Protocol-Version after it) or 2026-07-28 (every request names its version in
    `_meta` and in the headers, with Mcp-Method and, for a tool, Mcp-Name)."""

    def __init__(self, pub, token, version=VERSION, method_header=False):
        self.pub, self.token, self.n, self.version, self.method_header = pub, token, 0, version, method_header

    def call(self, method, params=None, note=False):
        self.n += 1
        msg = {"jsonrpc": "2.0", "method": method}
        if not note:
            msg["id"] = self.n
        h = {"Authorization": "Bearer " + self.token, "Accept": "application/json, text/event-stream"}
        if method != "initialize":
            h["MCP-Protocol-Version"] = self.version
        if self.method_header and self.version != MODERN:
            h["Mcp-Method"] = method  # a 2025-11-25 client that also sends the newer header (P6-563)
        if self.version == MODERN:
            params = {**(params or {}), "_meta": {"io.modelcontextprotocol/protocolVersion": MODERN, "io.modelcontextprotocol/clientCapabilities": {}}}
            h["Mcp-Method"] = method
            if method == "tools/call":
                h["Mcp-Name"] = params["name"]
        if params is not None:
            msg["params"] = params
        st, hh, b = http(self.pub, "POST", "/mcp", msg, h)
        try:
            return st, json.loads(b) if b else None
        except ValueError:
            return st, None

    def tool(self, name, **args):
        st, r = self.call("tools/call", {"name": name, "arguments": args})
        res = (r or {}).get("result") or {}
        texts = [c.get("text", "") for c in res.get("content", [])]
        return st == 200 and not res.get("isError", True), ("\n".join(texts) if texts else str(r))[:160]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=os.path.expanduser("~/proiecte/cyber-universe"))
    ap.add_argument("--secunde", type=int, default=180)
    ap.add_argument("--cu-semn", action="store_true", help="telecomanda.releu cu un semn (<nume>:<port>/<semn>), ca pe TUF (P6-567)")
    ap.add_argument("--mcp-method", action="store_true", help="si un client 2025-11-25 care trimite Mcp-Method (OS-ul de la 8cab6ee, P6-563)")
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    if not os.path.exists(os.path.join(repo, "build", "cyber-universe.iso")):
        sys.exit(f"proba-impreuna: lipseste {repo}/build/cyber-universe.iso (tools/build.sh intai)")
    work = tempfile.mkdtemp(prefix="proba-impreuna-")
    key = secrets.token_hex(32)
    keyfile = os.path.join(work, "punte.cheie")
    with open(keyfile, "w") as f:
        f.write(key + "\n")
    os.chmod(keyfile, 0o600)
    pub, phone, front = free_port(), free_port(), free_port()
    public = "https://proba-impreuna.exemplu"
    mcp = public + "/mcp"
    relay = subprocess.Popen([sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(pub), "--telefon-port", str(phone),
                              "--jurnal", os.path.join(work, "jurnal.txt"), "--punte-cheie", keyfile, "--punte-public", public,
                              "--punte-acord", f"https://proba-impreuna.tailnet:{phone}/authorize", "--punte-stare", os.path.join(work, "stare.json")],
                             stdout=subprocess.DEVNULL, stderr=open(os.path.join(work, "releu.err"), "w"))
    qemu = None
    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", pub), timeout=1).close()
                break
            except OSError:
                time.sleep(0.1)
        seen = tls_front(front, pub, os.path.join(repo, "tls", "tests", "data"))
        token, refresh = oauth(pub, phone, mcp)
        claude = Claude(pub, token)
        st, _ = claude.call("initialize", {"protocolVersion": VERSION, "capabilities": {}, "clientInfo": {"name": "proba", "version": "1"}})
        check(st == 503, f"inainte de OS: 503 ({st})")

        os.makedirs(os.path.dirname(LOCK), exist_ok=True)
        env = {**os.environ, "PUNTE_RELEU": f"test.cyber.local:{front}{'/' + secrets.token_urlsafe(24) if a.cu_semn else ''} 10.0.2.2", "PUNTE_CHEIE": keyfile, "PUNTE_SECUNDE": str(a.secunde)}
        out = open(os.path.join(work, "test.out"), "w")
        print(f"proba-impreuna: pornesc OS-ul in QEMU (punte-tine, {a.secunde} s)", flush=True)
        qemu = subprocess.Popen(["flock", LOCK, os.path.join(repo, "tools", "test.sh"), "punte-tine"], cwd=repo, env=env,
                                stdout=out, stderr=subprocess.STDOUT)
        t0, st = time.time(), 503
        # 4 s apart: below the relay's 30 internet calls a minute.
        while time.time() - t0 < 600 and qemu.poll() is None:
            st, r = claude.call("initialize", {"protocolVersion": VERSION, "capabilities": {}, "clientInfo": {"name": "proba", "version": "1"}})
            if st != 503:
                break
            time.sleep(4)
        linked = time.time()
        info = ((r or {}).get("result") or {}).get("serverInfo", {})
        check(st == 200 and seen["tls"] >= 1, f"OS-ul adevarat s-a legat prin TLS; initialize: {st} {info.get('name', '')} {info.get('version', '')}")
        st, _ = claude.call("notifications/initialized", note=True)
        check(st == 202, f"notifications/initialized: {st}")
        st, r = claude.call("tools/list")
        names = [t["name"] for t in ((r or {}).get("result") or {}).get("tools", [])]
        check(st == 200 and len(names) == 6, f"tools/list: {names}")
        for name, args in [("stare", {}), ("listeaza", {"cale": "/disk/raport"}), ("scrie", {"cale": "/disk/punte/impreuna.txt", "text": "scris prin releu\n"}),
                           ("citeste", {"cale": "/disk/punte/impreuna.txt"}),
                           ("copiaza", {"din": "/disk/punte/impreuna.txt", "in": "/disk/punte/impreuna-copie.txt"}),
                           ("citeste", {"cale": "/disk/punte/impreuna-copie.txt"}), ("listeaza", {"cale": "/disk/punte"})]:
            ok, text = claude.tool(name, **args)
            check(ok, f"{name}: {text!r}")
            if name == "citeste":
                check("scris prin releu" in text, "citeste da inapoi ce s-a scris")
            time.sleep(2)
        ok, text = claude.tool("listeaza", cale="/disk")
        check(not ok, f"listeaza /disk (in afara dosarelor permise): refuzat ({text!r})")
        st, r = claude.call("tools/call", {"name": "citeste", "arguments": {"cale": "/disk/punte/nu-exista.txt"}})
        check(st == 200 and ((r or {}).get("result") or {}).get("isError"), "citeste un fisier care nu exista: eroare a uneltei, nu a legaturii")
        new = Claude(pub, token, MODERN)
        st, r = new.call("server/discover")
        check(st == 200 and MODERN in ((r or {}).get("result") or {}).get("supportedVersions", []), f"2026-07-28 server/discover: {st}")
        st, r = new.call("tools/list")
        check(st == 200 and len(((r or {}).get("result") or {}).get("tools", [])) == 6, f"2026-07-28 tools/list: {st}")
        ok, text = new.tool("citeste", cale="/disk/punte/impreuna-copie.txt")
        check(ok and "scris prin releu" in text, f"2026-07-28 citeste: {text!r}")
        time.sleep(2)
        if a.mcp_method:
            mixed = Claude(pub, token, VERSION, method_header=True)
            ok, text = mixed.tool("citeste", cale="/disk/punte/impreuna.txt")
            check(ok and "scris prin releu" in text, f"2025-11-25 cu antetul Mcp-Method (P6-563): {text[:70]!r}")
            time.sleep(2)
        st, h, _ = http(pub, "POST", "/mcp", {"jsonrpc": "2.0", "id": 99, "method": "tools/list"}, {"Authorization": "Bearer alt-token"})
        check(st == 401, "prin releu cu alt token: 401")
        # Hold the link, a read every 8 s, until the OS ends its time and closes.
        calls, wrong = 0, 0
        while qemu.poll() is None and time.time() - linked < a.secunde + 60:
            ok, _ = claude.tool("stare")
            if not ok:
                st, _ = claude.call("tools/list")
                if st == 503:
                    break
                wrong += 1
            calls += 1
            time.sleep(8)
        held = time.time() - linked
        check(wrong == 0 and held >= a.secunde - 30, f"legatura a tinut {held:.0f} s, {calls} citiri, {wrong} gresite")
        st, _ = claude.call("tools/list")
        check(st == 503, f"dupa capatul OS-ului: 503 ({st})")
        rc = qemu.wait(400)
        qemu = None
        tail = open(os.path.join(work, "test.out")).read().strip().splitlines()[-6:]
        check(rc == 0, f"tools/test.sh punte-tine: cod {rc} ({tail[-1] if tail else ''})")
        if rc != 0:
            print("\n".join("  " + x for x in tail))
    finally:
        if qemu is not None:
            qemu.terminate()
            qemu.wait(30)
        relay.terminate()
        relay.wait(5)
    log = open(os.path.join(work, "jurnal.txt")).read()
    check(key not in log and token not in log and "scris prin releu" not in log, "jurnalul releului nu are cheia, tokenul sau continutul")
    serial = ""
    for p in ("build/serial.log", "build/punte-tine.serial"):
        if os.path.exists(os.path.join(repo, p)):
            serial += open(os.path.join(repo, p), errors="replace").read()
    check(key not in serial, "cheia nu apare pe portul serial")
    for f in os.listdir(work):
        os.remove(os.path.join(work, f))
    os.rmdir(work)
    print("PROBA IMPREUNA: TOATE VERIFICARILE AU TRECUT" if not pp.problems else f"PROBA IMPREUNA: {len(pp.problems)} verificari esuate")
    sys.exit(1 if pp.problems else 0)


if __name__ == "__main__":
    main()
