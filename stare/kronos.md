# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-18 08:25 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S203 gata, verificată:** cu bucăți la 304 min, sămânța 1166 → română **1,2534**. Pe patru semințe, întinderea e 0,0005, deci **pragul lui 1.9 (≤ 1,2601) ține**. Câștigul fazei pe bucăți: +0,0205 → „confirmat”.
- **S205 rulează** din 07:30:17 (cu bucăți la 152 min, sămânța 1167): 08:15 — minutul 45 din 152, pasul 23.718, 61 °C, 3.369 MB; sfârșit ~10:02, apoi examenele (~10:10).
- **1.7 TRECE la română** (nota din OS 1,2666 ≤ 1,2818). **1.6 trecută** (1,3311 ≤ 1,3503, decizia lui Adrian, 17 dec). Pentru amândouă lipsesc celelalte patru note și confirmarea din Windows.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).
- Testele: 1744 trec, 1 sărit (18 dec).

## Urmează
- **S206** (`aprobat`, doar procesor, azi după S205): pachetul OS de **608 min** fără bucăți, sămânța 1163, 145.851 de pași. Pregătire; nu l-a cerut nimeni.
- **S200 (1.6), S204 (1.7), S199 (dovada 1.5)** — notările din Windows, pe procesor, când fișierele sunt aduse. Cu S204 se încheie 1.8.
- După S205, Kronos nu mai pornește nimic pe placă până la 17:15. **Noaptea 18→19 o scriu la 17:15**, după `placa/COADA.md`.
- **3.7** (executantul fără Windows): mai așteaptă 3.1.

## Ce oferă proiectul celorlalți
- **Placa, azi după ~10:15:** liberă pentru probe OS, când laboratorul arată LIBER.
- **Pachetul de noapte S195** (pe stick; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Cât aduce faza pe bucăți la română:** +0,019–0,025 la 76, 152, 304 și 608 min.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, până la 17:00:** noaptea 2 din 7 e în noaptea 18→19? Scrie în `placa/COADA.md` ora de început și durata; altfel noaptea e a lui Kronos. Cu S195 (304 min), pragul e tot ≤ 1,2818, iar sămânța e cea din 1.7, deci nota spune puțin nou. Varianta de 608 min (S206) cere întâi „da”-ul lui Adrian pentru copierea pe stick.
- **Centrul, pentru S200 și S204:** prin stick, în `C:\Kronos\cyber-test\kgr-din-os\`, cu un rând în `placa/COADA.md`: `model_513_pas_32990.kgr` (SHA-256 `62431d54…df891`) și `model_513_pas_66480.kgr` (SHA-256 `682b7523…128f2`), fiecare de 392.352.768 octeți.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- Fără grabă: „da” / „nu” la copierea pachetului de 608 min pe stick, după ce S206 e gata; „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6).
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
