#!/usr/bin/env python3
"""The proof of the Dispatcher in the relay (C-207 stage 1): the real releu.py with --dispecer on 127.0.0.1, a pretend
claude.ai that goes the OAuth way for the address /dispecer, the MCP tools `stare` and `context`, and Adrian's page.

    python3 proba-dispecer.py          one line per check; exit code 0 = all passed

The ports are random and local; the tools read the real hub (a `git fetch`, nothing written) and the real TUF state."""
import base64
import hashlib
import importlib.util
import json
import os
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("proba_punte", os.path.join(HERE, "proba-punte.py"))
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)
check, http, free_port, CALLBACK = pp.check, pp.http, pp.free_port, pp.CALLBACK
FORM = {"Content-Type": "application/x-www-form-urlencoded"}


def start(work, dispatcher):
    key = secrets.token_urlsafe(40).encode()
    with open(os.path.join(work, "punte.cheie"), "wb") as f:
        f.write(key + b"\n")
    pub, phone = free_port(), free_port()
    public = "https://proba-dispecer.exemplu"
    args = [sys.executable, os.path.join(HERE, "releu.py"), "--os-port", str(pub), "--telefon-port", str(phone),
            "--jurnal", os.path.join(work, "jurnal.txt"), "--punte-cheie", os.path.join(work, "punte.cheie"),
            "--punte-public", public, "--punte-acord", f"https://proba.tailnet:{phone}/authorize",
            "--punte-stare", os.path.join(work, "stare.json")] + (["--dispecer"] if dispatcher else [])
    proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for _ in range(50):
        try:
            socket.create_connection(("127.0.0.1", pub), timeout=1).close()
            socket.create_connection(("127.0.0.1", phone), timeout=1).close()
            break
        except OSError:
            time.sleep(0.1)
    return proc, pub, phone, public


def oauth(pub, phone, resource):
    """register -> consent 'da' -> token for `resource`; -> (client, access, refresh, consent page)."""
    st, _, b = http(pub, "POST", "/register", {"redirect_uris": [CALLBACK], "client_name": "Claude"})
    client = json.loads(b)["client_id"]
    verifier = secrets.token_urlsafe(48)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    q = {"response_type": "code", "client_id": client, "redirect_uri": CALLBACK, "code_challenge": challenge,
         "code_challenge_method": "S256", "state": "s1", "resource": resource, "scope": "punte"}
    st, h, b = http(phone, "GET", "/authorize?" + urllib.parse.urlencode(q))
    page = b.decode()
    ask = page.split('name=cerere value="')[1].split('"')[0]
    st, h, _ = http(phone, "POST", "/authorize", f"cerere={ask}&raspuns=da".encode(), FORM)
    code = urllib.parse.parse_qs(urllib.parse.urlsplit(h["location"]).query)["code"][0]
    body = urllib.parse.urlencode({"grant_type": "authorization_code", "code": code, "client_id": client,
                                   "redirect_uri": CALLBACK, "code_verifier": verifier, "resource": resource}).encode()
    st, _, b = http(pub, "POST", "/token", body, FORM)
    tok = json.loads(b)
    return client, tok.get("access_token"), tok.get("refresh_token"), page, st


def rpc(pub, token, method, params=None, mid=1, headers=None):
    h = {"Authorization": f"Bearer {token}", **(headers or {})}
    st, rh, b = http(pub, "POST", "/dispecer", {"jsonrpc": "2.0", "id": mid, "method": method, "params": params or {}}, h)
    return st, (json.loads(b) if b else None)


def text_of(res):
    return "".join(c.get("text", "") for c in res["result"]["content"])


