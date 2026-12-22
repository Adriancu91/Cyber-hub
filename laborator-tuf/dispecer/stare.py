#!/usr/bin/env python3
"""The Dispatcher, stage 1 (C-207): a read-only picture of the whole project, without Claude and without tokens.

It reads the hub (a `git fetch`, then only `origin/main` and the two live branches; the working tree is never touched),
and on TUF: the relay journal, the CI loop, the board-candidate log, the disk and the load. It writes nothing anywhere.

  stare.py                     the state, as text (what the `stare` tool and the page show)
  stare.py --json              the same, as JSON
  stare.py context <category>  one sheet (C-207, the "Context" section): kronos, os, cyber-gpu, navigator, placa,
                               puntea, dispecer, laborator, reguli, aprobari
  stare.py jurnal | alarme | placa | rezultate     one part only

Clean-room, written for this project; the idea of one status page over many workers is generic (any CI dashboard)."""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta

HOME = os.path.expanduser("~")
HUB = os.environ.get("DISPECER_HUB", os.path.join(HOME, "proiecte/cyber-hub"))
RELAY_LOG = os.environ.get("DISPECER_RELEU", os.path.join(HOME, "releu/jurnal.txt"))
CI_OUT = os.path.join(HOME, "laborator-ci/ci-tuf.out")
CAND_LOG = os.path.join(HOME, "cyber-candidat/candidat.log")
REF = "origin/main"

# Who is who in the hub history. `quiet_h`: after this many hours without a sign the session counts as silent.
SESSIONS = [
    {"id": "centru", "nume": "Centrul de comandă", "author": "Centrul de comanda", "quiet_h": 8},
    {"id": "kronos", "nume": "Kronos (supraveghetor)", "author": "Claude (supraveghetor)", "stare": "stare/kronos.md", "quiet_h": 8},
    {"id": "kronos-exec", "nume": "Kronos executant (workstation)", "branch": "origin/kronos/live", "quiet_h": None},
    {"id": "os", "nume": "Cyber Universe OS", "author": "Adriancu91", "prefix": "cyber-universe", "stare": "stare/cyber-universe.md",
     "lucru": "in-lucru/cyber-universe.md", "quiet_h": 8},
    {"id": "navigator", "nume": "Navigator", "prefix": "navigator", "stare": "stare/navigator.md", "lucru": "in-lucru/navigator.md", "quiet_h": 8},
    {"id": "cyber-gpu", "nume": "Cyber-GPU", "prefix": "cyber-gpu", "stare": "stare/cyber-gpu.md", "lucru": "in-lucru/cyber-gpu.md", "quiet_h": 24},
    {"id": "laborator-tuf", "nume": "Laborator TUF", "author": "Laborator TUF", "stare": "stare/laborator-tuf.md",
     "lucru": "in-lucru/laborator-tuf.md", "quiet_h": 8},
]
# Commits the OS itself sends (reports, the on-board agent): signs that the workstation runs the OS.
OS_MACHINE_AUTHOR = "Adrian"
NOISE = ("raport din OS", "starea live", "starea cozii de teste OS")

# Context sheets: which session, which words in orders and decisions.
CONTEXT = {
    "kronos": {"sesiune": "kronos", "cuvinte": ["kronos"]},
    "os": {"sesiune": "os", "cuvinte": ["cyber-universe", " OS"]},
    "cyber-gpu": {"sesiune": "cyber-gpu", "cuvinte": ["cyber-gpu", "GPU"]},
    "navigator": {"sesiune": "navigator", "cuvinte": ["navigator"]},
    "laborator": {"sesiune": "laborator-tuf", "cuvinte": ["laborator"]},
    "placa": {"sesiune": None, "cuvinte": ["placa", "placă", "coada"]},
    "puntea": {"sesiune": None, "cuvinte": ["punte", "C-202", "C-206"]},
    "dispecer": {"sesiune": None, "cuvinte": ["dispecer", "C-207"]},
    "reguli": {"sesiune": None, "cuvinte": ["regul"]},
    "aprobari": {"sesiune": None, "cuvinte": ["DA", "„da”", "aprob"]},
}


def run(*cmd, cwd=None, timeout=30):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return r.stdout if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def git(*args):
    return run("git", *args, cwd=HUB)


def show(path, ref=REF):
    return git("show", f"{ref}:{path}")


