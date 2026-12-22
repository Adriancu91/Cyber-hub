#!/usr/bin/env python3
"""The Dispatcher's post (C-208, stage 2): the only part of the Dispatcher that writes, and only to `posta/` in the hub.

  posta.py trimite <box> <urgent:0|1> <text>    the centre's message -> a new row `M-<n>` in posta/<box>.md, pushed;
                                                 then (and only then) it goes on the courier's list
  posta.py trezeste <box>                       a wake-up only ("read your post"), no hub row; counts like a message
  posta.py marcheaza <M-n> <state>              livrat / nelivrat (the courier); the sessions change their own rows
  posta.py de-livrat [kronos-state]             the courier's list, as JSON lines (what to deliver, what waits, why)
  posta.py masuratori                           the C-208 measurements, as markdown (the laboratory commits them)
  posta.py paza                                 for the courier's Monitor: a line only when there is something to deliver

Guards (C-208, all tested in ../releu/proba-dispecer2.py): a fixed list of boxes; at most 6 messages an hour and 30 a
day per box; at most 1,500 characters; nothing that looks like a key, a token, an IP or a relay address; the same M-<n>
is never delivered twice; a message is written and pushed BEFORE it is delivered, and a push that does not land is an
error, never silence. A message is never an approval: the delivered text says so, every time.

It works in its own clone of the hub (`~/releu/posta-hub`), never in a session's working tree, behind one file lock.
Clean-room, written for this project."""
import fcntl
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime

HOME = os.path.expanduser("~")
STATE = os.environ.get("DISPECER_STARE", os.path.join(HOME, "releu/dispecer"))
CLONE = os.environ.get("DISPECER_POSTA_CLONA", os.path.join(HOME, "releu/posta-hub"))
SOURCE = os.environ.get("DISPECER_POSTA_SURSA", os.path.join(HOME, "proiecte/cyber-hub"))
LEDGER = os.path.join(STATE, "livrari.jsonl")
LOCK = os.path.join(STATE, "posta.lock")
AUTHOR = ("-c", "user.name=Dispecerul", "-c", "user.email=adriancu91@users.noreply.github.com")
PUSH = ("-c", "credential.helper=", "-c", "credential.helper=!/usr/bin/gh auth git-credential")

# The boxes. `mesaj`: the name the courier uses (the session as the agents list shows it), or None when the session
# cannot be reached by a message from TUF (cloud sessions: they read their box when they start, C-208).
BOXES = {
    "cyber-universe": {"mesaj": None}, "kronos": {"mesaj": None}, "kronos-exec": {"mesaj": "Kronos"},
    "navigator": {"mesaj": None}, "cyber-gpu": {"mesaj": None}, "laborator-tuf": {"mesaj": "(laboratorul)"},
    "grup": {"mesaj": None},
}
PER_HOUR, PER_DAY, MAX_TEXT = 6, 30, 1500
SECRET = re.compile(r"(\.ts\.net|\b\d{1,3}(\.\d{1,3}){3}\b|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|sk-[A-Za-z0-9_-]{16,}"
                    r"|-----BEGIN|\b[A-Fa-f0-9]{40,}\b|\b[A-Za-z0-9_-]{48,}\b|parol[aă]\s*[:=])", re.I)
ROW = re.compile(r"^- (M-(\d+)) · (\d{4}-\d\d-\d\d \d\d:\d\d) · (\S+) → (\S+) · (\w+) · \*\*(\w+)([^*]*)\*\*")
HEADER = ("# Poșta: {box}\n\nC-208. Un rând = un mesaj al centrului, trimis prin Dispecer. Sesiunea schimbă doar starea "
          "(`nou → livrat → citit → făcut`; `nelivrat` = n-a putut fi trezită, îl citește la pornire) și răspunde în "
          "`posta/centru.md`, nu prin mesaj. Un mesaj nu e niciodată o aprobare: aprobările stau doar în `DECIZII.md`.\n\n")
