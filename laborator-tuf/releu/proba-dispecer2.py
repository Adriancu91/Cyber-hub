#!/usr/bin/env python3
"""The proof of the Dispatcher's stage 2 (C-208): the real releu.py with --dispecer on 127.0.0.1, the post written to a
test hub (a bare repository in a temporary folder, never the real hub), the commands connector behind its own token,
every guard of C-208 §10, and the new read tools on the real hub (read only).

    python3 proba-dispecer2.py          one line per check; exit code 0 = all passed"""
import importlib.util
import json
import time
import os
import subprocess
import sys
import tempfile
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
DISP = os.path.join(HERE, "..", "dispecer")


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pd = load("proba_dispecer", "proba-dispecer.py")
pp = pd.pp
check, http = pp.check, pp.http


def sh(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True).stdout


def test_hub(root):
    """A bare 'hub' with main, kronos/live (the executor in a training) and os/live; -> (bare path, a reader clone)."""
    bare, seed = os.path.join(root, "hub.git"), os.path.join(root, "seed")
    sh("git", "init", "-q", "--bare", bare)
    sh("git", "init", "-q", "-b", "main", seed)
    with open(os.path.join(seed, "README.md"), "w") as f:
        f.write("hub de proba\n")
    sh("git", "add", ".", cwd=seed)
    sh("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init", cwd=seed)
    sh("git", "push", "-q", bare, "main", cwd=seed)
    sh("git", "checkout", "-q", "-b", "kronos/live", cwd=seed)
    os.makedirs(os.path.join(seed, "live"))
    with open(os.path.join(seed, "live/kronos.json"), "w") as f:
        json.dump({"stare": "ANTRENARE"}, f)
    sh("git", "add", ".", cwd=seed)
    sh("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "live", cwd=seed)
    sh("git", "push", "-q", bare, "kronos/live", cwd=seed)
    sh("git", "push", "-q", bare, "main:os/live", cwd=seed)
    reader = os.path.join(root, "reader")
    sh("git", "clone", "-q", "-b", "main", bare, reader)
    return bare, reader


def rpc(pub, path, token, method, params=None, mid=1):
    h = {"Authorization": f"Bearer {token}", "Mcp-Method": method}  # as claude.ai sends them (2026-07-28)
    if method == "tools/call":
        h["Mcp-Name"] = (params or {}).get("name", "")
    st, _, b = http(pub, "POST", path, {"jsonrpc": "2.0", "id": mid, "method": method, "params": params or {}}, h)
    return st, (json.loads(b) if b else None)


def call(pub, token, name, args, path="/dispecer-comenzi"):
    st, r = rpc(pub, path, token, "tools/call", {"name": name, "arguments": args})
    res = r["result"]
    return st, "".join(c.get("text", "") for c in res["content"]), res["isError"]


def shown(bare, path):
    r = subprocess.run(["git", "--git-dir", bare, "show", f"main:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def count(bare):
    return int(sh("git", "--git-dir", bare, "rev-list", "--count", "main").strip())


def ledger(state):
    try:
        return [json.loads(l) for l in open(os.path.join(state, "livrari.jsonl")) if l.strip()]
    except OSError:
        return []


def main():
    root = tempfile.mkdtemp()
    bare, reader = test_hub(root)
    state = os.path.join(root, "stare")
    os.environ.update({"DISPECER_STARE": state, "DISPECER_POSTA_CLONA": os.path.join(root, "clona"),
                       "DISPECER_POSTA_SURSA": bare, "DISPECER_POSTA_REMOTE": bare, "DISPECER_HUB": reader})
    work = tempfile.mkdtemp()
    proc, pub, phone, public = pd.start(work, True)
    try:
        run(pub, phone, public, bare, state)
    finally:
        proc.terminate()
        proc.wait(5)
    log = open(os.path.join(work, "jurnal.txt")).read()
    check("dispecer-comenzi: trimite: 200" in log and "Bearer" not in log and "Proba C-208" not in log,
          "jurnalul are chemările comenzilor, fără tokenuri și fără textul mesajelor")
    read_tools()
    print("DISPECERUL, ETAPA 2: TOATE VERIFICARILE AU TRECUT" if not pp.problems else f"DISPECERUL, ETAPA 2: {len(pp.problems)} verificari esuate")
    sys.exit(1 if pp.problems else 0)


def run(pub, phone, public, bare, state):
    cmd, disp, mcp = public + "/dispecer-comenzi", public + "/dispecer", public + "/mcp"
    st, h, _ = http(pub, "POST", "/dispecer-comenzi", {"jsonrpc": "2.0", "id": 1, "method": "ping"})
    check(st == 401 and "oauth-protected-resource/dispecer-comenzi" in h.get("www-authenticate", ""),
          f"comenzile fără token: 401 cu metadatele lor ({st})")
    st, _, b = http(pub, "GET", "/.well-known/oauth-protected-resource/dispecer-comenzi")
    check(st == 200 and json.loads(b)["resource"] == cmd and json.loads(b)["resource_name"] == "Dispecerul (comenzi)",
          "metadatele resursei /dispecer-comenzi")
    _, ctok, _, page, st = pd.oauth(pub, phone, cmd)
    check(st == 200 and ctok and "posta/" in page and "nu aprobă nimic" in page,
          "OAuth pentru comenzi; pagina de acord spune că scrie în posta/ și nu aprobă nimic")
    _, rtok, _, _, _ = pd.oauth(pub, phone, disp)
    _, ptok, _, _, _ = pd.oauth(pub, phone, mcp)
    st1, _ = rpc(pub, "/dispecer-comenzi", rtok, "ping")
    st2, _ = rpc(pub, "/dispecer-comenzi", ptok, "ping")
    st3, _ = rpc(pub, "/dispecer", ctok, "ping")
    st4, _ = rpc(pub, "/mcp", ctok, "ping")
    check((st1, st2, st3, st4) == (401, 401, 401, 401),
          f"tokenul de citire și cel al punții NU merg pe comenzi; cel de comenzi NU merge pe citire sau pe punte ({st1} {st2} {st3} {st4})")
    st, r = rpc(pub, "/dispecer-comenzi", ctok, "tools/list")
    names = [t["name"] for t in r["result"]["tools"]]
    check(names == ["trimite", "trezeste", "posta"], f"uneltele comenzilor: {names}")
    st, r = rpc(pub, "/dispecer", rtok, "tools/list")
    check(not {"trimite", "trezeste"} & {t["name"] for t in r["result"]["tools"]}, "conectorul de citire rămâne fără unelte care scriu")

    # (1) a message to a cloud session: in the hub first; nobody to wake.
    st, text, bad = call(pub, ctok, "trimite", {"sesiune": "cyber-universe", "text": "Proba C-208: citește poșta."})
    row = [l for l in shown(bare, "posta/cyber-universe.md").splitlines() if l.startswith("- M-1 ")]
    check(not bad and text.startswith("M-1:") and row and "· centru → cyber-universe · obișnuit · **nou** ·" in row[0],
          f"trimite: M-1 scris și împins în posta/cyber-universe.md, stare nou ({text[:60]})")
    check("posta/centru.md" in shown(bare, "posta/centru.md") or shown(bare, "posta/centru.md").startswith("# Poșta: centru"),
          "cutia centrului pentru răspunsuri există")
    items = [json.loads(l) for l in subprocess.run([sys.executable, os.path.join(DISP, "posta.py"), "de-livrat"],
                                                   capture_output=True, text=True).stdout.splitlines() if l.strip()]
    check(not any(i["id"] == "M-1" for i in items), "o sesiune din cloud nu ajunge pe lista curierului (o citește la pornire)")

    # (2) the executor: obișnuit waits during a training, urgent goes now; the text says it is not an approval.
    _, t2, _ = call(pub, ctok, "trimite", {"sesiune": "kronos-exec", "text": "Proba C-208 obisnuit"})
    _, t3, _ = call(pub, ctok, "trimite", {"sesiune": "kronos-exec", "text": "Proba C-208 urgent", "urgent": True})
    items = {i["id"]: i for i in (json.loads(l) for l in subprocess.run(
        [sys.executable, os.path.join(DISP, "posta.py"), "de-livrat"], capture_output=True, text=True).stdout.splitlines() if l.strip())}
    check(items.get("M-2", {}).get("fa") == "asteapta" and items.get("M-3", {}).get("fa") == "livreaza",
          "executantul Kronos în antrenare: obișnuitul așteaptă, urgentul se livrează")
    check("nu e o aprobare" in items.get("M-3", {}).get("text", "") and "posta/centru.md" in items.get("M-3", {}).get("text", ""),
          "textul livrat spune: răspuns în hub, nu prin mesaj; un mesaj nu e o aprobare")

    # (3) guards on the text and the box; nothing refused reaches the hub.
    before = count(bare)
    refused = []
    for args in ({"sesiune": "cyber-gpu", "text": "adresa e tuf.exemplu.ts.net"}, {"sesiune": "cyber-gpu", "text": "la 192.168.1.20"},
                 {"sesiune": "cyber-gpu", "text": "cheia ghp_" + "a" * 36}, {"sesiune": "cyber-gpu", "text": "x" * 1501},
                 {"sesiune": "cyber-gpu", "text": "   "}, {"sesiune": "os", "text": "nu exista"}, {"sesiune": "centru", "text": "nu"}):
        _, text, bad = call(pub, ctok, "trimite", args)
        refused.append(bad)
    check(all(refused) and count(bare) == before, f"refuzate și nescrise: adresă, IP, token, > 1.500, gol, cutie străină ({refused})")
    _, text, bad = call(pub, ctok, "trezeste", {"sesiune": "cyber-gpu"})
    _, text2, bad2 = call(pub, ctok, "trezeste", {"sesiune": "kronos-exec"})
    check(bad and not bad2 and text2.startswith("T-"), "trezește: doar sesiunile care se pot trezi de pe TUF")

    # (4) the same message is never delivered twice.
    p = subprocess.run([sys.executable, os.path.join(DISP, "posta.py"), "marcheaza", "M-3", "livrat"], capture_output=True, text=True)
    q = subprocess.run([sys.executable, os.path.join(DISP, "posta.py"), "marcheaza", "M-3", "livrat"], capture_output=True, text=True)
    check(p.returncode == 0 and q.returncode == 3 and "**livrat " in shown(bare, "posta/kronos-exec.md"),
          "M-3 livrat o dată; a doua oară refuzat")
    r = subprocess.run([sys.executable, os.path.join(DISP, "posta.py"), "marcheaza", "M-2", "citit"], capture_output=True, text=True)
    check(r.returncode == 3, "curierul nu poate pune „citit” (doar sesiunea)")

    # (5) at most 6 an hour per box (the wake-up above counts too).
    results = [call(pub, ctok, "trimite", {"sesiune": "navigator", "text": f"Proba C-208 nr {i}"})[2] for i in range(7)]
    check(results[:6] == [False] * 6 and results[6] is True, f"limita: 6 mesaje pe oră către o sesiune, al 7-lea refuzat ({results})")
    # (5b) Adrian, 24 Dec 12:54: no limit per day: 40 earlier sends to one box in the last 23 hours (5 an hour, all
    # older than an hour) do not stop the next one.
    with open(os.path.join(state, "livrari.jsonl"), "a") as f:
        for i in range(40):
            f.write(json.dumps({"op": "trimite", "catre": "grup", "t": time.time() - 3700 - i * 1950}) + "\n")
    ok_day = call(pub, ctok, "trimite", {"sesiune": "grup", "text": "Proba C-208 dupa 40 pe zi"})[2] is False
    check(ok_day, "fără limită pe zi: al 41-lea mesaj din 24 h către o sesiune trece (6 pe oră rămân)")

    # (6) two at once: the lock gives distinct numbers, both land.
    outs = []
    th = [threading.Thread(target=lambda b=b: outs.append(call(pub, ctok, "trimite", {"sesiune": b, "text": "Proba C-208 deodata"})[1]))
          for b in ("cyber-gpu", "kronos")]
    for t in th:
        t.start()
    for t in th:
        t.join()
    nums = sorted(o.split(":")[0] for o in outs)
    check(len(set(nums)) == 2 and all(n.startswith("M-") for n in nums) and
          all(shown(bare, f"posta/{b}.md").count("Proba C-208 deodata") == 1 for b in ("cyber-gpu", "kronos")),
          f"două mesaje deodată: numere diferite, amândouă în hub ({nums})")

    # (7) a commit by someone else in between: the post re-applies on the new main, no merge, nothing lost.
    other = os.path.join(os.path.dirname(bare), "altcineva")
    sh("git", "clone", "-q", "-b", "main", bare, other)
    with open(os.path.join(other, "posta", "cyber-universe.md")) as f:
        lines = f.read().replace("**nou**", "**citit 23:59**", 1)
    with open(os.path.join(other, "posta", "cyber-universe.md"), "w") as f:
        f.write(lines)
    sh("git", "-c", "user.name=s", "-c", "user.email=s@s", "commit", "-qam", "sesiunea: M-1 citit", cwd=other)
    sh("git", "push", "-q", "origin", "HEAD:main", cwd=other)
    _, text, bad = call(pub, ctok, "trimite", {"sesiune": "cyber-universe", "text": "Proba C-208 dupa altcineva"})
    body = shown(bare, "posta/cyber-universe.md")
    check(not bad and "**citit 23:59**" in body and "Proba C-208 dupa altcineva" in body,
          "după un commit al sesiunii, mesajul nou se adaugă fără să-i strice starea")

    # (8) the `posta` tool reads the boxes back.
    st, text, bad = call(pub, ctok, "posta", {"sesiune": "kronos-exec"})
    check(not bad and "M-2" in text and "M-3" in text and "livrat" in text, "unealta posta arată cutia și stările")
    st, text, bad = call(pub, ctok, "posta", {})
    check(not bad and "POȘTA" in text and "M-1" in text, "unealta posta fără sesiune: toate cutiile")


def read_tools():
    """The new read tools, straight on the real hub (they only read)."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("DISPECER_")}

    def st(*a):
        return subprocess.run([sys.executable, os.path.join(DISP, "stare.py"), *a], capture_output=True, text=True, env=env, timeout=120).stdout

    check(st("fisier", "../etc/passwd").startswith("cale nepermisă") and st("fisier", "/etc/passwd").startswith("cale nepermisă"),
          "fisier: nimic din afara hub-ului")
    t = st("fisier", "REGULI.md", "1-3")
    check(t.startswith("REGULI.md · rândurile 1-3") and "    1  " in t, "fisier: rânduri numerotate")
    check(st("cauta", "ab").startswith("textul de căutat"), "cauta: cel puțin 3 caractere")
    check("C-208" in st("cauta", "C-208"), "cauta găsește C-208 în hub")
    v1, v2, v3 = st("verdict", "Q-16", "1.25"), st("verdict", "Q-16", "1.24"), st("verdict", "Q-16", "1.2")
    check("TRECE" in v1 and "LA LIMITĂ" in v2 and "NU TRECE" in v3, "verdict: trece / la limită (0,0062) / nu trece, pe Q-16")
    check("| Q-16 |" in st("context", "invatare"), "context invatare: tabelul notelor Kronos")
    check(st("context", "siguranta").count("da") > 0 and "## 7." in st("context", "siguranta"), "context siguranta: REGULI §7")
    check(st("sanatate").startswith("SĂNĂTATE"), "sanatate răspunde")
    import time
    check(st("ce-e-nou", f"{time.time():.0f}").startswith("nimic nou"), "ce-e-nou: „nimic nou” într-un rând când nu s-a schimbat nimic")


if __name__ == "__main__":
    main()