def ago(seconds):
    """'acum 5 min' / 'acum 3 h 10 min' / 'acum 2 zile'."""
    if seconds is None:
        return "niciodată"
    m = int(seconds // 60)
    if m < 1:
        return "acum"
    if m < 60:
        return f"acum {m} min"
    h, m = divmod(m, 60)
    if h < 48:
        return f"acum {h} h {m} min" if m else f"acum {h} h"
    return f"acum {h // 24} zile"


def hhmm(ts):
    return datetime.fromtimestamp(ts).strftime("%d.%m %H:%M")


# ---- the hub ---------------------------------------------------------------------------------------------------

def fetch():
    """Bring origin/* up to date. Touches only the remote-tracking refs, never the working tree."""
    try:
        return subprocess.run(["git", "fetch", "-q", "origin", "main", "kronos/live", "os/live"], cwd=HUB,
                              capture_output=True, timeout=60).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def commits(days=8, ref=REF):
    out = git("log", ref, f"--since={days}.days", "--format=%at\x1f%an\x1f%s")
    rows = []
    for line in out.splitlines():
        parts = line.split("\x1f")
        if len(parts) == 3:
            rows.append({"t": int(parts[0]), "autor": parts[1], "titlu": parts[2]})
    return rows


def owner(c):
    """Which session made this hub commit (None: the OS machine itself, or unknown)."""
    if c["autor"] == OS_MACHINE_AUTHOR:
        return "os-masina"
    for s in SESSIONS:
        if "author" in s and c["autor"] == s["author"] and "prefix" not in s:
            return s["id"]
    for s in SESSIONS:
        if "prefix" in s and c["titlu"].startswith(s["prefix"] + ":"):
            if "author" not in s or c["autor"] == s["author"]:
                return s["id"]
    return None


def line_of(path):
    text = show(path).strip()
    return text.splitlines()[0] if text else ""


def updated(path):
    """The 'Actualizat:' line of a status file -> (datetime or None, the text after it)."""
    for line in show(path).splitlines():
        if "Actualizat:" in line:
            m = re.search(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2})", line)
            when = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M") if m else None
            return when, re.sub(r"\*\*", "", line).strip()
    return None, ""


def section(path, title):
    """The lines under '## <title>' of a hub file."""
    out, inside = [], False
    for line in show(path).splitlines():
        if line.startswith("## "):
            inside = line[3:].strip().lower().startswith(title.lower())
            continue
        if inside and line.strip():
            out.append(line.rstrip())
    return out


# ---- TUF ------------------------------------------------------------------------------------------------------

def tail(path, n):
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - 64 * 1024))
            return f.read().decode("utf-8", "replace").splitlines()[-n:]
    except OSError:
        return []


def relay():
    lines = tail(RELAY_LOG, 4000)
    linked, last_up, last_down, last_tool = False, None, None, None
    for line in lines:
        if "OS-ul legat si dovedit" in line:
            linked, last_up = True, line[:19]
        elif "punte: OS-ul" in line and ("cazut" in line or "inchis" in line):
            linked, last_down = False, line[:19]
        elif "releu pornit" in line:
            linked = False
        elif re.search(r"punte: (stare|listeaza|citeste|scrie|copiaza|lista-verifica|tools/call): 200", line):
            last_tool = line[:19]
    active = run("systemctl", "--user", "is-active", "releu-telecomanda").strip() == "active"
    return {"activ": active, "os_legat": linked and active, "legat_la": last_up, "cazut_la": last_down, "ultima_unealta": last_tool}


def tuf():
    disk = shutil.disk_usage(HOME)
    load = os.getloadavg()[0]
    with open("/proc/uptime") as f:
        up = float(f.read().split()[0])
    ci_alive = bool(run("pgrep", "-f", "ci-tuf.sh").strip())
    return {"pornit_de": ago(up).replace("acum ", ""), "incarcare": round(load, 1), "nuclee": os.cpu_count(),
            "liber_gb": disk.free // 10**9, "ci_viu": ci_alive, "ci": [l.strip() for l in tail(CI_OUT, 2)],
            "candidat": (tail(CAND_LOG, 1) or [""])[0].strip(), "releu": relay()}


# ---- the parts ------------------------------------------------------------------------------------------------

