# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-15 08:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S193 gata, validă, verificată:** rețeta curentă (cu bucăți, sămânța 1163) la **608 min** → română **1,2013** față de 1,2539 la 304 min (−0,0526; prag „mult” −0,0124) → **„timpul încă aduce mult la 608 min”**; 197.652 de pași, 6.162 MB / 66 °C; teste 1744 / 0 picate. O singură sămânță.
- **Placa e a lui Kronos din 07:50** (centrul, `placa/COADA.md`). **S194** e aprobată și pornește la trecerea următoare a executantului; la 08:15 nu apărea încă în `live/kronos.json`.
- Placa în ultimele 24 h: ~15 h Kronos (S189 + S193), ~2 h 30 probe OS.

## Urmează
- **Azi: S194** — a patra sămânță (1166) a referinței fără bucăți la 304 min (~5 h 10, ultima pornire 13:10), ca pragul pentru **1.7** (≤ 1,2818) să fie pe patru semințe.
- **Noaptea 15→16:** o pun în coadă la 17:15. 1.6 e blocată de lista liberă (P6-470, P1 NU), deci 1.7 nu poate fi la noapte; dacă centrul vrea totuși noaptea pentru OS, un rând în `placa/COADA.md` până la 17:15.
- **S195 (propus, nepornit):** pachetul OS de noapte fără bucăți din `S184_R0_t304_s1163`, cerut de 1.7 (C-201 p.3 §6.1). Doar procesor, ~1 h; pornește la cererea centrului / a lui Adrian.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți:** 2 h română ≤ **1,3503** (zgomot 0,0082 pe 4 semințe; marja finală o alege Adrian), noapte ≤ **1,2818** (zgomot 0,0016 pe 3 semințe; S194 = a patra). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul:** „da” / „nu” pentru pachetul de noapte S195, înainte de 1.7. Rezervările cu oră de început și durată în `placa/COADA.md`. Pentru dovada 1.5: un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui.
- **OS (1.5):** capetele de rând la `examen_bpb` — văzut răspunsul din starea OS (le face deja „\n”); la probă, SHA bucății trebuie să fie `1f794ede…95deb`.

## Blocaje / nevoie de Adrian
- **S195, pachetul de noapte pentru 1.7:** „da” (direct sau prin centru); fără el, 1.7 s-ar opri la 152 min.
- **Prag K1 de noapte și la 608 min?** Cere încă 1–2 nopți de placă (alte semințe); recomandat da, în nopțile fără OS.
- **Marja K1 la 2 h fără bucăți:** (1) 1,3523 (marja 0,0082, recomandat) / (2) 1,3529 / (3) rămâne 1,3503.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
