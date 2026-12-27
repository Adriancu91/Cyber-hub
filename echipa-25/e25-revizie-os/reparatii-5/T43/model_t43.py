# T43 (e25-revizie-os, trecerea 43): modelul pe procesor al randului cheii G in refuzul pazei, dupa P6-640 (R42-2).
# Scris de noi, dupa citirea codului (OS ecb937d6 gpu_i14.rs r. 18635-18648; Cyber-GPU 367721c nefinit.rs r. 821-878).
# Intrebarea: randul `garda_creste ...` apare in mesajul de refuz exact atunci cand cheia G e un motiv al refuzului?
# `resumed()` (scara, pasi buni, refaceri) e modelat ca un singur da / nu: "alt motiv de refuz".
GROW_AFTER = 2000
S_MAX = 16384

def grow_key(key):                      # Ok(None) / Ok(v) / Err
    if key is None:
        return ("ok", None)
    try:
        v = int(key.strip())
        return ("ok", v) if v > 0 else ("err", None)
    except ValueError:
        return ("err", None)

def resumed_with_grow(key, s, g_run, other_err):
    k = grow_key(key)
    if k[0] == "err":
        return "G"                        # cheia stricata: refuz din cauza cheii
    if other_err:
        return "ALT"
    v = k[1]
    if v is not None and v != g_run:
        return "G"
    if v is None and s < S_MAX and g_run != GROW_AFTER:
        return "G"
    return None

def grow_key_line(key, g_run, at_ceiling):
    k = grow_key(key)
    if k[0] == "err":
        shown, ok = "gresita", False
    elif k[1] is None:
        shown, ok = "lipsa", at_ceiling or g_run == GROW_AFTER
    else:
        shown, ok = str(k[1]), k[1] == g_run
    return "garda_creste: punct %s, rand %d: %s" % (shown, g_run, "DA" if ok else "NU")

def refusal_shows_row(line, before_p6_640):
    return True if before_p6_640 else line.endswith(": NU")

bad = {False: 0, True: 0}
cases = 0
for key in [None, "250", "2000", "100", "x", ""]:
    for s in [S_MAX, 8192, 1024]:
        for g in [250, 2000, 100]:
            for other in [False, True]:
                err = resumed_with_grow(key, s, g, other)
                if err is None:
                    continue
                cases += 1
                line = grow_key_line(key, g, s == S_MAX)
                g_is_cause = line.endswith(": NU")   # cheia G singura ar refuza randul?
                g_alone = resumed_with_grow(key, s, g, False) == "G"
                assert g_is_cause == g_alone, (key, s, g, other, line)
                for before in (True, False):
                    shows = refusal_shows_row(line, before)
                    if shows != g_alone:
                        bad[before] += 1
print("refuzuri modelate: %d" % cases)
print("inainte de P6-640: randul G gresit (DA langa un refuz din alt motiv) in %d cazuri" % bad[True])
print("dupa P6-640:       randul G gresit in %d cazuri" % bad[False])
print("REZULTAT:", "TRECE" if bad[False] == 0 and bad[True] > 0 else "PICA")