def sessions(rows, now):
    out = []
    for s in SESSIONS:
        if "branch" in s:
            got = git("log", "-1", "--format=%at\x1f%s", s["branch"]).strip().split("\x1f")
            last = {"t": int(got[0]), "titlu": got[1]} if len(got) == 2 and got[0].isdigit() else None
        else:
            mine = [c for c in rows if owner(c) == s["id"]]
            last = mine[0] if mine else None
        t = last["t"] if last else None
        age = now - t if t else None
        if age is None:
            mood = "tăcut" if s["quiet_h"] else "fără semn"
        elif age < 3600:
            mood = "activ"
        elif s["quiet_h"] is None:
            mood = "scrie doar cât rulează o antrenare"
        elif age < s["quiet_h"] * 3600:
            mood = "inactiv"
        else:
            mood = "tăcut"
        work = line_of(s["lucru"]) if s.get("lucru") else ""
        if not work and s.get("stare"):
            work = updated(s["stare"])[1]
        if s["id"] == "kronos-exec":
            j = {}
            try:
                j = json.loads(show("live/kronos.json", "origin/kronos/live") or "{}")
            except ValueError:
                pass
            work = " · ".join(str(j[k]) for k in ("stare", "sarcina", "rulare", "actualizat") if j.get(k))
        out.append({"id": s["id"], "nume": s["nume"], "stare": mood, "ultimul_semn": ago(age), "ultimul_commit": last["titlu"][:140] if last else "",
                    "lucreaza_la": work[:200], "tacut_ore": round(age / 3600, 1) if age else None, "prag_ore": s["quiet_h"]})
    return out


def board(rows, now, rel):
    lines = [l for l in show("placa/coada-os-stare.md").splitlines() if l.startswith("Q-")]
    running = None
    last = {}
    for l in lines:
        m = re.match(r"(Q-\d+) · (\w+) (\d\d:\d\d)", l)
        if m:
            last[m.group(1)] = (m.group(2), m.group(3), l)
    for q, (kind, at, l) in last.items():
        if kind == "PORNIT":
            running = f"{q} pornit la {at} ({l.split('·', 3)[-1].strip()[:90]})"
    k = {}
    try:
        k = json.loads(show("live/kronos.json", "origin/kronos/live") or "{}")
    except ValueError:
        pass
    os_sign = next((c for c in rows if owner(c) == "os-masina"), None)
    exec_t = git("log", "-1", "--format=%at", "origin/kronos/live").strip()
    exec_t = int(exec_t) if exec_t.isdigit() else None
    if rel["os_legat"]:
        where = "în Cyber Universe OS (legat la releu acum)"
    elif os_sign and now - os_sign["t"] < 30 * 60:
        where = f"în Cyber Universe OS (ultimul raport {ago(now - os_sign['t'])})"
    elif k.get("stare") and k.get("stare") != "LIBER" and exec_t and now - exec_t < 6 * 3600:
        where = f"în Windows, Kronos rulează {k.get('rulare', '')}"
    else:
        where = "necunoscut (niciun semn proaspăt)"
    centre = [c for c in rows if c["autor"] == "Centrul de comanda" and re.match(r"(COADA|coada-os|Q-\d|PORNIT|placa|urgenta)", c["titlu"])][:3]
    return {"workstation": where,
            "os_ultimul_semn": ago(now - os_sign["t"]) if os_sign else "niciodată",
            "windows_kronos": " · ".join(str(k[x]) for x in ("stare", "rulare", "actualizat") if k.get(x)) or "necunoscut",
            "coada_os_ruleaza": running or "nimic pornit (ultimul rând e GATA)",
            "coada_os_ultimele": [l[:160] for l in lines[-4:]],
            "centrul_despre_placa": [f"{hhmm(c['t'])} · {c['titlu'][:140]}" for c in centre]}


def results(rows):
    lines = [l for l in show("placa/coada-os-stare.md").splitlines() if l.startswith("Q-") and " GATA " in l]
    rec = {}
    try:
        rec = json.loads(show("placa/record.json") or "{}")
    except ValueError:
        pass
    verdicts = [f"{hhmm(c['t'])} · {c['titlu'][:150]}" for c in rows if re.search(r"TRECE|NU TRECE|GATA DE TEST|record", c["titlu"])][:6]
    return {"ultimele_gata": [l[:200] for l in lines[-5:]],
            "record": f"{rec.get('simboluri_s')} simboluri/s ({rec.get('procent_windows')} % din Windows), {rec.get('versiune')}, {rec.get('data')}" if rec else "",
            "verdicte_si_versiuni": verdicts}


def day_journal(rows, now):
    start = datetime.fromtimestamp(now).replace(hour=0, minute=0, second=0).timestamp()
    today = [c for c in rows if c["t"] >= start]
    groups = {}
    noise = {}
    for c in reversed(today):
        who = owner(c) or "altii"
        if who == "os-masina" or any(n in c["titlu"] for n in NOISE):
            noise[who] = noise.get(who, 0) + 1
            continue
        groups.setdefault(who, []).append(f"{datetime.fromtimestamp(c['t']).strftime('%H:%M')} {c['titlu'][:130]}")
    return {"rapoarte_automate": sum(noise.values()), "pe_sesiuni": groups}


