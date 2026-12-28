# Runs the OS's own row checker (tools/verifica-rand.py: the parser copied out of ciclu.rs) and prints its raw
# answers, I9 text included. argv[1] = the root of the OS tree, stdin = rows.
import importlib.util, os, subprocess, sys, tempfile
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("vr", os.path.join(root, "tools/verifica-rand.py"))
vr = importlib.util.module_from_spec(spec); spec.loader.exec_module(vr)
rows = [" ".join(l.split()) for l in sys.stdin.read().splitlines() if l.strip() and not l.startswith("#")]
with tempfile.TemporaryDirectory() as d:
    src, exe = os.path.join(d, "rand.rs"), os.path.join(d, "rand")
    open(src, "w", encoding="utf-8").write(vr.build_source())
    b = subprocess.run(["rustc", "--edition", "2021", "-O", "-o", exe, src], capture_output=True, text=True)
    if b.returncode != 0:
        print("NU SE COMPILEAZA:\n" + b.stderr[-3000:]); sys.exit(2)
    r = subprocess.run([exe], input="\n".join(rows) + "\n", capture_output=True, text=True)
for line in r.stdout.splitlines():
    v, row, detail = line.split("\t", 2)
    tail = detail if v == "REFUZAT" else "I9 ...%s" % detail[-110:]
    print("%s | %s\n         -> %s" % (v, row.replace("test-placa --baza --pas-q8-adunare-2 --viteza-513 ", "[B] ").replace(" --rata-kronos --start-pachet", " [RS]").replace(" --ferestre-pachet --faza-bucati", " [FB]"), tail[:330]))
