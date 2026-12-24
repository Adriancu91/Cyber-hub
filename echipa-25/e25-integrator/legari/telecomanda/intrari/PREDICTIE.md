# Predicție: legarea rândurilor de mouse și text (T2) — scrisă la 09:59, înainte de cod (24 dec 2026)

Baza: `Adriancu91/cyber-universe` `main` la `d6a92c8` + `cec3/legare.diff`. Biblioteca: `telecomanda/intrari/`, suma `f5244844…`.

**Ce ating (6 fișiere de cod):** `net/telecomanda.rs`, `net/telecomanda_cadre.rs`, un fișier nou `net/telecomanda_intrari.rs`, `net/mod.rs`, `ui/mod.rs`, `ui/server.rs`;
plus `Cargo.toml` / `Cargo.lock`, dosarul bibliotecii, un scenariu nou cu clientul lui și rândul `SAL` din clientul `cec3`.
Nu ating: parola unică, cine are control, criptarea, rândurile de azi.
**La salut:** `SAL 1 cec3 mouse,text`. Fără `rotita` și fără `taste`: OS-ul nu le are.

| # | Ce cred | Cât de sigur |
|---|---|---|
| I1 | 20 de mișcări venite deodată + clic: clicul cade exact pe pixelul cerut (prag: 0 pixeli) | 85 % |
| I2 | O fereastră trasă ajunge exact unde a fost lăsată (prag: 0 pixeli) | 80 % |
| I3 | Text, apoi clic în altă fereastră, în același pachet: textul ajunge în prima fereastră | 80 % |
| I4 | Buton ținut + `sus` / `vedere` / legătură ruptă: fereastra nu mai merge după mouse, în toate trei | 85 % |
| I5 | Scenariile vechi (`telecomanda`, `-cec3`, `-fereastra`, `-releu`, `-reporneste`) trec | 85 % |
| I6 | Prima rulare a scenariului nou pică din cauza probei mele, nu a nucleului | 60 % |

## Adăugat la 10:18, după prima rulare (trecută) și înainte de a doua
Mă răzgândesc la salut: `SAL 1 cec3 mouse,taste,text`. Fără `taste` pagina nu poate lipi textul copiat la Ctrl + V (așa e scrisă),
iar o tastă necunoscută se pierde fără semn. Cu `k` legat, OS-ul spune numele tastei pe care nu o are. `rotita` rămâne nespusă.

| # | Ce cred | Cât de sigur |
|---|---|---|
| I7 | Shift + literă, Shift + cifră, săgeată, Enter din dreapta, Ctrl + C și o tastă ținută ajung ca de la tastatura OS-ului | 90 % |
| I8 | Page Up, Alt + F, Ctrl + 1: refuzate cu numele lor, nimic scris în fereastră | 90 % |
| I9 | Două stricături făcute dinadins (butonul nu se mai ridică; coada nu se mai golește înaintea clicului) pică la proba nouă | 85 % |

## Ce a ieșit (24 dec 2026, 10:48; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| I1 | clicul pe pixelul cerut, după 20 de mișcări venite deodată | DA |
| I2 | fereastra trasă la (+123, +77) exact | DA |
| I3 | textul în A, apoi clicul în B | DA |
| I4 | `sus`, `vedere`, legătura ruptă: nimic ținut | DA |
| I5 | `telecomanda`, `-cec3`, `-fereastra`, `-releu`, `-reporneste`: trec (6 / 6 cu `-intrari`) | DA |
| I6 | prima rulare **a trecut** | NU (am greșit predicția) |
| I7 | Shift + A, Shift + 2, a, săgeată, Enter din dreapta, Ctrl + C, o tastă ținută (de 2 ori `z`) | DA |
| I8 | Page Up, Alt + F, Ctrl + 1: refuzate cu numele lor | DA |
| I9 | doar una din două: butonul neridicat la `vedere` **nu** l-a prins prima probă; după o verificare în plus (`ui::holding`), da. Cozile negolite: prinse | PARȚIAL |

## Adus la zi după `telecomanda/predare/T2b-cyber-universe.md` — predicția, scrisă la 12:41, înainte de cod
Ating: `telecomanda_intrari.rs` (`Hand::row` întoarce și un răspuns), `telecomanda.rs` (două rânduri), proba. Tasta neștiută: `NUT <n> <cod> <modificatori>` în locul lui `TXT REFUZAT: OS-ul nu are inca tasta …`.
| # | Ce cred | Cât de sigur |
|---|---|---|
| N1 | `NUT` vine o dată la apăsare, nimic la repetare și la ridicare, nimic pentru Shift / Ctrl singure; textul de după ajunge | 90 % |
| N2 | celelalte scenarii ale telecomenzii trec neschimbate; avertismentele 44 / 116 / 108 | 85 % |

| # | Rezultatul (24 dec, 12:59) | Verdict |
|---|---|---|
| N1 | `NUT 42 PageUp 0`, `NUT 45 KeyF 4`, `NUT 48 Digit1 2`, câte unul, nimic în plus în 1,5 s; textul de după a ajuns | DA |
| N2 | 7 / 7 scenarii; 44 / 116 / 108 | DA |
