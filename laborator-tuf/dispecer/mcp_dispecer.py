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
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LEGACY, MODERN = "2025-11-25", "2026-07-28"
META_VERSION = "io.modelcontextprotocol/protocolVersion"
META_SERVER = "io.modelcontextprotocol/serverInfo"
PARTS = ["sesiuni", "placa", "rezultate", "tuf", "alarme", "jurnal"]
CATEGORIES = ["kronos", "os", "cyber-gpu", "navigator", "laborator", "placa", "puntea", "dispecer", "reguli", "aprobari",
              "centru", "adrian", "invatare", "siguranta"]
INSTRUCTIONS = ("Dispecerul proiectului Cyber Universe (doar citire). `stare` = toate sesiunile, placa, rezultatele, TUF "
                "și alarmele într-un singur apel; `context` = fișa unei categorii. Nu schimbă nimic nicăieri.")
TOOLS = [
    {"name": "stare", "title": "Starea proiectului",
     "description": "Toate sesiunile (activ / inactiv / tăcut, ultimul semn, la ce lucrează), placa și workstation-ul, "
                    "ultimele rezultate, TUF, alarmele. Cu `parte`: doar o bucată (sau `jurnal` = jurnalul zilei).",
     "inputSchema": {"type": "object", "properties": {"parte": {"type": "string", "enum": PARTS}}, "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
    {"name": "ce-e-nou", "title": "Ce e nou",
     "description": "Doar ce s-a schimbat de la ultima chemare (sau de la `de_la`, „AAAA-LL-ZZ HH:MM”); „nimic nou” într-un rând. "
                    "Trezirea cea mai ieftină.",
     "inputSchema": {"type": "object", "properties": {"de_la": {"type": "string"}}, "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": False, "openWorldHint": False}},
    {"name": "cauta", "title": "Caută în hub", "description": "Text simplu (3–200 de caractere), fără să țină cont de litere mari; cel mult 40 de rânduri.",
     "inputSchema": {"type": "object", "properties": {"text": {"type": "string", "minLength": 3, "maxLength": 200}},
                     "required": ["text"], "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
    {"name": "fisier", "title": "Un fișier din hub", "description": "Cu numere de rând; cel mult 300 de rânduri pe chemare (`randuri`: „N” sau „N-M”).",
     "inputSchema": {"type": "object", "properties": {"cale": {"type": "string", "maxLength": 200}, "randuri": {"type": "string", "maxLength": 20}},
                     "required": ["cale"], "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
    {"name": "sanatate", "title": "Sănătatea hub-ului și a TUF",
     "description": "Fișiere peste limitele din REGULI.md §3, stări mai vechi decât orarul, „ocupat” peste 3 h, mesaje necitite, TUF / releu / punte.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
    {"name": "verdict", "title": "Nota unei probe față de prag",
     "description": "Nota Kronos a probei Q-N (din placa/coada-os-stare.md) față de pragul scris înainte: TRECE / LA LIMITĂ (a doua probă) / NU TRECE.",
     "inputSchema": {"type": "object", "properties": {"proba": {"type": "string", "pattern": "^Q-[0-9]{1,5}$"}, "prag": {"type": "number"},
                                                      "nota": {"type": "string", "enum": ["romana", "examen_bpb", "cod", "numere", "fabule"]}},
                     "required": ["proba", "prag"], "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
    {"name": "context", "title": "Fișa unei categorii",
     "description": "O pagină pe categorie: Acum, Urmează, ordinele deschise, deciziile în vigoare, ultimii pași (scrisă de program din hub).",
     "inputSchema": {"type": "object", "properties": {"categorie": {"type": "string", "enum": CATEGORIES}},
                     "required": ["categorie"], "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
]
RUN_LIMIT = 90.0

# C-208: the commands connector (/dispecer-comenzi), separate from the read-only one, so the read connector stays clean.
BOXES = ["cyber-universe", "kronos", "kronos-exec", "navigator", "cyber-gpu", "laborator-tuf", "grup"]
WAKEABLE = ["kronos-exec", "laborator-tuf"]
POSTA_IDS = ["centru"] + BOXES
COMMAND_INSTRUCTIONS = ("Dispecerul (comenzi), C-208: doar centrul trimite. `trimite` scrie mesajul în hub (posta/<sesiune>.md) "
                        "și abia apoi îl dă curierului; `trezeste` cere unei sesiuni să-și citească poșta; `posta` arată cutiile. "
                        "Paze: listă fixă de sesiuni, cel mult 6 mesaje pe oră și 30 pe zi pe sesiune, 1.500 de caractere, "
                        "fără chei sau adrese. Un mesaj nu e o aprobare: aprobările stau doar în DECIZII.md.")
COMMAND_TOOLS = [
    {"name": "trimite", "title": "Trimite un mesaj unei sesiuni",
     "description": "Scrie mesajul în hub (posta/<sesiune>.md, cu număr M-<n>), apoi îl dă curierului. Obișnuit: livrat doar când "
                    "sesiunea e liberă; urgent: oricând. Sesiunile din cloud nu se pot trezi de pe TUF: își citesc poșta la pornire.",
     "inputSchema": {"type": "object", "properties": {"sesiune": {"type": "string", "enum": BOXES},
                                                      "text": {"type": "string", "maxLength": 1500},
                                                      "urgent": {"type": "boolean"}},
                     "required": ["sesiune", "text"], "additionalProperties": False},
     "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": False, "openWorldHint": False}},
    {"name": "trezeste", "title": "Trezește o sesiune",
     "description": "Doar „citește-ți poșta”, fără alt text. Merge doar la sesiunile care se pot trezi de pe TUF.",
     "inputSchema": {"type": "object", "properties": {"sesiune": {"type": "string", "enum": WAKEABLE}},
                     "required": ["sesiune"], "additionalProperties": False},
     "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": False, "openWorldHint": False}},
    {"name": "posta", "title": "Poșta",
     "description": "Mesajele și starea lor (nou, livrat, nelivrat, citit, făcut); `centru` = răspunsurile sesiunilor.",
     "inputSchema": {"type": "object", "properties": {"sesiune": {"type": "string", "enum": POSTA_IDS}}, "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False}},
]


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
        elif name in READ_ARGS:
            argv, problem = READ_ARGS[name](args)
            if problem:
                result = tool_text(problem, True)
            else:
                started = time.time()
                text, err = await runner(argv)
                # The mark moves to the START of this call, so nothing that lands while it runs is lost next time.
                if name == "ce-e-nou" and err is None and not args.get("de_la"):
                    remember_since(f"{started:.0f}")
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


STATE_DIR = os.environ.get("DISPECER_STARE", os.path.join(os.path.expanduser("~"), "releu/dispecer"))
SINCE_FILE = os.path.join(STATE_DIR, "ce-e-nou.ultima")


def last_since():
    """When the centre last asked `ce-e-nou` (a file on TUF, never in the hub); the first time: 3 hours ago."""
    try:
        with open(SINCE_FILE) as f:
            return float(f.read().strip())
    except (OSError, ValueError):
        return time.time() - 3 * 3600


def remember_since(started):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(SINCE_FILE + ".nou", "w") as f:
        f.write(started)
    os.replace(SINCE_FILE + ".nou", SINCE_FILE)


def since_args(a):
    if a.get("de_la"):
        try:
            t = datetime.strptime(str(a["de_la"]).strip(), "%Y-%m-%d %H:%M").timestamp()
        except ValueError:
            return None, "de_la: „AAAA-LL-ZZ HH:MM”"
        return ["ce-e-nou", f"{t:.0f}"], None
    return ["ce-e-nou", f"{last_since():.0f}"], None


def verdict_args(a):
    try:
        prag = float(a.get("prag"))
    except (TypeError, ValueError):
        return None, "prag: un număr"
    return ["verdict", str(a.get("proba", "")), repr(prag), a.get("nota") or "romana"], None


READ_ARGS = {
    "ce-e-nou": since_args,
    "cauta": lambda a: (["cauta", str(a.get("text", ""))], None) if isinstance(a.get("text"), str) else (None, "text: lipsește"),
    "fisier": lambda a: (["fisier", str(a.get("cale", ""))] + ([str(a["randuri"])] if a.get("randuri") else []), None)
    if isinstance(a.get("cale"), str) else (None, "cale: lipsește"),
    "sanatate": lambda a: (["sanatate"], None),
    "verdict": verdict_args,
}


async def run_posta(args, limit=150.0):
    """`posta.py <args>` -> (text, is_error). Exit 3 = refused by a guard, 4 = could not write to the hub."""
    try:
        proc = await asyncio.create_subprocess_exec(sys.executable, os.path.join(HERE, "posta.py"), *args,
                                                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        out, err = await asyncio.wait_for(proc.communicate(), limit)
    except asyncio.TimeoutError:
        proc.kill()
        return f"posta.py n-a terminat în {limit:g} s (mesajul poate fi sau nu în hub: verifică `posta`)", True
    except OSError as e:
        return f"posta.py n-a pornit: {e.__class__.__name__}", True
    text = out.decode("utf-8", "replace").strip() or err.decode("utf-8", "replace").strip()[-300:]
    return text, proc.returncode != 0


async def answer_commands(head, body, runner=run_state, poster=run_posta):
    """One POST /dispecer-comenzi -> (HTTP status, JSON object or None for 202). Same MCP shape as `answer`."""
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
    server = {"name": "cyber-dispecer-comenzi", "version": "1"}
    caps = {"tools": {}}
    if method == "initialize":
        result = {"protocolVersion": LEGACY, "capabilities": caps, "serverInfo": server, "instructions": COMMAND_INSTRUCTIONS}
    elif method == "ping":
        result = {}
    elif method == "server/discover":
        result = {"supportedVersions": [MODERN, LEGACY], "capabilities": caps, "instructions": COMMAND_INSTRUCTIONS,
                  "_meta": {META_SERVER: server}}
    elif method == "tools/list":
        result = {"tools": COMMAND_TOOLS}
    elif method == "tools/call":
        name = params.get("name")
        a = params.get("arguments") if isinstance(params.get("arguments"), dict) else {}
        box = a.get("sesiune")
        if name == "trimite":
            if box not in BOXES:
                result = tool_text(f"sesiune necunoscută; sunt: {', '.join(BOXES)}", True)
            elif not isinstance(a.get("text"), str) or not a["text"].strip():
                result = tool_text("text: lipsește", True)
            elif "urgent" in a and not isinstance(a["urgent"], bool):
                result = tool_text("urgent: adevărat sau fals", True)
            else:
                text, bad = await poster(["trimite", box, "1" if a.get("urgent") else "0", a["text"]])
                result = tool_text(text, bad)
        elif name == "trezeste":
            if box not in WAKEABLE:
                result = tool_text(f"se pot trezi de pe TUF doar: {', '.join(WAKEABLE)}; celelalte își citesc poșta la pornire", True)
            else:
                text, bad = await poster(["trezeste", box])
                result = tool_text(text, bad)
        elif name == "posta":
            if box is not None and box not in POSTA_IDS:
                result = tool_text(f"cutie necunoscută; sunt: {', '.join(POSTA_IDS)}", True)
            else:
                text, err = await runner(["posta"] + ([box] if box else []))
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
