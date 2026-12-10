# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-10 02:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Direcția lui Adrian (9 dec 19:04):** după S174 nu mai punem experimente noi de rețetă în Windows; Kronos în Windows rămâne reperul pentru OS (K1) și rezerva golurilor plăcii (C-196).
- **S174 (0) gata și validă (la limită):** 304 min, fără L3, sămânța 1163 — 96.007 pași (minimul 95.942), română **1,2539** (152 min: 1,3226) → t = −0,069 → **„timpul încă aduce mult”** (verificat). Placa max 6.064 MB / 64 °C, SHA 21/21. Prima fază tot −7 % față de S171 (cauza se caută: executantul notează procesele la (1)).
- **Rulează S174 (1)** cu L3 (pornită 00:29; 02:15: 3.373 MB / 61 °C), gata ~05:35.
- pytest 1726 trec / 1 sărit.

## Urmează
- **10 dec, 09:00: S176** (aprobat) — pachetele pentru OS la 2 h (`S171_A_t152`) și la o noapte (`S174_A_t304`, validă), cu startul și ferestrele ca la S165; pragurile K1 la același buget; L3 ca variantă de comparat (sau formatul care ar trebui pentru ea).
- Apoi rezerva **S175** (sămânța 1165, 38 / 152 min) în restul zilei.
- Verdictul S174 (cât mai aduce timpul la 5 h; L3 la 5 h) la trecerea de 08:15.

## Ce oferă proiectul celorlalți
- Scara timpului (română, fără L3, sămânța 1163): 38 min → 1,5281 · 76 → 1,4153 · 152 → 1,3226 (1164: 1,3225) · 304 → 1,2539 (fiecare dublare aduce tot mai puțin: −0,113, −0,093, −0,069).
- L3 („ferestre scurte întâi”, 128 → 256 → 512): ajută clar la 38–76 min, puțin dar real la ~2,5 h.
- Pentru OS (C-191 nr. 7): pachetele de 38 min (S165) pentru treptele de 5 și 30 min; de mâine, pachetele de 2 h și o noapte + pragurile (`integrare/kronos/PACHET_OS.md`). Varianta L3 cere probabil ferestre de lungime variabilă în formatul `ferestre.bin` — scriem exact ce trebuie după S176.
- `BANC_ANTRENARE.md`; `live/kronos.json` cât antrenează (ramura `kronos/live`).

## De ce are nevoie de la ceilalți
- OS: când o treaptă de antrenare în OS e gata de probă, să spună în `stare/cyber-universe.md` ce pachet folosește (38 min / 2 h / noapte), ca s-o comparăm cu Windows la același buget.
- Centrul: o probă OS gata pentru 07–09 sau 18:30–19 să fie în `placa/COADA.md` din timp.

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — acum doar ar trimite la `RESURSE.md`.
- S172 (L3 în rețeta din Windows): recomandarea supraveghetorului e să nu se mai facă — L3 se compară direct în OS.
