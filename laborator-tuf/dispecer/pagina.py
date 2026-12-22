"""Adrian's Dispatcher page (C-207 stage 1): only in the tailnet, served by the relay on the phone port at /dispecer.

Every button is a plain link (GET), and every view only reads: none writes to a session, sends a message (C-208: only
the centre sends, through its own connector) or starts anything on the board. The text comes from `stare.py`, the same as the centre's `stare` tool, so both always say the same thing."""
import html
import time
import urllib.parse

from mcp_dispecer import CATEGORIES, run_state

VIEWS = [("stare", "Stare", []), ("nou", "Ce e nou (3 h)", "nou"), ("placa", "Placa", ["placa"]), ("rezultate", "Rezultate", ["rezultate"]),
         ("jurnal", "Jurnalul zilei", ["jurnal"]), ("alarme", "Alarme", ["alarme"]), ("sanatate", "Sănătate", ["sanatate"]),
         ("posta", "Poșta", ["posta"]), ("context", "Context", None), ("centrul", "Cheamă centrul", None)]
CALL_CENTRE = ("Încă nu se poate din pagină. Centrul e o conversație în claude.ai: un program de pe TUF nu are cum s-o "
               "trezească (doar sesiunile Claude Code se pot trezi cu un mesaj; proba din etapa 0 a mers spre Kronos).\n\n"
               "Până atunci: scrie-i centrului în claude.ai „Adrian cere starea”. Centrul are unealta `stare` a Dispecerului "
               "și îți răspunde dintr-un singur apel.")
CSP = "Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; form-action 'none'; frame-ancestors 'none'"
HEADERS = ("Cache-Control: no-store", "X-Frame-Options: DENY", "Referrer-Policy: no-referrer", CSP)


async def render(query, runner=run_state):
    """-> (status, html bytes, extra headers)."""
    q = {k: v[0] for k, v in urllib.parse.parse_qs(query).items()}
    view = q.get("vedere", "stare")
    cat = q.get("cat", "")
    known = {v[0] for v in VIEWS}
    if view not in known:
        view = "stare"
    if view == "centrul":
        body = CALL_CENTRE
    elif view == "context":
        if cat in CATEGORIES:
            text, err = await runner(["context", cat])
            body = text or err
        else:
            body = "Alege o categorie de mai sus."
    elif view == "nou":  # the last 3 hours; never moves the centre's own `ce-e-nou` mark
        text, err = await runner(["ce-e-nou", f"{time.time() - 3 * 3600:.0f}"])
        body = text or err
    else:
        args = next(v[2] for v in VIEWS if v[0] == view)
        text, err = await runner(args)
        body = text or err
    buttons = "".join(f'<a class="b{" on" if v == view else ""}" href="?vedere={v}">{html.escape(label)}</a>' for v, label, _ in VIEWS)
    cats = ""
    if view == "context":
        cats = '<div class="cats">' + "".join(
            f'<a class="c{" on" if c == cat else ""}" href="?vedere=context&amp;cat={c}">{c}</a>' for c in CATEGORIES) + "</div>"
    page = ("<!doctype html><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
            "<title>Dispecerul</title><style>"
            "body{font:16px system-ui,sans-serif;margin:0;padding:12px;background:#111;color:#eee}"
            "h1{font-size:20px;margin:4px 0 10px}"
            ".bar{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}"
            ".b,.c{display:inline-block;padding:10px 12px;border-radius:8px;background:#2a2a2a;color:#eee;text-decoration:none}"
            ".c{padding:7px 10px;font-size:14px}.on{background:#3d5afe}"
            ".cats{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}"
            "pre{white-space:pre-wrap;word-wrap:break-word;font:14px ui-monospace,monospace;background:#1b1b1b;padding:12px;border-radius:8px}"
            "p{color:#999;font-size:13px}</style>"
            "<h1>Dispecerul · doar citire</h1>"
            f'<div class="bar">{buttons}</div>{cats}<pre>{html.escape(body)}</pre>'
            "<p>Nimic de aici nu scrie unei sesiuni și nu pornește nimic pe placă. Apasă din nou butonul ca să reîmprospătezi.</p>")
    return 200, page.encode(), HEADERS
