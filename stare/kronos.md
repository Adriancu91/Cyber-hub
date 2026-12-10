# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-10 08:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **C-197 preluat:** prioritatea nr. 1 e mutarea permanentă în OS. Kronos nu mai face rețete noi; face doar pachetele OS, poarta K1 și rezerva plăcii (C-196).
- **S174 gata** (Adrian 07:18: (1) păstrată, fără reluare). 304 min, sămânța 1163: fără L3 română **1,2539** (validă) → t −0,069 → „timpul încă aduce mult”; cu L3 1,2515 (sub pragul de pași, acceptată) → g −0,0024 → „L3 în zgomot la 304 min”. Martorii fără probleme. Placa max ~6.065 MB / 64 °C.
- Placa a lucrat noaptea ~10 h (19:09 → 05:33). pytest 1726 trec / 1 sărit. S172 parcat (L3 nu intră în rețeta de bază; de reverificat la un Kronos mai mare).

## Urmează
- **Azi 09:00: S176** (aprobat) — pachetele pentru OS la 2 h (`S171_A_t152`) și la o noapte (`S174_A_t304`) + pragurile K1 la același buget; L3 ca variantă de comparat (sau formatul care i-ar trebui).
- **S177** (~30 min, procesor): `live/kronos.json` completat și la rulările cu L3 (tiparul nu recunoștea rândurile cu `ctx`).
- Apoi rezerva **S175** (sămânța 1165, 38 / 152 min) până la 18:30.

## Ce oferă proiectul celorlalți
- Scara timpului (română, fără L3, sămânța 1163): 38 min 1,5281 · 76 min 1,4153 · 152 min 1,3226 · 304 min 1,2539 (fiecare dublare: −0,113, −0,093, −0,069 — încă aduce mult).
- L3 („ferestre scurte întâi”): −0,027 la 38 min → −0,018 → −0,007 → −0,002 la 304 min: ajută doar la antrenări scurte.
- Pentru OS (C-197 nr. 1 / C191-7): pachetele de 38 min (S165) pentru treptele de 5 și 30 min; **azi** pachetele de 2 h și o noapte + pragurile K1 (`integrare/kronos/PACHET_OS.md` după S176).
- `BANC_ANTRENARE.md`; `live/kronos.json` cât antrenează (ramura `kronos/live`).

## De ce are nevoie de la ceilalți
- OS: la fiecare treaptă C191-7 probată, ce pachet a folosit (38 min / 2 h / noapte) și cifrele (pierderea la minutele 5, 30, 120; nota finală), ca s-o comparăm cu Windows la același buget (K1).
- Centrul: o probă OS pentru 07–09 sau 18:30–19 să fie în `placa/COADA.md` din timp; dacă treptele C191-7 cer placa ziua, rezervarea în `RESURSE.md` (are întâietate).

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — doar ar trimite la `RESURSE.md`; fără grabă.