def alarms(sess, t, brd, now):
    out = []
    for s in sess:
        if s["stare"] == "tăcut":
            out.append(f"{s['nume']}: tăcut ({s['ultimul_semn']}, pragul {s['prag_ore']} h)")
        if s["lucreaza_la"].startswith("ocupat"):
            m = re.search(r"început (\d{4}-\d{2}-\d{2} \d{2}:\d{2})", s["lucreaza_la"])
            if m and now - datetime.strptime(m.group(1), "%Y-%m-%d %H:%M").timestamp() > 3 * 3600:
                out.append(f"{s['nume']}: „ocupat” de peste 3 h (se consideră părăsit, REGULI)")
    if t.get("hub_vechi"):
        out.append("Hub: nu s-a putut împrospăta (git fetch a eșuat); starea poate fi veche")
    if not t["ci_viu"]:
        out.append("TUF: bucla de teste (ci-tuf.sh) nu rulează")
    if not t["releu"]["activ"]:
        out.append("TUF: releul nu rulează")
    if t["liber_gb"] < 80:
        out.append(f"TUF: doar {t['liber_gb']} GB liberi pe disc")
    if t["incarcare"] > (t["nuclee"] or 16) * 1.5:
        out.append(f"TUF: încărcare mare ({t['incarcare']})")
    if brd["workstation"].startswith("necunoscut"):
        out.append("Workstation: niciun semn proaspăt (nici OS legat, nici raport, nici Kronos în lucru)")
    return out


def state():
    now = time.time()
    fresh = fetch()
    rows = commits()
    t = tuf()
    sess = sessions(rows, now)
    brd = board(rows, now, t["releu"])
    t["hub_vechi"] = not fresh
    hub_t = git("log", "-1", "--format=%ct", REF).strip()
    hub = ("proaspăt" if fresh else "NEÎMPROSPĂTAT (git fetch a eșuat)") + (f", ultimul commit {ago(now - int(hub_t))}" if hub_t.isdigit() else "")
    return {"ora": datetime.fromtimestamp(now).strftime("%Y-%m-%d %H:%M"), "hub": hub, "sesiuni": sess, "placa": brd,
            "rezultate": results(rows), "tuf": t, "alarme": alarms(sess, t, brd, now), "jurnal": day_journal(rows, now)}


# ---- context sheets -------------------------------------------------------------------------------------------

def open_orders(words):
    text = show("COMENZI.md")
    out = []
    for block in re.split(r"\n(?=### C-)", text):
        if not block.startswith("### C-"):
            continue
        head = block.splitlines()[0]
        st = re.search(r"^- stare: (\S+)", block, re.M)
        if st and st.group(1) in ("nou", "preluat") and any(w.lower() in head.lower() for w in words):
            out.append(head[4:].strip()[:160])
    return out


def decisions(words, n=5):
    lines = [l for l in show("DECIZII.md").splitlines() if l.startswith("- 20")]
    return [l[2:220] for l in lines if any(w.lower() in l.lower() for w in words)][-n:]


def context(category):
    c = CONTEXT.get(category)
    if not c:
        return {"eroare": f"categorie necunoscută; sunt: {', '.join(CONTEXT)}"}
    fetch()
    now = time.time()
    rows = commits(days=14)
    s = next((x for x in SESSIONS if x["id"] == c["sesiune"]), None)
    sheet = {"categorie": category, "scris": datetime.fromtimestamp(now).strftime("%Y-%m-%d %H:%M"),
             "sursa": "hub origin/main, scris de program (doar citire)"}
    if s and s.get("stare"):
        when, line = updated(s["stare"])
        old = when is None or (datetime.now() - when) > timedelta(hours=48)
        sheet["acum"] = section(s["stare"], "Acum")[:12]
        sheet["urmeaza"] = section(s["stare"], "Urmează")[:10]
        sheet["actualizat"] = line + ("  [VECHI: peste 48 h]" if old else "")
    if category == "placa":
        sheet["acum"] = board(rows, now, relay())["coada_os_ultimele"]
    if category == "puntea":
        r = relay()
        sheet["acum"] = [f"releul activ: {'da' if r['activ'] else 'NU'}; OS legat: {'da' if r['os_legat'] else 'nu'}; "
                         f"legat ultima oară: {r['legat_la'] or '-'}; căzut: {r['cazut_la'] or '-'}; ultima unealtă: {r['ultima_unealta'] or '-'}"]
    sheet["ordine_deschise"] = open_orders(c["cuvinte"])
    sheet["decizii"] = decisions(c["cuvinte"])
    mine = [x for x in rows if (s and owner(x) == s["id"]) or (not s and any(w.lower() in x["titlu"].lower() for w in c["cuvinte"]))]
    sheet["ultimii_pasi"] = [f"{hhmm(x['t'])} · {x['titlu'][:140]}" for x in mine if not any(n in x["titlu"] for n in NOISE)][:5]
    return sheet