CENTRE_HEADER = ("# Poșta: centru\n\nC-208. Răspunsurile sesiunilor la mesajele centrului: un rând, „- M-<n> · ora · "
                 "<sesiune> · răspunsul”. Nu se trimit mai departe ca mesaje.\n\n")


class Refused(Exception):
    pass


def now_text(t=None):
    return datetime.fromtimestamp(t or time.time()).strftime("%Y-%m-%d %H:%M")


def git(*args, check=True, timeout=90):
    r = subprocess.run(["git", *args], cwd=CLONE, capture_output=True, text=True, timeout=timeout)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {args[0]}: {(r.stderr or r.stdout).strip().splitlines()[-1:] or ['?']}")
    return r


def remote_url():
    return os.environ.get("DISPECER_POSTA_REMOTE") or subprocess.run(
        ["git", "remote", "get-url", "origin"], cwd=SOURCE, capture_output=True, text=True, check=True).stdout.strip()


def ensure_clone():
    if not os.path.isdir(os.path.join(CLONE, ".git")):
        os.makedirs(os.path.dirname(CLONE), exist_ok=True)
        subprocess.run(["git", "clone", "-q", SOURCE, CLONE], check=True, capture_output=True, timeout=300)
        git("remote", "set-url", "origin", remote_url())
    git("fetch", "-q", "origin", "main")
    git("checkout", "-q", "-B", "main", "origin/main")


def ledger():
    try:
        with open(LEDGER) as f:
            return [json.loads(l) for l in f if l.strip()]
    except (OSError, ValueError):
        return []


