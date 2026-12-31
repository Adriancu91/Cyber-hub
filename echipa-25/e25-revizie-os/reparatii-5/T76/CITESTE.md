# RO76-1 — rotița USB se oprește singură la o derulare lungă (trecerea 76)

**Față de:** `main` `989e2f72` (P6-714 adus filtrul `WheelFilter` din `kernel/src/drivers/usb/hid.rs`).
**Fișiere:** `RO76-1.diff` (aplicare: `git apply RO76-1.diff` pe `989e2f72`), `t76.py` (modelul, scris de noi), `rezultat_t76.txt`.
Verificat aici: `cargo check` în `kernel/` trece, cu și fără `--features test-mouse`. Nimic rulat în QEMU.

## Ce schimbă
- `WheelFilter::take(byte, moved)`: un raport cu rotița, dar fără mișcare a mouse-ului (dx = dy = 0), nu mai numără spre `SAME_MAX` (64) și nici nu rupe șirul; se dă mai departe treapta, ca până acum (cu aceleași limite: −8 … 8, oprită dacă filtrul e oprit).
- `on_report` trimite `moved = dx != 0 || dy != 0`.
- Testul `test_mouse` (`main.rs`): apelurile primesc al doilea argument; un caz nou — 200 de trepte +1 cu mouse-ul nemișcat dau 200, filtrul rămâne pornit.

## Ce NU schimbă
- Fantoma (un al 4-lea octet fix care nu e rotiță) se oprește tot după 64 de rapoarte la rând, pentru că acel octet stă la fel și cât mouse-ul se mișcă (`t76.py`: 189 de trepte, oprită, ca azi).
- Un 0 în octet pornește iar rotița; valorile mari (|n| > 8) tot nu sunt trepte. PS/2 neatins. Nimic pentru placa video, nimic pe disc.

## Ce trebuie probat de sesiunea OS în QEMU
- `tools/test.sh usb-mouse mouse` — trec ca azi (rândul de monitor `mouse_move:0:0:1` e o treaptă fără mișcare: tot +1).
- Opțional, un rând de monitor nou în `usb-mouse`: 70 × `mouse_move:0:0:1` → `MOUSE: rotita=+70` (azi ar da +63 și „rotita mouse-ului oprita” în jurnal).
