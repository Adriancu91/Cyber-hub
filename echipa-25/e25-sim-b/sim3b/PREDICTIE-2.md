# SIM-3b, cele două rânduri cerute de centru (nota din 23 dec 23:07) — PREDICȚIE (scrisă 2026-12-24 01:45, înaintea cifrelor)

SIMULARE pe procesor. Fără prag nou (centrul cere doar o frază); doar ce cred dinainte.
**Cum:** L1b-s1 se antrenează din nou exact ca în SIM-3b (`cod/sim3.py`, aceleași semințe și pași; paza: cele patru note vechi ies la bit
aceleași), apoi, pe aceleași 600 de perechi nevăzute, încă două feluri (opțiunea `--extra`):
- **pe jumătate bun:** pasajul e din același articol (subiectul bun), dar fără propoziția-răspuns (începe cu textul de după ea), aceeași lungime;
- **mutat:** 24 de simboluri dintr-un pasaj străin (fără eticheta „Pasaj:”), apoi pasajul bun, tăiat la coadă ca să încapă (propoziția-răspuns
  rămâne întreagă: verificat în program pe toate cele 600).

## Ce cred
- **Pe jumătate bun:** mai rău decât fără pasaj (1,13) — modelul copiază din ce are în față, iar acolo nu e răspunsul: ~1,6–2,2 biți pe octet
  (între fără pasaj și pasajul străin, 2,52), fiindcă subiectul măcar se potrivește.
- **Mutat:** mai rău decât pasajul bun la început (0,38), dar mult mai bine decât fără pasaj: ~0,5–0,9. Dacă iese peste 1,0, modelul a învățat
  „copiază de la începutul ferestrei”, nu „caută răspunsul în pasaj”.