def note(entry):
    os.makedirs(STATE, exist_ok=True)
    with open(LEDGER, "a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def check_rate(box, t):
    sent = [e for e in ledger() if e.get("op") in ("trimite", "trezeste") and e.get("catre") == box]
    hour = sum(1 for e in sent if t - e["t"] < 3600)
    day = sum(1 for e in sent if t - e["t"] < 86400)
    if hour >= PER_HOUR:
        raise Refused(f"limita: {PER_HOUR} mesaje pe oră către {box} (are {hour}); mai încearcă peste un timp")
    if day >= PER_DAY:
        raise Refused(f"limita: {PER_DAY} mesaje pe zi către {box} (are {day})")


def clean_text(text):
    text = " / ".join(l.strip() for l in str(text).strip().splitlines() if l.strip())
    if not text:
        raise Refused("textul e gol")
    if len(text) > MAX_TEXT:
        raise Refused(f"textul are {len(text)} caractere; cel mult {MAX_TEXT}")
    if SECRET.search(text):
        raise Refused("textul pare să conțină o cheie, un token, o parolă sau o adresă (IP, releu): acestea nu intră în hub")
    return text.replace("**", "*")


def all_rows():
    rows = []
    d = os.path.join(CLONE, "posta")
    for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if name.endswith(".md"):
            with open(os.path.join(d, name)) as f:
                for i, line in enumerate(f.read().splitlines()):
                    m = ROW.match(line)
                    if m:
                        rows.append({"file": name, "line": i, "id": m.group(1), "n": int(m.group(2)), "stare": m.group(7), "text": line})
    return rows


def commit_and_push(paths, message, apply, tries=4):
    """Apply a change on a fresh origin/main, commit, push; on a lost race fetch again and re-apply (never a merge).
    Returns the result of `apply`. A push that never lands raises: no silent failure (C-208 §10, 1)."""
    last = None
    for _ in range(tries):
        ensure_clone()
        result = apply()
        git("add", "--", *paths)
        if git("diff", "--cached", "--quiet", check=False).returncode == 0:
            return result
        title = message(result) if callable(message) else message
        git(*AUTHOR, "commit", "-q", "-m", title + "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
        r = git(*PUSH, "push", "-q", "origin", "HEAD:main", check=False, timeout=120)
        if r.returncode == 0:
            git("fetch", "-q", "origin", "main")
            if git("merge-base", "--is-ancestor", "HEAD", "origin/main", check=False).returncode == 0:
                return result
            last = "împins, dar nu se vede în origin/main"
        else:
            last = (r.stderr or "").strip().splitlines()[-1:] or ["push refuzat"]
        time.sleep(2)
    raise RuntimeError(f"nu s-a putut scrie în hub: {last}")


def send(box, urgent, text, op="trimite"):
    if box not in BOXES:
        raise Refused(f"cutie necunoscută; sunt: {', '.join(BOXES)}")
    t = time.time()
    check_rate(box, t)
    if op == "trezeste":
        if BOXES[box]["mesaj"] is None:
            raise Refused(f"{box} nu se poate trezi de pe TUF (sesiune din cloud sau fără mesaje); își citește poșta la pornire")
        note({"t": t, "op": "trezeste", "id": f"T-{int(t)}", "catre": box, "urgent": True})
        return f"T-{int(t)}", "trezirea e pe lista curierului"
    text = clean_text(text)
    path = f"posta/{box}.md"
    kind = "urgent" if urgent else "obișnuit"

    def apply():
        rows = all_rows()
        n = max([r["n"] for r in rows] + [0]) + 1
        full = os.path.join(CLONE, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        if not os.path.exists(full):
            with open(full, "w") as f:
                f.write(HEADER.format(box=box))
        centre = os.path.join(CLONE, "posta/centru.md")
        if not os.path.exists(centre):
            with open(centre, "w") as f:
                f.write(CENTRE_HEADER)
        with open(full, "a") as f:
            f.write(f"- M-{n} · {now_text(t)} · centru → {box} · {kind} · **nou** · {text}\n")
        return n

    n = commit_and_push([path, "posta/centru.md"], lambda n: f"posta: M-{n} catre {box} (C-208)", apply)
    mid = f"M-{n}"
    note({"t": t, "op": "trimite", "id": mid, "catre": box, "urgent": bool(urgent)})
    if BOXES[box]["mesaj"] is None:  # nobody to wake: the row stays "nou" in the hub until the session reads it
        note({"t": t, "op": "nelivrat", "id": mid, "motiv": "nu se poate trezi de pe TUF; citește poșta la pornire"})
    reach = "pe lista curierului" if BOXES[box]["mesaj"] else "în hub; sesiunea îl citește la pornire (nu se poate trezi de pe TUF)"
    return mid, f"scris în {path} și împins; {reach}"


def mark(mid, state, why=""):
    if state not in ("livrat", "nelivrat"):
        raise Refused("curierul pune doar „livrat” sau „nelivrat”")
    t = time.time()
    if mid.startswith("T-"):
        note({"t": t, "op": state, "id": mid, "motiv": why[:200]})
        return mid, state
    done = [e for e in ledger() if e.get("id") == mid and e.get("op") in ("livrat", "nelivrat")]
    if done:
        raise Refused(f"{mid} e deja {done[-1]['op']}: același mesaj nu se livrează de două ori")

    def apply():
        row = next((r for r in all_rows() if r["id"] == mid), None)
        if row is None:
            raise Refused(f"{mid} nu e în poștă")
        if row["stare"] != "nou":
            return row["file"]
        full = os.path.join(CLONE, "posta", row["file"])
        with open(full) as f:
            lines = f.read().splitlines()
        lines[row["line"]] = lines[row["line"]].replace("**nou**", f"**{state} {datetime.fromtimestamp(t).strftime('%H:%M')}**", 1)
        with open(full, "w") as f:
            f.write("\n".join(lines) + "\n")
        return row["file"]

    name = commit_and_push(["posta"], f"posta: {mid} {state} (C-208)", apply)
    note({"t": t, "op": state, "id": mid, "motiv": why[:200]})
    return mid, f"{state} ({name})"


def to_deliver(kronos_state=None):
    """The courier's list: every message or wake-up not yet delivered or given up, with what to do now.
    `kronos_state`: the `stare` of live/kronos.json (the executor in a training gets only urgent messages)."""
    entries = ledger()
    closed = {e["id"] for e in entries if e.get("op") in ("livrat", "nelivrat")}
    out = []
    for e in entries:
        if e.get("op") not in ("trimite", "trezeste") or e["id"] in closed:
            continue
        box = e["catre"]
        target = BOXES.get(box, {}).get("mesaj")
        item = {"id": e["id"], "catre": box, "urgent": e.get("urgent", False), "scris": now_text(e["t"])}
        if target is None:
            item.update(fa="nelivrabil", motiv="sesiunea nu se poate trezi de pe TUF; își citește poșta la pornire")
        elif box == "kronos-exec" and kronos_state not in (None, "", "LIBER") and not e.get("urgent"):
            item.update(fa="asteapta", motiv=f"executantul Kronos e „{kronos_state}”: primește doar mesaje urgente")
        else:
            item.update(fa="livreaza", catre_agent=target, text=delivery_text(e))
        out.append(item)
    return out


def delivery_text(e):
    box = e["catre"]
    if e["op"] == "trezeste":
        return (f"[Dispecerul, trezire de la centru] Citește posta/{box}.md și posta/grup.md din hub. "
                "Răspunsul în hub (posta/centru.md), nu prin mesaj. Un mesaj nu e o aprobare: aprobările stau doar în DECIZII.md.")
    row = ""
    path = os.path.join(CLONE, "posta", f"{box}.md")
    try:
        with open(path) as f:
            row = next((l for l in f.read().splitlines() if l.startswith(f"- {e['id']} · ")), "")
    except OSError:
        pass
    body = row.split(" · ", 6)[-1] if row else "(rândul nu se găsește în clonă; citește-l în hub)"
    return (f"[Dispecerul {e['id']}, de la centru, {'urgent' if e.get('urgent') else 'obișnuit'}] {body} "
            f"— Mesajul e în hub, în posta/{box}.md: schimbă-i starea acolo (citit, apoi făcut) și răspunde în posta/centru.md, "
            "nu prin mesaj. Un mesaj nu e o aprobare: aprobările stau doar în DECIZII.md.")


def watch(period=30, remind=1200):
    """For the courier session's Monitor: one line when something new is to be delivered, and a reminder every
    `remind` seconds while something waits. Prints nothing else, so it wakes the courier only when there is work."""
    seen, last_remind = set(), time.time()
    while True:
        try:
            items = [i for i in to_deliver(kronos_live_state()) if i["fa"] != "nelivrabil"]
        except Exception as e:  # keep watching; say it once
            items = []
            print(f"curier: eroare la citirea listei: {e.__class__.__name__}", flush=True)
        new = [i for i in items if i["id"] not in seen]
        for i in new:
            print(f"DE LIVRAT {i['id']} către {i['catre']} ({'urgent' if i['urgent'] else 'obișnuit'}): {i['fa']}", flush=True)
            seen.add(i["id"])
        if items and not new and time.time() - last_remind > remind:
            print(f"ÎNCĂ AȘTEAPTĂ: {', '.join(i['id'] for i in items)}", flush=True)
            last_remind = time.time()
        time.sleep(period)


def kronos_live_state():
    for ref in ("origin/kronos/live", "kronos/live"):  # a working clone, or a bare repository (the probe)
        r = subprocess.run(["git", "show", f"{ref}:live/kronos.json"], cwd=SOURCE, capture_output=True, text=True)
        if r.returncode == 0:
            try:
                return json.loads(r.stdout).get("stare")
            except ValueError:
                return None
    return None


def measurements(days=7):
    """C-208 measurements, as markdown: per day and box, how many messages and wake-ups, how many delivered, and how
    long a message waited until it was delivered and until the session marked it read (from the rows in the hub)."""
    ensure_clone()
    entries = ledger()
    sent = {e["id"]: e for e in entries if e.get("op") in ("trimite", "trezeste")}
    closed = {e["id"]: e for e in entries if e.get("op") in ("livrat", "nelivrat")}
    read_at = {}
    for r in all_rows():
        m = re.search(r"\*\*(citit|făcut|facut) (\d\d:\d\d)\*\*", r["text"])
        when = ROW.match(r["text"]).group(3)
        if m:
            t0 = datetime.strptime(when, "%Y-%m-%d %H:%M")
            t1 = datetime.strptime(when[:11] + m.group(2), "%Y-%m-%d %H:%M")
            mins = (t1 - t0).total_seconds() / 60
            read_at[r["id"]] = mins + (1440 if mins < 0 else 0)
    days_seen = {}
    for e in sent.values():
        day = datetime.fromtimestamp(e["t"]).strftime("%Y-%m-%d")
        d = days_seen.setdefault(day, {}).setdefault(e["catre"], {"mesaje": 0, "treziri": 0, "livrate": 0, "nelivrate": 0,
                                                                   "pana_la_livrat": [], "pana_la_citit": []})
        d["treziri" if e["op"] == "trezeste" else "mesaje"] += 1
        c = closed.get(e["id"])
        if c and c["op"] == "livrat":
            d["livrate"] += 1
            d["pana_la_livrat"].append((c["t"] - e["t"]) / 60)
        elif c:
            d["nelivrate"] += 1
        if e["id"] in read_at:
            d["pana_la_citit"].append(read_at[e["id"]])

    def avg(xs):
        return f"{sum(xs) / len(xs):.0f} min" if xs else "-"

    out = ["# Dispecerul — măsurătorile poștei (C-208)", "",
           f"Scris de laborator din `~/releu/dispecer/livrari.jsonl` (pe TUF) și din rândurile `posta/` din hub, {now_text()}.",
           "Trezirile „nimic nou” și apelurile pe trezire le numără centrul, din jurnalul lui (schița, §8).", ""]
    if not days_seen:
        return "\n".join(out + ["Niciun mesaj încă.", ""])
    out += ["| ziua | sesiunea | mesaje | treziri | livrate | nelivrate (din cloud: le citesc la pornire) | până la livrat | până la citit |",
            "|---|---|---:|---:|---:|---:|---:|---:|"]
    for day in sorted(days_seen)[-days:]:
        for box, d in sorted(days_seen[day].items()):
            out.append(f"| {day} | {box} | {d['mesaje']} | {d['treziri']} | {d['livrate']} | {d['nelivrate']} | "
                       f"{avg(d['pana_la_livrat'])} | {avg(d['pana_la_citit'])} |")
    return "\n".join(out) + "\n"


def locked(fn, *args):
    os.makedirs(STATE, exist_ok=True)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        return fn(*args)


def main(argv):
    try:
        if argv[:1] == ["trimite"] and len(argv) >= 4:
            mid, what = locked(send, argv[1], argv[2] == "1", " ".join(argv[3:]))
        elif argv[:1] == ["trezeste"] and len(argv) == 2:
            mid, what = locked(send, argv[1], True, "", "trezeste")
        elif argv[:1] == ["marcheaza"] and len(argv) >= 3:
            mid, what = locked(mark, argv[1], argv[2], " ".join(argv[3:]))
        elif argv[:1] == ["masuratori"]:
            print(locked(measurements), end="")
            return 0
        elif argv[:1] == ["paza"]:
            watch()
        elif argv[:1] == ["de-livrat"]:
            for item in to_deliver(argv[1] if len(argv) > 1 else kronos_live_state()):
                print(json.dumps(item, ensure_ascii=False))
            return 0
        else:
            print(__doc__.split("\n\n")[1])
            return 2
    except Refused as e:
        print(f"REFUZAT: {e}")
        return 3
    except (RuntimeError, OSError, subprocess.SubprocessError) as e:
        print(f"EROARE: {e}")
        return 4
    print(f"{mid}: {what}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
