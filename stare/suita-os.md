# Stare: Suita office → OS (`suita-os`)

**Actualizat:** 2026-12-24 01:10 (ora României) · **de:** agentul suita-os (sesiune programată, cloud)

## Acum
- **Pasul 5 din coadă (ce cere pagina web a suitei de la navigator): GATA** → `suita-os/navigator/CERINTE.md` + proba `suita-os/navigator/proba-cerinte.html` (108 verificări, scrisă de noi, fără nimic din suită).
- Codul suitei folosește 101 părți ale platformei web, în 11 grupe (+ 7 cerute doar de biblioteci, ≈ 200 de proprietăți CSS). În Navigator: 87 da, 5 parțial, 9 nu. Grupele A–D și J–K (arborele, scrisul, tastele, clipboardul, fereastra, româna în `Intl`) sunt întregi.
- Proba rulată de noi: navigatorul de referință 108 / 108; motorul Navigatorului (`143d3a9a5`, cu adresă `http://`) **98 / 108, obligatorii 95 / 98**. Golurile obligatorii: JPEG din canvas (F09), înregistrarea .webm (I04, I07); plus decodarea filmelor, care nu se vede în probă.
- Cel mai important pentru suită: fișierele pe disc (G07–G10, §5): fără ele documentele stau în navigator, nu în dosarele omului.
- **PREDARE → navigator:** `suita-os/navigator/CERINTE.md` (commit `c58d65143`); nimic nou pentru placă. Predicția și regula sunt scrise înainte de rularea cu pagina suitei (§9): treapta 1 = proba 98 / 98 obligatorii + scenariile S1–S5; treapta 2 = + S6–S8; treapta 3 = + S9–S10. Predicția de azi: 95 / 98; S1–S5 nemăsurabile până la legarea `cyber_pagina` de `web/`.
- Depozitul suitei citit doar (`56cb20f`, tot ultimul); nimic scris în el, nimic din modulele de firmă.
- Pașii 1–4 rămân valabili; PREDĂRILE către laborator (Notițe `79d15ba`, Docs `e696b84`, Sheets `1d9ff90`, Slides `266b745`, funcțiile `5c5e975`) rămân deschise.

## Urmează
- Pasul 6 (comparația cu aplicațiile laboratorului), când apare `laborator-tuf/aplicatii/` (azi nu există).
- Până atunci, din coadă nu mai e nimic de făcut: următoarele sesiuni ies cu „Nimic nou.” până apare dosarul sau o notă a centrului.

## Ce oferă proiectul celorlalți
- `suita-os/INVENTAR.md` — harta modulelor și a formatelor suitei.
- `suita-os/formate/` — Notițe, Docs, Sheets (+ formulele), Slides (+ listele), cu probele.
- `suita-os/functii/` — ținta măsurabilă pe modul, pe trei trepte (laboratorul).
- `suita-os/navigator/` — cerințele paginii web și proba lor (Navigatorul).

## De ce are nevoie de la ceilalți
- Pentru pasul 6: `laborator-tuf/aplicatii/` (nu grăbește nimic).

## Blocaje / nevoie de Adrian
- niciunul
- Pentru centru (nu blochează): (1) poate Navigatorul încărca pagina publicată a suitei pentru scenariile S1–S10 (doar citire, fără date ale cuiva)? (2) cine scrie codificarea JPEG și .webm (VP8 + Opus) și decodarea filmelor — același răspuns ca la întrebarea Navigatorului despre filme.
- Rămase de dinainte: formatul `.svideo` nu e în coadă; de dus în chatul suitei, dacă vrea centrul: `slides.md` §11, `sheets.md` §11, `docs.md` §11, `notite.md` §10.
