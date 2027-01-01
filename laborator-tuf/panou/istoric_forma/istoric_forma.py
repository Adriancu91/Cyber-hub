#!/usr/bin/env python3
"""Turns the panel's Kronos history (kronos-istoric.jsonl) into the chat window's "original" file, in the form of
echipa-25/e25-chat-unelte/FORMA.md, so the TUF tab's chats go down the same road as the OS window's (C-220, centre's
note 1 Jan 17:54: only a change of form, not one word changed; the file stays on TUF).

  istoric_forma.py --istoric F.jsonl --model NUME --suma SHA256|SUMA8 --de-la "AAAA-LL-ZZ HH:MM" [--pana-la ...]
                   --dosar DIR [--pauza-min 30]

- Picks the history rows with de_la <= ora_s < pana_la (Romania local time): the panel does not record which model
  answered, so the time window says it (the model was loaded at a known minute).
- One file per day: DIR/AAAA-LL-ZZ_<model>_<suma8>-original.txt. First line: the window's title, with the day and the
  HH:MM of that day's first question. Then "Întrebare: <q>" / "Răspuns: <a>" per row, in time order; a blank line before
  a new discussion = the gap between two rows is at least --pauza-min minutes (the panel has no "clear" button).
- Words are never changed. A text that cannot be written without changing it (a blank line inside it, or a line that
  would read as "Întrebare:" / "Răspuns:") stops everything with code 2 and nothing written; so does a day file already
  there whose content is not the start of the new one (the files only grow).
"""
import argparse, datetime, json, os, re, sys
from pathlib import Path

KEY = re.compile(r"^\s*(î|i)ntrebare\s*:|^\s*r(ă|a)spuns\s*:", re.IGNORECASE)

class Stop(Exception):
    pass

def local_ts(s):
    return datetime.datetime.strptime(s, "%Y-%m-%d %H:%M").timestamp()

def check_text(t, what, idx):
    lines = t.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    for k, ln in enumerate(lines):
        if ln.strip() == "" and 0 < k < len(lines) - 1:
            raise Stop(f"randul {idx}: {what} are o linie goala inauntru; nu pot scrie fara sa schimb forma")
        if k > 0 and KEY.match(ln):
            raise Stop(f"randul {idx}: {what} are un rand care s-ar citi ca intrebare/raspuns nou")
    # Leading/trailing blank lines carry no words; FORMA's normalisation N drops them too.
    return "\n".join(lines).strip("\n")

def build(rows, model, suma8, pauza_s):
    """rows: [(ora_s, q, a)] sorted. Returns {day: text}."""
    days = {}
    for ts, q, a in rows:
        d = datetime.datetime.fromtimestamp(ts)
        days.setdefault(d.strftime("%Y-%m-%d"), []).append((ts, d, q, a))
    out = {}
    for day, items in days.items():
        title = (f"Discuții cu Kronos · {day} · de la {items[0][1].strftime('%H:%M')} · model {model}_{suma8}"
                 " · originalul, scris de fereastra")
        parts, prev = [title], None
        for ts, d, q, a in items:
            if prev is not None and ts - prev >= pauza_s:
                parts.append("")
            parts.append("Întrebare: " + q)
            parts.append("Răspuns: " + a)
            prev = ts
        out[day] = "\n".join(parts) + "\n"
    return out

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--istoric", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--suma", required=True)
    ap.add_argument("--de-la", required=True)
    ap.add_argument("--pana-la")
    ap.add_argument("--dosar", required=True)
    ap.add_argument("--pauza-min", type=int, default=30)
    a = ap.parse_args(argv)
    model = a.model[:-4] if a.model.endswith(".kgr") else a.model
    suma8 = a.suma.lower()[:8]
    try:
        if not re.fullmatch(r"[0-9a-f]{8}", suma8):
            raise Stop("suma trebuie sa inceapa cu 8 semne hex")
        if not re.fullmatch(r"[A-Za-z0-9._-]+", model):
            raise Stop("numele modelului are semne care nu merg intr-un nume de fisier")
        lo = local_ts(a.de_la)
        hi = local_ts(a.pana_la) if a.pana_la else float("inf")
        rows = []
        with open(a.istoric, encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                if not line.strip():
                    continue
                r = json.loads(line)
                ts = float(r["ora_s"])
                if lo <= ts < hi:
                    rows.append((ts, check_text(str(r["intrebare"]), "intrebarea", i),
                                 check_text(str(r["raspuns"]), "raspunsul", i)))
        rows.sort(key=lambda x: x[0])
        files = build(rows, model, suma8, a.pauza_min * 60)
        dosar = Path(a.dosar)
        plan = []
        for day, text in sorted(files.items()):
            p = dosar / f"{day}_{model}_{suma8}-original.txt"
            if p.exists():
                old = p.read_text(encoding="utf-8")
                if not text.startswith(old):
                    raise Stop(f"{p.name} exista si nu e inceputul celui nou (fisierele doar cresc); nimic scris")
            plan.append((p, text))
    except Stop as e:
        print("OPRIT:", e, file=sys.stderr)
        return 2
    dosar.mkdir(parents=True, exist_ok=True)
    for p, text in plan:
        tmp = p.with_suffix(".txt.tmp")
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, p)
        print(f"{p.name}: {text.count(chr(10) + 'Întrebare: ') + text.startswith('Întrebare: ')} perechi")
    if not plan:
        print("nicio pereche in fereastra de timp")
    return 0

if __name__ == "__main__":
    sys.exit(main())
