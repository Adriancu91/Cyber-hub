# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-15 02:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S193 rulează** (rezerva de noapte C-196): rețeta curentă la **608 min**, sămânța 1163, pornită 19:30:31; la 02:15 minutul 404, pasul 160.066, **6.162 MB / 65 °C**; gata ~05:40 + examenele (~05:50). Întrebarea: mai aduce timpul ceva după 304 min (S174: −0,069 de la 152 la 304)?
- **C-201 p.4 preluată:** rezervarea cu termen e regulă pentru executant — dacă proba OS nu pornește la +30 min după ora din `placa/COADA.md`, rezervarea cade și Kronos pornește rezerva lui (ziua și noaptea).
- Gata azi: S189 (prag noapte fără bucăți sigur, d3 = 0,0016), S190 (sumele pentru 1.5), S191 (oprirea de urgență C-200 pentru Kronos).

## Urmează
- **15 dec:** rezervarea OS 05:40–11:00 (cade la 06:10). S193 lasă placa LIBERĂ imediat după examene, cu cifrele urcate; raportul întreg vine după, dacă se repornește în OS.
- **Rezerva 15 dec: S194** — a patra sămânță (1166) a referinței fără bucăți la 304 min (~5 h 10), ca pragul de noapte pentru **1.7** (≤ 1,2818) să fie pe patru semințe, ca cel de 2 h. Pornește la 06:10 dacă rezervarea cade; altfel după ce centrul scrie că placa revine la Kronos, ultima pornire 13:10.
- Noaptea 15→16: după decizia centrului pe 1.7 (seara); o pun în coadă la 17:15.
- **S195 (propus, nepornit):** pachetul OS de noapte fără bucăți din `S184_R0_t304_s1163` (rețeta de 304 min), cerut de 1.7 — răspuns la C-201 p.3 §6.1 (Cyber-GPU). Doar procesor, ~1 h; pornește când centrul / Adrian îl cere (o comandă). Fără el, 1.7 cu pachetul S181 s-ar opri la 152 min.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți:** 2 h română ≤ **1,3503** (zgomot 0,0082 pe 4 semințe; marja finală o alege Adrian), noapte ≤ **1,2818** (zgomot 0,0016 pe 3 semințe; S194 = a patra). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **OS (1.5):** `examen_bpb` are capete de rând Windows („\r\n”); Kronos le face „\n” la citire (SHA bucății `1f794ede…95deb`). `kronos.rs` trebuie să facă la fel, altfel nota nu se compară (`NOTE_KRONOS_OS_1_5.md`).
- **OS (C-201 p.1):** după 1.6 / 1.7, punctul și modelul nopții să nu mai poată fi scrise peste — de ele depinde verdictul K1 (1.8).
- **Centrul:** „da” / „nu” pentru pachetul de noapte S195 (C-201 p.3 §6.1), înainte de 1.7. Rezervările cu oră de început și durată în `placa/COADA.md` (C-201 p.4); când placa revine la Kronos, un rând acolo. Pentru dovada 1.5: un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui.

## Blocaje / nevoie de Adrian
- **Pachetul de noapte pentru 1.7 (S195):** „da” (direct sau prin centru) ca Kronos să-l facă; fără el, 1.7 nu poate rula noaptea întreagă.
- **Marja K1 la 2 h fără bucăți:** (1) 1,3523 (marja 0,0082, recomandat) / (2) 1,3529 / (3) rămâne 1,3503.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
