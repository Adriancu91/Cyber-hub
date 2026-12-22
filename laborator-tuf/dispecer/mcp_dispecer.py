"""The Dispatcher's MCP tools (C-207 stage 1), served by the relay at /dispecer behind the bridge's OAuth.

Two read-only tools: `stare` (the whole picture, or one part) and `context` (one sheet). Both run `stare.py` in a child
process with a time limit, so a slow `git fetch` can never block the relay. Speaks the two MCP revisions the OS bridge
speaks (2025-11-25 with initialize; 2026-07-28 with server/discover and the version in `_meta`), leniently: a client
that names a version gets that version's shape back; nothing here changes state, so being lenient costs nothing.
Written from the MCP specification (modelcontextprotocol.io), clean-room."""
import asyncio
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEGACY, MODERN = "2025-11-25", "2026-07-28"
META_VERSION = "io.modelcontextprotocol/protocolVersion"
META_SERVER = "io.modelcontextprotocol/serverInfo"
PARTS = ["sesiuni", "placa", "rezultate", "tuf", "alarme", "jurnal"]
CATEGORIES = ["kronos", "os", "cyber-gpu", "navigator", "laborator", "placa", "puntea", "dispecer", "reguli", "aprobari"]
INSTRUCTIONS = ("Dispecerul proiectului Cyber Universe (doar citire). `stare` = toate sesiunile, placa, rezultatele, TUF "
                "și alarmele într-un singur apel; `context` = fișa unei categorii. Nu schimbă nimic nicăieri.")
TOOLS = [
    {"name": "stare", "title": "Starea proiectului",
     "description": "Toate sesiunile (activ / inactiv / tăcut, ultimul semn, la ce lucrează), placa și workstation-ul, "
                    "ultimele rezultate, TUF, alarmele. Cu `parte`: doar o bucată (sau `jurnal` = jurnalul zilei).",
     "inputSchema": {"type": "object", "properties": {"parte": {"type": "string", "enum": PARTS}}, "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
    {"name": "context", "title": "Fișa unei categorii",
     "description": "O pagină pe categorie: Acum, Urmează, ordinele deschise, deciziile în vigoare, ultimii pași (scrisă de program din hub).",
     "inputSchema": {"type": "object", "properties": {"categorie": {"type": "string", "enum": CATEGORIES}},
                     "required": ["categorie"], "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
]
RUN_LIMIT = 90.0


async def run_state(args, limit=RUN_LIMIT):
    """`stare.py <args>` -> its text, or an error text."""
    try:
        proc = await asyncio.create_subprocess_exec(sys.executable, os.path.join(HERE, "stare.py"), *args,
                                                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        out, err = await asyncio.wait_for(proc.communicate(), limit)
    except asyncio.TimeoutError:
        proc.kill()
        return None, f"stare.py n-a terminat in {limit:g} s"
    except OSError as e:
        return None, f"stare.py n-a pornit: {e.__class__.__name__}"
    if proc.returncode != 0:
        return None, "stare.py a esuat: " + err.decode("utf-8", "replace").strip().splitlines()[-1:][0] if err.strip() else "stare.py a esuat"
    return out.decode("utf-8", "replace"), None


def envelope(mid, key, value):
    return {"jsonrpc": "2.0", "id": mid, key: value}


def fail(mid, code, text, status=200):
    return status, envelope(mid, "error", {"code": code, "message": text})


async def answer(head, body, runner=run_state):
    """One POST /dispecer -> (HTTP status, JSON object or None for 202)."""
    try:
        msg = json.loads(body)
    except ValueError:
        return fail(None, -32700, "the body is not JSON", 400)
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str):
        return fail(None, -32600, "expected one JSON-RPC request", 400)
    if "id" not in msg:
        return 202, None
    mid, method = msg["id"], msg["method"]
    if not (isinstance(mid, str) or (isinstance(mid, int) and not isinstance(mid, bool))):
        return fail(None, -32600, "id must be a string or an integer", 400)
    params = msg.get("params") if isinstance(msg.get("params"), dict) else {}
    meta = params.get("_meta") if isinstance(params.get("_meta"), dict) else {}
    modern = meta.get(META_VERSION) == MODERN or head.get("mcp-protocol-version") == MODERN
    server = {"name": "cyber-dispecer", "version": "1"}
    caps = {"tools": {}}
    if method == "initialize":
        result = {"protocolVersion": LEGACY, "capabilities": caps, "serverInfo": server, "instructions": INSTRUCTIONS}
    elif method == "ping":
        result = {}
    elif method == "server/discover":
        result = {"supportedVersions": [MODERN, LEGACY], "capabilities": caps, "instructions": INSTRUCTIONS,
                  "_meta": {META_SERVER: server}}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") if isinstance(params.get("arguments"), dict) else {}
        if name == "stare":
            part = args.get("parte")
            if part is not None and part not in PARTS:
                result = tool_text(f"parte necunoscuta; sunt: {', '.join(PARTS)}", True)
            else:
                text, err = await runner([part] if part else [])
                result = tool_text(text or err, err is not None)
        elif name == "context":
            cat = args.get("categorie")
            if cat not in CATEGORIES:
                result = tool_text(f"categorie necunoscuta; sunt: {', '.join(CATEGORIES)}", True)
            else:
                text, err = await runner(["context", cat])
                result = tool_text(text or err, err is not None)
        else:
            return fail(mid, -32602, f"Unknown tool: {str(name)[:64]}", 400 if modern else 200)
    else:
        return fail(mid, -32601, "Method not found", 404 if modern else 200)
    if modern:
        result = {"resultType": "complete", **result}
        if method != "tools/call":
            result.update({"ttlMs": 60000, "cacheScope": "private"})
    return 200, envelope(mid, "result", result)


def tool_text(text, is_error):
    return {"content": [{"type": "text", "text": text}], "isError": bool(is_error)}
