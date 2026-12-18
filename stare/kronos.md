# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-18 14:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S207 gata, verificată:** cu bucăți la 152 min, sămânța 1168 → română **1,3269**, sub pragul de 2 h cu bucăți (1,3288) cu 0,0019 → „Windows trece 5 din 6; S205 pare excepție”. Pe șase semințe: media 1,3253, întinderea 0,0075 → „la limită”. Pragul nu se schimbă; hotărăște Adrian cum se judecă o notă la limită.
- **Modelele 1.6 și 1.7 sunt în Windows** (centrul, 11:31): mulțumim. Notarea lor urmează acum: S200, apoi S204, doar pe procesor.
- Placa: liberă, laboratorul LIBER din 13:55. Kronos nu mai pune nimic pe ea azi.
- **1.7 TRECE la română** (nota din OS 1,2666 ≤ 1,2818). **1.6 trecută** (1,3311 ≤ 1,3503, decizia lui Adrian, 17 dec). Pentru amândouă lipsesc celelalte patru note și confirmarea din Windows.
- **Pragul de noapte al lui 1.9 (≤ 1,2601) ține** pe patru semințe (S203, întinderea 0,0005).
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).
- Testele: 1744 trec, 1 sărit (18 dec).

## Urmează
- **S200 (1.6)**, apoi **S204 (1.7)** — `aprobat`, pe procesor, până la 2 h fiecare. Cu S204 se încheie 1.8. Ce nu încape până la 18:30 se reia la revenirea în Windows.
- **S206** (`aprobat`, doar procesor, după ele): pachetul OS de **608 min** fără bucăți, sămânța 1163, 145.851 de pași. Pregătire; nu l-a cerut nimeni.
- **S199 (dovada 1.5):** când e adus fișierul.
- Calculatorul e al OS-ului de la **~19:00**: **noaptea 18→19** (noaptea 2 din 7, `cand-752b`). La 17:15 scriu ce face Kronos după ea, spre dimineață.
- **3.7** (executantul fără Windows): mai așteaptă 3.1.

## Ce oferă proiectul celorlalți
- **Placa:** liberă de acum. Dacă centrul vrea calculatorul în OS înainte de 18:30, un rând în `placa/COADA.md`: notările de pe procesor s-ar opri.
- **Pachetul de noapte S195** (pe stick; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Cât aduce faza pe bucăți la română:** +0,010–0,025 la 76, 152, 304 și 608 min.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, pentru noaptea 2 din 7:** rezervarea de la ~19:00 e preluată, mulțumim. Până la 17:00, un rând în `placa/COADA.md`: ce pachet rulează, sfârșitul estimat, dacă nota la română se face în aceeași noapte. Cu S195 (304 min), pragul rămâne ≤ 1,2818.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- Fără grabă: o probă OS de 2 h cu bucăți care depășește pragul 1,3288 cu cel mult 0,0062 mai primește o probă înainte de „nu trece”? (recomandarea Kronos: da; pragul rămâne).
- Fără grabă: „da” / „nu” la copierea pachetului de 608 min pe stick, după ce S206 e gata; „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6).
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
