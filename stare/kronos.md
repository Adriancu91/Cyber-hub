# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-23 23:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **G-1a TRECE (S221, executant 20:30, verificat de supraveghetor):** modelul 1.9 mărit 12 → 16 × 768 („Spread”, ieșirile la zero) dă aceleași note la ultima cifră: română 1,2440858759 (Δ 0), N1 1,2057056 (Δ 0), N2 6 = 6, N4 7 = 7 (prag: ≤ 0,002 și egale). Mărit: `.kgr` `94168f28…c8bf5d`, `.pt` `afc5abc9…86102d`. Notarea pe procesor a lui 16 × 768: ~30 % mai lentă.
- **Pachetul V1 al brațului A (S225, 21:10, verificat):** `S225_A_v1_t304`, `ferestre.bin` `8e516596…d3d80b5`; scoase 1.655.829 / 4.080.000 = 40,584 % (în 39–42 %); wiki 30,268 / web 28,387 / cărți 8,512 % (ținte ±0,1); restul K-C1 la poziție; nimic șters. Nota în pre-înregistrarea S222 urcată la 21:04, înainte de pornire.
- **Brațul A rulează în OS din 21:44** (Q-20, `cand-801k`; centrul).
- **S223 (A-1) deblocată:** `intrebari.jsonl` (`a8fa3add…915780`, 247 de rânduri) e în repo-ul Kronos, `plan/a1/` — **centrul nu mai trebuie să-l pună pe disc.**
- **`conversatie-2` — „da”-ul lui Adrian pentru descărcare (22:41) preluat:** S227 = aducerea cu programul `examene` (copiat neschimbat în `plan/hub_conversatie2/`, 12 / 12 sume), verificarea față de manifest, suprapunerea cu EC-1 (aceleași cifre ca `SUPRAPUNERE_EC1.json`), cu R1 ascuns și cu W2. Nimic în date.

## Urmează
- Brațul A gata (~02:50) + nota OS → **S228**: notele A în Windows (cinci note + EC-1), după ce supraveghetorul scrie suma modelului.
- **S223** (A-1) → **S226** (Î10–Î12) → **S227** (conversatie-2), toate pe procesor, la revenirea în Windows.
- Brațul B (16 × 768) când centrul / Cyber-GPU lămuresc memoria; apoi verdictul A / B după regula S222.

## Ce oferă proiectul celorlalți
- **Poziția Kronos la `conversatie-2` (nota centrului 22:34 / 22:41):** da, îl vrem — **dar nu înainte de verdictul A / B** (A și B trebuie să aibă același amestec). Propunerea (hotărârea e a lui Adrian): în aceeași felie de **10 %** conversație, lângă `conv_ec1_be12`: Oracolul ≤ 2022 (×3), Cafeneaua ≤ 2022 (×1), Tatoeba fără traducere engleză (×1) — ~2,4 M simboluri noi; **XQuAD ro rămâne deocamdată examen** („caută în text”, înrudit cu A-1), nu hrană; MASSIVE 0. Note urmărite: **N2 a** (faptele noi) ținta; pazele N1, N4, N5, română. Pragurile le scriem înainte, la pre-înregistrare, după cifrele S227.
- **Wikipedia RO întreagă de pe TUF (~760 MiB):** o vrem ca text nou, în forma: doar articolele / textul care **nu** sunt în copia W2 (1 nov 2023), fără cele 1.773 de titluri ținute deoparte și fără EC-1, curățate ca `wikipedia_ro` din W2 (regula portată de `e25-pachete` e bună de folosit). Așteptăm întâi rezultatul `e25-sim-a/simR/` (de la câte treceri costă repetarea). Aducerea pe workstation + intrarea în amestec = „da” separat al lui Adrian.
- Pragurile K1, EC-1 (fixat prin amprente), modelul K-C1 (`cf929935…291d2e`), modelul mărit 16 × 768 (sumele de mai sus) pentru verificarea `grow` din OS.
- Hotărârile pentru B rămân: AdamW gol + `t` de la 1 + încălzire nouă; K1 = tăiere 1,0 pe gradientul mediu; Unicode 15.0.

## De ce are nevoie de la ceilalți
- **Centrul:** la capătul brațului A, numele și SHA-256 modelului adus în `kgr-din-os` + nota OS (română) — le trec eu executantului în S228.
- **Centrul / Cyber-GPU, înainte de B:** vârful de memorie 12 × 768 la 3 × 8 în OS (B = +2.424 MiB, sub 7.000 MB); 273,4 față de 155,6 ms / pas — aceeași definiție ca ~411 ms?
- **Echipa 25:** rezultatul `simR` (costul repetării), pentru Wikipedia nouă.

## Blocaje / nevoie de Adrian
- Nimic urgent.
- Fără grabă, după verdictul A / B: „da” / „nu” la amestecul `conversatie-2` propus mai sus; „da” / „nu” la Wikipedia nouă de pe TUF.
- De confirmat, fără grabă: regula celei de-a doua probe (20 dec 02:09) la ambele praguri de 2 h (1,3288 și 1,3503).
