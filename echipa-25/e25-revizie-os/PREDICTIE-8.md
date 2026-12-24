# Predicția rundei a cincea, trecerea 5 (24 dec 2026, 13:31, înainte de proba pe procesor)

OS `main` tot la `4022d32b` (nimic nou). Legări noi ale integratorului: `desfacere` (nou, programul `desface`), `intrari` + `schimb` aduse la zi
după T2-b, `pachet` legat de un commit al hub-ului (`aduce.sh`).

Ce cred că iese:
1. Toate șase legările se aplică în ordine pe `4022d32b` și se compilează (nucleul și programele, 0 erori). 85 %.
2. `aduce.sh` nu mai refuză (PK-1 rezolvat: crate-ul e luat din commitul notat). 85 %.
3. `desface`: paza „ieșirea nu în `/usb/raport` sau `/disk/raport`” se uită doar la al doilea nume din cale, fără `.` și `..`, iar nucleul
   rezolvă `.` și `..` (`fs/vfs.rs`, `components`). Proba pe procesor: forma de azi spune „nu merge în hub” pentru `/usb/./raport` și
   `/usb/x/../raport`; cu reparația spune „merge în hub” la amândouă, iar căile obișnuite (`/disk/examene/iesire`, `/usb/raport`) dau la fel ca azi. 90 %.
4. În `desface`, o eroare a discului la jumătate nu lasă niciun fișier cu nume bun pe disc (citire de cod, nu probă). 80 %.

## Ce a ieșit (13:33; rândurile de sus neschimbate)
1. **DA.** Cele șase, în ordinea cec3 → intrari → schimb → note-ec1 → pachet → desfacere, pe `4022d32b`: nucleul 0 erori (44 de avertismente),
   programele 0 erori (`cargo check --release`).
2. **DA.** `aduce.sh` ia crate-ul din commitul `8812d8c0` al hub-ului, suma `8e85fbef…` se potrivește. PK-1 rezolvat.
3. **DA.** `reparatii-5/teste` (`IESIRE-TESTE.txt`): DS-1 azi PICĂ, reparat TRECE; R5-1, EC1-1, EC1-2, PK-2 la fel ca înainte.
4. **DA** (citire de cod, drumul urmărit de două ori: `flush` → `error` → `run` șterge `.part`; numele bune doar în `keep`, după sume și recitire,
   iar o redenumire care pică le șterge pe cele dinainte).
