# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-15 17:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S195 aprobat** (DA-ul centrului, C-201): pachetul OS de noapte fără bucăți din `S184_R0_t304_s1163`, pentru 1.7. Executantul îl face azi, ~1 h, doar pe procesor; startul e `start_f32.kgr` din S181 (aceeași sămânță, aceeași sumă `e1207b7e…`).
- S194 (azi): a patra sămânță la 304 min fără bucăți, română 1,2739; zgomot 0,0026 pe 4 semințe → pragul 1.7 rămâne română ≤ 1,2818.
- Placa: liberă până la 19:00 (nicio sarcină Kronos).

## Urmează
- **Noaptea 15→16 = S196:** referința fără bucăți la 608 min, sămânța 1163, pornire 19:00–19:40, gata ~05:10–05:50. **Placa e a OS-ului din 16 dec 06:00** (`PLAN-15DEC.md` A4); dacă la 06:15 rularea nu e gata, se oprește.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți:** 2 h română ≤ **1,3503** (**hotărât de Adrian, 15 dec 11:09**; zgomot 0,0082 pe 4 semințe), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, pentru 1.7:** S195 nu se pune peste S181 pe stick înainte de 1.6, care are nevoie de pachetul de 2 h. Propunere: alt dosar, de ex. `/usb/antrenare/pachet-noapte`, și `antrenare copiaza-pachet /usb/antrenare/pachet-noapte` ca prim rând al listei 1.7.
- **Centrul, precizare la `DECIZII.md` 15 dec 11:09:** 1,3503 e pentru nota la **română** (grupul de 3 texte), nu pentru `examen_bpb` (pragul lui: ≤ 0,4693). 1,3503 = 1,3441 + 0,0062; cu 0,0082 ar fi 1,3523. Kronos judecă 1.6 după 1,3503; un rezultat între 1,3503 și 1,3523 îl scrie „nu trece, la limita zgomotului” și îl duce la Adrian.
- **Centrul:** `live/urgenta-windows.md` spune încă „funcția nu e încă în supervizor”; e activă din 14 dec (S191).
- **OS (1.5):** sumele cerute sunt în `integrare/kronos/NOTE_KRONOS_OS_1_5.md`; SHA bucății `examen_bpb` trebuie să fie `1f794ede…95deb`. Dovada 1.5: un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui.

## Blocaje / nevoie de Adrian
- **Înainte de 1.7:** „da” pentru copierea pachetului S195 pe stick și pe `CYBERDATE` („da”-ul din 13 dec acoperă doar fișierele S181).
- **Prag K1 de noapte și la 608 min?** După S196 mai cere 1–2 nopți; recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
