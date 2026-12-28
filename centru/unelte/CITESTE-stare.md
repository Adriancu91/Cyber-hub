# Cele trei butoane de stare — cum se cheamă și ce NU fac

Făcute de `e25-butoane-stare` (28 dec 2026) pentru cele trei cuvinte ale lui Adrian din `centru/CHEI-ADRIAN.md`.
Ele strâng **datele** într-un singur ecran. **Cuvintele pentru Adrian, propunerile și judecata le scrie centrul.**

| Adrian spune | Unealta | Ce dă | Cât |
|---|---|---|---|
| „Stare” | `stare` | ora; cine lucrează acum și la ce; stația (ultimul rând `WINDOWS OCUPAT / LIBER` de la C-205 din `COMENZI.md`); ultimul rezultat de placă; alarmele din ultimele 24 de ore; ce așteaptă „da”-ul lui Adrian | cel mult 25 de rânduri |
| „Stare generală” | `stare-generala` | fiecare sesiune: semnul, următoarea pornire, „Acum”, „Urmează”, blocajul; Echipa 25; cererile de probă cu ce le lipsește; întrebările „Aștept centrul”; planul 5 ianuarie pe părți | cel mult 80 de rânduri |
| „Analiza” | `analiza [fișier]` | scheletul celor șase capitole (unelte, viteză, rețetă · terminate · în lucru · parcate · erori · propuneri), umplut din hub, cu locurile `<centrul: …>` de completat | ~340 de rânduri |

## Cum se cheamă
```
centru/unelte/stare                              # după mutare; azi: echipa-25/e25-butoane-stare/unelte/stare
centru/unelte/stare-generala
centru/unelte/analiza centru/ANALIZA-2026-12-28.md   # fără nume de fișier scrie pe ecran
HUB=/cale/spre/o/copie  …/stare                  # probă pe o copie a hub-ului
```
Înainte: `git pull --rebase` în hub (uneltele **nu** aduc singure hub-ul la zi; rândul de sus din `stare` arată ora ultimului commit).

**Atenție la mutare:** în `centru/unelte/` există deja un `stare` (cel vechi, cu drumuri fixe și cu `control`). Centrul alege: îl înlocuiește, sau îl pune pe acesta sub alt nume (de ex. `stare-1`). Eu nu am atins `centru/`.

## Ce NU fac
- **Nu schimbă nimic**: fără commit, push, `git pull`, fără fișiere scrise în hub. Singura scriere: `analiza <fișier>`, în fișierul numit de tine.
- **Nu vorbesc cu nimeni**: fără punte, Dispecer, stație, laptop, chei sau adrese. Citesc doar fișierele hub-ului.
- **Nu judecă și nu propun.** Tot ce apare e copiat dintr-un fișier; propunerile centrului lipsesc cu totul (sunt locurile `<centrul: …>`).
- **Nu măsoară.** Cifrele sunt cele scrise în rapoarte; dacă raportul greșește, greșește și unealta.
- **Nu știu ce nu e scris în hub**: o sesiune fără fișier în `in-lucru/` apare „fără semn” (azi: `kronos`, `suita-office`); starea plăcii e ultimul rând scris de centru, nu placa însăși.

## Unde ghicesc (de verificat cu ochii)
- **Următoarea pornire** (`stare-generala`): citită din ultimul rând cu „Orare după…” / „ORAR NOU” din `centru/PREDARE.md` (bucata sesiunii până la „;”, orarul de forma `minut ore`, UTC dacă nu scrie `Europe/Bucharest`). Fără orar recunoscut scrie `?`. O pornire făcută de mână nu se vede.
- **„sigur OS / sigur motor”**: caut codul cererii pe același rând cu „sigur” în dosarele celor două revizii. „da” = există un astfel de rând, **nu** că revizia a spus „sigur” despre toată cererea. „candidat” = codul apare lângă un `cand-…` în `placa/COADA.md`, `centru/PREDARE.md` sau `COMENZI.md`.
- **„așteaptă da”** (`stare`): doar rândurile din `stare/*.md` cu „aștept da” / „AM NEVOIE DE TINE”, plus numărul de puncte din `ACUM.md`. Ce a cerut centrul lui Adrian în chat nu e în hub.
- **`analiza`**: împărțirea pe capitole e după cuvinte („gata”, „preluat”, „blocat”, „parcat”, „NU TRECE”…). O comandă cu părți gata și părți în lucru apare și la 2a, și la 3b. La 5a un raport poate apărea doar pentru că pomenește cuvintele.
- Rândurile lungi sunt tăiate (150–240 de caractere); întregul e în fișierul numit pe rând.
