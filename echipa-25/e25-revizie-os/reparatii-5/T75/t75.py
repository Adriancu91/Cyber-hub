"""T75 / RO75-1: model of the row layout in Kronos' list of models (user/src/bin/kronos.rs, OS main e1f448ea, P6-711).

A long path is cut to its end so it fits; the size ("821 KiB", "1234 MiB") sits at the right end of the row.
The model measures the gap in pixels between the end of the path and the start of the size, today and repaired.
Written by us from the code read; no OS code copied.
"""
SIDE, CH = 264, 6

def gap(win_w, size_len, used, repaired):
    left, right = SIDE + 16, win_w - 16
    size_x = right - 10 - size_len * CH
    if repaired:
        fits = size_x - (left + 10 + 12)
        fits = max(fits, 0) // CH
    else:
        fits = (right - left - 10) // CH - (size_len + 2)
    keep = max(fits - 16, 0) if used else min(fits, 96)
    chars = keep + (16 if used else 0)          # a path longer than `keep`: cut to `keep` characters
    end = left + 10 + chars * CH
    return size_x - end

ok = True
lines = []
for repaired in (False, True):
    worst = None
    for win_w in range(640, 1921):              # 2/3 of 960 up to a wide screen
        for size_len in (5, 6, 7, 8, 9):         # "1 KiB" .. "12345 MiB"
            for used in (False, True):
                g = gap(win_w, size_len, used, repaired)
                if worst is None or g < worst[0]:
                    worst = (g, win_w, size_len, used)
    name = "cu reparatia" if repaired else "azi"
    lines.append(f"{name}: cel mai mic loc intre cale si marime = {worst[0]} px (fereastra {worst[1]} px, marimea {worst[2]} caractere, in folosinta={worst[3]})")
    if repaired and worst[0] < 12:
        ok = False
    if not repaired and worst[0] >= 12:
        ok = False                                # the model must show today's fault
# the paths never pass the size, and short windows do not underflow
for win_w in (640, 700, 960):
    lines.append(f"fereastra {win_w} px, marimea '821 KiB': azi {gap(win_w, 7, False, False)} px, cu reparatia {gap(win_w, 7, False, True)} px")
print("\n".join(lines))
print("TOATE TREC" if ok else "PICA")
