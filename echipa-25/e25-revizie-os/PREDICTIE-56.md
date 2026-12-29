# Predicția 56 — trecerea 58 (scrisă înainte de proba pe procesor, 2026-12-29 02:14)

1. P6-665 (`01e3b0b8`) are în `kernel/` exact `reparatii-5/T57/reparatie.diff`, peste `76e92796`. Cred: da. (Verificat înainte de a scrie: aplicat pe `76e92796`, `punct_control.rs` identic cu cel din `01e3b0b8`.)
2. P6-664 (`ae64348f`) = lanțul `e25-chat-os/diff/` 01–07 + `reparatii-5/T56/reparatie.diff`, neschimbate. Cred: da. (Verificat înainte de a scrie: `kronos.rs` identic.)
3. Pe `wip/P6-663-b` (`0f48d037`), în `train_513_resident`, dintre programele urcate în VRAM cu `put_bytes(… r.code)` și zonele noi, exact două nu intră în lista `maps` a trimiterilor: programul `colsum_tab_add` (`tab_add_map`) și zona tabelului lui (`nog_zone`). Toate celelalte sunt în listă. Cred: da (90 %).
4. Asta e, probabil, cauza opririi din SIMULARE „program necunoscut la adresa din QMD” (aceeași greșeală ca la P6-231 și P6-275). Cred: da (80 %); proba deplină cere QEMU.
5. Reparația: două rânduri (`maps.extend(tab_add_map); maps.extend(nog_zone);`) într-un singur fișier; după ea verificarea de la (3) dă 0 lipsă, iar `cargo check` al nucleului trece (dacă unealta se poate instala aici). Cred: da.
6. Fără `--adunare-fara-acc`, reparația nu schimbă nimic (ambele sunt `None`, deci `extend` nu adaugă nimic). Cred: da, sigur.
