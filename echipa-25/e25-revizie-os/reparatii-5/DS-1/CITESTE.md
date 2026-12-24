# DS-1 — `desface`: paza „nu în dosarul de rapoarte” se ocolește cu `.` sau `..` în cale

**Pe ce se aplică:** după `echipa-25/e25-integrator/legari/desfacere/legare.diff` (pe OS `main` `4022d32b`; probat și cu toate șase legările).
`git apply reparatie.diff` din rădăcina depozitului OS.

**Ce schimbă:** doar `goes_to_the_hub` din `user/src/bin/desface.rs`: rezolvă `.` și `..` la fel ca nucleul (`kernel/src/fs/vfs.rs`, `components`),
apoi se uită la al doilea nume. Azi `run desface cod <EXAMEN> /usb/./raport` sau `/disk/x/../raport` trece de pază, iar nucleul scrie
fișierele desfăcute (textele examenului) chiar în `/usb/raport` / `/disk/raport`, de unde rapoartele urcă în hub-ul public.

**Ce NU schimbă:** celelalte verificări, mesajele, codurile de ieșire, nimic în nucleu.

**Testul pe procesor:** `reparatii-5/teste/` (`cargo run --release`): DS-1 azi PICĂ, reparat TRECE (`IESIRE-TESTE.txt`). Căile obișnuite
(`/disk/iesire`, `/disk/examene/raport`, `/usb/raport/../desfacute`) nu sunt refuzate nici azi, nici reparat.

**Proba în QEMU (a sesiunii OS):** în scenariul `desface`, un refuz în plus: ieșirea `/disk/./raport` → cod 2, nimic scris în `/disk/raport`.