# ---- text -----------------------------------------------------------------------------------------------------

def text(st, part=None):
    out = []
    if part in (None, "sesiuni"):
        out.append(f"STAREA PROIECTULUI · {st['ora']} · hub {st['hub']}")
        out.append("")
        out.append("Sesiunile:")
        for s in st["sesiuni"]:
            out.append(f"- {s['nume']}: {s['stare']}, ultimul semn {s['ultimul_semn']}")
            if s["lucreaza_la"]:
                out.append(f"    {s['lucreaza_la']}")
    if part in (None, "placa"):
        b = st["placa"]
        out += ["", "Placa / workstation:", f"- workstation: {b['workstation']}", f"- coada OS: {b['coada_os_ruleaza']}",
                f"- Kronos în Windows: {b['windows_kronos']}", f"- ultimul semn din OS: {b['os_ultimul_semn']}"]
        out += [f"- centrul: {x}" for x in b["centrul_despre_placa"]]
    if part in (None, "rezultate"):
        r = st["rezultate"]
        out += ["", "Rezultate:"] + [f"- {x}" for x in r["ultimele_gata"][-3:]] + [f"- {x}" for x in r["verdicte_si_versiuni"][:4]]
        if r["record"]:
            out.append(f"- recordul de viteză: {r['record']}")
    if part in (None, "tuf"):
        t = st["tuf"]
        rl = t["releu"]
        out += ["", "TUF:", f"- pornit de {t['pornit_de']}, încărcare {t['incarcare']} pe {t['nuclee']} nuclee, {t['liber_gb']} GB liberi",
                f"- bucla de teste: {'rulează' if t['ci_viu'] else 'OPRITĂ'}; {t['ci'][-1] if t['ci'] else ''}",
                f"- releul: {'activ' if rl['activ'] else 'OPRIT'}; OS legat: {'da' if rl['os_legat'] else 'nu'}"
                f" (legat {rl['legat_la'] or '-'}, căzut {rl['cazut_la'] or '-'})"]
    if part in (None, "alarme"):
        out += ["", "Alarme:"] + ([f"- {a}" for a in st["alarme"]] or ["- niciuna"])
    if part == "jurnal":
        j = st["jurnal"]
        out += [f"JURNALUL ZILEI · {st['ora']} · rapoarte automate: {j['rapoarte_automate']}"]
        for who, items in j["pe_sesiuni"].items():
            out += ["", f"{who}:"] + [f"- {x}" for x in items[-15:]]
    return "\n".join(out).strip() + "\n"


def context_text(sheet):
    if "eroare" in sheet:
        return sheet["eroare"] + "\n"
    out = [f"CONTEXT · {sheet['categorie']} · scris {sheet['scris']} ({sheet['sursa']})"]
    if sheet.get("actualizat"):
        out.append(sheet["actualizat"])
    for key, title in (("acum", "Acum"), ("urmeaza", "Urmează"), ("ordine_deschise", "Ordine deschise"),
                       ("decizii", "Decizii în vigoare (ultimele)"), ("ultimii_pasi", "Ultimii pași")):
        if sheet.get(key):
            out += ["", title + ":"] + [x if x.startswith(("-", " ", "1", "2", "3", "4", "5")) else f"- {x}" for x in sheet[key]]
    return "\n".join(out) + "\n"


def main(argv):
    if argv[:1] == ["context"]:
        sheet = context(argv[1] if len(argv) > 1 else "")
        print(json.dumps(sheet, ensure_ascii=False, indent=1) if "--json" in argv else context_text(sheet), end="")
        return
    st = state()
    if "--json" in argv:
        print(json.dumps(st, ensure_ascii=False, indent=1))
    else:
        part = argv[0] if argv and argv[0] in ("sesiuni", "placa", "rezultate", "tuf", "alarme", "jurnal") else None
        print(text(st, part), end="")


if __name__ == "__main__":
    main(sys.argv[1:])