def main():
    work = tempfile.mkdtemp()
    proc, pub, phone, public = start(work, True)
    try:
        run(pub, phone, public)
    finally:
        proc.terminate()
        proc.wait(5)
    log = open(os.path.join(work, "jurnal.txt")).read()
    check("Bearer" not in log and "STAREA PROIECTULUI" not in log and "dispecer: stare: 200" in log,
          "jurnalul are cererile Dispecerului, fara tokenuri sau continut")
    # Without --dispecer the address does not exist.
    work2 = tempfile.mkdtemp()
    proc, pub, phone, public = start(work2, False)
    try:
        st, _, _ = http(pub, "POST", "/dispecer", {"jsonrpc": "2.0", "id": 1, "method": "ping"})
        st2, _, _ = http(phone, "GET", "/dispecer")
        check(st == 404 and st2 == 404, f"fara --dispecer: /dispecer nu exista ({st}, pagina {st2})")
    finally:
        proc.terminate()
        proc.wait(5)
    print("DISPECERUL DIN RELEU: TOATE VERIFICARILE AU TRECUT" if not pp.problems else f"DISPECERUL: {len(pp.problems)} verificari esuate")
    sys.exit(1 if pp.problems else 0)


def run(pub, phone, public):
    disp, mcp = public + "/dispecer", public + "/mcp"
    st, h, _ = http(pub, "POST", "/dispecer", {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    check(st == 401 and f'resource_metadata="{public}/.well-known/oauth-protected-resource/dispecer"' in h.get("www-authenticate", ""),
          f"fara token: 401 cu metadatele Dispecerului ({st})")
    st, _, b = http(pub, "GET", "/.well-known/oauth-protected-resource/dispecer")
    meta = json.loads(b)
    check(st == 200 and meta["resource"] == disp and meta["authorization_servers"] == [public] and "Dispecer" in meta["resource_name"],
          "metadatele resursei /dispecer (RFC 9728)")
    st, _, b = http(pub, "GET", "/.well-known/oauth-protected-resource/mcp")
    check(json.loads(b)["resource"] == mcp, "metadatele punții raman ale punții")

    client, access, refresh, page, st = oauth(pub, phone, disp)
    check(st == 200 and access and refresh, f"OAuth pentru /dispecer: token ({st})")
    check("Dispecerul proiectului" in page and "nu scrie nimic" in page and "/disk/punte" not in page,
          "pagina de acord spune ca e Dispecerul (doar citire), nu puntea")

    # The token is bound to its address, both ways.
    st, _ = rpc(pub, access, "ping")
    check(st == 200, f"tokenul Dispecerului merge pe /dispecer ({st})")
    st, h, _ = http(pub, "POST", "/mcp", {"jsonrpc": "2.0", "id": 1, "method": "ping"}, {"Authorization": f"Bearer {access}"})
    check(st == 401, f"tokenul Dispecerului NU merge pe /mcp (puntea OS-ului) ({st})")
    _, paccess, _, _, _ = oauth(pub, phone, mcp)
    st, _ = rpc(pub, paccess, "ping")
    check(st == 401, f"tokenul punții NU merge pe /dispecer ({st})")
    body = urllib.parse.urlencode({"grant_type": "refresh_token", "refresh_token": refresh, "client_id": client, "resource": mcp}).encode()
    st, _, b = http(pub, "POST", "/token", body, FORM)
    check(st == 400 and json.loads(b)["error"] == "invalid_target", "reinnoirea nu poate muta tokenul pe alta adresa (invalid_target)")
    body = urllib.parse.urlencode({"grant_type": "refresh_token", "refresh_token": refresh, "client_id": client}).encode()
    st, _, b = http(pub, "POST", "/token", body, FORM)
    access = json.loads(b).get("access_token")
    st2, _ = rpc(pub, access, "ping")
    check(st == 200 and st2 == 200, "reinnoirea pastreaza adresa: noul token merge pe /dispecer")

    # MCP, the 2025-11-25 way.
    st, r = rpc(pub, access, "initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "proba"}})
    check(st == 200 and r["result"]["protocolVersion"] == "2025-11-25" and r["result"]["serverInfo"]["name"] == "cyber-dispecer",
          "initialize: 200, cyber-dispecer")
    st, _, b = http(pub, "POST", "/dispecer", {"jsonrpc": "2.0", "method": "notifications/initialized"}, {"Authorization": f"Bearer {access}"})
    check(st == 202 and not b, f"notifications/initialized: 202 ({st})")
    st, r = rpc(pub, access, "tools/list")
    names = [t["name"] for t in r["result"]["tools"]]
    check(names == ["stare", "ce-e-nou", "cauta", "fisier", "sanatate", "verdict", "context"] and all(t["annotations"]["readOnlyHint"] for t in r["result"]["tools"]),
          f"tools/list: {names}, doar citire")
    t0 = time.time()
    st, r = rpc(pub, access, "tools/call", {"name": "stare", "arguments": {}})
    txt = text_of(r)
    check(st == 200 and not r["result"]["isError"] and "STAREA PROIECTULUI" in txt and "Sesiunile:" in txt and "Alarme:" in txt,
          f"stare: tot tabloul intr-un apel ({time.time() - t0:.1f} s, {len(txt)} caractere)")
    st, r = rpc(pub, access, "tools/call", {"name": "stare", "arguments": {"parte": "jurnal"}})
    check(st == 200 and "JURNALUL ZILEI" in text_of(r), "stare parte=jurnal: jurnalul zilei")
    st, r = rpc(pub, access, "tools/call", {"name": "context", "arguments": {"categorie": "puntea"}})
    check(st == 200 and text_of(r).startswith("CONTEXT · puntea") and "releul activ" in text_of(r), "context puntea: fisa")
    st, r = rpc(pub, access, "tools/call", {"name": "context", "arguments": {"categorie": "../../etc"}})
    check(st == 200 and r["result"]["isError"] and "categorie necunoscuta" in text_of(r), "context cu categorie straina: eroare a uneltei")
    st, r = rpc(pub, access, "tools/call", {"name": "sterge", "arguments": {}})
    check("error" in r and r["error"]["code"] == -32602, "o unealta care nu exista: refuzata")

    # MCP, the 2026-07-28 way (what claude.ai used on 22 Dec).
    meta = {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientCapabilities": {}}
    hd = {"MCP-Protocol-Version": "2026-07-28", "Mcp-Method": "server/discover"}
    st, r = rpc(pub, access, "server/discover", {"_meta": meta}, headers=hd)
    check(st == 200 and r["result"]["resultType"] == "complete" and "2026-07-28" in r["result"]["supportedVersions"], "2026-07-28 server/discover")
    st, r = rpc(pub, access, "tools/call", {"_meta": meta, "name": "stare", "arguments": {"parte": "alarme"}},
                headers={"MCP-Protocol-Version": "2026-07-28", "Mcp-Method": "tools/call", "Mcp-Name": "stare"})
    check(st == 200 and r["result"]["resultType"] == "complete" and "Alarme:" in text_of(r), "2026-07-28 stare parte=alarme")

    # Adrian's page, only on the tailnet port.
    st, _, _ = http(pub, "GET", "/dispecer?vedere=stare")
    check(st == 401, f"pagina NU e pe portul public (acolo e doar unealta, cu token) ({st})")
    st, h, b = http(phone, "GET", "/dispecer")
    page = b.decode()
    csp = h.get("content-security-policy", "")
    check(st == 200 and all(w in page for w in ("Stare", "Placa", "Rezultate", "Jurnalul zilei", "Alarme", "Context", "Cheamă centrul"))
          and "STAREA PROIECTULUI" in page, "pagina: cele 7 butoane si starea")
    check("default-src 'none'" in csp and "form-action 'none'" in csp and "<script" not in page and "<form" not in page,
          "pagina: fara scripturi, fara formulare (butoanele sunt doar legaturi de citit)")
    st, _, b = http(phone, "GET", "/dispecer?vedere=context&cat=dispecer")
    check(st == 200 and "CONTEXT · dispecer" in b.decode(), "pagina: Context, categoria dispecer")
    st, _, b = http(phone, "GET", "/dispecer?vedere=centrul")
    check(st == 200 and "claude.ai" in b.decode(), "pagina: Cheamă centrul spune cinstit ce se poate azi")
    st, _, b = http(phone, "GET", "/dispecer?vedere=<script>&cat=<b>")
    check(st == 200 and "<script>" not in b.decode().split("<pre>")[0], "pagina: o vedere straina nu intra in pagina")


if __name__ == "__main__":
    main()
