"""T74 / RO74-1: model of `Server::size_to` + `set_client_size` (kernel/src/ui/server.rs, OS main bdafc195).

The corner of a resizable window is dragged with the button held. The model counts the new canvases made
(`RESIZED`), today and with the repair. Written by us from the code read; no OS code copied.
"""
SIZE_STEP = 8

def fit(w, h, room, mn):
    return (max(min(w, room[0]), mn[0]), max(min(h, room[1]), mn[1]))

def drag(moves, start_client, room, mn, repaired):
    cw, ch = start_client          # the contents now
    w0, h0 = start_client          # size when the drag started
    px = py = 0                    # cursor offset from the press point
    made = 0
    def set_size(w, h):
        nonlocal cw, ch, made
        w, h = fit(w, h, room, mn)
        if (w, h) == (cw, ch):
            return
        cw, ch = w, h
        made += 1
    for dx, dy in moves:
        px += dx; py += dy
        w, h = max(w0 + px, 1), max(h0 + py, 1)
        tw, th = fit(w, h, room, mn) if repaired else (w, h)
        if abs(tw - cw) < SIZE_STEP and abs(th - ch) < SIZE_STEP:
            continue
        set_size(w, h)
    # button let go: the exact size
    set_size(max(w0 + px, 1), max(h0 + py, 1))
    return made, (cw, ch)

ok = True
def case(name, moves, start, room, mn, limit):
    global ok
    old, size_old = drag(moves, start, room, mn, False)
    new, size_new = drag(moves, start, room, mn, True)
    good = new <= limit and size_old == size_new
    ok &= good
    print(f"{name}: azi {old} panze, cu reparatia {new} (cel mult {limit}); marimea la eliberare {size_old} / {size_new}: {'TRECE' if good else 'PICA'}")
    return old, new

# 1. the QEMU case of P6-704: 200 moves of (+1, +1), room enough: both <= 26.
case("1 loc destul", [(1, 1)] * 200, (640, 400), (1900, 1000), (320, 200), 26)
# 2. the width already at the screen's edge (room 650 px), the cursor goes on diagonally: today one canvas a pixel.
o, n = case("2 latimea la margine", [(1, 1)] * 200, (640, 400), (650, 1000), (320, 200), 27)
if not o > 100:
    ok = False
    print("2: azi ar trebui sa faca peste 100 de panze (RO74-1)")
# 3. below the minimum height, the cursor goes on to the right.
o, n = case("3 sub inaltimea minima", [(0, -1)] * 300 + [(1, 0)] * 200, (640, 400), (1900, 1000), (320, 200), 60)
print("TOATE TREC" if ok else "NU TREC TOATE")
