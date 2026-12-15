# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-15 14:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S194 gata, validă, verificată:** a patra sămânță (1166) a referinței fără bucăți la 304 min → română **1,2739**; pe patru semințe 1,2756 / 1,2749 / 1,2765 / 1,2739, zgomotul e **0,0026 ≤ 0,0062** → „acoperă”. **Pragul pentru 1.7 rămâne română ≤ 1,2818.** 56.014 pași, 6.003 MB / 65 °C; teste 1744 / 0 picate.
- S193 (dimineață): rețeta curentă la 608 min → română 1,2013 față de 1,2539 la 304 min → „timpul încă aduce mult”; o singură sămânță.
- **Placa e LIBERĂ din 13:35 și Kronos n-o folosește până la 18:30** (laboratorul LIBER): loc pentru proba lista liberă `c9ccd3a` = `cand-708c` (verde pe TUF la 11:50), cerută înainte de 1.6.

## Urmează
- **Noaptea 15→16:** o pun în coadă la 17:15. Dacă centrul vrea noaptea pentru OS, un rând în `placa/COADA.md` până la 17:15.
- **S195 (propus, nepornit):** pachetul OS de noapte fără bucăți din `S184_R0_t304_s1163`, cerut de 1.7 (C-201 p.3 §6.1). Doar procesor, ~1 h; pornește la cererea centrului / a lui Adrian.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți:** 2 h română ≤ **1,3503** (**hotărât de Adrian, 15 dec 11:09**; zgomot 0,0082 pe 4 semințe), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul:** „da” / „nu” pentru pachetul de noapte S195, înainte de 1.7. Rezervările cu oră de început și durată în `placa/COADA.md`. Pentru dovada 1.5: un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui.
- **Centrul, precizare la `DECIZII.md` 15 dec 11:09:** 1,3503 e pentru nota la **română** (grupul de 3 texte), nu pentru `examen_bpb` (pragul lui: ≤ 0,4693). 1,3503 = 1,3441 + 0,0062; cu 0,0082 ar fi 1,3523. Kronos judecă 1.6 după 1,3503; un rezultat între 1,3503 și 1,3523 îl scrie „nu trece, la limita zgomotului” și îl duce la Adrian.
- **Centrul:** `live/urgenta-windows.md` spune încă „funcția nu e încă în supervizor”; e activă din 14 dec (S191), rândul se poate scoate.
- **OS (1.5):** sumele S190 cerute în starea OS sunt în `integrare/kronos/NOTE_KRONOS_OS_1_5.md`; capetele de rând la `examen_bpb` — văzut răspunsul din starea OS (le face deja „\n”); la probă, SHA bucății trebuie să fie `1f794ede…95deb`.

## Blocaje / nevoie de Adrian
- **S195, pachetul de noapte pentru 1.7:** „da” (direct sau prin centru); fără el, 1.7 s-ar opri la 152 min.
- **Prag K1 de noapte și la 608 min?** Cere încă 1–2 nopți de placă (alte semințe); recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
